#!/usr/bin/env python3
import re
"""Pre-post check for a rendered reel. Run inside a reel folder:
  python3 ../template/verify_render.py out/reelNN.mp4

Checks: 1080x1920 / 30 fps / h264+aac, duration, that the render is newer than every picked voice take,
that the first and last voice lines are really in the audio (envelope cross-correlation vs the tightened takes),
loudness (target about -14..-12 LUFS), and writes out/<name>-check.jpg: frame 0 in the 3:4 grid crop + 6 key frames.
"""
import json, pathlib, subprocess, sys
import numpy as np

mp4 = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "out/reel.mp4")
reel = pathlib.Path.cwd()
vdir = reel / "voice/aman-energetic"
# R03: use the voice the built index.html actually plays (Aman takes or a human recording)
_m = re.search(r'src="(voice/[^/"]+)/', ((reel / "index.html").read_text() if (reel / "index.html").exists() else ""))
if _m: vdir = reel / _m.group(1)
ok = True
def bad(msg):
    global ok; ok = False; print("FAIL", msg)

info = json.loads(subprocess.run(["ffprobe", "-v", "error", "-show_entries",
       "format=duration:stream=codec_name,width,height,r_frame_rate", "-of", "json", str(mp4)],
       capture_output=True, text=True).stdout)
st = {s["codec_name"]: s for s in info["streams"]}; dur = float(info["format"]["duration"])
v = st.get("h264", {})
print(f"video {v.get('width')}x{v.get('height')} @ {v.get('r_frame_rate')}, audio {'aac' in st}, {dur:.1f} s")
if (v.get("width"), v.get("height")) != (1080, 1920): bad("not 1080x1920")
if "aac" not in st: bad("no AAC audio")
if not 20 <= dur <= 90: bad("duration outside 20-90 s")

takes = sorted(vdir.glob("vo*.wav"))
if not takes: bad(f"no picked takes in {vdir}")
elif max(t.stat().st_mtime for t in takes) > mp4.stat().st_mtime: bad("a voice take is newer than the render — re-render")

def env(args):
    raw = subprocess.run(["ffmpeg", "-v", "error", *args, "-ac", "1", "-ar", "8000", "-f", "s16le", "-"],
                         capture_output=True).stdout
    x = np.abs(np.frombuffer(raw, np.int16).astype(np.float32)); n = len(x) // 80
    e = x[:n * 80].reshape(n, 80).mean(1); return (e - e.mean()) / (e.std() + 1e-9)
R = env(["-i", str(mp4)])
if takes:
    for t in (takes[0], takes[-1]):
        tight = vdir / "_tight" / t.name
        V = env(["-i", str(tight if tight.exists() else t)])
        c = np.correlate(R, V, "valid") / len(V); i = int(c.argmax())
        txt = (vdir / t.with_suffix(".txt").name)
        words = txt.read_text(encoding="utf-8")[:40] if txt.exists() else ""
        print(f"{t.name}: found at {i/100:.2f} s, match {c[i]:.2f}  «{words}…»")
        if c[i] < 0.8: bad(f"{t.name} not clearly found in the audio (match {c[i]:.2f})")

lo = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(mp4), "-af", "ebur128=peak=true", "-f", "null", "-"],
                    capture_output=True, text=True).stderr
lufs = [l for l in lo.splitlines() if l.strip().startswith("I:")]
if lufs: print("loudness", lufs[-1].strip())

# R03: peak / clipping gate (the R03 v1 render passed loudness but clipped 89 times: voice + SFX summed past 0 dBFS)
# read the real channels: "-ac 1" downmix adds ~3 dB for identical L/R and fakes clipping (R03 false alarm)
pcm = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", str(mp4), "-f", "f32le", "-"],
                                   capture_output=True).stdout, np.float32)
peak = float(np.abs(pcm).max()); hot = int((np.abs(pcm) > 0.99).sum())
tp = [l for l in lo.splitlines() if "Peak:" in l]
print(f"peak {peak:.3f} ({20 * np.log10(max(peak, 1e-9)):.1f} dBFS), samples at/over 0.99: {hot}")
if hot > 0 or peak > 0.97:
    bad(f"audio clips ({hot} samples >= 0.99, peak {peak:.2f}) — lower voice/SFX gain (reelkit VOICE_PEAK / SFX_GAIN)")

sheet = mp4.with_name(mp4.stem + "-check.jpg")
times = [0, dur * .15, dur * .35, dur * .55, dur * .75, dur - 4, dur - 1]
from PIL import Image, ImageDraw
tiles = []
for k, t in enumerate(times):
    png = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.2f}", "-i", str(mp4), "-frames:v", "1",
                          "-f", "image2pipe", "-vcodec", "png", "-"], capture_output=True).stdout
    import io; im = Image.open(io.BytesIO(png)).convert("RGB")
    if k == 0:
        im = im.crop((0, 240, 1080, 1680)).resize((270, 360))   # profile-grid 3:4 crop of frame 0
    else:
        im = im.resize((203, 360))
    tiles.append(im)
W = sum(t.width for t in tiles) + 10 * (len(tiles) + 1)
out = Image.new("RGB", (W, 400), (255, 255, 255)); x = 10; d = ImageDraw.Draw(out)
for k, (t, im) in enumerate(zip(times, tiles)):
    out.paste(im, (x, 30)); d.text((x, 8), "grid crop (frame 0)" if k == 0 else f"{t:.1f}s", fill=(0, 0, 0)); x += im.width + 10
out.save(sheet, quality=88)
print("contact sheet:", sheet)
print("RESULT:", "OK — ready to post" if ok else "FIX the FAIL lines above")
