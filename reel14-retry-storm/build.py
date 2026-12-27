#!/usr/bin/env python3
"""Reel 14 — Retry storm (short format, 8 lines). Built on template/reelkit.py (pipeline v2, Bunty whole take).
  python3 build.py                       -> index.html (needs voice/bunty-full/vo01..08.wav)
  python3 build.py --preview             -> preview/reel-bunty-full.html with placeholder timing (no voice needed)
  npx --yes hyperframes@0.8.162 render --fps=30 --quality=high --output=out/reel14.mp4
Beats (reel09 recipe): BEATS = spoken word per beat, timed from the whole take's character timestamps; re-rolled lines
(no timestamps) get fractions in F_FIX from asr_words.py word stamps. Scene JS uses r14-prefixed names.
"""
import json, pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parent / "template"))
sys.path.insert(0, str(ROOT))
import reelkit as rk  # noqa: E402
from script import SCRIPT  # noqa: E402

TARGET = None
rk.PAUSE_KEEP = 0.21
rk.GAP = 0.30
VOICE = "voice/bunty-full"
# re-roll vo02 (rc, [dramatic]) has a low crest factor: it reaches the full -16 LUFS while the other lines are peak-capped
# ~2 dB lower -> review_voice LOUD. Trim it per line (after changing LINE_TRIM, move voice/bunty-full/_tight aside: the cache key ignores it).
LINE_TRIM = {"vo02": -1.8}
_rk_gain = rk._line_gain
rk._line_gain = lambda q, pre, peak_cap=True: _rk_gain(q, pre, peak_cap) + LINE_TRIM.get(q.name.split(".")[0], 0)
LINES = [{k: v for k, v in s.items() if k in ("caption", "title")} for s in SCRIPT]
T = rk.T
SY = rk.LAYOUT["stage_y"]
VT = json.loads((ROOT / "voice/voice_text.json").read_text())

BEATS = {
    0: {"slow": ["स्लो"], "retry": ["retry"], "gir": ["गिर"], "common": ["कॉमन"]},
    1: {"storm": ["retry storm"], "fail": ["fail"], "requests": ["requests"], "double": ["डबल"]},
    2: {"backoff": ["exponential backoff"], "ek": ["एक सेकंड"], "do": ["फिर दो"], "char": ["फिर चार"], "wait": ["वेट"]},
    3: {},
    4: {"limit": ["retry limit"], "teen": ["तीन"], "ruk": ["रुक"], "error": ["error"]},
    5: {"payment": ["payment"], "safe": ["safe"], "idem": ["idempotent"], "do": ["दो बार"], "asar": ["असर"]},
    6: {"backoff": ["exponential backoff"], "jitter": ["jitter"], "limit": ["limit"], "key": ["idempotency key"]},
    7: {"follow": ["फ़ॉलो"]},
}
# line 4 = re-roll rb (Whisper word stamps 27 Dec, 5.44 s: jitter 0.80, random 2.28, ek saath 3.88)
# line 2 = re-roll rc (4.32 s: retry storm 0.92, fail 2.34, requests 2.98, double 4.02)
F_FIX = {1: {"storm": .21, "fail": .54, "requests": .69, "double": .9}, 3: {"jitter": .15, "random": .42, "ek": .71}}


def _line_texts():
    d = ROOT / VOICE
    try:
        al = json.loads((d / "align.json").read_text()); spans = json.loads((d / "lines.json").read_text())
        ch, st = al["characters"], al["character_start_times_seconds"]
        return [("".join(ch[a:b]), st[a:b]) for a, b in spans]
    except (OSError, KeyError, ValueError):
        return [(VT[str(i + 1)], None) for i in range(len(SCRIPT))]


def _fractions():
    out = {}
    for i, words in BEATS.items():
        txt, st = TEXTS[i]
        low = txt.lower()
        f = {}
        for name, alts in words.items():
            idx = next((low.find(w.lower()) for w in alts if low.find(w.lower()) >= 0), -1)
            if idx < 0:
                print(f"! beat {i + 1}.{name}: none of {alts} in the spoken text -> 0.5"); f[name] = .5; continue
            if st:
                sp = [k for k, c in enumerate(txt) if not c.isspace()]
                t0, t1 = st[sp[0]], st[sp[-1]]
                f[name] = round(max(0, (st[idx] - t0) / max(.1, t1 - t0)), 3)
            else:
                f[name] = round(idx / len(txt), 3)
        f.update(F_FIX.get(i, {}))
        out[i] = f
    return out


TEXTS = _line_texts()
F = _fractions()


def K_of(tm, i):
    return {k: round(tm.at(i, f), 3) for k, f in F[i].items()}


HELP = """
function r14tag(sel, t, hold) { tl.to(sel, { opacity: 1, duration: .15 }, t).fromTo(sel, { scale: .4 }, { scale: 1, duration: .3, ease: "back.out(3)" }, t).to(sel, { opacity: 0, duration: .2 }, t + hold); }
function r14pop(sel, t) { tl.to(sel, { opacity: 1, duration: .15 }, t).fromTo(sel, { scale: .3 }, { scale: 1, duration: .3, ease: "back.out(3)" }, t); }
function r14shake(sel, t) { tl.fromTo(sel, { x: -10 }, { x: 0, duration: .45, ease: "elastic.out(1,.25)" }, t); }
function r14stamp(sel, t) { tl.to(sel, { opacity: 1, duration: .1 }, t).fromTo(sel, { scale: 1.8 }, { scale: 1, duration: .3, ease: "back.out(2.5)" }, t); }
"""
STAMP_CSS = (f'font-family:"Unbounded",sans-serif; font-weight:900; color:#fff; background:{T["red"]}; border-radius:16px; '
             f'text-align:center; opacity:0; box-shadow:0 14px 40px rgba(244,63,94,.4);')
CYL_CSS = f"""
.r14cyl {{ position:absolute; }}
.r14cyl i {{ position:absolute; left:0; right:0; top:14%; bottom:0; background:{T['panel']}; border:6px solid {T['cyan']}; border-top:none;
  border-radius:0 0 50% 50% / 0 0 22% 22%; }}
.r14cyl b {{ position:absolute; left:0; right:0; top:0; height:28%; background:{T['line']}; border:6px solid {T['cyan']}; border-radius:50%; }}
.r14cyl em {{ position:absolute; left:-40px; right:-40px; top:50%; text-align:center; font-style:normal; font-weight:800; color:{T['body']}; }}
"""


def cyl(id_, x, y, w, h, label="", fs=34):
    return (f'<div class="r14cyl" id="{id_}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px"><i></i><b></b>'
            f'<em style="font-size:{fs}px">{label}</em></div>')


SV_CSS = f"""
.r14sv {{ position:absolute; border-radius:24px; background:{T['panel']}; border:6px solid {T['cyan']}; }}
.r14sv i {{ display:block; margin:24px 22px 0; height:30px; border-radius:8px; background:{T['line']}; }}
.r14sv span {{ position:absolute; left:0; right:0; bottom:16px; text-align:center; font-size:28px; font-weight:800; color:{T['body']}; }}
.r14ar {{ position:absolute; width:46px; height:14px; border-radius:7px; background:{T['cyan']}; transform-origin:23px 7px; }}
.r14ar::after {{ content:""; position:absolute; right:-12px; top:-7px; border-left:16px solid {T['cyan']}; border-top:14px solid transparent; border-bottom:14px solid transparent; }}
.r14ar.r14red {{ background:{T['red']}; }} .r14ar.r14red::after {{ border-left-color:{T['red']}; }}
"""
HSV = (540, 800)
H_SRC = [(110, 640), (90, 760), (100, 900), (140, 1030), (300, 610), (790, 610), (960, 650), (980, 780), (970, 920), (930, 1040),
         (330, 1060), (760, 1070), (220, 700), (860, 700), (230, 960), (860, 980)]


# ───────────── hook: every client retries at once -> wave of requests, server red DOWN by ~1 s ─────────────
def hook(tm):
    import math
    k = K_of(tm, 0)
    red_t = min(k["retry"], 1.0)
    arrows = "".join(f'<div class="r14ar" id="h14a{j}" style="left:{sx - 23}px;top:{sy - 7}px;transform:rotate({math.degrees(math.atan2(HSV[1] - sy, HSV[0] - sx)):.1f}deg)"></div>'
                     for j, (sx, sy) in enumerate(H_SRC))
    src = json.dumps([[HSV[0] - sx, HSV[1] - sy] for sx, sy in H_SRC])
    return {
        "title": ["RETRY", "*STORM*"], "size": 110, "chip": "SABSE COMMON GALTI",
        "ping": {"x": 50, "y": 1010, "scale": .28},
        "html": f"""<div class="r14sv" id="h14sv" style="left:{HSV[0] - 110}px;top:{HSV[1] - 130}px;width:220px;height:260px"><i></i><i></i><i></i><span>SERVER</span></div>
{arrows}<div id="h14down">DOWN</div><div id="h14rt">RETRY! RETRY!</div>""",
        "css": SV_CSS + f"""
#h14down {{ position:absolute; left:{HSV[0] - 170}px; width:340px; top:{HSV[1] - 50}px; font-size:72px; padding:8px 0; transform:rotate(-7deg); z-index:6; {STAMP_CSS} }}
#h14rt {{ position:absolute; left:{HSV[0] - 200}px; width:400px; top:{HSV[1] + 150}px; text-align:center; font-size:36px; font-weight:900; color:{T['red']}; opacity:0; }}
""",
        "js": HELP + f"""
P.face(0, "x", E[0] - .6);
const h14src = {src}, h14per = .55;
h14src.forEach((d, j) => {{
  const sel = "#h14a" + j, len = Math.hypot(d[0], d[1]) - 140, ux = d[0] / Math.hypot(d[0], d[1]), uy = d[1] / Math.hypot(d[0], d[1]);
  for (let c = 0; c * h14per < {k['common']:.3f} + h14per; c++) {{
    let st = c * h14per - (j / h14src.length) * h14per, f0 = 0;
    if (st < 0) {{ f0 = -st / h14per; st = 0; }}
    tl.fromTo(sel, {{ x: ux * len * f0, y: uy * len * f0, opacity: 1 }}, {{ x: ux * len, y: uy * len, duration: h14per * (1 - f0), ease: "none", immediateRender: c === 0 }}, st);
  }}
}});
tl.set(".r14ar", {{ className: "r14ar r14red" }}, {red_t:.3f} - .3);
tl.to("#h14sv", {{ borderColor: TOK.red, duration: .2 }}, {red_t:.3f} - .2);
r14shake("#h14sv", {red_t:.3f} - .2);
r14stamp("#h14down", {red_t:.3f});
tl.to("#h14rt", {{ opacity: 1, duration: .15 }}, {k['retry']:.3f}).fromTo("#h14rt", {{ scale: .5 }}, {{ scale: 1, duration: .3, ease: "back.out(3)" }}, {k['retry']:.3f});
r14shake("#h14down", {k['gir']:.3f}); r14shake("#h14sv", {k['gir']:.3f}); P.shake({k['gir']:.3f});
""",
        "sfx": [(.05, "pop"), (red_t, "buzz"), (k["gir"], "buzz")],
    }


def scenes(tm):
    k = [K_of(tm, i) for i in range(1, 6)]
    # storm: 1 -> 2 -> 4 -> 8 request dots
    dots = "".join(f'<div class="r14dt" id="r14dt{j}" style="left:{140 + (j % 4) * 70}px;top:{180 + (j // 4) * 90}px"></div>' for j in range(8))
    # jitter: 12 client dots; all at t=2 s, then spread
    jit = [(.45, 0), (.62, 1), (.38, 2), (.80, 3), (.55, 4), (.70, 0), (.30, 1), (.90, 2), (.48, 3), (.66, 4), (.75, 1), (.40, 3)]
    jdots = "".join(f'<div class="r14jd" id="r14j{j}" style="top:{150 + row * 62}px" data-f="{f}"></div>' for j, (f, row) in enumerate(jit))
    html = f"""<div id="r14box">
<div id="r14s2">
  <div class="r14sv" id="r14sv" style="left:700px;top:150px;width:220px;height:300px"><i></i><i></i><i></i><span>SERVER</span></div>
  {dots}<div id="r14fx">FAIL</div>
  <div id="r14ld"><i id="r14ldB"></i></div><div id="r14lx">LOAD x1</div>
</div>
<div id="r14s3">
  <div id="r14ax"></div>{''.join(f'<div class="r14tk" style="left:{100 + s * 190}px"><b></b><span>{s}s</span></div>' for s in range(5))}
  {''.join(f'<div class="r14bo" id="r14bo{j}" style="left:{100 + s * 190 - 34}px"><span>{n}</span></div>' for j, (s, n) in enumerate([(1, "RETRY 1"), (2, "RETRY 2"), (4, "RETRY 3")]))}
  <div id="r14gap1" class="r14gap" style="left:290px;width:190px">1s</div><div id="r14gap2" class="r14gap" style="left:480px;width:380px">2s</div>
</div>
<div id="r14s4"><div id="r14jax"></div>{jdots}<div id="r14spk">SPIKE!</div><div id="r14flat">PHAILA HUA LOAD</div></div>
<div id="r14s5">
  <div id="r14cnt"><small>RETRY</small><b id="r14cn">1</b></div>
  <div id="r14stop">STOP</div>
  <div id="r14err"><b>!</b><span>Kuch galat hua.<br/>Thodi der baad try karo.</span></div>
</div>
<div id="r14s6">
  <div class="r14rq" id="r14r0">PAY Rs 500<small>key: a7f3</small></div><div class="r14rq" id="r14r1">PAY Rs 500<small>key: a7f3</small></div>
  <div class="r14sv" id="r14ps" style="left:600px;top:130px;width:320px;height:250px"><i></i><i></i><span>PAYMENT SERVER</span></div>
  <div id="r14seen">KEY DEKHI HAI: SKIP</div><div id="r14chg">CHARGED: <b>1x</b> Rs 500</div>
</div>
<div class="r14tg red" id="r14tStorm">RETRY STORM</div><div class="r14tg" id="r14tBo">FIX 1: EXPONENTIAL BACKOFF</div>
<div class="r14tg" id="r14tJit">FIX 2: JITTER</div><div class="r14tg" id="r14tLim">FIX 3: RETRY LIMIT</div><div class="r14tg" id="r14tIdem">IDEMPOTENT: ASAR EK BAAR</div>
</div>"""
    css = SV_CSS + f"""
#r14box {{ position:absolute; left:0; top:{SY}px; width:1080px; height:{rk.LAYOUT['stage_h']}px; }}
#r14s2, #r14s3, #r14s4, #r14s5, #r14s6 {{ position:absolute; inset:0; opacity:0; }}
.r14dt {{ position:absolute; width:44px; height:44px; border-radius:50%; background:{T['cyan']}; opacity:0; }}
#r14fx {{ position:absolute; left:120px; top:110px; padding:4px 16px; border-radius:10px; background:{T['red']}; color:#fff; font-size:26px; font-weight:900; opacity:0; }}
#r14ld {{ position:absolute; left:700px; top:480px; width:220px; height:28px; border-radius:14px; background:{T['line']}; overflow:hidden; }}
#r14ldB {{ position:absolute; left:0; top:0; bottom:0; width:12%; background:{T['cyan']}; }}
#r14lx {{ position:absolute; left:640px; top:520px; width:340px; text-align:center; font-family:"Unbounded",sans-serif; font-size:44px; font-weight:900; color:{T['body']}; }}
#r14ax, #r14jax {{ position:absolute; left:90px; width:800px; top:380px; height:8px; border-radius:4px; background:{T['muted']}; }}
#r14jax {{ top:470px; }}
.r14tk {{ position:absolute; top:368px; width:2px; }}
.r14tk b {{ position:absolute; left:-4px; top:0; width:10px; height:32px; border-radius:4px; background:{T['muted']}; }}
.r14tk span {{ position:absolute; left:-40px; width:80px; top:44px; text-align:center; font-size:32px; font-weight:800; color:{T['muted']}; }}
.r14bo {{ position:absolute; top:250px; width:76px; height:76px; border-radius:50%; background:{T['cyan']}; opacity:0; }}
.r14bo span {{ position:absolute; left:-40px; width:156px; top:-48px; text-align:center; font-size:26px; font-weight:900; color:{T['cyan']}; }}
.r14gap {{ position:absolute; top:480px; text-align:center; font-family:"Unbounded",sans-serif; font-size:36px; font-weight:900; color:{T['green']};
  border-top:6px solid {T['green']}; padding-top:6px; opacity:0; }}
.r14jd {{ position:absolute; left:{90 + 800 * .2 - 20}px; width:40px; height:40px; border-radius:50%; background:{T['cyan']}; opacity:0; }}
#r14spk {{ position:absolute; left:240px; top:60px; width:240px; font-size:44px; padding:6px 0; transform:rotate(-6deg); {STAMP_CSS} }}
#r14flat {{ position:absolute; left:290px; top:540px; width:500px; text-align:center; font-size:34px; font-weight:800; color:{T['navy900']}; background:{T['green']};
  border-radius:14px; padding:6px 0; opacity:0; }}
#r14cnt {{ position:absolute; left:110px; top:120px; width:300px; height:300px; border-radius:40px; background:{T['panel']}; border:6px solid {T['cyan']}; }}
#r14cnt small {{ position:absolute; left:0; right:0; top:28px; text-align:center; font-size:34px; font-weight:800; letter-spacing:.12em; color:{T['muted']}; }}
#r14cnt b {{ position:absolute; left:0; right:0; top:80px; text-align:center; font-family:"Unbounded",sans-serif; font-size:150px; font-weight:900; color:{T['body']}; }}
#r14stop {{ position:absolute; left:500px; top:130px; width:280px; height:280px; clip-path:polygon(30% 0,70% 0,100% 30%,100% 70%,70% 100%,30% 100%,0 70%,0 30%);
  background:{T['red']}; color:#fff; font-family:"Unbounded",sans-serif; font-size:64px; font-weight:900; display:flex; align-items:center; justify-content:center; opacity:0; }}
#r14err {{ position:absolute; left:110px; top:470px; width:780px; height:120px; border-radius:22px; background:{T['body']}; display:flex; align-items:center; gap:22px;
  padding:0 26px; box-sizing:border-box; opacity:0; }}
#r14err b {{ flex:none; width:70px; height:70px; border-radius:50%; background:{T['red']}; color:#fff; font-size:48px; font-weight:900; display:flex; align-items:center; justify-content:center; }}
#r14err span {{ font-size:32px; font-weight:800; color:{T['navy900']}; line-height:1.2; }}
.r14rq {{ position:absolute; left:80px; width:330px; height:110px; border-radius:22px; background:#F5B942; color:{T['navy900']}; font-size:36px; font-weight:900;
  display:flex; flex-direction:column; align-items:center; justify-content:center; opacity:0; }}
.r14rq small {{ font-family:"DejaVu Sans Mono",monospace; font-size:24px; font-weight:700; }}
#r14r0 {{ top:140px; }} #r14r1 {{ top:290px; }}
#r14seen {{ position:absolute; left:560px; top:410px; width:400px; text-align:center; font-size:30px; font-weight:900; color:{T['navy900']}; background:{T['cyan']};
  border-radius:14px; padding:8px 0; opacity:0; }}
#r14chg {{ position:absolute; left:200px; top:520px; width:680px; text-align:center; font-family:"Unbounded",sans-serif; font-size:40px; font-weight:900; color:{T['navy900']};
  background:{T['green']}; border-radius:16px; padding:8px 0; opacity:0; }}
.r14tg {{ position:absolute; left:90px; width:820px; top:0px; text-align:center; font-size:36px; font-weight:800; color:{T['navy900']};
  background:{T['green']}; border-radius:14px; padding:8px 0; opacity:0; z-index:8; }}
.r14tg.red {{ background:{T['red']}; color:#fff; }}
"""
    js = ("const r142 = " + json.dumps(k[0]) + ", r143 = " + json.dumps(k[1]) + ", r144 = " + json.dumps(k[2]) +
          ", r145 = " + json.dumps(k[3]) + ", r146 = " + json.dumps(k[4]) + ";\n" + HELP + """
// 2 · retry storm: each failure brings more requests -> load doubles
tl.to("#r14s2", { opacity: 1, duration: .2 }, S[1]);
r14tag("#r14tStorm", r142.storm, E[1] - r142.storm - .1);
tl.to("#r14dt0", { opacity: 1, duration: .1 }, S[1] + .1);
r14pop("#r14fx", r142.fail); tl.to("#r14dt0", { background: TOK.red, duration: .2 }, r142.fail);
const r14grow = [[1, r142.fail + .35, "x2"], [3, r142.requests, "x4"], [7, r142.double, "x8"]];
r14grow.forEach(([n, t, lab], g) => {
  for (let j = (g ? r14grow[g - 1][0] + 1 : 1); j <= n; j++) tl.to("#r14dt" + j, { opacity: 1, duration: .1 }, t + j * .03).fromTo("#r14dt" + j, { scale: .3 }, { scale: 1, duration: .25, ease: "back.out(3)" }, t + j * .03);
  tl.to("#r14ldB", { width: [25, 50, 100][g] + "%", background: g ? TOK.red : TOK.cyan, duration: .3 }, t).set("#r14lx", { textContent: "LOAD " + lab }, t);
  tl.fromTo("#r14lx", { scale: 1.3 }, { scale: 1, duration: .3, ease: "back.out(2)" }, t);
});
tl.to("#r14sv", { borderColor: TOK.red, duration: .2 }, r142.double); r14shake("#r14sv", r142.double);
P.face(r142.double, "x", .8);
tl.to("#r14s2", { opacity: 0, duration: .25 }, S[2]);
// 3 · exponential backoff: retries at 1 s, 2 s, 4 s - the wait keeps doubling
tl.to("#r14s3", { opacity: 1, duration: .2 }, S[2]);
r14tag("#r14tBo", r143.backoff, E[2] - r143.backoff - .1);
[["ek", 0], ["do", 1], ["char", 2]].forEach(([w, j]) => { r14pop("#r14bo" + j, r143[w]); });
r14pop("#r14gap1", r143.do + .2); r14pop("#r14gap2", r143.char + .2);
tl.fromTo("#r14gap2", { scaleX: 1.15 }, { scaleX: 1, duration: .3 }, r143.wait);
tl.to("#r14s3", { opacity: 0, duration: .25 }, S[3]);
// 4 · jitter: random wait, so the clients don't all come back together
tl.to("#r14s4", { opacity: 1, duration: .2 }, S[3]);
r14tag("#r14tJit", r144.jitter, E[3] - r144.jitter - .1);
tl.to(".r14jd", { opacity: 1, duration: .1, stagger: .03 }, S[3] + .1);
r14stamp("#r14spk", S[3] + .3);
document.querySelectorAll(".r14jd").forEach((d, j) => {
  tl.to(d, { x: (+d.dataset.f - .2) * 800, duration: .7, ease: "power2.out" }, r144.random + j * .04);
});
tl.to("#r14spk", { opacity: 0, duration: .2 }, r144.random);
r14pop("#r14flat", r144.ek);
P.glow(r144.ek, TOK.green, .8);
tl.to("#r14s4", { opacity: 0, duration: .25 }, S[4]);
// 5 · retry limit: after 3-4 tries stop, show an error
tl.to("#r14s5", { opacity: 1, duration: .2 }, S[4]);
r14tag("#r14tLim", r145.limit, E[4] - r145.limit - .1);
[2, 3, 4].forEach((n, j) => {
  const t = r145.teen - .4 + j * (r145.ruk - r145.teen + .4) / 3;
  tl.set("#r14cn", { textContent: n }, t).fromTo("#r14cn", { scale: 1.3 }, { scale: 1, duration: .25 }, t);
});
tl.to("#r14cnt", { borderColor: TOK.red, duration: .2 }, r145.ruk).to("#r14cn", { color: TOK.red, duration: .2 }, r145.ruk);
r14stamp("#r14stop", r145.ruk);
r14pop("#r14err", r145.error);
tl.to("#r14s5", { opacity: 0, duration: .25 }, S[5]);
// 6 · idempotent: same payment sent twice with the same key -> charged once
tl.to("#r14s6", { opacity: 1, duration: .2 }, S[5]);
r14pop("#r14ps", S[5] + .1);
tl.to("#r14r0", { opacity: 1, duration: .1 }, r146.payment).fromTo("#r14r0", { x: -60 }, { x: 0, duration: .3 }, r146.payment)
  .to("#r14r0", { x: 300, scale: .6, opacity: 0, duration: .4, ease: "power2.in" }, r146.safe);
r14tag("#r14tIdem", r146.idem, E[5] - r146.idem - .1);
tl.to("#r14r1", { opacity: 1, duration: .1 }, r146.do - .3).fromTo("#r14r1", { x: -60 }, { x: 0, duration: .3 }, r146.do - .3)
  .to("#r14r1", { x: 300, y: -100, scale: .6, opacity: 0, duration: .4, ease: "power2.in" }, r146.do + .15);
r14pop("#r14seen", r146.do + .5);
r14pop("#r14chg", r146.asar);
tl.to("#r14ps", { borderColor: TOK.green, duration: .2 }, r146.asar);
P.glow(r146.asar, TOK.green, .8);
""")
    sfx = [(k[0]["fail"], "buzz"), (k[0]["double"], "tick"), (k[1]["ek"], "tick"), (k[1]["do"], "tick"), (k[1]["char"], "tick"),
           (k[2]["random"], "pop"), (k[2]["ek"], "ding"), (k[3]["ruk"], "buzz"), (k[4]["payment"], "pop"), (k[4]["do"] + .5, "tick"), (k[4]["asar"], "ding")]
    return {"id": "r14main", "lines": (2, 6), "html": html, "css": css, "js": js, "sfx": sfx}


def recap(tm):
    ticks = [tm.at(6, F[6][k]) - .05 for k in ("backoff", "jitter", "limit", "key")]
    rows = ["*Exponential backoff*: 1, 2, 4 s", "*Jitter*: random wait", "*Retry limit*: 3-4 baar", "*Idempotency key*"]
    return {
        "id": "recap", "lines": (7, 7),
        "html": "\n".join(f'<div class="rc14" id="rc14{j}"><span class="ck14">{rk.ICONS["check"]}</span><span>{rk.rich(t)}</span></div>'
                          for j, t in enumerate(rows)),
        "css": f"""
#recap .rc14 {{ position:absolute; left:80px; right:130px; height:118px; display:flex; align-items:center; gap:26px; padding:0 30px;
  font-size:40px; font-weight:700; border-radius:28px; background:{T['panel']}; border:5px solid {T['line']}; }}
#recap .ck14 {{ flex:none; width:72px; height:72px; border-radius:50%; display:flex; align-items:center; justify-content:center; font-size:46px; font-weight:800; }}
#recap .ck14 .ico {{ color:inherit; }}
#rc140 {{ top:490px; }} #rc141 {{ top:630px; }} #rc142 {{ top:770px; }} #rc143 {{ top:910px; }}
""",
        "js": f"""
tl.from("#recap .rc14", {{ x: -80, opacity: 0, duration: .4, stagger: .12, ease: "power3.out" }}, S[6] + .05);
tl.set("#recap .ck14", {{ background: TOK.line, color: TOK.line }}, 0);
{json.dumps(ticks)}.forEach((t, k) => {{
  tl.to("#rc14" + k + " .ck14", {{ background: TOK.green, color: TOK.navy900, duration: .2 }}, t)
    .fromTo("#rc14" + k + " .ck14", {{ scale: .5 }}, {{ scale: 1, duration: .35, ease: "back.out(3)" }}, t)
    .to("#rc14" + k, {{ borderColor: TOK.green, scale: 1.03, duration: .2 }}, t).to("#rc14" + k, {{ scale: 1, duration: .25 }}, t + .25);
}});
P.face({ticks[0]:.3f}, "ok", {tm.E[6] - ticks[0] - .1:.3f}); P.glow({ticks[3]:.3f}, TOK.green, .8);
document.querySelector("#cta .c0 svg path").setAttribute("d", "M2 13L22 3l-6 22-5-9z M11 16L22 3");
""",
        "sfx": [(t, "ding") for t in ticks],
    }


REEL = {
    "title": "Retry storm in 45 seconds",
    "hook": hook,
    "cta": {"save": "DOST KO BHEJO", "sub": "Roz 1 System Design concept", "next": "Kal: *Vertical vs Horizontal*", "follow_at": F[7]["follow"]},
}

DEFAULTS = [round(len(VT[str(i + 1)].split()) / 2.75, 2) for i in range(len(SCRIPT))]


def build(voice=None, target=TARGET, out="index.html", prefix=""):
    return rk.build(ROOT, reel=REEL, lines=LINES, scenes=[scenes, recap], voice_dir=voice or VOICE,
                    target=target, out_name=out, prefix=prefix, defaults=DEFAULTS)


if __name__ == "__main__":
    rk.cli(build)
