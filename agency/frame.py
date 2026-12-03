"""Shared pieces for ExplainFrame Studio reels (standalone HyperFrames compositions, no Reel to Hire kit).

    from frame import Reel
    R = Reel(HERE, LINES)                 # timing from voice/voNN.wav (or estimated), R.V/S/E/durs/TOTAL, R.at(i, f)
    R.scene("hook", 0, 0, html)           # a clip spanning lines a..b
    R.js(" tl.fromTo(...) ")
    R.write(css, title, extra_body="")    # captions + audio + timeline -> index.html (+ assets, hyperframes.json, package.json)

Caption markup in LINES: *accent* -> <span class="hl">, {ok} -> <span class="ok">. Style them with .cap p / .hl / .ok in css.
GSAP on SVG: put the id on an UNtransformed <g> (x/y tweens replace a transform attribute) and use "50% 50%" origins.
"""
import html, pathlib, re, shutil, subprocess

W, H = 1080, 1920
AG = pathlib.Path(__file__).resolve().parent


def _dur(p):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)],
                                capture_output=True, text=True).stdout.strip())


def plain(s):
    return re.sub(r"[*{}]", "", s)


def rich(s):
    s = html.escape(s, quote=False)
    s = re.sub(r"\*(.+?)\*", r'<span class="hl">\1</span>', s)
    return re.sub(r"\{(.+?)\}", r'<span class="ok">\1</span>', s)


def chunks(text, maxc=40):
    parts = re.split(r"(?<=[,?.…—:])\s+", text)
    out = []
    for p in parts:
        cur = ""
        for w_ in p.split():
            if cur and len(plain(cur + " " + w_)) > maxc:
                out.append(cur); cur = w_
            else:
                cur = (cur + " " + w_).strip()
        if cur:
            if out and len(plain(out[-1] + " " + cur)) <= maxc and not re.search(r"[?.…]['\"]?$", out[-1]):
                out[-1] += " " + cur
            else:
                out.append(cur)
    fixed, open_ = [], None
    for c in out:
        if open_: c = open_ + c
        open_ = None
        for a, b in (("*", "*"), ("{", "}")):
            if a == b and c.count(a) % 2: c += a; open_ = a
            if a != b and c.count(a) > c.count(b): c += b; open_ = a
        fixed.append(c)
    return fixed


class Reel:
    def __init__(self, here, lines, lead=.15, gap=.30, tail=1.2, wps=2.9, maxc=40):
        self.here, self.lines, self.maxc = pathlib.Path(here), lines, maxc
        voice = [self.here / "voice" / f"vo{i+1:02d}.wav" for i in range(len(lines))]
        self.have_voice = all(p.exists() for p in voice)
        self.durs = [_dur(p) if self.have_voice else round(len(plain(l["caption"]).split()) / wps + .35, 2)
                     for p, l in zip(voice, lines)]
        self.V, t = [], lead
        for d in self.durs:
            self.V.append(round(t, 3)); t += d + gap
        self.TOTAL = round(t - gap + tail, 2)
        self.S = [0.0] + self.V[1:]
        self.E = self.S[1:] + [self.TOTAL]
        self.scenes, self._js = [], []

    def at(self, i, f):
        return round(self.V[i] + self.durs[i] * f, 3)

    def scene(self, sid, a, b, inner, track=2):
        self.scenes.append(f'<div id="{sid}" class="clip scene" data-start="{self.S[a]}" data-duration="{self.E[b]-self.S[a]:.3f}" '
                           f'data-track-index="{track}">{inner}</div>')

    def clip(self, cid, start, end, inner, track=4, cls=""):
        self.scenes.append(f'<div id="{cid}" class="clip {cls}" data-start="{start:.3f}" data-duration="{end-start:.3f}" '
                           f'data-track-index="{track}">{inner}</div>')

    def js(self, s):
        self._js.append(s)

    def captions(self):
        caps = []
        for i, ln in enumerate(self.lines):
            cs = chunks(ln["caption"], self.maxc); tot = sum(len(plain(c)) for c in cs); a = self.V[i]
            for k, c in enumerate(cs):
                b = a + self.durs[i] * len(plain(c)) / tot
                st = self.S[i] if k == 0 else a
                en = self.E[i] if k == len(cs) - 1 else b
                caps.append(f'<div id="cap{i+1}-{k+1}" class="clip cap" data-start="{st:.3f}" data-duration="{en-st:.3f}" '
                            f'data-track-index="5"><p>{rich(c)}</p></div>')
                a = b
        return caps

    def write(self, css, title, extra_body="", cap_anim=True):
        caps = self.captions()
        audio = []
        if self.have_voice:
            audio = [f'<audio id="vo{i+1}" class="clip" src="voice/vo{i+1:02d}.wav" data-start="{self.V[i]}" '
                     f'data-duration="{self.durs[i]:.3f}" data-track-index="6" data-volume="1"></audio>' for i in range(len(self.lines))]
        base = f"""
@font-face {{ font-family: 'Noto Color Emoji'; src: local('Noto Color Emoji'); }}
* {{ margin:0; padding:0; box-sizing:border-box; }}
html, body {{ width:{W}px; height:{H}px; overflow:hidden; }}
#root {{ position:relative; width:{W}px; height:{H}px; overflow:hidden; }}
.clip {{ position:absolute; inset:0; }}
.full {{ position:absolute; left:0; top:0; width:{W}px; height:{H}px; overflow:visible; }}
.cap p {{ text-wrap:balance; }}
"""
        cap_js = """
document.querySelectorAll(".cap p").forEach(p => {
  const st = +p.parentElement.dataset.start;
  if (st > .05) tl.fromTo(p, {y:24, opacity:0, scale:.96}, {y:0, opacity:1, scale:1, duration:.22, ease:"back.out(2)"}, st + .01);
});""" if cap_anim else ""
        page = f"""<!doctype html>
<html lang="en" data-resolution="portrait">
<head><meta charset="UTF-8"/><meta name="viewport" content="width={W}, height={H}"/>
<title>{html.escape(title)}</title>
<script src="assets/gsap.min.js"></script><style>{base}{css}</style></head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{self.TOTAL}" data-width="{W}" data-height="{H}">
{extra_body}
{chr(10).join(self.scenes)}
{chr(10).join(caps)}
{chr(10).join(audio)}
</div>
<script>
window.__timelines = window.__timelines || {{}};
const tl = gsap.timeline({{ paused: true }});
{cap_js}
{"".join(self._js)}
window.__timelines["main"] = tl;
tl.seek(0);
</script>
</body></html>
"""
        kit = AG.parent / "template" / "assets"
        for p in kit.rglob("*"):
            if p.is_file():
                d = self.here / "assets" / p.relative_to(kit); d.parent.mkdir(parents=True, exist_ok=True)
                if not d.exists(): shutil.copy(p, d)
        for f in ("hyperframes.json", "package.json"):
            if not (self.here / f).exists(): shutil.copy(AG / "sample01-codenest-api" / f, self.here / f)
        gi = self.here / ".gitignore"
        if not gi.exists(): gi.write_text(".hyperframes/\nout/\nvoice/check/\nvoice/rr/\nvoice/take/\n")
        (self.here / "index.html").write_text(page)
        print(f"built index.html  total={self.TOTAL}s  voice={'yes' if self.have_voice else 'NO (estimated timing, silent)'}  "
              f"captions={len(caps)}")
        print("line starts:", self.V)
