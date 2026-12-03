#!/usr/bin/env python3
"""Scaffold a new reel from template/skeleton.

  python3 template/new_reel.py 02 round-robin "Round Robin" --next "Caching"
  -> reel02-round-robin/ with script.py, build.py, make_voice.sh, package.json, ...
"""
import argparse, json, pathlib, shutil

KIT = pathlib.Path(__file__).resolve().parent
ap = argparse.ArgumentParser()
ap.add_argument("num"); ap.add_argument("slug"); ap.add_argument("title")
ap.add_argument("--next", default="TODO")
a = ap.parse_args()
nn = f"{int(a.num):02d}"
dst = KIT.parent / f"reel{nn}-{a.slug}"
if dst.exists():
    raise SystemExit(f"{dst} already exists")
shutil.copytree(KIT / "skeleton", dst)
words = a.title.upper().split()
hook = [" ".join(words[:-1]), f"*{words[-1]}*"] if len(words) > 1 else [f"*{words[0]}*"]
b = (dst / "build.py").read_text()
b = (b.replace("__NN__", nn).replace("__TITLE__", a.title).replace("__NEXT__", a.next)
      .replace("__HOOK_TITLE__", json.dumps(hook, ensure_ascii=False)))
(dst / "build.py").write_text(b)
(dst / "meta.json").write_text(json.dumps({"id": f"reel{nn}", "name": f"reel{nn}"}, indent=2))
pkg = json.loads((dst / "package.json").read_text()); pkg["name"] = f"reel{nn}"
(dst / "package.json").write_text(json.dumps(pkg, indent=2) + "\n")
sp = dst / "script.py"
sp.write_text(sp.read_text().replace("__NN__", nn).replace("__TITLE__", a.title))
(dst / "voice").mkdir(exist_ok=True)
print(f"created {dst.name}/ — next: fill script.py, then the MAIN scene in build.py; voice: bash make_voice_aman.sh "
      f"&& python3 ../template/pick_takes.py all-A && python3 build.py  (full steps: PLAYBOOK.md)")
