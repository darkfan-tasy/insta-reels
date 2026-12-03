#!/usr/bin/env python3
"""Reel 03 — CAP Theorem. Built on template/reelkit.py (see template/README.md).

  bash make_voice_aman.sh                             -> Parler "Aman" energetic takes A/C per line
  python3 ../template/pick_takes.py all-A             -> copy picks into voice/aman-energetic/
  python3 build.py voice/<name>                       -> index.html (render source)
  python3 build.py --preview voice/a voice/b          -> preview/reel-<name>.html
  npx --yes hyperframes@0.8.162 render --fps=30 --quality=high --output=out/reel03.mp4
"""
import pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parent / "template"))
sys.path.insert(0, str(ROOT))
import reelkit as rk  # noqa: E402
from script import SCRIPT  # noqa: E402

TARGET = None   # Reel 01 lesson: energetic Aman at natural speed. Set e.g. 60.0 to force a length.
# Reel 02 review: the kit defaults (0.14 s) squashed sentence breaks and switched scenes right on the last word.
rk.PAUSE_KEEP = 0.21   # internal pauses longer than this are shortened to it
rk.GAP = 0.30          # silence between lines (before the next scene starts)
VOICE = "voice/aman-energetic"
if any("anupam" in a for a in sys.argv):   # human voice (R03 B): keep more of the natural breathing room
    rk.PAUSE_KEEP = 0.26
    rk.VOICE_LUFS = -18.0                  # human voice: lower target so the limiter only touches a few plosives
    rk.VOICE_COMP = rk.HUMAN_COMP          # gentle voiceover compression: human peaks are higher than TTS
    TARGET = 72.0                          # gentle atempo (pitch kept) so a natural read lands near 70 s   # picked takes land here (make_voice_aman.sh + pick_takes.py)

LINES = [{k: v for k, v in s.items() if k in ("caption", "title")} for s in SCRIPT]
T = rk.T
SY = rk.LAYOUT["stage_y"]
import json  # noqa: E402

# ───────────── stage geometry (stage-box coords: x 0..1080, y 0..650) ─────────────
AX, BX, CY, CW, CH = 70, 650, 140, 300, 250     # counter A / B (left x), top, width, height
WX0, WX1, WY = AX + CW, BX, CY + 125              # phone line from A's right edge to B's left edge
WM = (WX0 + WX1) // 2
CUST_Y = 470
CHIPS = {"C": 360, "A": 510, "P": 660}            # CAP chip centres (x), row at y 560


def hook(tm):
    """Line 1 — mid-chaos: three letters, only two survive; the red X keeps jumping."""
    t_two = tm.at(0, .5)          # "milengi sirf do"
    t_which = tm.at(0, .68)        # "kaunsi do?"
    xs = [470, 630, 790]
    letters = "\n".join(f'<div class="hcap" id="hl{k}" style="left:{x - 70}px">{c}<i class="hx">✕</i></div>'
                        for k, (x, c) in enumerate(zip(xs, "CAP")))
    jumps = [round(t_which + .25 * j, 3) for j in range(4)]
    seq = [0, 2, 1, 0]
    return {
        "title": ["CAP", "*THEOREM*"], "size": 104, "chip": "INTERVIEW KA #1 SAWAAL",
        "ping": {"x": 70, "y": 700, "scale": .58},
        "html": f'{letters}<div id="h2">3 mein se sirf <b>2</b></div>',
        "css": f"""
.hcap {{ position:absolute; top:760px; width:140px; height:140px; border-radius:50%; background:{T['panel']}; border:6px solid {T['cyan']};
  display:flex; align-items:center; justify-content:center; font-size:86px; font-weight:800; color:{T['body']}; }}
.hcap .hx {{ position:absolute; inset:-10px; display:flex; align-items:center; justify-content:center; font-style:normal; font-size:150px;
  font-weight:800; color:{T['red']}; opacity:0; text-shadow:0 0 30px rgba(244,63,94,.7); }}
#hl1 {{ border-color:{T['red']}; }} #hl1 .hx {{ opacity:1; }} #hl1 {{ opacity:.55; }}
#h2 {{ position:absolute; left:400px; width:460px; top:940px; text-align:center; font-size:46px; font-weight:700; color:{T['ear']}; opacity:0; }}
#h2 b {{ color:{T['green']}; font-size:56px; }}
""",
        "js": f"""
P.face(0, "q", E[0] - .7);
const HJ = {json.dumps(jumps)}, HS = {json.dumps(seq)};
// frame 0: A already crossed out (thumbnail shows the tension)
tl.to("#hl1", {{ x: 6, duration: .05, yoyo: true, repeat: 9 }}, .1)
  .set("#hl1 .hx", {{ opacity: 0 }}, {t_two - .3:.3f}).set("#hl1", {{ borderColor: TOK.cyan, opacity: 1 }}, {t_two - .3:.3f})
  .fromTo(".hcap", {{ scale: 1.15 }}, {{ scale: 1, duration: .3, stagger: .08, ease: "back.out(3)" }}, {t_two - .3:.3f})
  .to("#h2", {{ opacity: 1, duration: .25 }}, {t_two:.3f}).fromTo("#h2 b", {{ scale: .4 }}, {{ scale: 1, duration: .35, ease: "back.out(3)" }}, {t_two:.3f});
HJ.forEach((t, j) => {{
  const k = HS[j];
  [0, 1, 2].forEach(m => tl.set("#hl" + m + " .hx", {{ opacity: m === k ? 1 : 0 }}, t)
                           .set("#hl" + m, {{ borderColor: m === k ? TOK.red : TOK.cyan, opacity: m === k ? .55 : 1 }}, t));
  tl.fromTo("#hl" + k + " .hx", {{ scale: 1.5 }}, {{ scale: 1, duration: .2 }}, t);
}});
P.flick(.3); P.shake({t_which:.3f}); P.flick({t_two:.3f});
""",
        "sfx": [(.1, "buzz"), (t_two, "ding")],
    }


def stage(tm):
    at, S, E = tm.at, tm.S, tm.E
    sfx = []
    K = {}
    # 2 · two counters, one train, booking shared over the phone
    K["book"] = at(1, .78); K["ring"] = at(1, .9)
    sfx += [(K["book"], "pop"), (K["ring"] + .6, "pop")]
    # 3 · relabel: counters -> servers, seat count -> data, phone line -> network
    K["map"] = [at(2, .38), at(2, .72), at(2, .92)]
    
    # 4 · C: ask either counter, same answer
    K["c"] = S[3] + .1; K["ask"] = at(3, .62); K["same"] = at(3, .9)
    sfx += [(K["same"], "ding")]
    # 5 · A: every customer gets an answer, right away
    K["a"] = S[4] + .1; K["serve"] = [at(4, .5), at(4, .65), at(4, .78)]; K["aok"] = at(4, .9)
    sfx += [(K["aok"], "ding")]
    # 6 · P: the phone line is cut, the system keeps running
    K["p"] = S[5] + .1; K["cut"] = at(5, .52); K["run"] = at(5, .85)
    sfx += [(K["cut"], "buzz"), (K["run"], "ding")]
    # 7 · P is not optional: different machines, different places
    K["city"] = at(6, .3); K["must"] = at(6, .82)
    sfx += [(K["must"], "ding")]
    # 8 · last seat, two customers, two ways out
    K["last"] = at(7, .28); K["both"] = at(7, .45); K["fork"] = at(7, .6)
    sfx += [(K["fork"], "tick")]
    # 9 · CP: stop booking until the line is back
    K["stop"] = at(8, .1); K["safe"] = at(8, .5); K["cp"] = at(8, .72)
    sfx += [(K["stop"], "buzz"), (K["cp"], "ding")]
    # 10 · AP: keep selling, sync later -> double booking
    K["sell"] = at(9, .18); K["sync"] = at(9, .36); K["dbl"] = at(9, .56); K["ap"] = at(9, .74)
    sfx += [(K["sell"], "pop"), (K["dbl"], "buzz"), (K["ap"], "ding")]
    K = {k: ([round(x, 3) for x in v] if isinstance(v, list) else round(v, 3)) for k, v in K.items()}

    def counter(k, x, city):
        return (f'<div class="ctr" id="c{k}" style="left:{x}px"><div class="awn"></div>'
                f'<div class="nm"><span class="la">COUNTER {k}</span><span class="lb">SERVER {k}</span></div>'
                f'<div class="sl"><span class="la">SEATS</span><span class="lb">DATA</span></div>'
                f'<div class="num" id="n{k}">5</div><div class="sign" id="w{k}">WAIT</div>'
                f'<div class="ok" id="o{k}">{rk.ICONS["check"]}</div></div>'
                f'<div class="city" id="city{k}" style="left:{x}px">{city}</div>')
    chips = "\n".join(f'<div class="capk" id="k{c}" style="left:{x - 50}px">{c}</div>' for c, x in CHIPS.items())
    html = f"""<div id="sbox">
<div id="train">1 TRAIN · SAME SEATS</div>
{counter("A", AX, "MUMBAI")}{counter("B", BX, "DELHI")}
<div class="wire" id="wL"></div><div class="wire" id="wR"></div>
<div id="wlab"><span class="la">PHONE LINE</span><span class="lb">NETWORK</span></div>
<div id="cutx">✕</div><div class="sig" id="sig"></div>
<div class="cust" id="uA"></div><div class="cust" id="uB"></div><div class="cust" id="uA2"></div>
<div class="tk" id="tA">TICKET</div><div class="tk" id="tB">TICKET</div>
<div class="tag" id="same">SAME {rk.ICONS['check']}</div>
<div class="tag" id="turant">TURANT {rk.ICONS['check']}</div>
<div class="tag" id="running">SYSTEM CHALU {rk.ICONS['check']}</div>
<div class="tag red" id="dbl">DOUBLE BOOKING</div>
<div class="fork" id="f1"><i>1</i>Booking roko</div><div class="fork" id="f2"><i>2</i>Booking chalu</div>
<div class="res" id="rCP"><b>CP</b> · bank balance</div><div class="res" id="rAP"><b>AP</b> · likes count</div>
{chips}<div id="mustP">MUST</div>
</div>"""
    css = f"""
#sbox {{ position:absolute; left:0; top:{SY}px; width:1080px; height:{rk.LAYOUT['stage_h']}px; transform-origin:50% 50%; }}
.lb {{ opacity:0; }}
#train {{ position:absolute; left:290px; width:420px; top:40px; text-align:center; font-size:34px; font-weight:700; color:{T['ear']};
  border:3px solid {T['line']}; border-radius:14px; padding:8px 0; background:{T['panel']}; }}
.ctr {{ position:absolute; top:{CY}px; width:{CW}px; height:{CH}px; border-radius:28px; background:{T['panel']}; border:6px solid {T['cyan']};
  overflow:hidden; box-shadow:0 0 40px rgba(56,189,248,.22); }}
.ctr .awn {{ position:absolute; left:0; right:0; top:0; height:44px; background:repeating-linear-gradient(90deg,{T['cyan']} 0 34px,{T['navy700']} 34px 68px); opacity:.8; }}
.ctr .nm, .ctr .sl {{ position:absolute; left:0; right:0; text-align:center; font-weight:700; }}
.ctr .nm {{ top:56px; height:52px; font-size:42px; color:{T['body']}; }}
.ctr .sl {{ top:112px; height:40px; font-size:30px; color:{T['muted']}; letter-spacing:.1em; }}
.ctr .nm span, .ctr .sl span, #wlab span {{ position:absolute; left:0; right:0; }}
.ctr .num {{ position:absolute; left:0; right:0; top:146px; text-align:center; font-size:86px; font-weight:800; color:{T['cyan']}; }}
.ctr .sign {{ position:absolute; inset:0; display:flex; align-items:center; justify-content:center; font-size:76px; font-weight:800; color:#fff;
  background:rgba(244,63,94,.88); letter-spacing:.08em; opacity:0; }}
.ctr .ok {{ position:absolute; right:14px; top:150px; width:62px; height:62px; border-radius:50%; background:{T['green']}; color:{T['navy900']};
  display:flex; align-items:center; justify-content:center; font-size:40px; opacity:0; }}
.city {{ position:absolute; top:{CY + CH + 12}px; width:{CW}px; text-align:center; font-size:36px; font-weight:700; color:{T['ear']}; opacity:0; letter-spacing:.06em; }}
.wire {{ position:absolute; top:{WY - 5}px; height:10px; border-radius:5px; background:{T['cyan']}; box-shadow:0 0 16px rgba(56,189,248,.6); }}
#wL {{ left:{WX0}px; width:{WM - WX0}px; transform-origin:0 50%; }} #wR {{ left:{WM}px; width:{WX1 - WM}px; transform-origin:100% 50%; }}
#wlab {{ position:absolute; left:{WX0}px; width:{WX1 - WX0}px; top:{WY - 70}px; height:44px; text-align:center; font-size:32px; font-weight:700; color:{T['cyan']}; }}
#cutx {{ position:absolute; left:{WM - 40}px; width:80px; top:{WY - 50}px; text-align:center; font-size:90px; font-weight:800; line-height:100px; color:{T['red']}; opacity:0;
  text-shadow:0 0 24px rgba(244,63,94,.8); }}
.sig {{ position:absolute; left:{WX0 - 16}px; top:{WY - 16}px; width:32px; height:32px; border-radius:50%; background:{T['body']}; box-shadow:0 0 20px {T['cyan']}; opacity:0; }}
.cust {{ position:absolute; top:{CUST_Y}px; width:56px; height:56px; border-radius:50%; background:{T['green']}; box-shadow:0 0 16px rgba(34,197,94,.5); opacity:0; }}
#uA {{ left:{AX + CW // 2 - 28}px; }} #uB {{ left:{BX + CW // 2 - 28}px; }} #uA2 {{ left:{AX + CW // 2 - 108}px; }}
.tk {{ position:absolute; top:{CUST_Y - 60}px; width:170px; text-align:center; font-size:30px; font-weight:800; color:{T['navy900']}; background:{T['green']};
  border-radius:10px; padding:4px 0; opacity:0; }}
#tA {{ left:{AX + CW // 2 - 85}px; }} #tB {{ left:{BX + CW // 2 - 85}px; }}
.tag {{ position:absolute; left:340px; width:320px; top:{WY + 50}px; text-align:center; font-size:38px; font-weight:800; color:{T['navy900']}; background:{T['green']};
  border-radius:14px; padding:8px 0; opacity:0; z-index:4; }}
.tag.red {{ background:{T['red']}; color:#fff; left:300px; width:400px; }}
#running {{ left:300px; width:400px; }}
.fork {{ position:absolute; left:375px; width:270px; height:64px; white-space:nowrap; border-radius:16px; background:{T['panel']}; border:4px solid {T['line']};
  font-size:30px; font-weight:700; color:{T['body']}; display:flex; align-items:center; gap:10px; padding:0 12px; opacity:0; }}
.fork i {{ font-style:normal; width:42px; height:42px; border-radius:50%; background:{T['cyan']}; color:{T['navy900']}; display:flex; align-items:center; justify-content:center; }}
#f1 {{ top:{WY + 40}px; }} #f2 {{ top:{WY + 120}px; }}
.res {{ position:absolute; left:320px; width:360px; top:{WY + 130}px; text-align:center; font-size:40px; font-weight:700; color:{T['body']};
  border:4px solid {T['green']}; border-radius:16px; padding:8px 0; background:rgba(34,197,94,.12); opacity:0; }}
.res b {{ color:{T['green']}; }}
.capk {{ position:absolute; top:550px; width:100px; height:100px; border-radius:50%; background:{T['panel']}; border:5px solid {T['line']};
  display:flex; align-items:center; justify-content:center; font-size:58px; font-weight:800; color:{T['muted']}; opacity:0; }}
#mustP {{ position:absolute; left:{CHIPS['P'] + 60}px; top:575px; font-size:32px; font-weight:800; color:{T['green']}; opacity:0; }}
"""
    js = f"""
const K = {json.dumps(K)};
const glowCy = "0 0 40px rgba(56,189,248,.22)", glowOK = "0 0 70px rgba(34,197,94,.65)", glowRed = "0 0 60px rgba(244,63,94,.6)";
function pulse(sel, color, glow, t) {{
  tl.to(sel, {{ borderColor: color, boxShadow: glow, scale: 1.04, duration: .12 }}, t).to(sel, {{ scale: 1, duration: .25 }}, t + .15);
}}
function tagIn(sel, t, hold) {{
  tl.to(sel, {{ opacity: 1, duration: .15 }}, t).fromTo(sel, {{ scale: .4 }}, {{ scale: 1, duration: .3, ease: "back.out(3)" }}, t)
    .to(sel, {{ opacity: 0, duration: .2 }}, t + hold);
}}
function num(k, v, t, color) {{
  tl.set("#n" + k, {{ textContent: v }}, t).fromTo("#n" + k, {{ scale: 1.35 }}, {{ scale: 1, duration: .35, ease: "back.out(3)" }}, t);
  if (color) tl.to("#n" + k, {{ color: color, duration: .2 }}, t);
}}
function chip(c, state, t) {{   // state: "on" (cyan) | "ok" (green) | "off" (dim)
  const col = state === "ok" ? TOK.green : state === "on" ? TOK.cyan : TOK.line;
  tl.to("#k" + c, {{ borderColor: col, color: state === "off" ? TOK.line : TOK.body, opacity: state === "off" ? .45 : 1, duration: .2 }}, t);
  if (state !== "off") tl.fromTo("#k" + c, {{ scale: 1.25 }}, {{ scale: 1, duration: .35, ease: "back.out(3)" }}, t);
}}
function walkIn(sel, t) {{
  tl.set(sel, {{ y: 90, opacity: 0, scale: 1 }}, t - .4).to(sel, {{ y: 0, opacity: 1, duration: .35, ease: "power2.out" }}, t - .4)
    .to(sel, {{ y: -26, duration: .14, yoyo: true, repeat: 1 }}, t);
}}
const RL = (a, b, t) => tl.to(a, {{ opacity: 0, duration: .2 }}, t).to(b, {{ opacity: 1, duration: .25 }}, t + .1)
                          .fromTo(b, {{ scale: .5 }}, {{ scale: 1, duration: .35, ease: "back.out(3)" }}, t + .1);

tl.set("#sbox", {{ scale: 1.05, y: -10 }}, 0).set("#cutx", {{ opacity: 0 }}, 0);

// 2 · do counter, ek train — booking at A travels down the phone line to B
tl.from("#cA", {{ x: -240, opacity: 0, duration: .45, ease: "power3.out" }}, at(1, .25))
  .from("#cB", {{ x: 240, opacity: 0, duration: .45, ease: "power3.out" }}, at(1, .38))
  .from("#train", {{ y: -40, opacity: 0, duration: .4 }}, at(1, .68))
  .from("#wL", {{ scaleX: 0, duration: .35 }}, at(1, .84)).from("#wR", {{ scaleX: 0, duration: .35 }}, at(1, .84))
  .from("#wlab", {{ opacity: 0, duration: .3 }}, at(1, .86));
walkIn("#uA", K.book); num("A", "4", K.book + .2); pulse("#cA", TOK.green, glowOK, K.book + .2);
tl.to("#uA", {{ opacity: 0, duration: .25 }}, K.book + .8);
tl.set("#sig", {{ x: 0, opacity: 1 }}, K.ring).to("#sig", {{ x: {WX1 - WX0 + 32}, duration: .6, ease: "power1.inOut" }}, K.ring)
  .to("#sig", {{ opacity: 0, duration: .15 }}, K.ring + .6);
num("B", "4", K.ring + .6); pulse("#cB", TOK.green, glowOK, K.ring + .6);
tl.to("#cA, #cB", {{ borderColor: TOK.cyan, boxShadow: glowCy, duration: .3 }}, E[1] - .3);
cam("#sbox", S[1] + .4, {{ scale: 1, y: 0 }}, 1.2);
P.flick(K.ring);

// 3 · station → system
RL("#cA .nm .la", "#cA .nm .lb", K.map[0]); RL("#cB .nm .la", "#cB .nm .lb", K.map[0] + .12);
RL("#cA .sl .la", "#cA .sl .lb", K.map[1]); RL("#cB .sl .la", "#cB .sl .lb", K.map[1] + .12);
RL("#wlab .la", "#wlab .lb", K.map[2]);
tl.to("#train", {{ opacity: 0, duration: .3 }}, K.map[0]);
P.flick(K.map[2]);

// 4 · C — same answer everywhere
tl.to(".capk", {{ opacity: 1, duration: .25, stagger: .08 }}, S[3]);
chip("C", "on", K.c); cam("#sbox", S[3], {{ scale: 1.04, y: -6 }}, 1.0);
walkIn("#uA", K.ask); walkIn("#uB", K.ask);
pulse("#nA", TOK.cyan, "none", K.ask + .1); pulse("#nB", TOK.cyan, "none", K.ask + .1);
tl.to("#nA, #nB", {{ color: TOK.green, duration: .2 }}, K.same).to("#nA, #nB", {{ color: TOK.cyan, duration: .3 }}, E[3] - .2);
tagIn("#same", K.same, E[3] - K.same + .05);
tl.to("#uA, #uB", {{ opacity: 0, duration: .25 }}, E[3] - .25);
P.face(K.same, "ok", .8);

// 5 · A — every customer gets an answer, turant
chip("C", "off", K.a); chip("A", "on", K.a); cam("#sbox", S[4], {{ scale: 1, y: 0 }}, .8);
const SV = K.serve, SU = ["#uA", "#uB", "#uA2"], SC = ["A", "B", "A"];
SV.forEach((t, j) => {{
  walkIn(SU[j], t);
  tl.to("#o" + SC[j], {{ opacity: 1, duration: .1 }}, t + .3).fromTo("#o" + SC[j], {{ scale: .3 }}, {{ scale: 1, duration: .25, ease: "back.out(3)" }}, t + .3)
    .to("#o" + SC[j], {{ opacity: 0, duration: .15 }}, t + .65);
}});
tagIn("#turant", K.aok, E[4] - K.aok + .05);
tl.to("#uA, #uB, #uA2", {{ opacity: 0, duration: .25 }}, E[4] - .25);
P.hop(K.aok);

// 6 · P — line cut, system still running
chip("A", "off", K.p); chip("P", "on", K.p);
tl.to("#wL", {{ x: -26, rotation: -8, background: TOK.red, boxShadow: glowRed, duration: .25 }}, K.cut)
  .to("#wR", {{ x: 26, rotation: 8, background: TOK.red, boxShadow: glowRed, duration: .25 }}, K.cut)
  .to("#cutx", {{ opacity: 1, duration: .1 }}, K.cut).fromTo("#cutx", {{ scale: 2 }}, {{ scale: 1, duration: .3, ease: "back.out(2)" }}, K.cut)
  .to("#wlab", {{ color: TOK.red, duration: .2 }}, K.cut)
  .to("#sbox", {{ x: 8, duration: .05, yoyo: true, repeat: 7 }}, K.cut);
P.face(K.cut, "x", .9); P.shake(K.cut);
pulse("#cA", TOK.green, glowOK, K.run); pulse("#cB", TOK.green, glowOK, K.run);
tagIn("#running", K.run, E[5] - K.run + .05);
tl.to("#cA, #cB", {{ borderColor: TOK.cyan, boxShadow: glowCy, duration: .3 }}, E[5] - .2);

// 7 · P chhod nahi sakte — different machines, different cities; P = MUST
cam("#sbox", S[6], {{ scale: 1.04, y: -8 }}, 1.0);
tl.to("#cityA, #cityB", {{ opacity: 1, duration: .3, stagger: .15 }}, K.city)
  .fromTo("#cA", {{ x: 0 }}, {{ x: -14, duration: .5 }}, K.city).fromTo("#cB", {{ x: 0 }}, {{ x: 14, duration: .5 }}, K.city);
chip("P", "ok", K.must);
tl.to("#mustP", {{ opacity: 1, duration: .2 }}, K.must).fromTo("#mustP", {{ x: -20 }}, {{ x: 0, duration: .3, ease: "back.out(3)" }}, K.must);
P.glow(K.must, TOK.green, .9);
tl.to("#cityA, #cityB", {{ opacity: 0, duration: .25 }}, E[6] - .3).to("#cA, #cB", {{ x: 0, duration: .3 }}, E[6] - .3);
cam("#sbox", E[6] - .4, {{ scale: 1, y: 0 }}, .5);

// 8 · line kati, aakhri seat, two customers — do raste
num("A", "1", K.last, TOK.ear); num("B", "1", K.last, TOK.ear);
walkIn("#uA", K.both); walkIn("#uB", K.both);
P.face(K.both, "q", 1.6);
tl.to("#f1", {{ opacity: 1, duration: .2 }}, K.fork).fromTo("#f1", {{ x: -60 }}, {{ x: 0, duration: .3, ease: "back.out(2)" }}, K.fork)
  .to("#f2", {{ opacity: 1, duration: .2 }}, K.fork + .25).fromTo("#f2", {{ x: 60 }}, {{ x: 0, duration: .3, ease: "back.out(2)" }}, K.fork + .25)
  .to("#f1, #f2", {{ opacity: 0, duration: .25 }}, E[7] - .25);

// 9 · Raasta 1 · CP — WAIT on both counters, no wrong ticket; A drops
tl.to("#wA, #wB", {{ opacity: 1, duration: .2 }}, K.stop).fromTo("#wA, #wB", {{ scale: 1.3 }}, {{ scale: 1, duration: .3, ease: "back.out(2)" }}, K.stop);
chip("C", "ok", K.safe); chip("A", "off", K.safe);
P.face(K.safe, "ok", .9);
tagIn("#rCP", K.cp, E[8] - K.cp + .05);
tl.to("#uA, #uB", {{ opacity: .4, duration: .3 }}, K.stop + .3);

// 10 · Raasta 2 · AP — both sell the last seat, sync later: double booking
tl.to("#wA, #wB", {{ opacity: 0, duration: .2 }}, S[9]).to("#uA, #uB", {{ opacity: 1, duration: .2 }}, S[9]);
chip("C", "off", K.sell); chip("A", "ok", K.sell);
num("A", "0", K.sell); num("B", "0", K.sell + .1);
tl.to("#tA", {{ opacity: 1, duration: .15 }}, K.sell).fromTo("#tA", {{ y: -40 }}, {{ y: 0, duration: .3 }}, K.sell)
  .to("#tB", {{ opacity: 1, duration: .15 }}, K.sell + .1).fromTo("#tB", {{ y: -40 }}, {{ y: 0, duration: .3 }}, K.sell + .1);
tl.to("#cutx", {{ opacity: 0, duration: .2 }}, K.sync)
  .to("#wL, #wR", {{ x: 0, rotation: 0, background: TOK.cyan, boxShadow: "0 0 16px rgba(56,189,248,.6)", duration: .3 }}, K.sync)
  .to("#wlab", {{ color: TOK.cyan, duration: .2 }}, K.sync);
tl.to("#nA, #nB, #tA, #tB", {{ color: TOK.red, duration: .2 }}, K.dbl).to("#tA, #tB", {{ background: TOK.red, color: "#fff", duration: .2 }}, K.dbl);
pulse("#cA", TOK.red, glowRed, K.dbl); pulse("#cB", TOK.red, glowRed, K.dbl);
tl.to("#cA, #cB", {{ x: 8, duration: .05, yoyo: true, repeat: 7 }}, K.dbl);
tagIn("#dbl", K.dbl, K.ap - K.dbl - .1);
P.face(K.dbl, "x", .8);
tagIn("#rAP", K.ap, E[9] - K.ap + .05);
"""
    return {"id": "stage", "lines": (2, 10), "html": html, "css": css, "js": js, "sfx": sfx}


def recap(tm):
    ticks = [tm.at(10, f) - .15 for f in (.32, .47, .77)]
    rows = [("x", "“Koi bhi 2 chuno” — galat"), ("ck", "Partition hoga hi: P must"), ("ck", "Choice: Consistency ya Availability")]
    return {
        "id": "recap", "lines": (11, 11),
        "html": "\n".join(
            f'<div class="rc" id="rc{j}"><span class="ck">{rk.ICONS["check"] if k == "ck" else "✕"}</span>{t}</div>'
            for j, (k, t) in enumerate(rows)),
        "css": f"""
#recap .rc {{ position:absolute; left:90px; right:130px; height:140px; display:flex; align-items:center; gap:30px; padding:0 36px;
  font-size:44px; font-weight:700; border-radius:30px; background:{T['panel']}; border:5px solid {T['line']}; }}
#recap .ck {{ flex:none; width:80px; height:80px; border-radius:50%; display:flex; align-items:center; justify-content:center; font-size:52px; font-weight:800; }}
#rc0 {{ top:520px; }} #rc1 {{ top:700px; }} #rc2 {{ top:880px; }}
""",
        "js": f"""
tl.from("#recap .rc", {{ x: -80, opacity: 0, duration: .4, stagger: .12, ease: "power3.out" }}, S[10] + .05);
tl.set("#recap .ck", {{ background: TOK.line, color: TOK.line }}, 0);
const RT = {json.dumps(ticks)};
RT.forEach((t, k) => {{
  const bad = k === 0, col = bad ? TOK.red : TOK.green;
  tl.to("#rc" + k + " .ck", {{ background: col, color: bad ? "#fff" : TOK.navy900, duration: .2 }}, t)
    .fromTo("#rc" + k + " .ck", {{ scale: .5 }}, {{ scale: 1, duration: .35, ease: "back.out(3)" }}, t)
    .to("#rc" + k, {{ borderColor: col, scale: 1.03, duration: .2 }}, t)
    .to("#rc" + k, {{ scale: 1, duration: .25 }}, t + .25);
}});
P.shake(RT[0]); P.face(RT[1], "ok", {tm.E[10] - ticks[1] - .1:.3f}); P.glow(RT[2], TOK.green, .8);
""",
        "sfx": [(ticks[0], "buzz"), (ticks[2], "ding")],
    }


REEL = {
    "title": "CAP Theorem in 1 minute",
    "hook": hook,
    "cta": {"save": "SAVE KAR LO", "sub": "Roz 1 System Design concept", "next": "Next: *Database Sharding*", "follow_at": .5},
}


def build(voice=None, target=TARGET, out="index.html", prefix=""):
    return rk.build(ROOT, reel=REEL, lines=LINES, scenes=[stage, recap], voice_dir=voice or VOICE,
                    target=target, out_name=out, prefix=prefix, defaults=[5.0] * len(LINES))


if __name__ == "__main__":
    rk.cli(build)
