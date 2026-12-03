#!/usr/bin/env python3
"""Voice for any agency reel: whole take (ElevenLabs eleven_v3) -> split -> voice/vo01..voNN.wav (loudness-matched).
Run inside the reel folder; script.py gives LINES and VOICE = {"id": voice_id, "lang": "en"|"hi", "tags": ["[excited]", ...]}.

  python3 ../make_voice.py              # whole take -> voice/take/full.mp3 + align.json, then split into voice/voNN.wav
  python3 ../make_voice.py --split      # re-split an existing take only
  python3 ../make_voice.py --reroll 3 [text]   # one line again -> voice/take/r_vo03.wav (copy it over voice/vo03.wav if better)
  python3 ../make_voice.py --check [dir]       # Whisper every wav in voice/ (or dir), in the script's language

Spoken text = script.py caption with the *…* / {…} markup removed (captions stay word-for-word).
Key: $ELEVENLABS_API_KEY (cloud: a placeholder; the proxy adds the real xi-api-key header).
Cuts snap to the longest silence near each inter-line gap (same idea as template/split_whole_take.py), then each line
is trimmed to its speech +-80 ms, faded 15 ms at both edges and gained linearly so the whole take sits at -16 LUFS.
"""
import array, base64, json, os, pathlib, re, shutil, subprocess, sys, urllib.request

HERE = pathlib.Path.cwd()
sys.path.insert(0, str(HERE))
from script import LINES, VOICE  # noqa: E402

VID, LANG = VOICE["id"], VOICE.get("lang", "en")
TAGS = VOICE.get("tags") or [""] * len(LINES)
KEY = os.environ.get("ELEVENLABS_API_KEY", "").strip() or "injected-by-proxy"
D = HERE / "voice" / "take"; D.mkdir(parents=True, exist_ok=True)
R, W = 16000, 0.02


def spoken(i):
    return re.sub(r"[*{}]", "", LINES[i]["caption"])


def tts(text, path, timestamps=True):
    body = {"text": text, "model_id": "eleven_v3", "language_code": LANG,
            "voice_settings": {"stability": 0.5, "similarity_boost": 0.8}}
    url = f"https://api.elevenlabs.io/v1/text-to-speech/{VID}" + ("/with-timestamps" if timestamps else "") + "?output_format=mp3_44100_128"
    req = urllib.request.Request(url, data=json.dumps(body).encode(), headers={"xi-api-key": KEY, "Content-Type": "application/json"})
    raw = urllib.request.urlopen(req, timeout=300).read()
    if not timestamps:
        path.write_bytes(raw); return None
    r = json.loads(raw); path.write_bytes(base64.b64decode(r["audio_base64"]))
    return r.get("alignment") or r.get("normalized_alignment")


def pcm16(path):
    return array.array("h", subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-ac", "1", "-ar", str(R), "-f", "s16le", "-"],
                                           capture_output=True, check=True).stdout)


def quiet_frames(pcm):
    n = int(R * W)
    return [((sum(v * v for v in pcm[i:i + n]) / n) ** .5) < 32768 * 10 ** (-40 / 20) for i in range(0, len(pcm) - n, n)]


def lufs(path):
    err = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(path), "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
    return float(re.findall(r"I:\s+(-?[\d.]+) LUFS", err)[-1])


def speech_bounds(path):
    q = quiet_frames(pcm16(path))
    loud = [k for k, v in enumerate(q) if not v]
    return (loud[0] * W, (loud[-1] + 1) * W) if loud else (0, len(q) * W)


def export(src, lo, hi, gain_db, dst):
    """cut [lo,hi] of src, trim to speech +-80 ms, 15 ms fades, linear gain, mono 44.1k wav."""
    tmp = D / "_cut.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{lo:.3f}", "-to", f"{hi:.3f}", "-i", str(src), "-ac", "1", "-ar", "44100", str(tmp)], check=True)
    a, b = speech_bounds(tmp)
    a = max(0, a - .08); b = min(hi - lo, b + .08); d = b - a
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{a:.3f}", "-t", f"{d:.3f}", "-i", str(tmp),
                    "-af", f"volume={gain_db:.2f}dB,afade=t=in:d=0.015,afade=t=out:st={d-0.015:.3f}:d=0.015",
                    "-ac", "1", "-ar", "44100", "-c:a", "pcm_s16le", str(dst)], check=True)
    tmp.unlink()
    return d


def gain_for(path):
    g = -16 - lufs(path)
    peak = float(re.findall(r"max_volume: (-?[\d.]+) dB", subprocess.run(
        ["ffmpeg", "-hide_banner", "-i", str(path), "-af", "volumedetect", "-f", "null", "-"], capture_output=True, text=True).stderr)[-1])
    return min(g, -1.5 - peak)  # keep sample peak under -1.5 dBFS


def whole():
    text, spans = "", []
    for i in range(len(LINES)):
        if text: text += "\n\n"
        text += (TAGS[i] + " " if TAGS[i] else ""); a = len(text); text += spoken(i); spans.append([a, len(text)])
    (D / "input.txt").write_text(text)
    al = tts(text, D / "full.mp3")
    (D / "align.json").write_text(json.dumps(al, ensure_ascii=False)); (D / "lines.json").write_text(json.dumps(spans))
    print("take OK", len(text), "chars")


def split():
    al = json.loads((D / "align.json").read_text()); spans = json.loads((D / "lines.json").read_text())
    S, E = al["character_start_times_seconds"], al["character_end_times_seconds"]
    seg = [(S[x], E[y - 1]) for x, y in spans]
    q = quiet_frames(pcm16(D / "full.mp3")); total = len(q) * W

    def snap(t, lo, hi):
        runs, start = [], None
        for k in range(max(0, int(lo / W) - 40), min(len(q), int(hi / W) + 40)):
            if q[k] and start is None: start = k
            if not q[k] and start is not None: runs.append((start, k)); start = None
        runs = [(s, e) for s, e in runs if lo <= (s + e) / 2 * W <= hi]
        if not runs: return t
        s, e = max(runs, key=lambda r: r[1] - r[0]); return (s + e) / 2 * W

    cuts = [max(0, seg[0][0] - .15)]
    for i in range(len(seg) - 1):
        mid = (seg[i][1] + seg[i + 1][0]) / 2
        near = snap(None, max(cuts[-1] + .5, mid - .6), mid + .6)   # prefer a silence close to the timestamp gap
        cuts.append(near if near is not None else snap(mid, max(cuts[-1] + .5, mid - 1.4), mid + 1.4))
    cuts.append(total + 1)
    g = gain_for(D / "full.mp3")
    (D / "gain.txt").write_text(f"{g:.2f}")
    (HERE / "voice" / "check").mkdir(exist_ok=True)
    for i in range(len(seg)):
        dst = HERE / "voice" / f"vo{i+1:02d}.wav"
        d = export(D / "full.mp3", cuts[i], cuts[i + 1], g, dst)
        subprocess.run(["cp", str(dst), str(HERE / "voice" / "check" / dst.name)])
        print(i + 1, f"{cuts[i]:.2f}-{cuts[i+1]:.2f} -> {d:.2f}s")
    level_lines()


def level_lines(target=-18.5):  # mono lines; the stereo render reads ~3 dB louder -> ~-15.5 LUFS
    """the take's loudness includes its long pauses; measure the trimmed lines back to back and pull them to target."""
    vos = [HERE / "voice" / f"vo{i+1:02d}.wav" for i in range(len(LINES))]
    lst = D / "_list.txt"; lst.write_text("".join(f"file '{v}'\n" for v in vos))
    cat = D / "_cat.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(lst), str(cat)], check=True)
    corr = target - lufs(cat)
    peak = float(re.findall(r"max_volume: (-?[\d.]+) dB", subprocess.run(
        ["ffmpeg", "-hide_banner", "-i", str(cat), "-af", "volumedetect", "-f", "null", "-"], capture_output=True, text=True).stderr)[-1])
    corr = min(corr, -1.5 - peak)
    if abs(corr) > .3:
        for v in vos:
            tmp = v.with_suffix(".tmp.wav")
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(v), "-af", f"volume={corr:.2f}dB", "-c:a", "pcm_s16le", str(tmp)], check=True)
            tmp.replace(v)
            if (HERE / "voice" / "check").exists(): shutil.copy(v, HERE / "voice" / "check" / v.name)
    print(f"lines levelled by {corr:+.2f} dB -> {target} LUFS")
    lst.unlink(); cat.unlink()


def reroll(n, text=None):
    i = n - 1; text = text or spoken(i)
    src = D / f"r_vo{n:02d}.mp3"
    tts(f"{TAGS[i]} {text}".strip(), src, timestamps=False)
    g = gain_for(src)  # its own -16 LUFS (peak-capped), same target as the take
    dst = D / f"r_vo{n:02d}.wav"
    d = export(src, 0, 999, g, dst)
    print("reroll", n, f"{d:.2f}s ->", dst)


def check(d=None):
    import torch
    from transformers import pipeline
    d = pathlib.Path(d) if d else HERE / "voice"
    asr = pipeline("automatic-speech-recognition", model="openai/whisper-large-v3-turbo", device="cpu", dtype=torch.float32)
    lang = {"en": "english", "hi": "hindi"}.get(LANG, LANG)
    for w in sorted(d.glob("*.wav")):
        print(w.name, "->", asr(str(w), generate_kwargs={"language": lang, "task": "transcribe"})["text"].strip(), flush=True)


if __name__ == "__main__":
    a = sys.argv[1:]
    if a and a[0] == "--check":
        check(a[1] if len(a) > 1 else None)
    elif a and a[0] == "--reroll":
        reroll(int(a[1]), " ".join(a[2:]) or None)
    else:
        if not (a and a[0] == "--split"): whole()
        split()
