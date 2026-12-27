#!/usr/bin/env python3
"""Post a finished reel through the Instagram app on the Jarvis phone (adb). Phone only, not the cloud.

  python3 template/ig_post.py REEL.mp4 COVER.png CAPTION.txt            # prepares everything, stops on the last screen
  python3 template/ig_post.py REEL.mp4 COVER.png CAPTION.txt --share    # ...and taps Share (ONLY after Anupam's yes)

Route (tested 27 Dec 2026 up to the screen before Share): video + cover are copied to the phone's gallery as the newest items,
Instagram: Create (+) -> REEL tab -> newest video -> "Not now" (Edits promo) -> Next -> Edit cover -> Add from camera roll ->
newest image -> Finished (tick) -> Write a caption (typed with `adb input text`: ASCII ONLY, newlines via ENTER) -> Next.
Checks the logged-in account (--account, default reeltohire) before sharing.
"""
import argparse, re, shlex, subprocess, sys, time, pathlib
ADB = ["/data/data/com.termux/files/usr/bin/adb", "-s", "127.0.0.1:5555"]
PKG = "com.instagram.android"

def sh(*a, **k): return subprocess.run(ADB + ["shell", *a], capture_output=True, text=True, **k).stdout
def nodes():
    sh("uiautomator", "dump", "/sdcard/ui.xml"); x = sh("cat", "/sdcard/ui.xml"); out = []
    for n in re.findall(r'<node [^>]*>', x):
        t = re.search(r' text="([^"]*)"', n).group(1); d = re.search(r'content-desc="([^"]*)"', n).group(1)
        x1, y1, x2, y2 = map(int, re.search(r'bounds="\[(\d+),(\d+)\]\[(\d+),(\d+)\]"', n).groups())
        out.append((t, d, (x1 + x2) // 2, (y1 + y2) // 2))
    return out
def find(label, contains=False, ns=None):
    for t, d, x, y in ns or nodes():
        if (x, y) != (0, 0) and (label in (t, d) or (contains and (label in t or label in d))): return x, y
def tap(label, contains=False, wait=3, required=True):
    p = find(label, contains)
    if not p:
        if required: sys.exit(f"STOP: '{label}' not on screen (Instagram layout changed?)")
        return False
    sh("input", "tap", str(p[0]), str(p[1])); time.sleep(wait); return True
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

ap = argparse.ArgumentParser(); ap.add_argument("mp4"); ap.add_argument("cover"); ap.add_argument("caption")
ap.add_argument("--share", action="store_true")
ap.add_argument("--account", default="reeltohire", help="IG handle that must be logged in (e.g. explainframestudio)")
a = ap.parse_args()
cap = pathlib.Path(a.caption).read_text().strip()
type_check = [c for c in cap if ord(c) > 126]
if type_check: sys.exit(f"STOP: caption has non-ASCII characters {sorted(set(type_check))}")
stem = pathlib.Path(a.mp4).stem
sh("input", "keyevent", "KEYCODE_WAKEUP")
sh("mkdir", "-p", "/sdcard/Movies/ReelToHire", "/sdcard/Pictures/ReelToHire")
push_newest(a.mp4, f"/sdcard/Movies/ReelToHire/{stem}.mp4")
push_newest(a.cover, f"/sdcard/Pictures/ReelToHire/{stem}-cover.png")
sh("am", "force-stop", PKG); sh("monkey", "-p", PKG, "-c", "android.intent.category.LAUNCHER", "1"); time.sleep(7)
if not find(f"{a.account}'s story", contains=True): sys.exit(f"STOP: home feed does not show @{a.account}'s own story ring: wrong account? (switch accounts in the app)")
tap("Create", wait=4); tap("REEL", wait=4)
v = next(((x, y) for t, d, x, y in nodes() if "Video thumbnail" in d), None)
if not v: sys.exit("STOP: no video in the reel picker")
sh("input", "tap", str(v[0]), str(v[1])); time.sleep(6)
tap("Not now", wait=3, required=False)
tap("Next", wait=5); tap("OK", wait=2, required=False)
tap("Edit cover", wait=4); tap("Add from camera roll", wait=4)
img = next(((x, y) for t, d, x, y in nodes() if "Photo thumbnail" in d), None)
sh("input", "tap", str(img[0]), str(img[1])); time.sleep(4); tap("Finished", wait=4)
tap("Write a caption", wait=2); type_text(cap); time.sleep(1)
sh("input", "keyevent", "KEYCODE_BACK"); time.sleep(1)
sh("screencap", "-p", "/sdcard/Pictures/ig_post_check.png")
subprocess.run(ADB + ["pull", "/sdcard/Pictures/ig_post_check.png", f"/tmp/{stem}-ig-check.png"], capture_output=True)
print(f"READY on the last screen. Check /tmp/{stem}-ig-check.png")
if a.share:
    tap("Next", wait=6)
    ok = tap("Share", wait=10, required=False)
    print("SHARED" if ok else "STOP: no Share button after Next; look at the screen")
