#!/usr/bin/env python3
"""Split voice/bunty-full/full.mp3 into voNN.wav lines using the ElevenLabs character timestamps (stdlib + ffmpeg only).
Cuts at the middle of each inter-line gap (keeps natural breath); also copies to check/ for the Whisper check."""
import json, os, pathlib, subprocess
D = pathlib.Path("voice/bunty-full"); (D / "check").mkdir(exist_ok=True)
a = json.loads((D / "align.json").read_text()); spans = json.loads((D / "lines.json").read_text())
S, E = a["character_start_times_seconds"], a["character_end_times_seconds"]
seg = [(S[x], E[y - 1]) for x, y in spans]
for i, (s, e) in enumerate(seg):
    lo = max(0, s - 0.15 if i == 0 else max(s - 0.15, (seg[i - 1][1] + s) / 2))
    hi = e + 0.25 if i == len(seg) - 1 else min(e + 0.25, (e + seg[i + 1][0]) / 2)
    for d in (D / f"vo{i+1:02d}.wav", D / "check" / f"vo{i+1:02d}.wav"):
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{lo:.3f}", "-to", f"{hi:.3f}", "-i", str(D / "full.mp3"),
                        "-ac", "1", "-ar", "44100", str(d)], check=True)
    print(i + 1, f"{lo:.2f}-{hi:.2f}")
