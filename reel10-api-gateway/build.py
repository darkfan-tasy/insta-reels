#!/usr/bin/env python3
"""Reel 10 — API Gateway (short format, 8 lines). Built on template/reelkit.py (pipeline v2, Bunty whole take).
  python3 build.py                       -> index.html (needs voice/bunty-full/vo01..08.wav)
  python3 build.py --preview             -> preview/reel-bunty-full.html with placeholder timing (no voice needed)
  npx --yes hyperframes@0.8.162 render --fps=30 --quality=high --output=out/reel10.mp4
Beats: each visual lands on the word that names it (reel09 recipe): BEATS lists the spoken word per beat; its time comes
from the ElevenLabs character timestamps (voice/bunty-full/align.json + lines.json). A re-rolled line has no timestamps:
its fractions are in F_FIX (from asr_words.py word stamps).
Scene JS uses r10-prefixed names (kit globals: S E V D PZ P TOK tl).
"""
import json, math, pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parent / "template"))
sys.path.insert(0, str(ROOT))
import reelkit as rk  # noqa: E402
from script import SCRIPT  # noqa: E402

TARGET = None
rk.PAUSE_KEEP = 0.21
rk.GAP = 0.30
VOICE = "voice/bunty-full"
LINES = [{k: v for k, v in s.items() if k in ("caption", "title")} for s in SCRIPT]
T = rk.T
SY = rk.LAYOUT["stage_y"]
VT = json.loads((ROOT / "voice/voice_text.json").read_text())

BEATS = {
    0: {"login": ["लॉगिन"], "chaos": ["केऑस"], "fix": ["फ़िक्स"], "gw": ["api gateway"]},
    1: {"requests": ["requests"], "entry": ["एंट्री"], "reception": ["रिसेप्शन"]},
    2: {},
    3: {"dept": ["डिपार्टमेंट"], "routing": ["routing"], "orders": ["orders"], "osvc": ["order service"],
        "pay": ["pay"], "payment": ["payment"]},
    4: {"baar": ["बार"], "rate": ["rate limiting"], "limit": ["लिमिट"], "n429": ["फ़ोर"]},
    5: {"gate": ["गेट"], "down": ["डाउन"], "copies": ["मल्टिपल"], "lb": ["load balancer"]},
    6: {"single": ["सिंगल"], "auth": ["ऑथ"], "routing": ["routing"], "rate": ["rate limit"], "jagah": ["एक जगह"]},
    7: {"follow": ["फ़ॉलो"]},
}
# line 3 = re-roll rb (Whisper word stamps 27 Dec of 5.36 s: ID .66, authentication 1.58, gateway 3.14, token 4.44)
F_FIX = {2: {"id": .12, "auth": .29, "gateway": .58, "token": .82}}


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
function r10tag(sel, t, hold) { tl.to(sel, { opacity: 1, duration: .15 }, t).fromTo(sel, { scale: .4 }, { scale: 1, duration: .3, ease: "back.out(3)" }, t).to(sel, { opacity: 0, duration: .2 }, t + hold); }
function r10pop(sel, t) { tl.to(sel, { opacity: 1, duration: .15 }, t).fromTo(sel, { scale: .3 }, { scale: 1, duration: .3, ease: "back.out(3)" }, t); }
function r10shake(sel, t) { tl.fromTo(sel, { x: -10 }, { x: 0, duration: .45, ease: "elastic.out(1,.25)" }, t); }
function r10stamp(sel, t) { tl.to(sel, { opacity: 1, duration: .1 }, t).fromTo(sel, { scale: 1.8 }, { scale: 1, duration: .3, ease: "back.out(2.5)" }, t); }
"""
LOCK = ('<svg viewBox="0 0 24 24"><rect x="5" y="11" width="14" height="10" rx="2" fill="currentColor"/>'
        '<path d="M8 11V8a4 4 0 0 1 8 0v3" fill="none" stroke="currentColor" stroke-width="2.6"/></svg>')
STAMP_CSS = (f'font-family:"Unbounded",sans-serif; font-weight:900; color:#fff; background:{T["red"]}; border-radius:16px; '
             f'text-align:center; opacity:0; box-shadow:0 14px 40px rgba(244,63,94,.4);')

# ───────────── hook: a phone app wired to 50 microservices, each doing its own login check -> red tangle; "Fix: API Gateway" ─────────────
PH = (110, 660, 150, 270)                     # phone left, top, w, h (page coords)
GX0, GY0, GC, GR, GS, GB = 440, 690, 10, 5, 50, 38   # service grid: left, top, cols, rows, step, box size
GATE = (330, 640, 50, 380)                    # gateway bar left, top, w, h


def hook(tm):
    k = K_of(tm, 0)
    red_t = min(k["login"], 1.0)              # tangle turns red within the first second, whatever the voice says
    chaos_t = min(k["chaos"], 1.4)            # CHAOS stamp by 1.4 s
    pcx, pcy = PH[0] + PH[2], PH[1] + PH[3] / 2
    boxes, lines, glines = [], [], []
    for r in range(GR):
        for c in range(GC):
            x, y = GX0 + c * GS, GY0 + r * GS
            j = r * GC + c
            boxes.append(f'<div class="h10b" id="h10b{j}" style="left:{x}px;top:{y}px"><span>{LOCK}</span></div>')
            bx, by = x, y + GB / 2
            # bent wires: the tangle; a slight curve per wire so they cross
            mx = (pcx + bx) / 2 + ((j * 37) % 90 - 45)
            my = (pcy + by) / 2 + ((j * 53) % 160 - 80)
            lines.append(f'<path class="h10w" d="M{pcx},{pcy} Q{mx:.0f},{my:.0f} {bx},{by}"/>')
            glines.append(f'<path class="h10g" d="M{GATE[0] + GATE[2]},{GATE[1] + GATE[3] / 2} L{bx},{by}"/>')
    return {
        "title": ["API", "*GATEWAY*"], "size": 110, "chip": "50 SERVICES, EK GATE",
        "ping": {"x": 70, "y": 960, "scale": .3},
        "html": f"""<svg id="h10svg" width="1080" height="1920" viewBox="0 0 1080 1920">{''.join(lines)}<g id="h10gw">{''.join(glines)}</g>
<path id="h10main" d="M{pcx},{pcy} L{GATE[0]},{pcy}"/></svg>
<div id="h10ph"><i></i><b>APP</b></div>
{''.join(boxes)}
<div id="h10gate"><span>GATEWAY</span></div>
<div id="h10chaos">CHAOS!</div>""",
        "css": f"""
#h10svg {{ position:absolute; left:0; top:0; }}
.h10w {{ fill:none; stroke:{T['cyan']}; stroke-width:3; opacity:.75; }}
.h10g {{ fill:none; stroke:{T['green']}; stroke-width:3; opacity:0; }}
#h10main {{ fill:none; stroke:{T['green']}; stroke-width:14; stroke-linecap:round; opacity:0; }}
#h10ph {{ position:absolute; left:{PH[0]}px; top:{PH[1]}px; width:{PH[2]}px; height:{PH[3]}px; border-radius:26px; background:{T['panel']};
  border:6px solid {T['body']}; z-index:3; }}
#h10ph i {{ position:absolute; left:50%; margin-left:-22px; top:12px; width:44px; height:8px; border-radius:4px; background:{T['line']}; }}
#h10ph b {{ position:absolute; left:0; right:0; top:110px; text-align:center; font-size:36px; font-weight:800; color:{T['body']}; }}
.h10b {{ position:absolute; width:{GB}px; height:{GB}px; border-radius:9px; background:{T['panel']}; border:3px solid {T['cyan']}; z-index:2;
  display:flex; align-items:center; justify-content:center; color:{T['muted']}; }}
.h10b span {{ width:22px; height:22px; display:block; }} .h10b svg {{ width:100%; height:100%; display:block; }}
#h10gate {{ position:absolute; left:{GATE[0]}px; top:{GATE[1]}px; width:{GATE[2]}px; height:{GATE[3]}px; border-radius:16px; background:{T['green']};
  z-index:4; opacity:0; }}
#h10gate span {{ position:absolute; left:50%; top:50%; transform:translate(-50%,-50%) rotate(-90deg); font-size:30px; font-weight:900;
  letter-spacing:.12em; color:{T['navy900']}; white-space:nowrap; }}
#h10chaos {{ position:absolute; left:470px; top:790px; width:440px; font-size:70px; padding:10px 0; transform:rotate(-7deg); z-index:6; {STAMP_CSS} }}
""",
        "js": HELP + f"""
P.face(0, "x", E[0] - .6);
// every service checks login on its own: locks blink, wires go red, CHAOS by ~1.4 s
tl.to(".h10w", {{ stroke: TOK.red, opacity: .9, duration: .3, stagger: .006 }}, {red_t:.3f} - .35);
tl.to(".h10b", {{ borderColor: TOK.red, color: TOK.red, duration: .2, stagger: {{ each: .008, from: "random" }} }}, {red_t:.3f} - .2);
for (let c = 0; c < 6; c++) tl.to(".h10b span", {{ opacity: .25, duration: .12, yoyo: true, repeat: 1, stagger: {{ each: .004, from: "random" }} }}, .3 + c * .7);
r10shake(".h10b", {red_t:.3f});
r10stamp("#h10chaos", {chaos_t:.3f}); r10shake("#h10chaos", {k['chaos']:.3f});
P.shake({k['chaos']:.3f});
// "Fix: API Gateway": tangle gone, ONE wire to the gate, gate fans out (green)
tl.to(".h10w, #h10chaos", {{ opacity: 0, duration: .25 }}, {k['fix']:.3f});
tl.to(".h10b", {{ borderColor: TOK.cyan, color: TOK.muted, duration: .2 }}, {k['fix']:.3f});
r10pop("#h10gate", {k['gw']:.3f} - .1);
tl.to("#h10main", {{ opacity: 1, duration: .2 }}, {k['gw']:.3f});
tl.to(".h10g", {{ opacity: .8, duration: .3, stagger: .004 }}, {k['gw']:.3f} + .15);
tl.to(".h10b", {{ borderColor: TOK.green, duration: .2, stagger: .004 }}, {k['gw']:.3f} + .2);
P.face({k['gw']:.3f}, "ok", .8);
""",
        "sfx": [(.05, "pop"), (red_t, "buzz"), (chaos_t, "buzz"), (k["gw"], "ding")],
    }


# ───────────── lines 2-6: one office — visitors (requests), reception desk (gateway), departments (services) ─────────────
DESK = (300, 250, 270, 190)                     # left, top, w, h (stage coords)
ROOMS = [("ORDERS", 80), ("PAYMENTS", 290), ("USERS", 500)]
RX, RW, RH = 690, 250, 130
Q_X, Q_Y = 70, 345                              # visitor queue start (centre-left)
USER_ICON = '<svg viewBox="0 0 24 24"><circle cx="12" cy="8" r="4.2" fill="currentColor"/><path d="M3.5 22a8.5 8.5 0 0 1 17 0z" fill="currentColor"/></svg>'


def visitor(id_, card=""):
    return f'<div class="r10v" id="{id_}"><s></s><q></q>{card}</div>'


def office(tm):
    k = [K_of(tm, i) for i in range(1, 6)]
    dcx, dcy = DESK[0] + DESK[2], DESK[1] + DESK[3] / 2
    corr = "".join(f'<path class="r10c" id="r10c{j}" d="M{dcx},{dcy} C{dcx + 60},{dcy} {RX - 60},{y + RH / 2} {RX},{y + RH / 2}"/>'
                   for j, (_, y) in enumerate(ROOMS))
    rooms = "".join(f'<div class="r10r" id="r10r{j}" style="top:{y}px"><span>{n}</span><em>SERVICE</em></div>' for j, (n, y) in enumerate(ROOMS))
    flow = "".join(f'<div class="r10d" id="r10d{j}"></div>' for j in range(6))
    reps = "".join(visitor(f"r10rp{j}") for j in range(6))
    html = f"""<div id="r10box"><div id="r10room">
<svg id="r10svg" width="1080" height="650" viewBox="0 0 1080 650">{corr}</svg>
<div id="r10desk"><div id="r10rcp"><s></s><q></q></div><b id="r10dl">RECEPTION</b><i id="r10scan"></i></div>
{rooms}{flow}
{visitor("r10va", '<u class="r10id">ID</u>')}{visitor("r10vb")}{reps}
<div id="r10ok">{rk.ICONS['check']}</div><div id="r10no">✕</div>
<div class="r10pl" id="r10p0">/orders</div><div class="r10pl" id="r10p1">/pay</div>
<div id="r10cnt">0/5</div><div id="r10s429">429</div><div id="r10dn">DOWN</div>
</div>
<div id="r10ha">
  <div class="r10hb" id="r10lb">LOAD<br/>BALANCER</div>
  <div class="r10hb r10gw" id="r10g0">GATEWAY 1</div><div class="r10hb r10gw" id="r10g1">GATEWAY 2</div><div class="r10hb r10gw" id="r10g2">GATEWAY 3</div>
  <div class="r10hb" id="r10sv">SERVICES</div>
  <svg id="r10hsv" width="1080" height="650" viewBox="0 0 1080 650">
    <path class="r10ha" id="r10a0" d="M260,330 L420,140"/><path class="r10ha" id="r10a1" d="M260,330 L420,330"/><path class="r10ha" id="r10a2" d="M260,330 L420,520"/>
    <path class="r10ha" id="r10b0" d="M640,140 L760,300"/><path class="r10ha" id="r10b1" d="M640,330 L760,330"/><path class="r10ha" id="r10b2" d="M640,520 L760,360"/>
  </svg>
  <div id="r10x">✕</div>
</div>
<div class="r10tg" id="r10tEntry">EK HI ENTRY GATE</div><div class="r10tg" id="r10tAuth">AUTHENTICATION</div>
<div class="r10tg" id="r10tRoute">ROUTING</div><div class="r10tg" id="r10tRate">RATE LIMITING</div>
<div class="r10tg red" id="r10tDown">GATE DOWN = SAB DOWN</div><div class="r10tg" id="r10tHA">MULTIPLE COPIES + LOAD BALANCER</div>
<div class="r10chip" id="r10tok">TOKEN CHECK</div>
</div>"""
    css = f"""
#r10box {{ position:absolute; left:0; top:{SY}px; width:1080px; height:{rk.LAYOUT['stage_h']}px; }}
#r10room, #r10ha {{ position:absolute; inset:0; }}
#r10svg, #r10hsv {{ position:absolute; left:0; top:0; }}
.r10c {{ fill:none; stroke:{T['line']}; stroke-width:10; stroke-linecap:round; opacity:0; }}
#r10desk {{ position:absolute; left:{DESK[0]}px; top:{DESK[1]}px; width:{DESK[2]}px; height:{DESK[3]}px; border-radius:24px; background:{T['panel']};
  border:6px solid {T['cyan']}; opacity:0; z-index:3; }}
#r10dl {{ position:absolute; left:0; right:0; bottom:26px; text-align:center; font-size:34px; font-weight:800; color:{T['body']}; letter-spacing:.03em; }}
#r10rcp {{ position:absolute; left:50%; margin-left:-40px; top:22px; width:80px; height:90px; }}
#r10rcp s {{ position:absolute; left:20px; top:0; width:40px; height:40px; border-radius:50%; background:{T['body']}; }}
#r10rcp q {{ position:absolute; left:0; top:46px; width:80px; height:44px; border-radius:30px 30px 8px 8px; background:{T['cyan']}; }}
#r10scan {{ position:absolute; left:-16px; top:30px; width:8px; height:130px; border-radius:4px; background:{T['green']}; opacity:0; box-shadow:0 0 22px {T['green']}; }}
.r10r {{ position:absolute; left:{RX}px; width:{RW}px; height:{RH}px; border-radius:22px; background:{T['panel']}; border:5px solid {T['line']}; opacity:0; z-index:2; }}
.r10r span {{ position:absolute; left:0; right:0; top:24px; text-align:center; font-size:34px; font-weight:800; color:{T['body']}; }}
.r10r em {{ position:absolute; left:0; right:0; top:74px; text-align:center; font-size:22px; font-weight:700; font-style:normal; color:{T['muted']}; letter-spacing:.12em; }}
.r10v {{ position:absolute; left:{Q_X - 30}px; top:{Q_Y - 50}px; width:60px; height:100px; opacity:0; z-index:4; }}
.r10v s {{ position:absolute; left:12px; top:0; width:36px; height:36px; border-radius:50%; background:{T['ear']}; }}
.r10v q {{ position:absolute; left:0; top:42px; width:60px; height:56px; border-radius:26px 26px 10px 10px; background:{T['muted']}; }}
.r10id {{ position:absolute; left:30px; top:56px; width:44px; height:30px; border-radius:6px; background:{T['green']}; color:{T['navy900']};
  font-size:18px; font-weight:900; text-align:center; line-height:30px; text-decoration:none; }}
#r10rp0, #r10rp1, #r10rp2, #r10rp3, #r10rp4, #r10rp5 {{ }}
.r10d {{ position:absolute; left:{Q_X - 14}px; top:{Q_Y - 14}px; width:28px; height:28px; border-radius:50%; background:{T['cyan']}; opacity:0; z-index:4; }}
#r10ok, #r10no {{ position:absolute; left:{DESK[0] + DESK[2] / 2 - 45}px; top:{DESK[1] - 110}px; width:90px; height:90px; border-radius:50%;
  display:flex; align-items:center; justify-content:center; font-size:56px; font-weight:900; opacity:0; z-index:6; }}
#r10ok {{ background:{T['green']}; color:{T['navy900']}; }} #r10no {{ background:{T['red']}; color:#fff; }}
.r10pl {{ position:absolute; left:{DESK[0] + DESK[2] - 60}px; top:{DESK[1] + DESK[3] / 2 - 26}px; padding:6px 18px; border-radius:999px; background:{T['cyan']};
  color:{T['navy900']}; font-size:32px; font-weight:800; opacity:0; z-index:5; white-space:nowrap; }}
#r10cnt {{ position:absolute; left:60px; top:470px; width:200px; text-align:center; font-family:"Unbounded",sans-serif; font-size:54px; font-weight:900;
  color:{T['body']}; background:{T['panel']}; border:5px solid {T['line']}; border-radius:20px; padding:8px 0; opacity:0; z-index:5; }}
#r10s429 {{ position:absolute; left:70px; top:190px; width:200px; font-size:64px; padding:8px 0; transform:rotate(-8deg); z-index:7; {STAMP_CSS} }}
#r10dn {{ position:absolute; left:{DESK[0] + 5}px; top:{DESK[1] + 60}px; width:260px; font-size:54px; padding:8px 0; transform:rotate(-8deg); z-index:7; {STAMP_CSS} }}
#r10ha {{ opacity:0; }}
.r10hb {{ position:absolute; border-radius:22px; background:{T['panel']}; border:5px solid {T['cyan']}; display:flex; align-items:center; justify-content:center;
  text-align:center; font-size:30px; font-weight:800; color:{T['body']}; line-height:1.15; z-index:3; }}
#r10lb {{ left:70px; top:260px; width:190px; height:140px; }}
.r10gw {{ left:420px; width:220px; height:100px; border-color:{T['green']}; }}
#r10g0 {{ top:90px; }} #r10g1 {{ top:280px; }} #r10g2 {{ top:470px; }}
#r10sv {{ left:760px; top:250px; width:180px; height:160px; border-color:{T['line']}; }}
.r10ha {{ fill:none; stroke:{T['green']}; stroke-width:8; stroke-linecap:round; }}
#r10x {{ position:absolute; left:500px; top:275px; width:60px; height:60px; border-radius:50%; background:{T['red']}; color:#fff; font-size:40px; font-weight:900;
  display:flex; align-items:center; justify-content:center; opacity:0; z-index:6; }}
.r10tg {{ position:absolute; left:90px; width:820px; top:0px; text-align:center; font-size:36px; font-weight:800; color:{T['navy900']};
  background:{T['green']}; border-radius:14px; padding:8px 0; opacity:0; z-index:8; }}
.r10tg.red {{ background:{T['red']}; color:#fff; }}
.r10chip {{ position:absolute; left:{DESK[0] + 15}px; top:{DESK[1] + DESK[3] + 22}px; width:240px; text-align:center; font-size:28px; font-weight:800;
  padding:6px 0; border-radius:999px; background:{T['cyan']}; color:{T['navy900']}; opacity:0; z-index:6; }}
"""
    rooms_y = [y + RH / 2 for _, y in ROOMS]
    js = ("const r102 = " + json.dumps(k[0]) + ", r103 = " + json.dumps(k[1]) + ", r104 = " + json.dumps(k[2]) +
          ", r105 = " + json.dumps(k[3]) + ", r106 = " + json.dumps(k[4]) + ";\n" + HELP + f"""
const r10DX = {DESK[0] - Q_X + 30}, r10DY = {DESK[1] + DESK[3] / 2 - Q_Y}, r10RX = {RX + 20 - Q_X}, r10RY = {json.dumps([y - Q_Y for y in rooms_y])};
// 2 · all requests through ONE entry gate = the office reception
r10pop("#r10desk", S[1] + .1);
tl.to(".r10r", {{ opacity: 1, duration: .3, stagger: .1 }}, S[1] + .2).to(".r10c", {{ opacity: 1, duration: .3 }}, S[1] + .3);
[0, 1, 2, 3, 4, 5].forEach(j => {{
  const t0 = r102.requests + j * .22, yy = (j % 3 - 1) * 150;
  tl.fromTo("#r10d" + j, {{ x: -40, y: yy, opacity: 1 }}, {{ x: r10DX - 10, y: r10DY, duration: .55, ease: "power2.in" }}, t0)
    .to("#r10d" + j, {{ opacity: 0, duration: .1 }}, t0 + .55);
  tl.fromTo("#r10desk", {{ scale: 1.04 }}, {{ scale: 1, duration: .2 }}, t0 + .55);
}});
r10tag("#r10tEntry", r102.entry, r102.reception - r102.entry + .6);
tl.fromTo("#r10dl", {{ scale: 1.3, color: TOK.green }}, {{ scale: 1, color: TOK.body, duration: .5 }}, r102.reception);
P.flick(r102.reception);
// 3 · ID check = authentication: visitor with a token gets a tick, one without is bounced
tl.fromTo("#r10va", {{ opacity: 1, x: -60 }}, {{ x: r10DX - 70, duration: .7, ease: "power2.out" }}, S[2] + .05);
tl.to("#r10scan", {{ opacity: 1, duration: .1 }}, r103.id).fromTo("#r10scan", {{ y: -10 }}, {{ y: 60, duration: .4, yoyo: true, repeat: 1 }}, r103.id)
  .to("#r10scan", {{ opacity: 0, duration: .1 }}, r103.id + .8);
r10pop("#r10ok", r103.auth); r10tag("#r10tAuth", r103.auth, r103.token - r103.auth - .05);
tl.to("#r10desk", {{ borderColor: TOK.green, duration: .2 }}, r103.auth).to("#r10ok", {{ opacity: 0, duration: .2 }}, r103.gateway);
tl.to("#r10va", {{ x: r10DX + 120, opacity: 0, duration: .5 }}, r103.gateway - .2);
tl.set("#r10dl", {{ textContent: "API GATEWAY" }}, r103.gateway).fromTo("#r10dl", {{ scale: 1.25 }}, {{ scale: 1, duration: .35, ease: "back.out(2)" }}, r103.gateway);
tl.to("#r10desk", {{ borderColor: TOK.cyan, duration: .2 }}, r103.gateway);
tl.fromTo("#r10vb", {{ opacity: 1, x: -60 }}, {{ x: r10DX - 70, duration: .5, ease: "power2.out" }}, r103.gateway + .1);
r10pop("#r10tok", r103.token - .1);
r10pop("#r10no", r103.token + .25); r10shake("#r10vb", r103.token + .25);
tl.to("#r10desk", {{ borderColor: TOK.red, duration: .15 }}, r103.token + .25).to("#r10desk", {{ borderColor: TOK.cyan, duration: .3 }}, E[2] - .3);
tl.to("#r10vb", {{ x: -140, opacity: 0, duration: .5, ease: "power2.in" }}, r103.token + .7).to("#r10no, #r10tok", {{ opacity: 0, duration: .2 }}, E[2] - .2);
// 4 · send to the right department = routing: /orders -> Orders, /pay -> Payments
r10tag("#r10tRoute", r104.routing, E[3] - r104.routing - .1);
tl.to(".r10c", {{ stroke: TOK.cyan, duration: .3 }}, r104.routing);
tl.to("#r10p0", {{ opacity: 1, duration: .15 }}, r104.orders - .1)
  .to("#r10p0", {{ x: {RX - DESK[0] - DESK[2] + 80}, y: {rooms_y[0] - DESK[1] - DESK[3] / 2}, duration: r104.osvc - r104.orders + .25, ease: "power2.inOut" }}, r104.orders)
  .to("#r10r0", {{ borderColor: TOK.green, duration: .2 }}, r104.osvc).to("#r10c0", {{ stroke: TOK.green, duration: .2 }}, r104.osvc)
  .to("#r10p0", {{ opacity: 0, duration: .2 }}, r104.osvc + .35);
tl.to("#r10p1", {{ opacity: 1, duration: .15 }}, r104.pay - .1)
  .to("#r10p1", {{ x: {RX - DESK[0] - DESK[2] + 100}, y: {rooms_y[1] - DESK[1] - DESK[3] / 2}, duration: r104.payment - r104.pay + .2, ease: "power2.inOut" }}, r104.pay)
  .to("#r10r1", {{ borderColor: TOK.green, duration: .2 }}, r104.payment).to("#r10c1", {{ stroke: TOK.green, duration: .2 }}, r104.payment)
  .to("#r10p1", {{ opacity: 0, duration: .2 }}, r104.payment + .4);
tl.fromTo("#r10r0", {{ scale: 1.06 }}, {{ scale: 1, duration: .3 }}, r104.osvc).fromTo("#r10r1", {{ scale: 1.06 }}, {{ scale: 1, duration: .3 }}, r104.payment);
tl.to(".r10r", {{ borderColor: TOK.line, duration: .3 }}, E[3] - .2).to(".r10c", {{ stroke: TOK.line, duration: .3 }}, E[3] - .2);
// 5 · same visitor again and again: rate limit 5 -> the 6th gets 429
tl.to("#r10cnt", {{ opacity: 1, duration: .2 }}, r105.baar - .2);
[0, 1, 2, 3, 4, 5].forEach(j => {{
  const t0 = r105.baar + j * (r105.n429 - r105.baar - .1) / 6;
  tl.fromTo("#r10rp" + j, {{ opacity: 1, x: -60 }}, {{ x: r10DX - 70 - j * 4, duration: .35, ease: "power2.out" }}, t0);
  if (j < 5) {{
    tl.set("#r10cnt", {{ textContent: (j + 1) + "/5" }}, t0 + .35).to("#r10rp" + j, {{ opacity: 0, duration: .15 }}, t0 + .4);
  }}
}});
r10tag("#r10tRate", r105.rate, E[4] - r105.rate - .1);
tl.to("#r10cnt", {{ borderColor: TOK.red, color: TOK.red, duration: .2 }}, r105.limit);
r10stamp("#r10s429", r105.n429); r10shake("#r10rp5", r105.n429);
tl.to("#r10rp5", {{ x: -140, opacity: 0, duration: .4 }}, r105.n429 + .5);
tl.to("#r10s429, #r10cnt", {{ opacity: 0, duration: .2 }}, E[4] - .15);
P.face(r105.n429, "x", .8);
// 6 · one gate down = everything down -> gateway copies behind a load balancer
tl.to("#r10desk", {{ borderColor: TOK.red, duration: .2 }}, r106.down - .1).to("#r10dl", {{ opacity: .3, duration: .2 }}, r106.down);
r10stamp("#r10dn", r106.down); r10shake("#r10desk", r106.down);
tl.to(".r10r", {{ opacity: .3, duration: .3 }}, r106.down + .15).to(".r10c", {{ stroke: TOK.red, duration: .3 }}, r106.down + .15);
r10tag("#r10tDown", r106.gate, r106.copies - r106.gate - .1);
P.face(r106.down, "x", .9);
tl.to("#r10room", {{ opacity: 0, duration: .3 }}, r106.copies - .2).to("#r10ha", {{ opacity: 1, duration: .3 }}, r106.copies - .1);
tl.from(".r10gw", {{ scale: .4, opacity: 0, duration: .35, stagger: .12, ease: "back.out(2.5)" }}, r106.copies);
tl.from("#r10lb", {{ x: -60, opacity: 0, duration: .35 }}, r106.lb - .1);
tl.from("#r10sv", {{ x: 60, opacity: 0, duration: .35 }}, r106.copies + .3);
r10tag("#r10tHA", r106.lb, E[5] - r106.lb - .05);
tl.to("#r10g1", {{ borderColor: TOK.red, opacity: .5, duration: .2 }}, r106.lb + .6);
r10pop("#r10x", r106.lb + .6);
tl.to("#r10a1, #r10b1", {{ stroke: TOK.line, duration: .2 }}, r106.lb + .6);
tl.fromTo("#r10g0, #r10g2", {{ scale: 1.06 }}, {{ scale: 1, duration: .3, stagger: .1 }}, r106.lb + .8);
P.glow(r106.lb + .8, TOK.green, .9);
""")
    sfx = [(k[0]["requests"], "pop"), (k[0]["reception"], "ding"), (k[1]["auth"], "ding"), (k[1]["token"] + .25, "buzz"),
           (k[2]["osvc"], "pop"), (k[2]["payment"], "pop"), (k[3]["limit"], "tick"), (k[3]["n429"], "buzz"),
           (k[4]["down"], "buzz"), (k[4]["copies"], "pop"), (k[4]["lb"] + .8, "ding")]
    return {"id": "r10office", "lines": (2, 6), "html": html, "css": css, "js": js, "sfx": sfx}


def recap(tm):
    ticks = [tm.at(6, F[6][k]) - .05 for k in ("single", "auth", "routing", "rate")]
    rows = ["Single entry gate", "*Auth*: token check", "*Routing*: sahi service", "*Rate limit*: 429"]
    return {
        "id": "recap", "lines": (7, 7),
        "html": "\n".join(f'<div class="rc10" id="rc10{j}"><span class="ck10">{rk.ICONS["check"]}</span><span>{rk.rich(t)}</span></div>'
                          for j, t in enumerate(rows)) + '<div id="rc10all">SAB EK JAGAH</div>',
        "css": f"""
#recap .rc10 {{ position:absolute; left:80px; right:130px; height:118px; display:flex; align-items:center; gap:26px; padding:0 30px;
  font-size:40px; font-weight:700; border-radius:28px; background:{T['panel']}; border:5px solid {T['line']}; }}
#recap .ck10 {{ flex:none; width:72px; height:72px; border-radius:50%; display:flex; align-items:center; justify-content:center; font-size:46px; font-weight:800; }}
#recap .ck10 .ico {{ color:inherit; }}
#rc100 {{ top:470px; }} #rc101 {{ top:610px; }} #rc102 {{ top:750px; }} #rc103 {{ top:890px; }}
#rc10all {{ position:absolute; left:250px; width:580px; top:1028px; text-align:center; font-family:"Unbounded",sans-serif; font-size:40px; font-weight:900;
  color:{T['navy900']}; background:{T['green']}; border-radius:16px; padding:6px 0; opacity:0; }}
""",
        "js": f"""
tl.from("#recap .rc10", {{ x: -80, opacity: 0, duration: .4, stagger: .12, ease: "power3.out" }}, S[6] + .05);
tl.set("#recap .ck10", {{ background: TOK.line, color: TOK.line }}, 0);
{json.dumps(ticks)}.forEach((t, k) => {{
  tl.to("#rc10" + k + " .ck10", {{ background: TOK.green, color: TOK.navy900, duration: .2 }}, t)
    .fromTo("#rc10" + k + " .ck10", {{ scale: .5 }}, {{ scale: 1, duration: .35, ease: "back.out(3)" }}, t)
    .to("#rc10" + k, {{ borderColor: TOK.green, scale: 1.03, duration: .2 }}, t).to("#rc10" + k, {{ scale: 1, duration: .25 }}, t + .25);
}});
tl.to("#rc10all", {{ opacity: 1, duration: .15 }}, {tm.at(6, F[6]['jagah']):.3f}).fromTo("#rc10all", {{ scale: .5 }}, {{ scale: 1, duration: .35, ease: "back.out(3)" }}, {tm.at(6, F[6]['jagah']):.3f});
P.face({ticks[0]:.3f}, "ok", {tm.E[6] - ticks[0] - .1:.3f}); P.glow({tm.at(6, F[6]['jagah']):.3f}, TOK.green, .8);
// CTA is a share ask: swap the kit's bookmark icon for a paper plane
document.querySelector("#cta .c0 svg path").setAttribute("d", "M2 13L22 3l-6 22-5-9z M11 16L22 3");
""",
        "sfx": [(t, "ding") for t in ticks],
    }


REEL = {
    "title": "API Gateway in 45 seconds",
    "hook": hook,
    "cta": {"save": "DOST KO BHEJO", "sub": "Roz 1 System Design concept", "next": "Next: *Database Indexing*", "follow_at": F[7]["follow"]},
}

DEFAULTS = [round(len(VT[str(i + 1)].split()) / 2.75, 2) for i in range(len(SCRIPT))]


def build(voice=None, target=TARGET, out="index.html", prefix=""):
    return rk.build(ROOT, reel=REEL, lines=LINES, scenes=[office, recap], voice_dir=voice or VOICE,
                    target=target, out_name=out, prefix=prefix, defaults=DEFAULTS)


if __name__ == "__main__":
    rk.cli(build)
