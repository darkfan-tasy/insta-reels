#!/usr/bin/env python3
"""Post a finished reel through the Instagram app on the Jarvis phone (adb). Phone only, not the cloud.

  python3 template/ig_post.py REEL.mp4 COVER.png CAPTION.txt            # prepares everything, stops on the last screen
  python3 template/ig_post.py REEL.mp4 COVER.png CAPTION.txt --share    # ...and taps Share (ONLY after Anupam's yes)

Route (tested 27 Dec 2026 up to the screen before Share): video + cover are copied to the phone's gallery as the newest items,
Instagram: Create (+) -> REEL tab -> newest video -> "Not now" (Edits promo) -> Next -> Edit cover -> Add from camera roll ->
newest image -> Finished (tick) -> Write a caption (typed with `adb input text`: ASCII ONLY, newlines via ENTER) -> Next.
Checks the logged-in account (--account, default reeltohire) before sharing.
"""
import argparse, os, re, shlex, subprocess, sys, time, pathlib
ADB = ["/data/data/com.termux/files/usr/bin/adb", "-s", "127.0.0.1:5555"]
PKG = "com.instagram.android"

def sh(*a, **k): return subprocess.run(ADB + ["shell", *a], capture_output=True, text=True, **k).stdout
def nodes():
    sh("uiautomator", "dump", "/sdcard/ui.xml"); x = sh("cat", "/sdcard/ui.xml"); out = []
    for n in re.findall(r'<node [^>]*>', x):
        mt, md = re.search(r' text="([^"]*)"', n), re.search(r'content-desc="([^"]*)"', n)
        mb = re.search(r'bounds="\[(\d+),(\d+)\]\[(\d+),(\d+)\]"', n)
        if not mb: continue
        t, d = mt.group(1) if mt else "", md.group(1) if md else ""
        x1, y1, x2, y2 = map(int, mb.groups())
        out.append((t, d, (x1 + x2) // 2, (y1 + y2) // 2))
    return out
def find(label, contains=False, ns=None):
    for t, d, x, y in ns or nodes():
        if (x, y) != (0, 0) and (label in (t, d) or (contains and (label in t or label in d))): return x, y
def tap_where(what, pred, wait=3):
    """Tap the first node whose (text, desc, y) passes pred: for labels Instagram changes ("Profile, updates",
    "Create a post, story, reel or live video")."""
    mine()
    p = next(((x, y) for t, d, x, y in nodes() if (x, y) != (0, 0) and pred(t or "", d or "", y)), None)
    if not p: sys.exit(f"STOP: {what} not on screen (Instagram layout changed?)")
    sh("input", "tap", str(p[0]), str(p[1])); time.sleep(wait)
def tap_profile(): tap_where("the Profile tab", lambda t, d, y: y > 1800 and (d.startswith("Profile") and "picture" not in d), wait=4)
def tap_create(): tap_where("the Create (+) button", lambda t, d, y: y < 400 and d.startswith("Create"), wait=4)
def read_inbox(account):
    """READ ONLY: after a post, open the app's Messages tab and save the visible chats (and Requests count) to
    /tmp/ig-inbox-<account>.txt, so the daily job can tell Anupam about replies. Never opens or answers a chat."""
    try:
        time.sleep(15); relaunch()  # after Share the app shows the upload/reel view, which has no tab bar
        tap_where("the Messages tab", lambda t, d, y: y > 1800 and d.startswith("Message"), wait=5)
        if not find("Primary"):  # a one-time promo sheet on top (30 Dec: "Introducing the Instagram map"): Back closes it
            sh("input", "keyevent", "KEYCODE_BACK"); time.sleep(3)
        rows = [f"{t}\t{d}" for t, d, x, y in nodes() if (t or d) and 250 < y < 2150]
        pathlib.Path(f"/tmp/ig-inbox-{account}.txt").write_text("\n".join(rows))
        print(f"INBOX saved: /tmp/ig-inbox-{account}.txt ({len(rows)} labels)")
        tap_where("the Home tab", lambda t, d, y: y > 1800 and d.startswith("Home"), wait=2)
    except SystemExit as e:
        print("inbox not read:", e)
def mine():
    """While we work, Instagram must stay in front; if anyone else takes the screen we stop at once and leave it alone."""
    fg = (focus() or ("?", ""))[0]
    if fg != PKG:
        global prev; prev = None
        sys.exit(f"STOP: {fg} came to the front while posting (someone else is using the phone); stopped, nothing shared")
def tap(label, contains=False, wait=3, required=True):
    mine(); p = find(label, contains)
    for _ in range(2 if required else 0):  # slow screens (28 Dec: 'Add from camera roll' came late once): look again
        if p: break
        time.sleep(3); mine(); p = find(label, contains)
    if not p:
        if required:
            pathlib.Path("/tmp/ig-stop-screen.txt").write_text("\n".join(f"{y}\t{t!r}\t{d!r}" for t, d, x, y in nodes() if t or d))
            sys.exit(f"STOP: '{label}' not on screen (Instagram layout changed?) - labels on screen: /tmp/ig-stop-screen.txt")
        return False
    sh("input", "tap", str(p[0]), str(p[1])); time.sleep(wait); return True
# ---- sharing the phone safely (added 27 Dec 2026) -------------------------------------------------------------------------
# One Instagram job at a time: every job takes LOCK (flock) for its whole run, so Reel to Hire's morning post and
# ExplainFrame's evening post can never collide. Before touching the screen it waits until nobody is using the phone:
# for IDLE_MIN minutes: no touch, no other uiautomator, and only Jarvis/launcher/Instagram in front (see FREE_APPS). Gives up after WAIT_MAX.
LOCK = "/data/data/com.termux/files/home/.instagram-app.lock"
IDLE_MIN, WAIT_MAX = 3, 40
# Only start while one of these is in front, steadily for IDLE_MIN minutes. Chrome in front = Jarvis's browser may be working
# (27 Dec: a Swiggy web task ran with no touches at all), so Chrome or any other app means "busy". Injected adb taps do NOT
# reset the touch timer, so the foreground app is the main signal. Another app that was LEFT open (no touch for
# ABANDON_MIN, screen frozen) does not block: see take_phone.
FREE_APPS = {"com.jarvis.app", PKG, "com.google.android.apps.nexuslauncher", "com.android.launcher3", "com.sec.android.app.launcher",
             "com.miui.home", "com.oneplus.launcher", "com.nothing.launcher", "NotificationShade"}
def idle_ms():
    m = re.search(r"lastUserActivityTime=\d+ \((\d+) ms ago\)", sh("dumpsys", "power"))
    return int(m.group(1)) if m else 0
def focus():
    w = sh("dumpsys", "window")
    m = re.search(r"mCurrentFocus=Window\{\S+ \S+ ([\w.]+)/([\w.$]+)\}", w)
    if m: return (m.group(1), m.group(2))
    # Popups/dialogs (e.g. "Continue editing your draft?") have no activity name: "Window{id u0 .}". Use its owner package.
    m = re.search(r"mCurrentFocus=Window\{(\S+) ", w)
    if m:
        o = re.search(re.escape(m.group(1)) + r" [^}]*\}:.*?package=([\w.]+)", sh("dumpsys", "window", "windows"), re.S)
        if o: return (o.group(1), "popup")
    return None
ABANDON_MIN = 10
def screen_hash():
    """Hash of the screen without the status bar (clock) and the navigation bar; None if it can't be read."""
    import hashlib
    raw = subprocess.run(ADB + ["exec-out", "screencap"], capture_output=True).stdout
    if len(raw) < 16: return None
    w, h = int.from_bytes(raw[0:4], "little"), int.from_bytes(raw[4:8], "little")
    off = len(raw) - w * h * 4
    if w <= 0 or h <= 0 or off < 12: return None
    row = w * 4
    return hashlib.sha1(raw[off + row * (h // 10): off + row * (h - h // 12)]).hexdigest()
def take_phone():
    import fcntl
    f = open(LOCK, "w"); t0 = time.time()
    while True:
        try: fcntl.flock(f, fcntl.LOCK_EX | fcntl.LOCK_NB); break
        except BlockingIOError:
            if time.time() - t0 > WAIT_MAX * 60: sys.exit("STOP: another Instagram job held the lock for too long")
            print("waiting: another Instagram job is running"); time.sleep(30)
    calm_since, last_hash = None, {}
    while True:
        busy = []
        if idle_ms() < IDLE_MIN * 60000: busy.append(f"phone touched {idle_ms() // 1000} s ago")
        if sh("pidof", "uiautomator").strip(): busy.append("another uiautomator is running (Jarvis?)")
        if "isKeyguardShowing=true" in sh("dumpsys", "window"):
            busy.append("the phone is LOCKED (Anupam has to unlock it; never bypassed)")
        fg = (focus() or ("?", ""))[0]
        if fg not in FREE_APPS:
            # Another app in front. Busy while it is alive; "left open" when nobody touched the phone for ABANDON_MIN
            # and its screen (minus the status bar clock) has not changed since the last check: Jarvis's browser
            # brings the Jarvis app back itself when its steps end, so a frozen Chrome is not a running web task.
            h = screen_hash(); frozen = h is not None and h == last_hash.get(fg); last_hash[fg] = h
            if not (frozen and idle_ms() >= ABANDON_MIN * 60000):
                busy.append(f"{fg} is in front and in use (Jarvis's browser or the user)")
        calm_since = None if busy else (calm_since or time.time())
        if not busy and time.time() - calm_since >= IDLE_MIN * 60: break
        if not busy: busy.append("checking the phone stays free")
        if time.time() - t0 > WAIT_MAX * 60: sys.exit("STOP: phone stayed in use for " + str(WAIT_MAX) + " min: " + "; ".join(busy))
        print("waiting:", "; ".join(busy)); time.sleep(30)
    f.write(str(os.getpid())); f.flush(); return f
prev = None
def give_back(prev):
    """Leave the phone as found: the app that was in front comes back (Jarvis, usually); never after someone else took it."""
    if prev and prev[0] != PKG and (focus() or ("",))[0] == PKG:
        sh("am", "start", "-n", f"{prev[0]}/{prev[1]}")
def active_account():
    """Open the Profile tab and read the handle in its top bar (plain text, y < 300). Returns (handle, (x, y))."""
    tap_profile()
    for t, d, x, y in nodes():
        if 0 < y < 300 and re.fullmatch(r"[a-z0-9._]{3,30}", t or ""): return t, (x, y)
    return None, None
def relaunch():
    sh("am", "force-stop", PKG); sh("monkey", "-p", PKG, "-c", "android.intent.category.LAUNCHER", "1"); time.sleep(7)
def ensure_account(target):
    """Make @target the active Instagram account: Profile tab -> handle in the top bar -> account list -> target.
    Checked again on the Profile tab afterwards; the app is relaunched so the next step starts from the home feed."""
    now, hdr = active_account()
    if not now: sys.exit("STOP: can't read the active account on the Profile tab (Instagram layout changed?)")
    if now != target:
        mine(); sh("input", "tap", str(hdr[0]), str(hdr[1])); time.sleep(3)
        if not tap(target, wait=6, required=False):
            sh("input", "keyevent", "KEYCODE_BACK")
            sys.exit(f"STOP: @{target} is not in the app's account list: add it in Instagram (Profile > account name > Add account)")
        relaunch(); now, _ = active_account()
        if now != target: sys.exit(f"STOP: tried to switch to @{target}, but the app shows @{now}")
        print(f"switched to @{target}")
    else: print(f"already on @{target}")
    relaunch()
def push_newest(local, remote):
    subprocess.run(ADB + ["push", local, remote], capture_output=True, check=True)
    sh("am", "broadcast", "-a", "android.intent.action.MEDIA_SCANNER_SCAN_FILE", "-d", "file://" + remote); time.sleep(2)
def type_text(text):
    bad = sorted({c for c in text if ord(c) > 126})
    if bad: sys.exit(f"STOP: caption has non-ASCII characters {bad}; make an ASCII version (no emoji/Devanagari)")
    for i, line in enumerate(text.split("\n")):
        if i: sh("input", "keyevent", "KEYCODE_ENTER")
        for k in range(0, len(line), 60):
            c = line[k:k + 60].replace(" ", "%s")
            if c: sh("input", "text", shlex.quote(c))

ap = argparse.ArgumentParser(); ap.add_argument("mp4", nargs="?"); ap.add_argument("cover", nargs="?"); ap.add_argument("caption", nargs="?")
ap.add_argument("--share", action="store_true")
ap.add_argument("--account", default="reeltohire", help="IG handle to post as; the app is switched to it if needed")
ap.add_argument("--switch-only", action="store_true", help="only switch the app to --account (test), post nothing")
ap.add_argument("--inbox-only", action="store_true", help="only switch to --account and save a read-only inbox snapshot")
a = ap.parse_args()
if a.inbox_only: a.switch_only = True
if not a.switch_only and not (a.mp4 and a.cover and a.caption): ap.error("mp4, cover and caption are needed")
cap = "" if a.switch_only else pathlib.Path(a.caption).read_text().strip()
type_check = [c for c in cap if ord(c) > 126]
if type_check: sys.exit(f"STOP: caption has non-ASCII characters {sorted(set(type_check))}")
lock = take_phone(); prev = focus()
try:
    sh("input", "keyevent", "KEYCODE_WAKEUP")
    sh("am", "force-stop", PKG); sh("monkey", "-p", PKG, "-c", "android.intent.category.LAUNCHER", "1"); time.sleep(7)
    ensure_account(a.account)
    if a.switch_only:
        if a.inbox_only: read_inbox(a.account)
        sys.exit(0)
    stem = pathlib.Path(a.mp4).stem
    sh("mkdir", "-p", "/sdcard/Movies/ReelToHire", "/sdcard/Pictures/ReelToHire")
    push_newest(a.mp4, f"/sdcard/Movies/ReelToHire/{stem}.mp4")
    push_newest(a.cover, f"/sdcard/Pictures/ReelToHire/{stem}-cover.png")
    tap_create()
    tap("Start new video", wait=3, required=False)  # leftover-draft dialog pops up right after Create (old draft stays in Drafts)
    tap("REEL", wait=4)
    tap("Start new video", wait=3, required=False)
    v = next(((x, y) for t, d, x, y in nodes() if "Video thumbnail" in d), None)
    if not v: sys.exit("STOP: no video in the reel picker")
    mine(); sh("input", "tap", str(v[0]), str(v[1])); time.sleep(6)
    tap("Not now", wait=3, required=False)
    tap("Next", wait=5); tap("OK", wait=2, required=False)
    tap("Edit cover", wait=4); tap("Add from camera roll", wait=4)
    img = next(((x, y) for t, d, x, y in nodes() if "Photo thumbnail" in d), None)
    mine(); sh("input", "tap", str(img[0]), str(img[1])); time.sleep(4); tap("Finished", wait=4)
    tap("Write a caption", wait=2); type_text(cap); time.sleep(1)
    # close the caption editor with its own OK (28 Dec: BACK left the keyboard up, so Next landed on the keyboard)
    if not tap("OK", wait=2, required=False): sh("input", "keyevent", "KEYCODE_BACK"); time.sleep(1)
    sh("screencap", "-p", "/sdcard/Pictures/ig_post_check.png")
    subprocess.run(ADB + ["pull", "/sdcard/Pictures/ig_post_check.png", f"/tmp/{stem}-ig-check.png"], capture_output=True)
    print(f"READY on the last screen. Check /tmp/{stem}-ig-check.png")
    if a.share:
        if not find("Share"): tap("Next", wait=6)  # 30 Dec: closing the caption with OK can land straight on the Share page
        ok = tap("Share", wait=6, required=False)
        if not ok and find("Next"):  # still on the caption page: one more Next, then Share
            tap("Next", wait=6); ok = tap("Share", wait=6, required=False)
        # One-time sheet "Update on your original audio" has its own Share button (tested 28 Dec: plain Share keeps defaults)
        if find("Update on your original audio", contains=True): tap("Share", wait=10, required=False)
        print("SHARED" if ok else "STOP: no Share button after Next; look at the screen")
        if ok: read_inbox(a.account)
finally:
    if a.share or a.switch_only: give_back(prev)
