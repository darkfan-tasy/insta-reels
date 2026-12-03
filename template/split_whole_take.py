#!/usr/bin/env python3
"""Split voice/bunty-full/full.mp3 into voNN.wav lines using the ElevenLabs character timestamps (stdlib + ffmpeg only).
Each cut starts at the middle of the inter-line gap from the timestamps, then SNAPS to the middle of the longest real
silence within +-1.4 s (R08: v3 timestamps drifted ~0.9 s late by line 7 and cut "load kam"/"concept" off line ends).
The last line runs to the end of the file. Also copies every line to check/ for the Whisper check."""
import array, json, pathlib, subprocess
D = pathlib.Path("voice/bunty-full"); (D / "check").mkdir(exist_ok=True)
a = json.loads((D / "align.json").read_text()); spans = json.loads((D / "lines.json").read_text())
S, E = a["character_start_times_seconds"], a["character_end_times_seconds"]
seg = [(S[x], E[y - 1]) for x, y in spans]
R, W = 16000, 0.02                                     # 20 ms energy frames on a 16 kHz mono decode
pcm = array.array("h", subprocess.run(["ffmpeg", "-v", "error", "-i", str(D / "full.mp3"), "-ac", "1", "-ar", str(R),
                                       "-f", "s16le", "-"], capture_output=True, check=True).stdout)
n = int(R * W); rms = [(sum(v * v for v in pcm[i:i + n]) / n) ** .5 for i in range(0, len(pcm) - n, n)]
quiet = [r < 32768 * 10 ** (-40 / 20) for r in rms]   # below -40 dBFS = silence
total = len(pcm) / R
def snap(t, lo, hi):
    """middle of the longest silent run whose centre is in [lo, hi]; t if none."""
    best, i, f0, f1 = None, 0, int(lo / W), min(len(quiet), int(hi / W))
    runs, start = [], None
    for k in range(max(0, f0 - 40), min(len(quiet), f1 + 40)):
        if quiet[k] and start is None: start = k
        if not quiet[k] and start is not None: runs.append((start, k)); start = None
    runs = [(s, e) for s, e in runs if lo <= (s + e) / 2 * W <= hi]
    if not runs: return t
    s, e = max(runs, key=lambda r: r[1] - r[0]); return (s + e) / 2 * W
cuts = [max(0, seg[0][0] - 0.15)]
for i in range(len(seg) - 1):
    mid = (seg[i][1] + seg[i + 1][0]) / 2
    cuts.append(snap(mid, max(cuts[-1] + 0.5, mid - 1.4), mid + 1.4))
cuts.append(total)
for i in range(len(seg)):
    lo, hi = cuts[i], cuts[i + 1]
    for d in (D / f"vo{i+1:02d}.wav", D / "check" / f"vo{i+1:02d}.wav"):
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{lo:.3f}", "-to", f"{hi:.3f}", "-i", str(D / "full.mp3"),
                        "-ac", "1", "-ar", "44100", str(d)], check=True)
    print(i + 1, f"{lo:.2f}-{hi:.2f}", f"(timestamps {seg[i][0]:.2f}-{seg[i][1]:.2f})")
