#!/usr/bin/env python3
"""Voice + timing review (PLAYBOOK step 4b and 7b). Run inside a reel folder.

  python3 ../template/review_voice.py takes          # after make_voice_aman.sh: score every take, suggest picks,
                                                      # write out/review/takes.mp3 (+ timestamps) to listen on the phone
  python3 ../template/review_voice.py render out/reelNN.mp4   # after render: per-line loudness, pace, gaps, cut-offs

What it can and can't do: it MEASURES pitch, pitch movement, speaking rate, pauses, loudness and
timing. It cannot hear pronunciation — a human still listens to every tech word (list in PLAYBOOK).
Flags (tuned on Reel 01/02, Parler "Aman" energetic):
  PITCH   median pitch > 12 % away from the reel's median  -> voice character changes between scenes
  FAST    > 245 words/min                                  -> sounds rushed
  FLAT    pitch range (p10..p90) < 60 Hz                   -> robotic / monotone
  GAP     < 0.25 s between last word and next scene        -> scene changes on the last word
  LOUD    line loudness > 1.5 LU away from the reel median
"""
import json, pathlib, re, subprocess, sys

import numpy as np

REEL = pathlib.Path.cwd()
VOICE = REEL / "voice/aman-energetic"
# R03: use the voice the built index.html actually plays (Aman takes or a human recording)
_m = re.search(r'src="(voice/[^/"]+)/', ((REEL / "index.html").read_text() if (REEL / "index.html").exists() else ""))
if _m: VOICE = REEL / _m.group(1)


def _dur(f):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(f)]))


def _pcm(f, ss=None, to=None):
    a = ["ffmpeg", "-v", "error"] + (["-ss", str(ss), "-to", str(to)] if ss is not None else []) + ["-i", str(f), "-ac", "1", "-ar", "16000", "-f", "s16le", "-"]
    return np.frombuffer(subprocess.run(a, capture_output=True).stdout, np.int16).astype(np.float32) / 32768


def _pitch(x, sr=16000):
    fr, hop, v = int(.04 * sr), int(.02 * sr), []
    for i in range(0, len(x) - fr, hop):
        w = x[i:i + fr]
        if np.sqrt((w ** 2).mean()) < .03:
            continue
        w = w - w.mean(); ac = np.correlate(w, w, "full")[fr - 1:]
        lo, hi = sr // 300, sr // 75; k = lo + int(np.argmax(ac[lo:hi]))
        if ac[k] > .4 * ac[0]:
            v.append(sr / k)
    v = np.array(v)
    return (float(np.median(v)), float(np.percentile(v, 90) - np.percentile(v, 10))) if len(v) else (0.0, 0.0)


def _silences(f, th="-38dB", d=.12):
    o = subprocess.run(["ffmpeg", "-i", str(f), "-af", f"silencedetect=n={th}:d={d}", "-f", "null", "-"], capture_output=True, text=True).stderr
    st = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", o)]
    en = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", o)]
    return list(zip(st, en))


def _lufs(f, ss=None, to=None):
    a = ["ffmpeg"] + (["-ss", str(ss), "-to", str(to)] if ss is not None else []) + ["-i", str(f), "-vn", "-af", "ebur128", "-f", "null", "-"]
    m = re.findall(r"I:\s+(-?[\d.]+) LUFS", subprocess.run(a, capture_output=True, text=True).stderr)
    return float(m[-1]) if m else None


def _words(i):
    sys.path.insert(0, str(REEL))
    from script import SCRIPT
    return len(re.sub(r"[*{}]|\[\[\w+\]\]", "", SCRIPT[i - 1]["caption"]).split())


def _measure(f, i):
    d = _dur(f); p = _silences(f)
    speech = d - sum(b - a for a, b in p)
    med, rng = _pitch(_pcm(f))
    inner = [round(b - a, 2) for a, b in p if a > .05 and b < d - .05]
    return {"dur": d, "f0": med, "rng": rng, "wpm": _words(i) / max(speech, .1) * 60, "pauses": inner}


def takes():
    files = sorted((VOICE / "takes").glob("vo*_[AC].wav"))
    rows = {}
    for f in files:
        i, t = int(f.name[2:4]), f.name[5]
        rows[(i, t)] = _measure(f, i)
    ref = float(np.median([r["f0"] for r in rows.values()]))
    print(f"reel median pitch {ref:.0f} Hz\n line take  dur   pitch  range  wpm  flags")
    best = {}
    for (i, t), r in sorted(rows.items()):
        fl = []
        if abs(r["f0"] - ref) / ref > .12: fl.append("PITCH")
        if r["wpm"] > 245: fl.append("FAST")
        if r["rng"] < 60: fl.append("FLAT")
        if any(p > .55 for p in r["pauses"]): fl.append("LONG-PAUSE")
        score = len(fl) + abs(r["f0"] - ref) / ref + (0.2 if t == "A" else 0)   # C = careful Devanagari, usually safer
        if i not in best or score < best[i][1]:
            best[i] = (t, score)
        print(f"  {i:2d}   {t}   {r['dur']:4.1f}s  {r['f0']:4.0f}  {r['rng']:4.0f}  {r['wpm']:4.0f}  {' '.join(fl)}")
    print("\nsuggested picks (measurements only — listen before you pick):", " ".join(f"{i}{t}" for i, (t, _) in sorted(best.items())))
    # one listening file for the phone: every take in order, with timestamps
    out = REEL / "out/review"; out.mkdir(parents=True, exist_ok=True)
    ins, fc, t, k, marks, prev = [], "", 0.0, 0, [], None
    for (i, tg), r in sorted(rows.items()):
        gap = .3 if prev is None else (.8 if prev == i else 1.6)
        ins += ["-f", "lavfi", "-t", str(gap), "-i", "anullsrc=r=44100:cl=mono", "-i", str(VOICE / f"takes/vo{i:02d}_{tg}.wav")]
        t += gap; marks.append(f"{i}{tg} {int(t // 60)}:{int(t % 60):02d}"); t += r["dur"]; k += 2; prev = i
    fc = "".join(f"[{j}:a]aresample=44100,aformat=sample_fmts=fltp:channel_layouts=mono[x{j}];" for j in range(k))
    fc += "".join(f"[x{j}]" for j in range(k)) + f"concat=n={k}:v=0:a=1[o]"
    subprocess.run(["ffmpeg", "-y", "-v", "error", *ins, "-filter_complex", fc, "-map", "[o]", "-b:a", "128k", str(out / "takes.mp3")], check=True)
    (out / "takes.txt").write_text("\n".join(marks) + "\n")
    print(f"listening file: {out / 'takes.mp3'}  (timestamps in takes.txt)")


def render(mp4):
    h = (REEL / "index.html").read_text()
    S, E, V = (json.loads(re.search(k + r" = (\[[^\]]*\])", h).group(1)) for k in ("S", "E", "V"))
    n = len(S); rows = []
    for i in range(n):
        f = VOICE / f"_tight/vo{i+1:02d}.wav"
        d = _dur(f); med, rng = _pitch(_pcm(f)); p = _silences(f, d=.1)
        speech = d - sum(b - a for a, b in p)
        rows.append({"i": i + 1, "start": S[i], "gap": (E[i] - V[i] - d) if i < n - 1 else None, "lufs": _lufs(mp4, S[i], E[i]),
                     "f0": med, "rng": rng, "wpm": _words(i + 1) / max(speech, .1) * 60})
    ref_f0 = float(np.median([r["f0"] for r in rows])); ref_l = float(np.median([r["lufs"] for r in rows]))
    bad = 0
    print(f"{mp4}: {_dur(mp4):.1f} s, {n} lines, median pitch {ref_f0:.0f} Hz, median loudness {ref_l:.1f} LUFS")
    print(" line  @time  LUFS  pitch range  wpm  gap→next  flags")
    for r in rows:
        fl = []
        if abs(r["f0"] - ref_f0) / ref_f0 > .12: fl.append("PITCH")
        if r["rng"] < 60: fl.append("FLAT")
        if r["wpm"] > 245: fl.append("FAST")
        if abs(r["lufs"] - ref_l) > 1.5: fl.append("LOUD")
        if r["gap"] is not None and r["gap"] < .25: fl.append("GAP")
        bad += bool(fl)
        g = f"{r['gap']:.2f}s" if r["gap"] is not None else "  end"
        print(f"  {r['i']:2d}  {int(r['start'] // 60)}:{r['start'] % 60:05.2f}  {r['lufs']:5.1f}  {r['f0']:4.0f}  {r['rng']:4.0f}  {r['wpm']:4.0f}  {g:>7}  {' '.join(fl)}")
    print("REVIEW:", "OK" if not bad else f"{bad} line(s) flagged — fix or accept consciously, then note it in HANDOFF.md")


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "takes":
        takes()
    elif len(sys.argv) > 2 and sys.argv[1] == "render":
        render(sys.argv[2])
    else:
        print(__doc__)
