#!/usr/bin/env python3
"""reelkit — shared builder for Reel to Hire (@reeltohire) reels.

One reel = one folder (reelNN-slug/) with a small build.py that describes:
  * the script lines (caption text + optional scene title), one voice file per line
  * hook + CTA text (standard scenes, provided by this kit)
  * the reel-specific middle scenes (HTML/CSS/JS on the shared timeline)

The kit supplies everything else: brand tokens, fonts, the Ping mascot (intro ->
corner badge -> CTA, cursor blink, ear flick, antenna glow), safe-zone layout,
chunked captions synced to the voice pauses, voice tightening (pause compression
+ tempo to hit a target length), progress bar, audio clips, and HyperFrames wiring.

Voice interface: voice/<name>/vo01.wav ... voNN.wav (any TTS). The kit writes
tightened copies to voice/<name>/_tight/ and the composition uses those.
"""
from __future__ import annotations

import html
import json
import pathlib
import re
import shutil
import subprocess
import sys
import wave

KIT = pathlib.Path(__file__).resolve().parent

# ───────────────────────── brand tokens (brand/ping/README.md) ─────────────────────────
T = {
    "navy900": "#0A1222",   # base / bg outer
    "navy700": "#1A2B4C",   # bg glow
    "screen":  "#0B1324",   # Ping face screen
    "body":    "#EEF2F7",   # Ping body, main text
    "ear":     "#C3CEDD",   # Ping ears, secondary text
    "cyan":    "#38BDF8",   # THE accent
    "green":   "#22C55E",   # "hired" / success / CTA
    "red":     "#F43F5E",   # failure only (server down) — use sparingly
    "panel":   "#13213D",   # cards
    "line":    "#27406B",   # card borders / grid
    "muted":   "#8FA3C7",   # secondary copy
}

# ───────────────────────── canvas + Instagram safe zones ─────────────────────────
W, H = 1080, 1920
# Reels UI covers ~ the top 220px (header), the bottom ~400px (caption, handle, audio)
# and a ~130px column on the right from mid-screen down (like/comment/share).
SAFE = {"top": 250, "bottom": 1520, "left": 64, "right": 950}
# Profile-grid crop is the centre 3:4 (y 240..1680) — keep the hook title inside it.
# Captions sit at ~60–65 % of the height (IG's own caption/username overlay starts ~1520), so the
# stage sits between the scene title and the captions.
LAYOUT = {
    "header_y": 240,                 # Ping badge (top-left)
    "title_y": 392,                  # scene title (centre line)
    "stage_y": 450, "stage_h": 650,  # free area for reel visuals (y 450..1100)
    "cap_bottom": 1250,              # captions are bottom-anchored here (≈65 %), max 2 lines
    "cap_left": 90, "cap_right": 130,
}

# ───────────────────────── timing defaults ─────────────────────────
LEAD, GAP, TAIL = 0.25, 0.14, 0.9      # s before line 1, between lines, after last line
PAUSE_KEEP = 0.14                       # internal pauses longer than this are shortened to it
TEMPO_MAX = 1.25                        # never speed the voice up more than this

# ───────────────────────── icons (fonts lack → ✓) ─────────────────────────
ICONS = {
    "arrow": '<svg class="ico" viewBox="0 0 24 24"><path d="M3 12h15M13 6l6 6-6 6" fill="none" stroke="currentColor" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    "check": '<svg class="ico" viewBox="0 0 24 24"><path d="M4 12.5l5 5L20 6.5" fill="none" stroke="currentColor" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    "play":  '<svg class="ico" viewBox="0 0 24 24"><path d="M7 4.5v15l12-7.5z" fill="currentColor"/></svg>',
}


def rich(s: str) -> str:
    """Markup: *cyan highlight*, {green highlight}, [[arrow]] / [[check]] icons."""
    out, i = [], 0
    for m in re.finditer(r"\*([^*]+)\*|\{([^}]+)\}|\[\[(\w+)\]\]", s):
        out.append(html.escape(s[i:m.start()]))
        if m.group(1):
            out.append(f'<span class="hl">{html.escape(m.group(1))}</span>')
        elif m.group(2):
            out.append(f'<span class="hl g">{html.escape(m.group(2))}</span>')
        else:
            out.append(ICONS[m.group(3)])
        i = m.end()
    out.append(html.escape(s[i:]))
    return "".join(out)


# ───────────────────────── Ping (exact README geometry) ─────────────────────────
PING_VIEWBOX = (190, 250, 700, 580)          # tight crop around the mascot (incl. translate 0,90)
PING_ASPECT = PING_VIEWBOX[3] / PING_VIEWBOX[2]


def ping_svg(pid: str = "ping") -> str:
    vb = " ".join(map(str, PING_VIEWBOX))
    return f'''<svg class="ping-svg" viewBox="{vb}" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
  <g transform="translate(0 90)">
    <g id="{pid}-earL"><rect x="230" y="360" width="110" height="260" rx="55" fill="{T['ear']}" transform="rotate(15 285 360)"/></g>
    <g id="{pid}-earR"><rect x="740" y="360" width="110" height="260" rx="55" fill="{T['ear']}" transform="rotate(-15 795 360)"/></g>
    <rect x="528" y="210" width="24" height="100" fill="{T['body']}"/>
    <circle id="{pid}-glow" cx="540" cy="205" r="32" fill="{T['cyan']}" opacity="0"/>
    <circle id="{pid}-tip" cx="540" cy="205" r="32" fill="{T['cyan']}"/>
    <rect x="300" y="300" width="480" height="420" rx="120" fill="{T['body']}"/>
    <rect x="350" y="360" width="380" height="280" rx="64" fill="{T['screen']}"/>
    <g id="{pid}-face-play">
      <polygon id="{pid}-eye" points="432,452 432,540 505,496" fill="{T['cyan']}" stroke="{T['cyan']}" stroke-width="20" stroke-linejoin="round"/>
      <rect id="{pid}-cursor" x="570" y="518" width="100" height="32" rx="8" fill="#FFFFFF"/>
    </g>
    <!-- expression faces (screen content swaps; body unchanged). Provisional until the designer's expression sheet. -->
    <g id="{pid}-face-q" opacity="0"><path d="M488 452 Q488 404 540 404 Q594 404 594 452 Q594 486 556 500 Q540 508 540 530 L540 542"
      fill="none" stroke="{T['cyan']}" stroke-width="30" stroke-linecap="round" stroke-linejoin="round"/><circle cx="540" cy="590" r="19" fill="{T['cyan']}"/></g>
    <g id="{pid}-face-x" opacity="0"><rect x="524" y="400" width="32" height="140" rx="16" fill="{T['red']}"/><circle cx="540" cy="592" r="20" fill="{T['red']}"/></g>
    <g id="{pid}-face-ok" opacity="0"><path d="M470 502 L522 554 L616 446" fill="none" stroke="{T['green']}" stroke-width="34" stroke-linecap="round" stroke-linejoin="round"/></g>
  </g>
</svg>'''


# ───────────────────────── voice: measure, tighten, find pauses ─────────────────────────
def _dur(p: pathlib.Path) -> float:
    with wave.open(str(p)) as w:
        return w.getnframes() / w.getframerate()


def _ffmpeg(*args):
    r = subprocess.run(["ffmpeg", "-v", "error", "-y", *args], capture_output=True, text=True)
    if r.returncode:
        sys.exit("ffmpeg failed: " + r.stderr[-800:])


def _pauses(p: pathlib.Path, min_len=0.08, thresh="-40dB"):
    r = subprocess.run(["ffmpeg", "-i", str(p), "-af", f"silencedetect=n={thresh}:d={min_len}", "-f", "null", "-"],
                       capture_output=True, text=True)
    st = [float(x) for x in re.findall(r"silence_start: ([0-9.]+)", r.stderr)]
    en = [float(x) for x in re.findall(r"silence_end: ([0-9.]+)", r.stderr)]
    return [((a + b) / 2) for a, b in zip(st, en)]


def prepare_voice(reel_dir: pathlib.Path, voice_dir: str, n: int, target: float | None):
    """Return list of {src, dur, pauses} for the line files the composition should play.
    With ffmpeg available: compress long pauses and speed up (≤TEMPO_MAX) so the reel lands
    near `target` seconds. Without ffmpeg: use the raw files as-is."""
    src = [reel_dir / voice_dir / f"vo{i+1:02d}.wav" for i in range(n)]
    have = [p.exists() for p in src]
    if not any(have):
        return None
    if not shutil.which("ffmpeg"):
        print("! ffmpeg not found — using raw voice files (no tightening)")
        return [{"src": f"{voice_dir}/{p.name}", "dur": _dur(p), "pauses": []} if h else None
                for p, h in zip(src, have)]

    tdir = reel_dir / voice_dir / "_tight"
    tdir.mkdir(exist_ok=True)
    trim = (f"silenceremove=start_periods=1:start_threshold=-45dB:stop_periods=-1:"
            f"stop_duration={PAUSE_KEEP + 0.02}:stop_threshold=-40dB:stop_silence={PAUSE_KEEP},"
            "areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse,"
            # R03: the cuts landed mid-waveform (edge samples up to 0.09) -> a click at 19 of 24 line edges.
            # Short fades make every edge start/end at zero without softening the words.
            "afade=t=in:st=0:d=0.010,areverse,afade=t=in:st=0:d=0.030,areverse")
    # pass 1: pause compression only (cached)
    stage1 = []
    for p, h in zip(src, have):
        if not h:
            stage1.append(None); continue
        q = tdir / f"{p.stem}.p3-{PAUSE_KEEP}.wav"   # p3 = crossfaded pause compression (R03); name carries PAUSE_KEEP
        if not q.exists() or q.stat().st_mtime < p.stat().st_mtime:
            _compress_pauses(p, q)
        stage1.append(q)
    speech = sum(_dur(q) for q in stage1 if q)
    overhead = LEAD + GAP * (n - 1) + TAIL
    tempo = 1.0
    if target:   # None / 0 = natural speed (pauses are still trimmed)
        tempo = max(1.0, min(TEMPO_MAX, speech / max(1.0, target - overhead)))
    tempo = round(tempo, 3)
    out = []
    for q in stage1:
        if not q:
            out.append(None); continue
        o = tdir / (q.name.split(".")[0] + ".wav")   # voNN.wav (from voNN.p2-<pause>.wav)
        stamp = tdir / (o.stem + ".tempo")
        key = f"{tempo}|gain-v3|{q.name}|{VOICE_COMP}|{VOICE_LUFS}"
        if not o.exists() or not stamp.exists() or stamp.read_text() != key or o.stat().st_mtime < q.stat().st_mtime:
            # R03 fix: single-pass loudnorm limited every line to -1.5 dBFS, and voice + SFX then summed past 0 dBFS
            # (clipping). Now: plain linear gain to VOICE_LUFS, capped so peaks stay <= VOICE_PEAK (headroom for SFX).
            pre = f"atempo={tempo}" + (f",{VOICE_COMP}" if VOICE_COMP else "")
            gain = _line_gain(q, pre)
            tail = ""
            if VOICE_COMP:   # human voice: reach VOICE_LUFS, a light limiter catches the few plosive peaks
                gain = _line_gain(q, pre, peak_cap=False)
                tail = f",alimiter=limit={10 ** (VOICE_PEAK / 20):.3f}:attack=3:release=60:level=false"
            _ffmpeg("-i", str(q), "-af", f"{pre},volume={gain:.2f}dB{tail},aresample=44100",
                    "-ar", "44100", "-ac", "1", "-c:a", "pcm_s16le", str(o))
            stamp.write_text(key)
        out.append({"src": f"{voice_dir}/_tight/{o.name}", "dur": _dur(o), "pauses": _pauses(o)})
    print(f"voice: {voice_dir}  speech {speech:.1f}s -> tempo x{tempo}")
    return out




def _compress_pauses(src, dst, th_db=-40.0, xf=0.02):
    """R03: ffmpeg silenceremove butted the pieces together with hard cuts (2-6 per line) -> audible "psh".
    Now: every pause longer than PAUSE_KEEP is shortened in its MIDDLE and the two sides are joined with a
    short equal-power crossfade; lead/trail silence trimmed to 40 ms; 10 ms fade-in / 30 ms fade-out."""
    import numpy as np
    SRr = 44100
    x = np.frombuffer(subprocess.check_output(["ffmpeg", "-v", "error", "-i", str(src), "-ac", "1", "-ar", str(SRr),
                                               "-f", "f32le", "-"]), np.float32).astype(np.float64)
    f = int(.01 * SRr); n = len(x) // f
    e = 20 * np.log10(np.sqrt((x[:n * f].reshape(n, f) ** 2).mean(1)) + 1e-12)
    loud = np.where(e > th_db)[0]
    if len(loud) == 0:
        y = x
    else:
        a, b = max(0, loud[0] * f - int(.04 * SRr)), min(len(x), (loud[-1] + 1) * f + int(.04 * SRr))
        x = x[a:b]; e = e[max(0, a // f):]; n = len(x) // f
        quiet = e[:n] <= th_db
        segs, i, keep = [], 0, int(PAUSE_KEEP * SRr)
        cuts = []
        while i < n:
            if quiet[i]:
                j = i
                while j < n and quiet[j]: j += 1
                L = (j - i) * f
                if L > keep + int(.02 * SRr):
                    mid0 = i * f + keep // 2; mid1 = j * f - keep // 2
                    cuts.append((mid0, mid1))
                i = j
            else:
                i += 1
        X = int(xf * SRr); w = np.linspace(0, np.pi / 2, X)
        out, pos = [], 0
        for c0, c1 in cuts:
            out.append(x[pos:c0]); pos = c1
        out.append(x[pos:])
        y = out[0]
        for piece in out[1:]:
            if len(y) > X and len(piece) > X:
                mixed = y[-X:] * np.cos(w) + piece[:X] * np.sin(w)
                y = np.concatenate([y[:-X], mixed, piece[X:]])
            else:
                y = np.concatenate([y, piece])
    fi, fo = int(.01 * SRr), int(.03 * SRr)
    if len(y) > fi + fo:
        y[:fi] *= np.linspace(0, 1, fi); y[-fo:] *= np.linspace(1, 0, fo)
    pcm = (np.clip(y, -1, 1) * 32767).astype(np.int16)
    with wave.open(str(dst), "wb") as w_:
        w_.setnchannels(1); w_.setsampwidth(2); w_.setframerate(SRr); w_.writeframes(pcm.tobytes())

VOICE_LUFS = -16.0    # per-line loudness target (linear gain, no limiter)
VOICE_PEAK = -3.0     # dBTP ceiling per line: leaves room for SFX so the mix never clips
VOICE_COMP = ""       # optional ffmpeg compressor for human recordings (TTS needs none), e.g. HUMAN_COMP
HUMAN_COMP = "acompressor=threshold=-24dB:ratio=2.5:attack=8:release=150:knee=4"


def _line_gain(q, pre, peak_cap=True):
    """Linear gain (dB) that brings a line to VOICE_LUFS without pushing its true peak above VOICE_PEAK."""
    import json as _json
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(q), "-af", f"{pre},loudnorm=print_format=json",
                        "-f", "null", "-"], capture_output=True, text=True)
    m = _json.loads(r.stderr[r.stderr.rindex("{"):r.stderr.rindex("}") + 1])
    g = VOICE_LUFS - float(m["input_i"])
    return min(g, VOICE_PEAK - float(m["input_tp"])) if peak_cap else g


# ───────────────────────── captions: split at punctuation, sync to pauses ─────────────────────────
def _split_chunks(text: str):
    # split after , . ? ! when followed by space — never inside *..* or {..}
    parts, buf, depth = [], "", 0
    for k, ch in enumerate(text):
        buf += ch
        if ch in "*":
            depth ^= 1
        elif ch == "{":
            depth += 1
        elif ch == "}":
            depth -= 1
        if ch in ",.?!" and depth == 0 and (k + 1 < len(text) and text[k + 1] == " "):
            parts.append(buf.strip()); buf = ""
    if buf.strip():
        parts.append(buf.strip())
    return parts


def _plain_len(s):
    return len(re.sub(r"[*{}]|\[\[\w+\]\]", "", s))


def caption_chunks(text, t0, t1, dur, pauses, min_chars=16, max_chars=46):
    """-> [(start, end, chunk_text)] covering [t0, t1). Boundaries = detected pauses when the
    count matches the punctuation, else proportional to characters."""
    parts = _split_chunks(text)
    if len(pauses) == len(parts) - 1:
        cuts = [t0 + p for p in pauses]
    else:
        tot = sum(_plain_len(p) for p in parts)
        acc, cuts = 0, []
        for p in parts[:-1]:
            acc += _plain_len(p)
            cuts.append(t0 + dur * acc / tot)
    bounds = [t0] + cuts + [t1]
    segs = [[bounds[i], bounds[i + 1], parts[i]] for i in range(len(parts))]
    # merge too-short chunks into a neighbour (if the merged chunk stays readable)
    merged = True
    while merged and len(segs) > 1:
        merged = False
        for i, s in enumerate(segs):
            if _plain_len(s[2]) < min_chars:
                j = i + 1 if i + 1 < len(segs) else i - 1
                a, b = sorted((i, j))
                if _plain_len(segs[a][2]) + _plain_len(segs[b][2]) + 1 <= max_chars:
                    segs[a] = [segs[a][0], segs[b][1], segs[a][2] + " " + segs[b][2]]
                    del segs[b]
                    merged = True
                    break
    # split chunks that would need 3+ lines (≈ >50 chars) at the word nearest the middle
    out = []
    for a, b, txt in segs:
        if _plain_len(txt) > 50:
            words = txt.split(" ")
            mid = _plain_len(txt) / 2
            best, acc = 1, 0
            for wi in range(1, len(words)):
                acc = _plain_len(" ".join(words[:wi]))
                if abs(acc - mid) < abs(_plain_len(" ".join(words[:best])) - mid) and not _inside_mark(words[:wi]):
                    best = wi
            left, right = " ".join(words[:best]), " ".join(words[best:])
            cut = a + (b - a) * _plain_len(left) / max(1, _plain_len(txt))
            out += [(a, cut, left), (cut, b, right)]
        else:
            out.append((a, b, txt))
    return out


def _inside_mark(words):
    t = " ".join(words)
    return t.count("*") % 2 == 1 or t.count("{") > t.count("}")


# ───────────────────────── timing shared by Python (SFX) and JS (animation) ─────────────────────────
class Timing:
    """Same numbers the page gets as S/E/V/D/PZ/at() — use it in Python to place SFX on the same beats."""
    def __init__(self, S, E, V, D, PZ, total):
        self.S, self.E, self.V, self.D, self.PZ, self.total = S, E, V, D, PZ, total

    def at(self, i, f):
        return self.V[i] + self.D[i] * f

    def last_pause(self, i, f):
        return self.PZ[i][-1] if self.PZ[i] else self.at(i, f)


# ───────────────────────── SFX: synthesised (deterministic, no downloads) + mixed to one track ─────────────────────────
SR = 44100


def _synth():
    import math
    def env(n, a, d):  # attack/decay envelope
        return [min(1.0, k / max(1, a)) * math.exp(-k / max(1, d)) for k in range(n)]
    seed = [12345]
    def rnd():
        seed[0] = (1103515245 * seed[0] + 12345) & 0x7FFFFFFF
        return seed[0] / 0x3FFFFFFF - 1.0
    out = {}
    # pop: short pitch-dropping blip (request dot lands)
    n = int(.08 * SR); ph = 0.0; pop = []
    for k, e in enumerate(env(n, 40, n / 5)):
        f = 900 - 600 * k / n; ph += 2 * math.pi * f / SR; pop.append(math.sin(ph) * e)
    out["pop"] = pop
    # ding: bell for success / ✓ / green
    n = int(.7 * SR); ding = []
    for k, e in enumerate(env(n, 60, n / 4)):
        t = k / SR
        ding.append(e * (math.sin(2 * math.pi * 1568 * t) * .6 + math.sin(2 * math.pi * 2352 * t) * .3 + math.sin(2 * math.pi * 3136 * t) * .1))
    out["ding"] = ding
    # buzz: error (server DOWN)
    n = int(.38 * SR); buzz = []
    for k, e in enumerate(env(n, 200, n / 2)):
        t = k / SR; trem = .65 + .35 * math.sin(2 * math.pi * 18 * t)
        v = sum(math.sin(2 * math.pi * 110 * h * t) / h for h in (1, 2, 3, 4, 5))
        buzz.append(e * trem * v * .55)
    out["buzz"] = buzz
    # whoosh: filtered noise swell (scene change)
    n = int(.42 * SR); wh = []; lp = 0.0
    for k in range(n):
        x = k / n; amp = math.sin(math.pi * x) ** 2
        a = .02 + .25 * math.sin(math.pi * x)          # sweeping one-pole low-pass
        lp += a * (rnd() - lp); wh.append(lp * amp * 2.2)
    out["whoosh"] = wh
    # tick: soft heartbeat ping (health check)
    n = int(.12 * SR); tick = []
    for k, e in enumerate(env(n, 30, n / 6)):
        tick.append(math.sin(2 * math.pi * 1200 * k / SR) * e)
    out["tick"] = tick
    return out


# R03: halved (about -6 dB) — at the old level SFX on top of speech pushed the mix past 0 dBFS
SFX_KEEP = {"pop", "ding", "buzz", "tick", "whoosh"}   # R03: the "psh" was the pause editing, not SFX; per-line whoosh stays off (AUTO_WHOOSH)
AUTO_WHOOSH = False   # R03: per-line whoosh removed (heard as noise); scenes can still add their own
SFX_GAIN = {"pop": .1, "ding": .16, "buzz": .13, "whoosh": .09, "tick": .07}


def mix_sfx(cues, total, path):
    """cues: [(time_s, kind)] -> mono 16-bit wav at path."""
    from array import array
    lib = _synth()
    buf = array("f", bytes(4 * int((total + 1) * SR)))
    for t, kind in cues:
        if t is None or t < 0 or kind not in lib or kind not in SFX_KEEP:
            continue
        g, src, o = SFX_GAIN[kind], lib[kind], int(t * SR)
        for k in range(min(len(src), len(buf) - o)):
            buf[o + k] += src[k] * g
    pcm = array("h", (max(-32767, min(32767, int(v * 32767))) for v in buf))
    path.parent.mkdir(parents=True, exist_ok=True)
    with wave.open(str(path), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())


# ───────────────────────── page shell ─────────────────────────
BASE_CSS = """
@font-face { font-family: "Space Grotesk"; font-weight: 500; src: url(assets/fonts/space-grotesk-latin-500-normal.woff2) format("woff2"); }
@font-face { font-family: "Space Grotesk"; font-weight: 700; src: url(assets/fonts/space-grotesk-latin-700-normal.woff2) format("woff2"); }
@font-face { font-family: "Unbounded"; font-weight: 800; src: url(assets/fonts/unbounded-latin-800-normal.woff2) format("woff2"); }
@font-face { font-family: "Unbounded"; font-weight: 900; src: url(assets/fonts/unbounded-latin-900-normal.woff2) format("woff2"); }
* { margin:0; padding:0; box-sizing:border-box; }
html, body { width:1080px; height:1920px; overflow:hidden; background:%(navy900)s; }
#root { position:relative; width:1080px; height:1920px; overflow:hidden; color:%(body)s;
  font-family: "Space Grotesk", ui-sans-serif, system-ui, sans-serif;
  background: radial-gradient(1500px 1300px at 50%% 38%%, %(navy700)s 0%%, %(navy900)s 72%%); }
.clip { position:absolute; inset:0; }
.ico { width:.9em; height:.9em; vertical-align:-.1em; display:inline-block; }
.disp { font-family: "Unbounded", "Space Grotesk", sans-serif; font-weight:900; letter-spacing:-.02em; }
/* backdrop */
#dots { position:absolute; inset:0; opacity:.55;
  background-image: radial-gradient(circle, %(line)s 2.2px, transparent 2.6px); background-size: 54px 54px; background-position: 27px 27px;
  -webkit-mask-image: radial-gradient(900px 1200px at 50%% 45%%, #000 30%%, transparent 85%%); mask-image: radial-gradient(900px 1200px at 50%% 45%%, #000 30%%, transparent 85%%); }
#progress { position:absolute; left:0; top:0; height:10px; width:1080px; background:%(cyan)s; transform-origin:0 50%%; }
/* Ping — one persistent element, moved between hook / badge / cta poses */
#ping { position:absolute; left:0; top:0; width:400px; height:%(ping_h)spx; transform-origin:0 0; z-index:20; }
#ping .ping-svg { width:100%%; height:100%%; display:block; overflow:visible; filter: drop-shadow(0 18px 40px rgba(0,0,0,.45)); }
/* titles */
.ttl h2 { position:absolute; top:%(title_y)spx; left:%(left)spx; right:%(left)spx; text-align:center; transform:translateY(-50%%);
  font-family:"Unbounded", sans-serif; font-weight:800; font-size:56px; line-height:1.1; letter-spacing:-.02em; }
.ttl h2 .ico { color:%(cyan)s; }
/* captions — bottom-anchored at ~65 %% height, ≤ 2 lines, clear of the right icon column */
.cap p { position:absolute; bottom:%(cap_from_bottom)spx; left:%(cap_left)spx; right:%(cap_right)spx; text-align:center;
  font-size:60px; line-height:1.2; font-weight:700; text-wrap:balance; color:#fff;
  text-shadow: 0 4px 0 rgba(10,18,34,.85), 0 8px 30px rgba(0,0,0,.6); }
.hl { color:%(navy900)s; background:%(cyan)s; padding:0 12px; border-radius:14px; text-shadow:none;
  box-decoration-break:clone; -webkit-box-decoration-break:clone; }
.hl.g { background:%(green)s; }
/* hook: big title on frame 0 (it is also the grid thumbnail) */
#hook .k2 { position:absolute; top:262px; width:100%%; text-align:center; font-size:%(hook_size)spx; line-height:1.0; }
#hook .k2 .hl { color:%(cyan)s; background:none; padding:0; }
#hook .k3 { position:absolute; top:%(hook_chip_y)spx; left:0; right:0; margin:0 auto; width:fit-content; white-space:nowrap;
  font-size:38px; font-weight:700; letter-spacing:.06em; color:%(navy900)s; background:%(body)s; padding:14px 30px; border-radius:999px; }
/* cta */
#cta .c0 { position:absolute; top:606px; left:0; right:0; margin:0 auto; width:fit-content; white-space:nowrap; display:flex; align-items:center; gap:18px;
  font-family:"Unbounded", sans-serif; font-weight:800; font-size:46px; letter-spacing:.02em; color:%(cyan)s; border:5px solid %(cyan)s;
  padding:14px 38px; border-radius:999px; background:rgba(56,189,248,.08); }
#cta .c0 svg { width:40px; height:48px; }
#cta .c1 { position:absolute; top:740px; left:0; right:0; margin:0 auto; width:fit-content; white-space:nowrap;
  font-family:"Unbounded", sans-serif; font-weight:900; font-size:88px; letter-spacing:-.01em;
  color:%(navy900)s; background:%(green)s; padding:24px 60px 28px; border-radius:999px; box-shadow:0 20px 70px rgba(34,197,94,.45); }
#cta .c2 { position:absolute; top:928px; width:100%%; text-align:center; font-size:44px; font-weight:700; }
#cta .c3 { position:absolute; top:988px; width:100%%; text-align:center; font-size:40px; font-weight:700; color:%(cyan)s; }
#cta .c4 { position:absolute; top:1046px; left:0; right:0; margin:0 auto; width:fit-content; white-space:nowrap; font-size:30px; font-weight:700;
  color:%(muted)s; border:3px solid %(line)s; padding:8px 22px; border-radius:999px; }
#cta .c4 .hl { background:none; color:%(body)s; padding:0; }
"""

BOOKMARK = '<svg viewBox="0 0 24 28"><path d="M4 2h16v24l-8-6-8 6z" fill="none" stroke="currentColor" stroke-width="3" stroke-linejoin="round"/></svg>'

PING_JS = r"""
// ── Ping helper: poses, faces, cursor blink, ear flick, antenna glow ─────────────
const P = (() => {
  const el = "#ping", W0 = 400;
  const pose = {
    hook:  HOOK_PING,
    badge: { x: LAY.left, y: LAY.header_y - 10, scale: 136 / W0 },
    cta:   { x: 390, y: 330, scale: .75 },
  };
  const FACES = ["play", "q", "x", "ok"];
  const api = {
    set(name, t) { tl.set(el, pose[name], t); },
    move(name, t, d = .6, ease = "power3.inOut") { tl.to(el, { ...pose[name], duration: d, ease }, t); },
    face(t, kind, hold = 1.2) {   // swap the screen content: "q" = ?, "x" = !, "ok" = ✓
      FACES.forEach(f => tl.set("#ping-face-" + f, { opacity: f === kind ? 1 : 0 }, t));
      tl.fromTo("#ping-face-" + kind, { scale: .4, svgOrigin: "540 500" }, { scale: 1, svgOrigin: "540 500", duration: .3, ease: "back.out(3)" }, t);
      if (hold < 60) FACES.forEach(f => tl.set("#ping-face-" + f, { opacity: f === "play" ? 1 : 0 }, t + hold));
    },
    flick(t) {   // ears ±6° from rest, 180ms ease-out, pivot at ear tops
      tl.to("#ping-earL", { rotation: -6, svgOrigin: "285 450", duration: .18, ease: "power2.out" }, t)
        .to("#ping-earL", { rotation: 0,  svgOrigin: "285 450", duration: .18, ease: "power2.in" }, t + .18)
        .to("#ping-earR", { rotation: 6,  svgOrigin: "795 450", duration: .18, ease: "power2.out" }, t)
        .to("#ping-earR", { rotation: 0,  svgOrigin: "795 450", duration: .18, ease: "power2.in" }, t + .18);
    },
    hop(t, h = 22) { tl.to("#ping .ping-svg", { y: -h, duration: .16, ease: "power2.out", yoyo: true, repeat: 1 }, t); },
    shake(t) { tl.to("#ping .ping-svg", { x: 8, duration: .05, yoyo: true, repeat: 7 }, t); },
    glow(t, color = TOK.green, hold = 1.4) {   // antenna tip lights up (green = success)
      tl.to("#ping-tip", { fill: color, duration: .15 }, t)
        .fromTo("#ping-glow", { attr: { r: 32 }, fill: color, opacity: .75 }, { attr: { r: 96 }, opacity: 0, duration: .7, ease: "power2.out" }, t);
      if (hold < 60) tl.to("#ping-tip", { fill: TOK.cyan, duration: .3 }, t + hold);
    },
    blink(from, to) {   // README: step timing, ~530ms on / 530ms off
      for (let t = from + .53; t < to; t += 1.06) {
        tl.set("#ping-cursor", { opacity: 0 }, t).set("#ping-cursor", { opacity: 1 }, Math.min(t + .53, to));
      }
    },
  };
  return api;
})();
// slow "camera" push on a stage container: cam("#sbox", t, {scale, x, y}, dur)
const cam = (sel, t, to, d = 1.2) => tl.to(sel, { ...to, duration: d, ease: "power2.inOut" }, t);
"""


def _part(p, tm):
    return p(tm) if callable(p) else p


def build(reel_dir, *, reel: dict, lines: list, scenes: list, voice_dir: str, target: float | None = 60.0,
          out_name="index.html", defaults=None, prefix=""):
    """Write <reel_dir>/<out_name>. See skeleton/build.py for the shape of `reel`, `lines`, `scenes`.
    A scene (and reel["hook"]) may be a dict or a function(Timing) -> dict with html/css/js and optional
    "sfx": [(time, kind)] where kind ∈ pop | ding | buzz | whoosh | tick."""
    reel_dir = pathlib.Path(reel_dir)
    sync_assets(reel_dir)
    n = len(lines)
    voice = prepare_voice(reel_dir, voice_dir, n, target)
    missing = [i + 1 for i in range(n) if not (voice and voice[i])]
    if missing and out_name == "index.html":
        sys.exit(f"✗ {voice_dir} is missing vo{', vo'.join(f'{i:02d}' for i in missing)}.wav — not building the render source "
                 f"with silent gaps. Add the takes (or use --preview to check timing with placeholders).")
    defaults = defaults or [3.6] * n
    durs = [(voice[i]["dur"] if voice and voice[i] else defaults[i]) for i in range(n)]
    pauses = [(voice[i]["pauses"] if voice and voice[i] else []) for i in range(n)]

    starts, t = [], LEAD
    for d in durs:
        starts.append(round(t, 3)); t += d + GAP
    scene_starts = [0.0] + starts[1:]
    total = round(t - GAP + TAIL, 2)
    scene_ends = scene_starts[1:] + [total]
    S, E = scene_starts, scene_ends
    PZ = [[round(starts[i] + p, 3) for p in pauses[i]] for i in range(n)]
    tm = Timing(S, E, starts, [round(d, 3) for d in durs], PZ, total)

    # captions
    caps = []
    for i, ln in enumerate(lines):
        for k, (a, b, txt) in enumerate(caption_chunks(ln["caption"], starts[i], scene_ends[i], durs[i], pauses[i])):
            a = S[i] if k == 0 else a
            caps.append(f'      <div class="clip cap" id="cap{i+1}_{k}" data-start="{a:.3f}" data-duration="{b-a:.3f}" data-track-index="4">'
                        f'<p>{rich(txt)}</p></div>')
    titles = [f'      <div class="clip ttl" id="ttl{i+1}" data-start="{S[i]}" data-duration="{E[i]-S[i]:.3f}" data-track-index="3">'
              f'<h2>{rich(ln["title"])}</h2></div>' for i, ln in enumerate(lines) if ln.get("title")]
    audio = [f'      <audio id="vo{i+1}" class="clip" src="{voice[i]["src"]}" data-start="{starts[i]}" '
             f'data-duration="{voice[i]["dur"]:.3f}" data-track-index="6" data-volume="1"></audio>'
             for i in range(n) if voice and voice[i]]

    def span(a, b):  # scene covering lines a..b (1-based, inclusive)
        return S[a - 1], E[b - 1]

    hook = _part(reel["hook"], tm)
    cta = reel["cta"]
    # R03: the automatic whoosh on EVERY line change read as a "phad phad" noise between lines -> off by default.
    sfx = [(S[i], "whoosh") for i in range(1, n)] if AUTO_WHOOSH else []
    sfx += hook.get("sfx", [])
    scene_html, scene_css, scene_js = [], [], []
    for sc in scenes:
        sc = _part(sc, tm)
        a, b = span(*sc["lines"])
        scene_html.append(f'      <div id="{sc["id"]}" class="clip scene" data-start="{a}" data-duration="{b-a:.3f}" data-track-index="2">\n'
                          f'{sc["html"]}\n      </div>')
        scene_css.append(sc.get("css", ""))
        scene_js.append(f"// ── scene {sc['id']} ──\n" + sc.get("js", ""))
        sfx += sc.get("sfx", [])
    cta_t = {"save": S[-1] + .1, "follow": tm.at(n - 1, cta.get("follow_at", .5))}
    sfx += [(cta_t["save"] + .05, "pop"), (cta_t["follow"] + .1, "ding")]

    voice_name = voice_dir.rstrip("/").split("/")[-1]
    sfx_rel = f"audio/sfx-{voice_name}.wav"
    mix_sfx(sorted(sfx), total, reel_dir / sfx_rel)
    audio.append(f'      <audio id="sfx" class="clip" src="{sfx_rel}" data-start="0" data-duration="{total}" data-track-index="7" data-volume="1"></audio>')

    hook_title = "<br/>".join(rich(x) for x in hook["title"])
    hook_size = hook.get("size", 104)
    hook_chip_y = 262 + int(hook_size * 1.0) * len(hook["title"]) + 30
    css = BASE_CSS % {**T, **LAYOUT, "left": SAFE["left"], "ping_h": round(400 * PING_ASPECT),
                      "cap_from_bottom": H - LAYOUT["cap_bottom"], "hook_size": hook_size, "hook_chip_y": hook_chip_y}
    hook_ping = hook.get("ping", {"x": 340, "y": 640, "scale": 1})

    page = f"""<!doctype html>
<html lang="en" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <title>{html.escape(reel['title'])} — @reeltohire</title>
    <script src="assets/gsap.min.js"></script>
    <style>{css}
{hook.get('css', '')}
{''.join(scene_css)}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{total}" data-width="1080" data-height="1920">
      <div id="bg" class="clip" data-start="0" data-duration="{total}" data-track-index="0">
        <div id="dots"></div>
        <div id="progress"></div>
        <div id="ping">{ping_svg()}</div>
      </div>
      <div id="hook" class="clip scene" data-start="0" data-duration="{E[0]:.3f}" data-track-index="1">
{hook.get('html', '')}
        <div class="k2 disp">{hook_title}</div>
        <div class="k3">{rich(hook['chip'])}</div>
      </div>
{chr(10).join(scene_html)}
      <div id="cta" class="clip scene" data-start="{S[-1]}" data-duration="{E[-1]-S[-1]:.3f}" data-track-index="1">
        <div class="c0">{BOOKMARK}{rich(cta.get('save', 'SAVE KAR LO'))}</div>
        <div class="c1">FOLLOW</div>
        <div class="c2">{rich(cta['sub'])}</div>
        <div class="c3">@reeltohire</div>
        <div class="c4">{rich(cta['next'])}</div>
      </div>
{chr(10).join(titles)}
{chr(10).join(caps)}
{chr(10).join(audio)}
    </div>
    <script>
      const S = {json.dumps(S)}, E = {json.dumps(E)}, V = {json.dumps(starts)}, TOTAL = {total};
      const D = {json.dumps(tm.D)};          // voice length per line
      const PZ = {json.dumps(PZ)};  // absolute pause times per line
      const at = (i, f) => V[i] + D[i] * f;                         // time at fraction f of line i's voice
      const lastP = (i, f) => (PZ[i].length ? PZ[i][PZ[i].length - 1] : at(i, f));
      const TOK = {json.dumps(T)}, LAY = {json.dumps({**LAYOUT, **SAFE})};
      const HOOK_PING = {json.dumps(hook_ping)};
      window.__timelines = window.__timelines || {{}};
      const tl = gsap.timeline({{ paused: true }});
{PING_JS}
      // ── chrome ──
      tl.fromTo("#progress", {{ scaleX: 0 }}, {{ scaleX: 1, duration: TOTAL, ease: "none" }}, 0);
      document.querySelectorAll(".cap p").forEach(p => {{
        const st = +p.parentElement.dataset.start;
        if (st < .05) tl.fromTo(p, {{ scale: 1.08 }}, {{ scale: 1, duration: .3, ease: "back.out(2)" }}, 0);
        else tl.from(p, {{ y: 28, opacity: 0, scale: .96, duration: .22, ease: "back.out(2)" }}, st + .01);
      }});
      document.querySelectorAll(".ttl h2").forEach(h => {{
        tl.from(h, {{ y: -24, opacity: 0, duration: .35, ease: "power3.out" }}, +h.parentElement.dataset.start + .02);
      }});
      P.blink(0, TOTAL);

      // ── hook: frame 0 = full title card (grid thumbnail); Ping in the scene, then → corner badge ──
      P.set("hook", 0);
      tl.fromTo("#hook .k2", {{ scale: 1.1 }}, {{ scale: 1, duration: .45, ease: "back.out(2.5)" }}, 0)
        .fromTo("#hook .k3", {{ scale: 1.2 }}, {{ scale: 1, duration: .4, ease: "back.out(3)" }}, .2);
      P.move("badge", E[0] - .55, .55);
      tl.to("#hook > *", {{ opacity: 0, duration: .3, ease: "power2.in" }}, E[0] - .4);
      P.flick(E[0] + .05);
{hook.get('js', '')}

{chr(10).join(scene_js)}

      // ── CTA: save first, then follow; Ping back, green antenna = hired ──
      const CS = S[S.length - 1], SAVE_T = {cta_t['save']}, FOLLOW_T = {cta_t['follow']};
      P.move("cta", CS, .5, "back.out(1.4)");
      tl.from("#cta .c0", {{ scale: .5, opacity: 0, duration: .4, ease: "back.out(2.6)" }}, SAVE_T)
        .to("#cta .c0", {{ scale: 1.08, duration: .25, yoyo: true, repeat: 3, ease: "sine.inOut" }}, SAVE_T + .5)
        .from("#cta .c1", {{ scale: .5, opacity: 0, duration: .45, ease: "back.out(2.2)" }}, FOLLOW_T)
        .to("#cta .c1", {{ scale: 1.06, duration: .3, yoyo: true, repeat: 3, ease: "sine.inOut" }}, FOLLOW_T + .6)
        .from("#cta .c2", {{ y: 30, opacity: 0, duration: .35 }}, FOLLOW_T + .25)
        .from("#cta .c3", {{ y: 30, opacity: 0, duration: .35 }}, FOLLOW_T + .4)
        .from("#cta .c4", {{ y: 30, opacity: 0, duration: .35 }}, FOLLOW_T + .55);
      P.flick(SAVE_T + .1); P.glow(FOLLOW_T + .1, TOK.green, 99); P.hop(FOLLOW_T + .3);

      window.__timelines["main"] = tl;
      tl.seek(0);
    </script>
  </body>
</html>
"""
    if prefix:   # preview copies live in a subfolder: re-point relative asset/voice URLs
        page = (page.replace('src="assets/', f'src="{prefix}assets/').replace("url(assets/", f"url({prefix}assets/")
                    .replace('src="voice/', f'src="{prefix}voice/').replace('src="audio/', f'src="{prefix}audio/'))
    out = reel_dir / out_name
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(page)
    print(f"built {out_name}  total={total}s  lines={n}  captions={len(caps)}  audio={len(audio)-1}/{n}  sfx={len(sfx)}")
    return tm


def sync_assets(reel_dir: pathlib.Path):
    """Copy kit assets (gsap, fonts) into the reel so the folder renders standalone."""
    src = KIT / "assets"
    for p in src.rglob("*"):
        if p.is_file():
            d = reel_dir / "assets" / p.relative_to(src)
            if not d.exists() or d.stat().st_size != p.stat().st_size:
                d.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(p, d)


def cli(build_fn):
    """Standard CLI:
      python3 build.py [voice/<name>] [--target 60] [--raw]      -> index.html (what gets rendered)
      python3 build.py --preview voice/a voice/b ...               -> preview/reel-<name>.html per voice
    """
    args = sys.argv[1:]
    target, voices, preview = None, [], False
    while args:
        a = args.pop(0)
        if a == "--target": target = float(args.pop(0))
        elif a == "--raw": target = 0
        elif a == "--preview": preview = True
        else: voices.append(a.rstrip("/"))
    kw = {} if target is None else {"target": target or None}     # None → the reel's own TARGET
    if not preview:
        return build_fn(voices[0] if voices else None, out="index.html", prefix="", **kw)
    for v in voices or [None]:
        name = (v or "default").rstrip("/").split("/")[-1]
        build_fn(v, out=f"preview/reel-{name}.html", prefix="../", **kw)
