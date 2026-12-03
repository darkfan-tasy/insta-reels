#!/usr/bin/env python3
"""Permanent storage for reels on Google Drive: My Drive/Reel to Hire/<reel folder>/...
(the cloud container is wiped after a session; git ignores audio + mp4). Uploader adapted from
intraday-system/drive_sync.py (same OAuth login, same resumable 8 MB chunks, no file-size limit).

  python3 template/drive_put.py put reel08-cdn/out/reel08.mp4 reel08-cdn/out/reel08-cover.png --dest reel08-cdn
  python3 template/drive_put.py put reel08-cdn/voice/bunty-full --dest reel08-cdn/voice     # a whole folder
  python3 template/drive_put.py ls [--dest reel08-cdn]                                       # what is there
  python3 template/drive_put.py pull --dest reel08-cdn/reel08.mp4 /tmp/reel08.mp4            # download one file
  python3 template/drive_put.py check                                                         # login + root folder OK?

Auth: env GDRIVE_OAUTH_JSON = {"client_id", "client_secret", "refresh_token"} (made by intraday-system's
`drive_auth.py --device`; the same value works here). Scope drive.file: the app sees ONLY files/folders it
created itself, so "Reel to Hire" is the folder this script made (a folder of the same name made by hand or by
the Drive connector is invisible to it). Access token kept in memory only, never printed.
put skips a file already on Drive with the same md5, replaces a changed one in place, and resumes an
interrupted upload when re-run (session URLs in ~/.cache/reels-drive-sessions.json).
"""
import argparse, hashlib, json, os, sys, time

import requests

API = "https://www.googleapis.com/drive/v3/files"
UPLOAD_API = "https://www.googleapis.com/upload/drive/v3/files"
FOLDER_MIME = "application/vnd.google-apps.folder"
ROOT_NAME = "Reel to Hire"
CHUNK = 8 << 20                      # multiple of 256 KiB
MIN_GAP = 0.3                        # seconds between API calls
SESSIONS = os.path.expanduser("~/.cache/reels-drive-sessions.json")


def q_esc(name):
    return name.replace("\\", "\\\\").replace("'", "\\'")


class Drive:
    def __init__(self):
        raw = os.environ.get("GDRIVE_OAUTH_JSON", "").strip()
        if not raw:
            sys.exit("GDRIVE_OAUTH_JSON is not set (environment settings: same value as for intraday-system). "
                     "Then start a new session.")
        try:
            c = json.loads(raw)
            self.cred = {k: c[k] for k in ("client_id", "client_secret", "refresh_token")}
        except (ValueError, KeyError):
            sys.exit("GDRIVE_OAUTH_JSON must be JSON with client_id, client_secret, refresh_token")
        self.s = requests.Session()
        self.s.headers["User-Agent"] = "reels-drive-put"
        self.token, self.last, self.calls = None, 0.0, 0

    def _refresh(self):
        r = requests.post("https://oauth2.googleapis.com/token", timeout=30, data=dict(self.cred, grant_type="refresh_token"))
        if r.status_code != 200:
            err = r.json().get("error", r.status_code) if "json" in r.headers.get("content-type", "") else r.status_code
            sys.exit(f"Drive login failed ({err}): refresh token expired/revoked? Run intraday-system's "
                     "`python3 drive_auth.py --device` and update GDRIVE_OAUTH_JSON in the environment settings.")
        self.token = r.json()["access_token"]
        self.s.headers["Authorization"] = "Bearer " + self.token

    def req(self, method, url, ok=(200,), tries=6, **kw):
        if self.token is None:
            self._refresh()
        err = ""
        for attempt in range(tries):
            wait = self.last + MIN_GAP - time.monotonic()
            if wait > 0:
                time.sleep(wait)
            self.last = time.monotonic(); self.calls += 1
            try:
                r = self.s.request(method, url, timeout=120, **kw)
            except requests.RequestException as e:
                err = type(e).__name__
            else:
                if r.status_code in ok:
                    return r
                err = f"HTTP {r.status_code}: {r.text[:300]}"
                if r.status_code == 401 and attempt == 0:
                    self._refresh(); continue
                if r.status_code not in (429, 500, 502, 503, 504) and not (r.status_code == 403 and "rate" in r.text.lower()):
                    raise RuntimeError(err)
            if attempt + 1 < tries:
                time.sleep(2 ** (attempt + 1))
        raise RuntimeError(f"gave up after {tries} tries: {err}")

    def find(self, name, parent, folder=None):
        q = f"name='{q_esc(name)}' and '{parent}' in parents and trashed=false"
        if folder is not None:
            q += f" and mimeType{'=' if folder else '!='}'{FOLDER_MIME}'"
        return self.req("GET", API, params={"q": q, "fields": "files(id,name,size,md5Checksum,mimeType)",
                                            "pageSize": 10, "spaces": "drive"}).json().get("files", [])

    def children(self, folder_id):
        out, tok = [], None
        while True:
            p = {"q": f"'{folder_id}' in parents and trashed=false", "pageSize": 1000,
                 "fields": "nextPageToken,files(id,name,size,mimeType,modifiedTime)"}
            if tok:
                p["pageToken"] = tok
            j = self.req("GET", API, params=p).json()
            out += j.get("files", []); tok = j.get("nextPageToken")
            if not tok:
                return out

    def folder(self, name, parent, create=True):
        hits = self.find(name, parent, folder=True)
        if len(hits) > 1:
            raise RuntimeError(f"{len(hits)} folders named {name!r} in one place: fix by hand")
        if hits:
            return hits[0]["id"]
        if not create:
            return None
        return self.req("POST", API, params={"fields": "id"},
                        json={"name": name, "mimeType": FOLDER_MIME, "parents": [parent]}).json()["id"]

    def path_folder(self, sub, create=True):
        fid = self.folder(ROOT_NAME, "root", create=create)
        for part in [x for x in (sub or "").split("/") if x]:
            if fid is None:
                return None
            fid = self.folder(part, fid, create=create)
        return fid

    def upload(self, local, parent, existing=None):
        size = os.path.getsize(local)
        key = f"{os.path.abspath(local)}|{size}|{os.path.getmtime(local)}|{parent}|{existing['id'] if existing else ''}"
        st = load_sessions(); uri = st.get(key); off = 0
        if uri is None:
            hdr = {"X-Upload-Content-Length": str(size), "X-Upload-Content-Type": "application/octet-stream"}
            if existing:
                r = self.req("PATCH", f"{UPLOAD_API}/{existing['id']}", params={"uploadType": "resumable"}, json={}, headers=hdr)
            else:
                r = self.req("POST", UPLOAD_API, params={"uploadType": "resumable"},
                             json={"name": os.path.basename(local), "parents": [parent]}, headers=hdr)
            uri = r.headers["Location"]; st[key] = uri; save_sessions(st)
        else:
            off = self._status(uri, size)
            if off is None:
                st.pop(key, None); save_sessions(st); return self.upload(local, parent, existing)
            if off == "done":
                st.pop(key, None); save_sessions(st); return None
            print(f"    resuming at {off/2**20:.1f} of {size/2**20:.1f} MB", flush=True)
        fails = 0
        with open(local, "rb") as f:
            while True:
                f.seek(off); buf = f.read(CHUNK)
                cr = f"bytes {off}-{off + len(buf) - 1}/{size}" if buf else f"bytes */{size}"
                try:
                    r = self.req("PUT", uri, ok=(200, 201, 308), tries=1, data=buf, headers={"Content-Range": cr})
                except RuntimeError as e:
                    fails += 1
                    if fails > 6:
                        raise RuntimeError(f"{local}: upload kept failing ({e}); re-run put to resume")
                    time.sleep(2 ** fails)
                    nxt = self._status(uri, size)
                    if nxt is None:
                        raise RuntimeError(f"{local}: upload session lost; re-run put")
                    if nxt == "done":
                        st = load_sessions(); st.pop(key, None); save_sessions(st); return None
                    off = nxt; continue
                fails = 0
                if r.status_code in (200, 201):
                    st = load_sessions(); st.pop(key, None); save_sessions(st); return r.json()
                rng = r.headers.get("Range")
                off = int(rng.split("-")[1]) + 1 if rng else 0

    def _status(self, uri, size):
        try:
            r = self.req("PUT", uri, ok=(200, 201, 308, 404, 410), data=b"", headers={"Content-Range": f"bytes */{size}"})
        except RuntimeError:
            return None
        if r.status_code in (404, 410):
            return None
        if r.status_code in (200, 201):
            return "done"
        rng = r.headers.get("Range")
        return int(rng.split("-")[1]) + 1 if rng else 0


def load_sessions():
    try:
        return json.load(open(SESSIONS))
    except (OSError, ValueError):
        return {}


def save_sessions(st):
    os.makedirs(os.path.dirname(SESSIONS), exist_ok=True)
    tmp = SESSIONS + ".tmp"
    with open(tmp, "w") as f:
        json.dump(st, f)
    os.chmod(tmp, 0o600)
    os.replace(tmp, SESSIONS)


def md5(path):
    h = hashlib.md5()
    with open(path, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def cmd_put(d, paths, dest):
    jobs = []
    for p in paths:
        if os.path.isdir(p):
            base = os.path.basename(os.path.normpath(p))
            for dp, dns, fns in os.walk(p):
                dns.sort()
                rel = os.path.relpath(dp, p)
                for fn in sorted(fns):
                    if fn.endswith(".tmp") or fn == ".DS_Store":
                        continue
                    sub = "/".join(x for x in [dest or base, "" if rel == "." else rel.replace(os.sep, "/")] if x)
                    jobs.append((os.path.join(dp, fn), sub))
        elif os.path.isfile(p):
            jobs.append((p, dest or ""))
        else:
            sys.exit(f"not found: {p}")
    up = same = 0; folders = {}
    for local, sub in jobs:
        if sub not in folders:
            folders[sub] = d.path_folder(sub)
        parent, name = folders[sub], os.path.basename(local)
        hits = d.find(name, parent, folder=False)
        if len(hits) > 1:
            raise RuntimeError(f"{sub}/{name}: {len(hits)} copies on Drive: fix by hand")
        ex = hits[0] if hits else None
        if ex and ex.get("md5Checksum") == md5(local):
            same += 1; continue
        d.upload(local, parent, ex); up += 1
        print(f"  {'updated' if ex else 'uploaded'} {ROOT_NAME}/{sub + '/' if sub else ''}{name} "
              f"({os.path.getsize(local)/2**20:.2f} MB)", flush=True)
    print(f"put: {up} uploaded, {same} already there, {d.calls} API calls")


def cmd_ls(d, dest):
    fid = d.path_folder(dest, create=False)
    if fid is None:
        sys.exit(f"{ROOT_NAME}/{dest or ''}: no such folder")
    kids = d.children(fid)
    for k in sorted(kids, key=lambda k: k["name"]):
        print(f"  {'dir ' if k['mimeType'] == FOLDER_MIME else int(k.get('size', 0)):>10}  {k['name']}")
    print(f"{ROOT_NAME}/{dest or ''}: {len(kids)} entries")


def cmd_pull(d, dest, out):
    sub, name = os.path.split(dest or "")
    parent = d.path_folder(sub, create=False) if name else None
    hits = d.find(name, parent, folder=False) if parent else []
    if len(hits) != 1:
        sys.exit(f"{ROOT_NAME}/{dest}: {len(hits)} matching files, nothing downloaded")
    r = d.req("GET", f"{API}/{hits[0]['id']}", params={"alt": "media"})
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    with open(out + ".tmp", "wb") as f:
        f.write(r.content)
    os.replace(out + ".tmp", out)
    print(f"pulled {ROOT_NAME}/{dest} -> {out} ({len(r.content)} bytes)")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cmd", choices=["put", "ls", "pull", "check"])
    ap.add_argument("paths", nargs="*")
    ap.add_argument("--dest", default="")
    a = ap.parse_args()
    d = Drive()
    if a.cmd == "put":
        cmd_put(d, a.paths, a.dest)
    elif a.cmd == "ls":
        cmd_ls(d, a.dest)
    elif a.cmd == "pull":
        if len(a.paths) != 1:
            sys.exit("pull needs --dest <path on Drive> and one local output path")
        cmd_pull(d, a.dest, a.paths[0])
    else:
        fid = d.path_folder("")
        print(f"Drive OK: My Drive/{ROOT_NAME} id {fid}")


if __name__ == "__main__":
    main()
