#!/usr/bin/env python3
"""Reel 15 — Vertical vs Horizontal scaling (short format, 8 lines). Built on template/reelkit.py (pipeline v2, Bunty whole take).
  python3 build.py                       -> index.html (needs voice/bunty-full/vo01..08.wav)
  python3 build.py --preview             -> preview/reel-bunty-full.html with placeholder timing (no voice needed)
  npx --yes hyperframes@0.8.162 render --fps=30 --quality=high --output=out/reel15.mp4
Beats (reel09 recipe): BEATS = spoken word per beat, timed from the whole take's character timestamps; re-rolled lines
(no timestamps) get fractions in F_FIX from asr_words.py word stamps. Scene JS uses r15-prefixed names.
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
# lines 6 (re-roll rc) + 7 (recap) sit ~1.5 LU over the median (review_voice LOUD): per-line trim (after a change, move voice/bunty-full/_tight aside)
LINE_TRIM = {"vo06": -1.2, "vo07": -1.2}
_rk_gain = rk._line_gain
rk._line_gain = lambda q, pre, peak_cap=True: _rk_gain(q, pre, peak_cap) + LINE_TRIM.get(q.name.split(".")[0], 0)
LINES = [{k: v for k, v in s.items() if k in ("caption", "title")} for s in SCRIPT]
T = rk.T
SY = rk.LAYOUT["stage_y"]
VT = json.loads((ROOT / "voice/voice_text.json").read_text())

BEATS = {
    0: {"traffic": ["ट्रैफ़िक"], "das": ["दस गुना"], "bada": ["बड़ा सर्वर"], "zyada": ["ज़्यादा सर्वर्स"], "classic": ["क्लासिक"]},
    1: {"vertical": ["vertical scaling"], "machine": ["मशीन"], "cpu": ["cpu"], "ram": ["ram"], "cook": ["कुक"], "chulha": ["चूल्हा"]},
    2: {"simple": ["सिंपल"], "limit": ["लिमिट"], "mehenga": ["महँगा"], "gayi": ["मशीन गई"], "sab": ["सब गया"]},
    3: {"horizontal": ["horizontal scaling"], "machines": ["मशीन्स"], "lb": ["load balancer"], "cooks": ["कुक्स"]},
    4: {"gira": ["गिरा"], "baaki": ["बाक़ी"], "stateless": ["stateless"], "session": ["session"], "redis": ["redis"]},
    5: {},
    6: {"vertical": ["vertical"], "horizontal": ["horizontal"], "lb": ["load balancer"]},
    7: {"follow": ["फ़ॉलो"]},
}
# line 6 = re-roll rc (Whisper word stamps 28 Dec, 4.48 s: horizontal .74, mushkil 1.54, replication 2.5, sharding 3.54)
F_FIX = {5: {"horizontal": .16, "mushkil": .34, "repl": .56, "shard": .79}}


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
function r15tag(sel, t, hold) { tl.to(sel, { opacity: 1, duration: .15 }, t).fromTo(sel, { scale: .4 }, { scale: 1, duration: .3, ease: "back.out(3)" }, t).to(sel, { opacity: 0, duration: .2 }, t + hold); }
function r15pop(sel, t) { tl.to(sel, { opacity: 1, duration: .15 }, t).fromTo(sel, { scale: .3 }, { scale: 1, duration: .3, ease: "back.out(3)" }, t); }
function r15shake(sel, t) { tl.fromTo(sel, { x: -10 }, { x: 0, duration: .45, ease: "elastic.out(1,.25)" }, t); }
function r15stamp(sel, t) { tl.to(sel, { opacity: 1, duration: .1 }, t).fromTo(sel, { scale: 1.8 }, { scale: 1, duration: .3, ease: "back.out(2.5)" }, t); }
"""
STAMP_CSS = (f'font-family:"Unbounded",sans-serif; font-weight:900; color:#fff; background:{T["red"]}; border-radius:16px; '
             f'text-align:center; opacity:0; box-shadow:0 14px 40px rgba(244,63,94,.4);')
CYL_CSS = f"""
.r15cyl {{ position:absolute; }}
.r15cyl i {{ position:absolute; left:0; right:0; top:14%; bottom:0; background:{T['panel']}; border:6px solid {T['cyan']}; border-top:none;
  border-radius:0 0 50% 50% / 0 0 22% 22%; }}
.r15cyl b {{ position:absolute; left:0; right:0; top:0; height:28%; background:{T['line']}; border:6px solid {T['cyan']}; border-radius:50%; }}
.r15cyl em {{ position:absolute; left:-40px; right:-40px; top:50%; text-align:center; font-style:normal; font-weight:800; color:{T['body']}; }}
"""


def cyl(id_, x, y, w, h, label="", fs=34):
    return (f'<div class="r15cyl" id="{id_}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px"><i></i><b></b>'
            f'<em style="font-size:{fs}px">{label}</em></div>')


BOX_CSS = f"""
.r15m {{ position:absolute; border-radius:20px; background:{T['panel']}; border:6px solid {T['cyan']}; }}
.r15m i {{ display:block; margin:18px 16px 0; height:22px; border-radius:6px; background:{T['line']}; }}
.r15ck {{ position:absolute; width:90px; height:140px; }}
.r15ck s {{ position:absolute; left:22px; top:0; width:46px; height:46px; border-radius:50%; background:{T['ear']}; }}
.r15ck s::before {{ content:""; position:absolute; left:-4px; top:-22px; width:54px; height:30px; border-radius:16px 16px 4px 4px; background:{T['body']}; }}
.r15ck q {{ position:absolute; left:0; top:52px; width:90px; height:80px; border-radius:34px 34px 10px 10px; background:{T['body']}; }}
.r15st {{ position:absolute; height:30px; border-radius:8px; background:{T['muted']}; }}
.r15st::after {{ content:""; position:absolute; left:15%; right:15%; top:-26px; height:26px; border-radius:50% 50% 0 0; background:#F59E0B; opacity:.9; }}
"""


# ───────────── hook: traffic graph shoots up x10 (red by ~1 s); one big server VS many small servers ─────────────
def hook(tm):
    k = K_of(tm, 0)
    spike = min(k["traffic"] + .3, 1.0)
    pts = [(0, 0), (60, 4), (120, 2), (180, 8), (240, 5), (300, 12), (330, 160), (360, 190)]
    path = "M" + " L".join(f"{90 + x},{1010 - y}" for x, y in pts)
    return {
        "title": ["VERTICAL", "*vs HORIZONTAL*"], "size": 76, "chip": "BADA SERVER YA ZYADA SERVERS?",
        "ping": {"x": 60, "y": 1040, "scale": .26},
        "html": f"""<svg id="h15g" width="1080" height="1920" viewBox="0 0 1080 1920"><path id="h15ax" d="M90,800 L90,1015 L470,1015"/><path id="h15ln" d="{path}"/></svg>
<div id="h15x10">TRAFFIC x10</div>
<div class="r15m" id="h15big" style="left:540px;top:640px;width:170px;height:200px"><i></i><i></i><i></i><i></i></div>
<div id="h15vs">VS</div>
{''.join(f'<div class="r15m" id="h15s{j}" style="left:{560 + (j % 3) * 120}px;top:{880 + (j // 3) * 105}px;width:95px;height:90px"><i></i></div>' for j in range(6))}""",
        "css": BOX_CSS + f"""
#h15g {{ position:absolute; left:0; top:0; }}
#h15ax {{ fill:none; stroke:{T['muted']}; stroke-width:6; stroke-linecap:round; }}
#h15ln {{ fill:none; stroke:{T['cyan']}; stroke-width:10; stroke-linecap:round; stroke-linejoin:round; stroke-dasharray:900; stroke-dashoffset:900; }}
#h15x10 {{ position:absolute; left:100px; top:690px; width:340px; font-size:46px; padding:8px 0; transform:rotate(-6deg); z-index:6; {STAMP_CSS} }}
#h15vs {{ position:absolute; left:780px; top:700px; width:100px; height:100px; border-radius:50%; background:{T['body']}; color:{T['navy900']};
  font-family:"Unbounded",sans-serif; font-size:38px; font-weight:900; display:flex; align-items:center; justify-content:center; z-index:4; }}
""",
        "js": HELP + f"""
P.face(0, "q", E[0] - .6);
tl.fromTo("#h15ln", {{ strokeDashoffset: 600 }}, {{ strokeDashoffset: 0, duration: {spike:.3f}, ease: "power2.in" }}, 0);
tl.to("#h15ln", {{ stroke: TOK.red, duration: .2 }}, {spike:.3f} - .2);
r15stamp("#h15x10", {spike:.3f}); r15shake("#h15x10", {k['das']:.3f});
tl.to("#h15big", {{ borderColor: TOK.red, duration: .2 }}, {spike:.3f}); r15shake("#h15big", {spike:.3f});
tl.fromTo("#h15big", {{ scale: 1.12 }}, {{ scale: 1, duration: .35, ease: "back.out(2)" }}, {k['bada']:.3f});
tl.to("#h15big", {{ borderColor: TOK.cyan, duration: .2 }}, {k['bada']:.3f});
tl.from(".r15m[id^=h15s]", {{ scale: .3, opacity: 0, duration: .3, stagger: .06, ease: "back.out(2.5)" }}, {k['zyada']:.3f});
tl.fromTo("#h15vs", {{ scale: 1.25 }}, {{ scale: 1, duration: .35, ease: "back.out(2)" }}, {k['classic']:.3f});
""",
        "sfx": [(.05, "tick"), (spike, "buzz"), (k["bada"], "pop"), (k["zyada"], "pop")],
    }


def scenes(tm):
    k = [K_of(tm, i) for i in range(1, 6)]
    cooks = "".join(f'<div class="r15ck" id="r15k{j}" style="left:{560 + (j % 2) * 200}px;top:{80 + (j // 2) * 250}px"><s></s><q></q></div>'
                    f'<div class="r15st" id="r15t{j}" style="left:{540 + (j % 2) * 200}px;top:{230 + (j // 2) * 250}px;width:130px"></div>' for j in range(4))
    tickets = "".join(f'<div class="r15tk" id="r15tk{j}"></div>' for j in range(8))
    html = f"""<div id="r15box">
<div id="r15s2">
  <div class="r15ck" id="r15c" style="left:180px;top:150px"><s></s><q></q></div>
  <div class="r15st" id="r15stv" style="left:130px;top:300px;width:190px"></div>
  <div id="r15mac" class="r15m" style="left:600px;top:80px;width:330px;height:420px">
    <b class="r15lb">MACHINE</b>
    <div class="r15bar" style="top:110px"><span>CPU</span><u><em id="r15cpu"></em></u></div>
    <div class="r15bar" style="top:200px"><span>RAM</span><u><em id="r15ram"></em></u></div>
    <div id="r15lim"></div><div id="r15limL">LIMIT</div>
  </div>
  <div id="r15price">Rs Rs Rs</div><div id="r15gone">SAB GAYA</div>
</div>
<div id="r15s4">
  <div id="r15lb">LOAD<br/>BALANCER</div>{cooks}{tickets}
  <div id="r15x">✕</div>
  <div id="r15ses">SESSION</div><div id="r15redis">REDIS</div>
</div>
<div id="r15s6">
  <div class="r15db" id="r15db"><i></i><b></b><em>DB</em></div>
  <div class="r15db r15sm" id="r15r0"><i></i><b></b><em>COPY</em></div><div class="r15db r15sm" id="r15r1"><i></i><b></b><em>COPY</em></div>
  <div class="r15db r15sm" id="r15h0"><i></i><b></b><em>A–M</em></div><div class="r15db r15sm" id="r15h1"><i></i><b></b><em>N–Z</em></div>
  <div class="r15cap" id="r15cR">REPLICATION · EP 09</div><div class="r15cap" id="r15cS">SHARDING · EP 04</div>
  <div id="r15hard">MUSHKIL</div>
</div>
<div class="r15tg" id="r15tV">VERTICAL: WAHI MACHINE, ZYADA CPU + RAM</div><div class="r15tg red" id="r15tL">LIMIT · MEHENGA · SINGLE POINT</div>
<div class="r15tg" id="r15tH">HORIZONTAL: ZYADA MACHINES + LB</div><div class="r15tg" id="r15tS">STATELESS: SESSION BAHAR</div>
<div class="r15tg" id="r15tD">DATABASE: REPLICATION + SHARDING</div>
</div>"""
    css = BOX_CSS + f"""
#r15box {{ position:absolute; left:0; top:{SY}px; width:1080px; height:{rk.LAYOUT['stage_h']}px; }}
#r15s2, #r15s4, #r15s6 {{ position:absolute; inset:0; opacity:0; }}
.r15lb {{ position:absolute; left:0; right:0; top:26px; text-align:center; font-size:34px; font-weight:800; color:{T['body']}; }}
.r15bar {{ position:absolute; left:28px; right:28px; height:60px; display:flex; align-items:center; gap:16px; }}
.r15bar span {{ width:80px; font-size:30px; font-weight:800; color:{T['muted']}; }}
.r15bar u {{ flex:1; height:30px; border-radius:15px; background:{T['line']}; position:relative; overflow:hidden; }}
.r15bar em {{ position:absolute; left:0; top:0; bottom:0; width:25%; background:{T['cyan']}; }}
#r15lim {{ position:absolute; left:20px; right:20px; top:300px; border-top:6px dashed {T['red']}; opacity:0; }}
#r15limL {{ position:absolute; left:0; right:0; top:312px; text-align:center; font-size:30px; font-weight:900; color:{T['red']}; opacity:0; }}
#r15price {{ position:absolute; left:120px; top:420px; width:300px; text-align:center; font-family:"Unbounded",sans-serif; font-size:44px; font-weight:900;
  color:#F5B942; opacity:0; }}
#r15gone {{ position:absolute; left:560px; top:230px; width:400px; font-size:58px; padding:8px 0; transform:rotate(-8deg); z-index:6; {STAMP_CSS} }}
#r15lb {{ position:absolute; left:70px; top:200px; width:230px; height:150px; border-radius:24px; background:{T['panel']}; border:6px solid {T['green']};
  display:flex; align-items:center; justify-content:center; text-align:center; font-size:32px; font-weight:900; color:{T['body']}; line-height:1.15; }}
#r15lb, .r15ck[id^=r15k], .r15st[id^=r15t] {{ opacity:0; }}
.r15tk {{ position:absolute; left:290px; top:262px; width:44px; height:30px; border-radius:6px; background:{T['body']}; opacity:0; z-index:4; }}
#r15x {{ position:absolute; left:775px; top:90px; width:70px; height:70px; border-radius:50%; background:{T['red']}; color:#fff; font-size:44px; font-weight:900;
  display:flex; align-items:center; justify-content:center; opacity:0; z-index:6; }}
#r15ses {{ position:absolute; left:770px; top:120px; padding:6px 14px; border-radius:10px; background:#F5B942; color:{T['navy900']}; font-size:24px; font-weight:900; opacity:0; z-index:5; }}
#r15redis {{ position:absolute; left:70px; top:480px; width:230px; height:110px; border-radius:22px; background:{T['panel']}; border:6px solid {T['red']};
  display:flex; align-items:center; justify-content:center; font-family:"Unbounded",sans-serif; font-size:36px; font-weight:900; color:{T['body']}; opacity:0; }}
.r15db {{ position:absolute; left:400px; top:90px; width:240px; height:220px; }}
.r15db i {{ position:absolute; left:0; right:0; top:14%; bottom:0; background:{T['panel']}; border:6px solid {T['cyan']}; border-top:none; border-radius:0 0 50% 50% / 0 0 22% 22%; }}
.r15db b {{ position:absolute; left:0; right:0; top:0; height:28%; background:{T['line']}; border:6px solid {T['cyan']}; border-radius:50%; }}
.r15db em {{ position:absolute; left:-30px; right:-30px; top:48%; text-align:center; font-style:normal; font-weight:900; font-size:40px; color:{T['body']}; }}
.r15sm {{ width:150px; height:140px; opacity:0; }} .r15sm em {{ font-size:28px; }}
#r15r0 {{ left:80px; top:380px; }} #r15r1 {{ left:260px; top:380px; }} #r15h0 {{ left:640px; top:380px; }} #r15h1 {{ left:820px; top:380px; }}
#r15h0 i, #r15h0 b, #r15h1 i, #r15h1 b {{ border-color:{T['green']}; }}
.r15cap {{ position:absolute; top:540px; width:340px; text-align:center; font-size:28px; font-weight:800; color:{T['muted']}; opacity:0; }}
#r15cR {{ left:80px; }} #r15cS {{ left:640px; }}
#r15hard {{ position:absolute; left:640px; top:120px; width:280px; font-size:44px; padding:6px 0; transform:rotate(-6deg); {STAMP_CSS} }}
.r15tg {{ position:absolute; left:90px; width:820px; top:0px; text-align:center; font-size:34px; font-weight:800; color:{T['navy900']};
  background:{T['green']}; border-radius:14px; padding:8px 0; opacity:0; z-index:8; }}
.r15tg.red {{ background:{T['red']}; color:#fff; }}
"""
    js = ("const r152 = " + json.dumps(k[0]) + ", r153 = " + json.dumps(k[1]) + ", r154 = " + json.dumps(k[2]) +
          ", r155 = " + json.dumps(k[3]) + ", r156 = " + json.dumps(k[4]) + ";\n" + HELP + """
// 2 · vertical: the same machine, more CPU and RAM = one cook gets a bigger stove
tl.to("#r15s2", { opacity: 1, duration: .2 }, S[1]);
r15tag("#r15tV", r152.vertical, E[1] - r152.vertical - .1);
tl.from("#r15mac", { scale: .6, opacity: 0, duration: .35, ease: "back.out(2)" }, r152.machine - .2);
tl.to("#r15cpu", { width: "85%", duration: .5, ease: "power2.out" }, r152.cpu).to("#r15ram", { width: "85%", duration: .5, ease: "power2.out" }, r152.ram);
tl.from("#r15c, #r15stv", { opacity: 0, y: 30, duration: .3, stagger: .1 }, r152.vertical + .4);
tl.fromTo("#r15c", { y: -16 }, { y: 0, duration: .35, ease: "bounce.out", immediateRender: false }, r152.cook);
tl.to("#r15stv", { width: 320, x: -65, duration: .5, ease: "back.out(2)" }, r152.chulha);
P.glow(r152.chulha, TOK.green, .6);
// 3 · simple, same code - but a ceiling, costly, and one machine down = all down
tl.fromTo("#r15mac", { scale: 1.05 }, { scale: 1, duration: .3 }, r153.simple);
tl.to("#r15lim, #r15limL", { opacity: 1, duration: .2 }, r153.limit);
tl.to("#r15cpu, #r15ram", { width: "100%", background: TOK.red, duration: .3 }, r153.limit + .1);
tl.to("#r15price", { opacity: 1, duration: .15 }, r153.mehenga).fromTo("#r15price", { scale: .5 }, { scale: 1, duration: .3, ease: "back.out(3)" }, r153.mehenga);
r15tag("#r15tL", r153.limit, E[2] - r153.limit - .1);
tl.to("#r15mac", { borderColor: TOK.red, opacity: .5, duration: .2 }, r153.gayi).to("#r15c, #r15stv", { opacity: .3, duration: .2 }, r153.gayi);
r15stamp("#r15gone", r153.sab); P.face(r153.sab, "x", .8);
tl.to("#r15s2", { opacity: 0, duration: .25 }, S[3]);
// 4 · horizontal: more machines, a load balancer in front = more cooks, one dispatcher
tl.to("#r15s4", { opacity: 1, duration: .2 }, S[3]);
r15tag("#r15tH", r154.horizontal, E[3] - r154.horizontal - .1);
[0, 1, 2, 3].forEach(j => { tl.to("#r15k" + j + ", #r15t" + j, { opacity: 1, duration: .2 }, r154.machines + j * .08).from("#r15k" + j, { y: 30, duration: .3 }, r154.machines + j * .08); });
r15pop("#r15lb", r154.lb);
const r15ck = [[560, 80], [760, 80], [560, 330], [760, 330]];
const r15sendT = (j, t, to) => tl.fromTo("#r15tk" + j, { x: 0, y: 0, opacity: 1 }, { x: r15ck[to][0] - 290 + 20, y: r15ck[to][1] - 262 + 150, duration: .45, ease: "power2.inOut", immediateRender: false }, t)
  .to("#r15tk" + j, { opacity: 0, duration: .1 }, t + .45);
[0, 1, 2, 3].forEach(j => r15sendT(j, r154.cooks + j * .15, j));
// 5 · one falls, the rest keep going; the app must be stateless: session outside, e.g. Redis
tl.to("#r15k1, #r15t1", { opacity: .25, duration: .2 }, r155.gira); r15pop("#r15x", r155.gira);
[4, 5, 6].forEach((j, n) => r15sendT(j, r155.baaki + n * .2, [0, 2, 3][n]));
r15tag("#r15tS", r155.stateless, E[4] - r155.stateless - .1);
r15pop("#r15ses", r155.stateless + .1);
r15pop("#r15redis", r155.session);
tl.to("#r15ses", { x: -610, y: 320, duration: .6, ease: "power2.inOut" }, r155.session + .2);
tl.fromTo("#r15redis", { scale: 1.1 }, { scale: 1, duration: .3 }, r155.redis);
P.glow(r155.redis, TOK.green, .8);
tl.to("#r15s4", { opacity: 0, duration: .25 }, S[5]);
// 6 · the database is hard to scale out: replication (EP 09) and sharding (EP 04) help
tl.to("#r15s6", { opacity: 1, duration: .2 }, S[5]);
tl.from("#r15db", { scale: .5, opacity: 0, duration: .35, ease: "back.out(2)" }, S[5] + .05);
r15stamp("#r15hard", r156.mushkil);
r15tag("#r15tD", r156.repl, E[5] - r156.repl - .1);
tl.to("#r15r0, #r15r1", { opacity: 1, duration: .2, stagger: .1 }, r156.repl).from("#r15r0, #r15r1", { x: 160, y: -200, duration: .4, stagger: .1 }, r156.repl);
tl.to("#r15cR", { opacity: 1, duration: .2 }, r156.repl + .3);
tl.to("#r15h0, #r15h1", { opacity: 1, duration: .2, stagger: .1 }, r156.shard).from("#r15h0, #r15h1", { x: -200, y: -200, duration: .4, stagger: .1 }, r156.shard);
tl.to("#r15cS", { opacity: 1, duration: .2 }, r156.shard + .3);
""")
    sfx = [(k[0]["cpu"], "pop"), (k[0]["chulha"], "ding"), (k[1]["limit"], "tick"), (k[1]["sab"], "buzz"), (k[2]["lb"], "pop"), (k[2]["cooks"], "ding"),
           (k[3]["gira"], "buzz"), (k[3]["redis"], "ding"), (k[4]["repl"], "pop"), (k[4]["shard"], "pop")]
    return {"id": "r15main", "lines": (2, 6), "html": html, "css": css, "js": js, "sfx": sfx}


def recap(tm):
    ticks = [tm.at(6, F[6][k]) - .05 for k in ("vertical", "horizontal", "lb")]
    rows = ["Pehle *vertical*: simple", "Badi scale: *horizontal*", "+ *load balancer*, stateless app"]
    return {
        "id": "recap", "lines": (7, 7),
        "html": "\n".join(f'<div class="rc15" id="rc15{j}"><span class="ck15">{rk.ICONS["check"]}</span><span>{rk.rich(t)}</span></div>'
                          for j, t in enumerate(rows)),
        "css": f"""
#recap .rc15 {{ position:absolute; left:80px; right:130px; height:140px; display:flex; align-items:center; gap:26px; padding:0 30px;
  font-size:40px; font-weight:700; border-radius:30px; background:{T['panel']}; border:5px solid {T['line']}; }}
#recap .ck15 {{ flex:none; width:80px; height:80px; border-radius:50%; display:flex; align-items:center; justify-content:center; font-size:52px; font-weight:800; }}
#recap .ck15 .ico {{ color:inherit; }}
#rc150 {{ top:520px; }} #rc151 {{ top:700px; }} #rc152 {{ top:880px; }}
""",
        "js": f"""
tl.from("#recap .rc15", {{ x: -80, opacity: 0, duration: .4, stagger: .12, ease: "power3.out" }}, S[6] + .05);
tl.set("#recap .ck15", {{ background: TOK.line, color: TOK.line }}, 0);
{json.dumps(ticks)}.forEach((t, k) => {{
  tl.to("#rc15" + k + " .ck15", {{ background: TOK.green, color: TOK.navy900, duration: .2 }}, t)
    .fromTo("#rc15" + k + " .ck15", {{ scale: .5 }}, {{ scale: 1, duration: .35, ease: "back.out(3)" }}, t)
    .to("#rc15" + k, {{ borderColor: TOK.green, scale: 1.03, duration: .2 }}, t).to("#rc15" + k, {{ scale: 1, duration: .25 }}, t + .25);
}});
P.face({ticks[0]:.3f}, "ok", {tm.E[6] - ticks[0] - .1:.3f}); P.glow({ticks[2]:.3f}, TOK.green, .8);
""",
        "sfx": [(t, "ding") for t in ticks],
    }


REEL = {
    "title": "Vertical vs Horizontal scaling in 45 seconds",
    "hook": hook,
    "cta": {"save": "SAVE + DOST KO BHEJO", "sub": "Roz 1 System Design concept", "next": "Agle hafte: *naye concepts*", "follow_at": F[7]["follow"]},
}

DEFAULTS = [round(len(VT[str(i + 1)].split()) / 2.75, 2) for i in range(len(SCRIPT))]


def build(voice=None, target=TARGET, out="index.html", prefix=""):
    return rk.build(ROOT, reel=REEL, lines=LINES, scenes=[scenes, recap], voice_dir=voice or VOICE,
                    target=target, out_name=out, prefix=prefix, defaults=DEFAULTS)


if __name__ == "__main__":
    rk.cli(build)
