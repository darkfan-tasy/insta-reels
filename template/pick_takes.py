#!/usr/bin/env python3
"""Copy chosen voice takes into the folder build.py reads.

Run inside a reel folder:
  python3 ../template/pick_takes.py all-A            # every line take A (C where A doesn't exist)
  python3 ../template/pick_takes.py "1A 4C 5C 12C"   # overrides; unlisted lines default to A
Reads  voice/aman-energetic/takes/voNN_{A,C}.wav  ->  writes voice/aman-energetic/voNN.wav (+ voNN.txt)
and records the picks in voice/aman-energetic/PICKS.txt. Old picks are moved to voice/aman-energetic/_old/.
"""
import pathlib, re, shutil, sys, time

reel = pathlib.Path.cwd()
src, dst = reel / "voice/aman-energetic/takes", reel / "voice/aman-energetic"
if not src.is_dir():
    sys.exit("no takes yet — run: bash make_voice_aman.sh")
lines = sorted({int(m.group(1)) for p in src.glob("vo*_?.wav") if (m := re.match(r"vo(\d+)_", p.name))})
arg = " ".join(sys.argv[1:]) or "all-A"
picks = {i: "A" for i in lines}
for m in re.finditer(r"(\d+)\s*([AC])", arg.upper().replace("ALL-A", "")):
    picks[int(m.group(1))] = m.group(2)
(dst / "_old").mkdir(parents=True, exist_ok=True)
stamp = int(time.time()); out = []
for i in lines:
    tag = picks[i] if (src / f"vo{i:02d}_{picks[i]}.wav").exists() else ("C" if picks[i] == "A" else "A")
    wav = dst / f"vo{i:02d}.wav"
    if wav.exists():
        shutil.move(wav, dst / "_old" / f"vo{i:02d}-{stamp}.wav")
    shutil.copy(src / f"vo{i:02d}_{tag}.wav", wav)   # copy, not copy2: a fresh mtime makes build.py re-trim it (R02 bug: stale _tight audio)
    shutil.copy2(src / f"vo{i:02d}_{tag}.txt", dst / f"vo{i:02d}.txt")
    out.append(f"{i}{tag}")
(dst / "PICKS.txt").write_text(" ".join(out) + "\n")
print("picked:", " ".join(out), "\nnext: python3 build.py && python3 build.py --preview voice/aman-energetic")
