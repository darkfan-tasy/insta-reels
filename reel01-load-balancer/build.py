#!/usr/bin/env python3
"""Reel 01 — Load Balancer in 1 minute (bank-cashier analogy, self-contained). Built on template/reelkit.py.

Usage:
  bash make_voice_aman.sh                                  -> (re)render changed lines in the chosen Parler "Aman" voice
  python3 build.py [voice/<name>] [--target N] [--raw]    -> index.html (render source; default: aman-energetic, normal speed)
  python3 build.py --preview voice/a voice/b               -> preview/reel-<name>.html (browser player)
  npx --yes hyperframes@0.8.162 render --fps=30 --quality=high --output=out/reel01.mp4
Script (captions + voice text) lives in script.py. Voice: voice/<name>/vo01.wav … vo12.wav.
"""
import json, pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parent / "template"))
sys.path.insert(0, str(ROOT))
import reelkit as rk  # noqa: E402
from script import SCRIPT  # noqa: E402

TARGET = None          # user: energetic Aman at normal speed — no tempo change (pauses still trimmed)
VOICE = "voice/aman-energetic"   # final per-line takes come from the voice chat
LINES = [{k: v for k, v in s.items() if k in ("caption", "title")} for s in SCRIPT]
T = rk.T
SY = rk.LAYOUT["stage_y"]

# ───────────── stage geometry (stage-box coords; box = x 0..1080, y 450..1100) ─────────────
CW, CH, CX = 420, 130, 510                      # counters: width, height, left
CY = [30, 184, 338, 492]                        # counter tops
CC = [y + CH // 2 for y in CY]                  # counter centres
GS, GX0 = 290, 100                              # guard (LB) circle size, left
GCY = (CC[1] + CC[2]) // 2                      # guard centre y
GY0 = GCY - GS // 2                             # guard top
GCX = GX0 + GS // 2                             # guard centre x
SB_Y = 500                                      # standby LB slot (top) — under the guard, scaled .5
SB_S = .5
DOT = 46
DOTS = [T["cyan"], T["body"], T["ear"]]
# a dot starts at x=-70 (left edge, guard height) → passes the guard → enters counter k
X_GUARD = GCX - DOT // 2 + 70
X_IN, X_OUT = CX - 34 + 70, CX + 60 + 70


def hook(tm):
    """Line 1: start mid-chaos — one overloaded server, requests piling up, Ping confused."""
    Q = 9
    piles = "\n".join(
        f'<div class="hq" id="hq{j}" style="left:{560 - 52 * (j % 5) - 26 * (j // 5)}px;top:{835 - 52 * (j // 5)}px;background:{DOTS[j % 3]}"></div>'
        for j in range(Q))
    t_stuck = tm.at(0, .42)          # "…aur tum atak gaye"
    return {
        "title": ["LOAD", "*BALANCER*"], "size": 104, "chip": "INTERVIEW KA #1 SAWAAL",
        "ping": {"x": 70, "y": 700, "scale": .58},
        "html": f"""<div id="hsrv"><div class="nm">SERVER</div><div class="cpu"><i></i></div><div class="pct">CPU 100%</div></div>
{piles}
<div id="hin"></div>""",
        "css": f"""
#hsrv {{ position:absolute; left:620px; top:700px; width:300px; height:250px; border-radius:30px; background:#3A1220;
  border:6px solid {T['red']}; box-shadow:0 0 80px rgba(244,63,94,.55); }}
#hsrv .nm {{ position:absolute; top:34px; width:100%; text-align:center; font-size:46px; font-weight:700; color:#FDA4AF; letter-spacing:.06em; }}
#hsrv .cpu {{ position:absolute; left:34px; right:34px; top:118px; height:30px; border-radius:15px; background:rgba(255,255,255,.12); overflow:hidden; }}
#hsrv .cpu i {{ position:absolute; left:0; top:0; bottom:0; width:100%; background:{T['red']}; transform-origin:0 50%; }}
#hsrv .pct {{ position:absolute; top:168px; width:100%; text-align:center; font-size:38px; font-weight:700; color:{T['red']}; }}
.hq {{ position:absolute; width:{DOT}px; height:{DOT}px; border-radius:50%; box-shadow:0 0 14px rgba(238,242,247,.3); }}
""",
        "js": f"""
P.face(0, "q", E[0] - .7);                                  // confused from frame 0
tl.fromTo("#hsrv .cpu i", {{ scaleX: .82 }}, {{ scaleX: 1, duration: .5, ease: "power2.out" }}, 0)
  .to("#hsrv", {{ x: 7, duration: .05, yoyo: true, repeat: 11 }}, .15)
  .to("#hsrv", {{ boxShadow: "0 0 130px rgba(244,63,94,.85)", duration: .35, yoyo: true, repeat: 5 }}, 0)
  .to("#hsrv", {{ x: 7, duration: .05, yoyo: true, repeat: 11 }}, {t_stuck:.3f});
document.querySelectorAll(".hq").forEach((el, j) => {{
  tl.fromTo(el, {{ x: -260 - 40 * j, opacity: j < 6 ? 1 : 0 }}, {{ x: 0, opacity: 1, duration: .5 + .07 * j, ease: "power2.out" }}, j < 6 ? 0 : .25 * j)
    .to(el, {{ y: -10, duration: .14, yoyo: true, repeat: 7, ease: "sine.inOut" }}, 1.2 + .05 * j);
}});
P.flick(.3); P.shake({t_stuck:.3f}); P.flick({t_stuck + .4:.3f});
""",
        "sfx": [(.15, "buzz"), (t_stuck, "buzz")] + [(.25 * j + .5 + .07 * j, "pop") for j in range(6, Q)],
    }


def stage(tm):
    at, S, E, V, D, PZ = tm.at, tm.S, tm.E, tm.V, tm.D, tm.PZ
    flights, sfx = [], []              # flights: [selector, counter, t0, flash]

    def fly(sel, k, t0, flash=True):
        flights.append([sel, k, round(t0, 3), flash])
        sfx.append((t0 + .86, "pop"))

    pool = [f"#f{j}" for j in range(18)]
    pi = [0]

    def req(k, t0, flash=True):
        fly(pool[pi[0] % len(pool)], k, t0, flash); pi[0] += 1

    # 4 · guard routes the queue
    for j, k in enumerate([0, 1, 2, 3, 0]):
        req(k, S[3] + 1.6 + j * .38)
    aha = tm.last_pause(3, .72)
    sfx.append((aha, "ding"))
    # 5 · website mapping
    for j, k in enumerate([2, 3]):
        req(k, at(4, .3) + j * .5)
    # 6 · round robin 1,2,3,4,1
    for j in range(5):
        fly(f"#rr{j}", j % 4, at(5, .3) + j * D[5] * .085)
    # 7 · least connections → counter 2 (index 1)
    lc_t = at(6, .62)
    fly("#lc0", 1, lc_t)
    sfx.append((lc_t + .9, "ding"))
    # 8 · health check
    down_t = S[7] + .2
    sfx.append((down_t, "buzz"))
    beats = [at(7, .28), at(7, .45)]
    for b in beats:
        sfx.append((b + .55, "tick"))
    hc_t = at(7, .62)
    sfx.append((hc_t, "ding"))
    for j, k in enumerate([0, 1, 3]):
        req(k, at(7, .74) + j * .35)
    # 9 · sticky session: user A → always Server 1
    st = [at(8, f) for f in (.18, .45, .72)]
    for t0 in st:
        sfx.append((t0 + .86, "pop"))
    sfx.append((st[0] + .9, "ding"))
    for j, k in enumerate([2, 3]):
        req(k, at(8, .3) + j * .3)
    # 10 · LB fails → standby takes over (swap)
    fail = at(9, .08)
    sfx.append((fail, "buzz"))
    sb, take = at(9, .45), at(9, .8)
    sfx.append((take + .5, "ding"))
    for j, k in enumerate([1, 3]):
        req(k, take + .7 + j * .3)

    counters = "\n".join(
        f'<div class="counter" id="c{k}" style="top:{y}px"><span class="lab a">Cashier {k+1}</span>'
        f'<span class="lab b">Server {k+1}</span><span class="down">DOWN</span>'
        f'<span class="load" id="ld{k}"><i class="n0">{[3, 1, 4, 2][k]}</i><i class="n1">{[3, 2, 4, 2][k]}</i></span></div>'
        for k, y in enumerate(CY))
    queue = "\n".join(
        f'<div class="dot q" id="q{j}" style="left:{CX - 60 - j*56}px;top:{CC[0] - DOT//2}px;background:{DOTS[j % 3]}"></div>' for j in range(8))
    dots = "\n".join(f'<div class="dot f" id="f{j}" style="background:{DOTS[j % 3]}"></div>' for j in range(18))
    rr = "\n".join(f'<div class="dot f" id="rr{j}" style="background:{T["cyan"]}">{j % 4 + 1}</div>' for j in range(5))
    lc = f'<div class="dot f" id="lc0" style="background:{T["body"]}"></div>'
    sticky = "\n".join(f'<div class="dot st" id="st{j}" style="background:{T["green"]}">A</div>' for j in range(3))
    beat_html = "\n".join(f'<div class="hb" id="hb{k}_{r}"></div>' for k in range(4) for r in range(2))

    js = f"""
const FLIGHTS = {json.dumps(flights)};
const CC = {json.dumps(CC)}, GCY = {GCY}, XG = {X_GUARD}, XIN = {X_IN}, XOUT = {X_OUT};
const glowOK = "0 0 60px rgba(34,197,94,.6)", glowCy = "0 0 36px rgba(56,189,248,.22)";
const DEAD = new Set();                        // counters currently down (never flash green)
function flash(k, t) {{
  tl.to("#c" + k, {{ borderColor: TOK.green, boxShadow: glowOK, scale: 1.04, duration: .1 }}, t)
    .to("#c" + k, {{ borderColor: TOK.cyan, boxShadow: glowCy, scale: 1, duration: .3 }}, t + .2);
}}
FLIGHTS.forEach(([sel, k, t0, fl]) => {{        // request → guard → counter k (flashes green = served)
  tl.set(sel, {{ x: 0, y: 0, opacity: 1, scale: 1 }}, t0)
    .to(sel, {{ x: XG, duration: .38, ease: "power1.in" }}, t0)
    .to(sel, {{ x: XIN, y: CC[k] - GCY, duration: .48, ease: "power2.out" }}, t0 + .38)
    .to(sel, {{ x: XOUT, scale: .3, opacity: 0, duration: .2 }}, t0 + .86);
  if (fl) flash(k, t0 + .86);
}});

// 2 · one cashier, queue grows — camera starts pushed in on the single counter
tl.set("#sbox", {{ scale: 1.06, x: -30, y: -10, transformOrigin: "50% 50%" }}, 0);
["#c1", "#c2", "#c3"].forEach(id => tl.set(id, {{ opacity: 0 }}, 0));
tl.set("#guard", {{ opacity: 0 }}, 0).set(".dot.q", {{ opacity: 0 }}, 0);
tl.from("#c0", {{ x: 220, opacity: 0, duration: .45, ease: "power3.out" }}, S[1] + .05);
tl.to(".dot.q", {{ opacity: 1, duration: .15, stagger: D[1] / 12 }}, S[1] + .4)
  .from(".dot.q", {{ scale: 0, duration: .25, stagger: D[1] / 12, ease: "back.out(3)" }}, S[1] + .4)
  .to("#c0", {{ borderColor: TOK.red, boxShadow: "0 0 50px rgba(244,63,94,.45)", duration: .3 }}, at(1, .7))
  .to("#c0", {{ x: 6, duration: .05, yoyo: true, repeat: 7 }}, at(1, .72));
// 3 · more cashiers (camera pulls back), confusion
cam("#sbox", S[2], {{ scale: 1, x: 0, y: 0 }}, .8);
tl.to("#c0", {{ borderColor: TOK.cyan, boxShadow: glowCy, duration: .3 }}, S[2] + .1)
  .to(["#c1", "#c2", "#c3"], {{ opacity: 1, duration: .25, stagger: .2 }}, S[2] + .15)
  .from(["#c1", "#c2", "#c3"], {{ x: 220, duration: .4, stagger: .2, ease: "power3.out" }}, S[2] + .15);
tl.to("#qmarks", {{ opacity: 1, duration: .25 }}, at(2, .55))
  .from("#qmarks", {{ y: 20, duration: .3, ease: "back.out(3)" }}, at(2, .55))
  .to(".dot.q", {{ y: -14, duration: .16, yoyo: true, repeat: 5, stagger: .04 }}, at(2, .55))
  .to("#qmarks", {{ opacity: 0, duration: .25 }}, E[2] - .3);
P.face(at(2, .55), "q", 1.4); P.flick(at(2, .58));

// 4 · guard appears (camera nudges toward it), queue spreads, customers routed
cam("#sbox", S[3], {{ scale: 1.04, x: 0, y: -8 }}, 1.0);
tl.to("#guard", {{ opacity: 1, duration: .25 }}, S[3] + .05)
  .from("#guard", {{ scale: 0, duration: .5, ease: "back.out(2.5)" }}, S[3] + .05);
P.hop(S[3] + .2);
document.querySelectorAll(".dot.q").forEach((el, j) => {{
  const k = j % 4;
  tl.to(el, {{ x: j * 56, y: CC[k] - CC[0], duration: .45, ease: "power2.inOut" }}, S[3] + .55 + j * .06)
    .to(el, {{ x: 110 + j * 56, scale: .3, opacity: 0, duration: .3 }}, S[3] + 1.05 + j * .06);
}});
const AHA = {aha:.3f};
tl.to("#guard", {{ boxShadow: "0 0 100px rgba(34,197,94,.75)", borderColor: TOK.green, scale: 1.06, duration: .2 }}, AHA)
  .to("#guard", {{ boxShadow: "0 0 60px rgba(56,189,248,.45)", borderColor: TOK.cyan, scale: 1, duration: .3 }}, E[3] - .1);
P.glow(AHA, TOK.green, 1.0); P.face(AHA, "ok", .9);
cam("#sbox", E[3] - .4, {{ scale: 1, x: 0, y: 0 }}, .6);

// 5 · relabel bank → website
tl.to(".counter .lab.a", {{ opacity: 0, duration: .25 }}, S[4] + .15)
  .to(".counter .lab.b", {{ opacity: 1, duration: .25, stagger: .12 }}, S[4] + .25)
  .to("#guard .lab.a", {{ opacity: 0, duration: .2 }}, at(4, .72))
  .to("#guard .lab.b", {{ opacity: 1, duration: .25 }}, at(4, .74))
  .from("#guard .lab.b", {{ scale: .4, duration: .35, ease: "back.out(3)" }}, at(4, .74))
  .to("#reqlab", {{ opacity: 1, duration: .25 }}, at(4, .35))
  .to("#reqlab", {{ opacity: 0, duration: .2 }}, E[4] - .2);
P.flick(S[4] + .3);

// 6 · round robin — order badges light up 1→2→3→4
cam("#sbox", S[5], {{ scale: 1.03, x: -5, y: -5 }}, 1.4);
P.flick(at(5, .3));

// 7 · least connections — camera onto the counters, loads shown, emptiest wins
cam("#sbox", S[6], {{ scale: 1.06, x: -30, y: -12 }}, 1.0);
tl.to(".counter .load", {{ opacity: 1, duration: .25, stagger: .1 }}, S[6] + .15)
  .from(".counter .load", {{ scale: 0, duration: .35, stagger: .1, ease: "back.out(3)" }}, S[6] + .15)
  .to("#ld2", {{ borderColor: TOK.red, duration: .2 }}, at(6, .15))
  .to("#ld2", {{ scale: 1.25, duration: .18, yoyo: true, repeat: 3 }}, at(6, .15))
  .to("#ld1", {{ borderColor: TOK.green, duration: .2 }}, at(6, .55))
  .to("#ld1 .n0", {{ opacity: 0, duration: .15 }}, {lc_t + .86:.3f}).to("#ld1 .n1", {{ opacity: 1, duration: .15 }}, {lc_t + .86:.3f})
  .to(".counter .load", {{ opacity: 0, duration: .25 }}, E[6] - .25);
P.flick(at(6, .55));
cam("#sbox", E[6] - .5, {{ scale: 1, x: 0, y: 0 }}, .5);

// 8 · health check — server 3 dies (camera onto it), heartbeats, traffic skips it
const DOWN_T = {down_t:.3f};
cam("#sbox", DOWN_T, {{ scale: 1.06, x: -30, y: -15 }}, .7);
tl.to("#c2", {{ borderColor: TOK.red, backgroundColor: "#3A1220", boxShadow: "0 0 50px rgba(244,63,94,.5)", duration: .25 }}, DOWN_T)
  .to("#c2 .lab.b", {{ color: "#FDA4AF", duration: .25 }}, DOWN_T)
  .to("#c2 .down", {{ opacity: 1, duration: .2 }}, DOWN_T)
  .from("#c2 .down", {{ scale: 2.2, duration: .3, ease: "back.out(3)" }}, DOWN_T)
  .to("#c2", {{ x: 10, duration: .05, yoyo: true, repeat: 9 }}, DOWN_T + .05);
P.face(DOWN_T, "x", 1.6); P.shake(DOWN_T + .05); P.flick(DOWN_T + .1);
cam("#sbox", {beats[0] - .3:.3f}, {{ scale: 1, x: 0, y: 0 }}, .6);
{json.dumps(beats)}.forEach((t0, r) => {{
  for (let k = 0; k < 4; k++) {{
    const id = "#hb" + k + "_" + r;
    tl.set(id, {{ x: 0, y: 0, opacity: 1, scale: 1 }}, t0)
      .to(id, {{ x: {CX - 24 - (GCX - 18)}, y: CC[k] - GCY, duration: .55, ease: "power1.inOut" }}, t0)
      .to(id, {{ opacity: 0, scale: 1.8, duration: .2 }}, t0 + .55);
    if (k !== 2) flash(k, t0 + .55);
    else tl.to("#c2", {{ x: 8, duration: .05, yoyo: true, repeat: 5 }}, t0 + .55);
  }}
}});
tl.to("#hc", {{ opacity: 1, duration: .25 }}, {hc_t:.3f}).from("#hc", {{ scale: .5, duration: .4, ease: "back.out(3)" }}, {hc_t:.3f});
P.glow({hc_t:.3f}, TOK.green, 1.2); P.face({hc_t:.3f}, "ok", 1.0);

// 9 · sticky session — new diagram: user A is pinned to Server 1
tl.to("#hc", {{ opacity: 0, duration: .2 }}, S[8])
  .to("#c2", {{ borderColor: TOK.cyan, backgroundColor: TOK.panel, boxShadow: glowCy, duration: .3 }}, S[8] + .1)
  .to("#c2 .lab.b", {{ color: TOK.cyan, duration: .3 }}, S[8] + .1)
  .to("#c2 .down", {{ opacity: 0, duration: .2 }}, S[8] + .1)
  .to("#userA", {{ opacity: 1, duration: .3 }}, S[8] + .1)
  .from("#userA", {{ x: -120, duration: .45, ease: "back.out(2)" }}, S[8] + .1)
  .to("#pin", {{ opacity: 1, duration: .2 }}, {st[0] + .86:.3f})
  .fromTo("#pin path", {{ strokeDashoffset: 900 }}, {{ strokeDashoffset: 0, duration: .6, ease: "power2.out" }}, {st[0] + .86:.3f})
  .to("#stTag", {{ opacity: 1, duration: .2 }}, {st[0] + .86:.3f})
  .from("#stTag", {{ scale: 0, duration: .35, ease: "back.out(3)" }}, {st[0] + .86:.3f})
  .to("#c0", {{ borderColor: TOK.green, boxShadow: glowOK, duration: .3 }}, {st[0] + .9:.3f});
{json.dumps(st)}.forEach((t0, j) => {{      // user A → guard → always Server 1
  const id = "#st" + j;
  tl.set(id, {{ x: 0, y: 0, opacity: 1, scale: 1 }}, t0)
    .to(id, {{ x: {GCX - (34 + 55)}, y: {GCY - 153}, duration: .38, ease: "power1.in" }}, t0)
    .to(id, {{ x: {X_IN - 70 - (34 + 55 - DOT // 2)}, y: {CC[0] - 153}, duration: .48, ease: "power2.out" }}, t0 + .38)
    .to(id, {{ x: {X_OUT - 70 - (34 + 55 - DOT // 2)}, scale: .3, opacity: 0, duration: .2 }}, t0 + .86);
  flash(0, t0 + .86);
}});
cam("#sbox", S[8] + .2, {{ scale: 1.04, x: 0, y: -10 }}, 1.2);
P.flick(at(8, .75));
tl.to("#userA, #pin, #stTag", {{ opacity: 0, duration: .25 }}, E[8] - .3)
  .to("#c0", {{ borderColor: TOK.cyan, boxShadow: glowCy, duration: .3 }}, E[8] - .3);

// 10 · the LB itself fails → standby swaps in
const FAIL = {fail:.3f}, SB = {sb:.3f}, TAKE = {take:.3f};
cam("#sbox", S[9], {{ scale: 1.05, x: -15, y: -10 }}, 1.0);
tl.to("#guard", {{ x: 12, duration: .05, yoyo: true, repeat: 9 }}, FAIL)
  .to("#guard", {{ borderColor: TOK.red, boxShadow: "0 0 70px rgba(244,63,94,.6)", duration: .2 }}, FAIL)
  .to("#guard .lab.b", {{ color: TOK.red, duration: .2 }}, FAIL);
P.face(FAIL, "x", 1.4); P.shake(FAIL + .05);
tl.to("#guard2", {{ opacity: 1, duration: .25 }}, SB)
  .fromTo("#guard2", {{ scale: .3 }}, {{ scale: {SB_S}, duration: .45, ease: "back.out(2)" }}, SB)
  .to("#tagStandby", {{ opacity: 1, duration: .2 }}, SB + .2)
  // swap: dead LB drops into the standby slot, LB2 rises into the active slot
  .to("#tagStandby", {{ opacity: 0, duration: .15 }}, TAKE - .1)
  .to("#guard", {{ y: {SB_Y - GY0}, scale: {SB_S}, transformOrigin: "50% 0", opacity: .45, duration: .6, ease: "power3.inOut" }}, TAKE)
  .to("#guard2", {{ y: {GY0 - SB_Y}, scale: 1, borderColor: TOK.green, boxShadow: "0 0 80px rgba(34,197,94,.6)", duration: .6, ease: "power3.inOut" }}, TAKE)
  .to("#guard2 .lab", {{ color: TOK.green, duration: .3 }}, TAKE)
  .to("#tagActive", {{ opacity: 1, duration: .2 }}, TAKE + .5)
  .from("#tagActive", {{ y: 20, duration: .3, ease: "back.out(3)" }}, TAKE + .5);
P.glow(TAKE + .5, TOK.green, 1.0); P.face(TAKE + .5, "ok", 1.0);
cam("#sbox", TAKE + .2, {{ scale: 1, x: 0, y: 0 }}, .8);
"""

    css = f"""
#sbox {{ position:absolute; left:0; top:{SY}px; width:1080px; height:{rk.LAYOUT['stage_h']}px; transform-origin:50% 50%; }}
.counter {{ position:absolute; left:{CX}px; width:{CW}px; height:{CH}px; border-radius:30px; background:{T['panel']};
  border:5px solid {T['cyan']}; box-shadow:0 0 36px rgba(56,189,248,.22); }}
.counter .lab {{ position:absolute; inset:0; display:flex; align-items:center; justify-content:center; font-size:52px; font-weight:700; }}
.counter .lab.b {{ opacity:0; color:{T['cyan']}; }}
.counter .down {{ position:absolute; right:-16px; top:-26px; background:{T['red']}; color:#fff; font-size:30px; font-weight:700;
  letter-spacing:.06em; padding:5px 16px; border-radius:10px; opacity:0; }}
.counter .load {{ position:absolute; left:-38px; top:50%; margin-top:-36px; width:72px; height:72px; border-radius:50%; opacity:0;
  background:{T['navy900']}; border:5px solid {T['ear']}; font-size:40px; font-weight:700; color:{T['body']}; }}
.counter .load i {{ position:absolute; inset:0; display:flex; align-items:center; justify-content:center; font-style:normal; }}
.counter .load .n1 {{ opacity:0; }}
.dot {{ position:absolute; width:{DOT}px; height:{DOT}px; border-radius:50%; box-shadow:0 0 16px rgba(238,242,247,.25);
  display:flex; align-items:center; justify-content:center; font-size:28px; font-weight:700; color:{T['navy900']}; }}
.dot.f {{ left:-70px; top:{GCY - DOT // 2}px; opacity:0; }}
.guard {{ position:absolute; left:{GX0}px; top:{GY0}px; width:{GS}px; height:{GS}px; border-radius:50%;
  background:{T['screen']}; border:7px solid {T['cyan']}; box-shadow:0 0 60px rgba(56,189,248,.45); transform-origin:50% 50%; }}
#guard2 {{ top:{SB_Y}px; opacity:0; border-color:{T['ear']}; box-shadow:none; transform-origin:50% 0; }}
#guard {{ z-index:2; }}
.guard .lab {{ position:absolute; inset:0; display:flex; align-items:center; justify-content:center; font-weight:700; color:{T['cyan']}; }}
.guard .lab.a {{ font-size:54px; letter-spacing:.04em; }}
#guard .lab.b {{ opacity:0; font-size:104px; }}
#guard2 .lab {{ color:{T['ear']}; font-size:88px; }}
.gtag {{ position:absolute; left:{GCX - 110}px; width:220px; text-align:center; top:{GY0 - 54}px; opacity:0;
  font-size:30px; font-weight:700; letter-spacing:.1em; color:{T['navy900']}; background:{T['green']}; padding:6px 0; border-radius:12px; }}
.gtag.sb {{ top:{SB_Y + int(GS * SB_S / 2) - 22}px; left:{GCX + int(GS * SB_S / 2) + 14}px; width:180px; background:{T['ear']}; }}
#stTag {{ position:absolute; left:{CX - 28}px; top:{CY[0] - 30}px; width:60px; height:60px; border-radius:50%; opacity:0; z-index:3;
  background:{T['green']}; color:{T['navy900']}; font-size:34px; font-weight:700; display:flex; align-items:center; justify-content:center; }}
#userA {{ position:absolute; left:34px; top:20px; width:110px; opacity:0; text-align:center; }}
#sbox .dot.st {{ left:{34 + 55 - DOT // 2}px; top:130px; opacity:0; }}
#userA svg {{ width:100px; height:100px; }}
#userA b {{ display:block; font-size:30px; color:{T['green']}; }}
#pin {{ position:absolute; left:0; top:0; width:1080px; height:{rk.LAYOUT['stage_h']}px; opacity:0; overflow:visible; }}
#pin path {{ stroke-dasharray:14 12; stroke-dashoffset:900; }}
.hb {{ position:absolute; left:{GCX - 18}px; top:{GCY - 18}px; width:36px; height:36px; border-radius:50%;
  border:6px solid {T['cyan']}; opacity:0; }}
#qmarks {{ position:absolute; left:70px; top:150px; font-size:110px; color:{T['cyan']}; opacity:0; letter-spacing:.1em; }}
#reqlab {{ position:absolute; left:{GX0 - 40}px; width:{GS + 80}px; text-align:center; top:{GY0 + GS + 30}px; font-size:38px; font-weight:700; color:{T['ear']}; opacity:0; }}
#reqlab i {{ display:inline-block; width:30px; height:30px; border-radius:50%; background:{T['cyan']}; vertical-align:-3px; }}
#hc {{ position:absolute; left:{GX0 - 30}px; width:{GS + 60}px; text-align:center; top:{GY0 + GS + 24}px; font-size:38px; font-weight:700; color:{T['green']}; opacity:0;
  border:4px solid {T['green']}; padding:10px 0; border-radius:16px; background:rgba(34,197,94,.1); }}
"""
    user_svg = (f'<svg viewBox="0 0 100 100"><circle cx="50" cy="32" r="20" fill="{T["green"]}"/>'
                f'<path d="M14 92 Q14 58 50 58 Q86 58 86 92 Z" fill="{T["green"]}"/></svg>')
    pin_path = f'M {GCX + GS // 2} {GCY} C {GCX + GS // 2 + 60} {GCY - 120}, {CX - 120} {CC[0]}, {CX - 6} {CC[0]}'
    html = f"""<div id="sbox">
<svg id="pin" viewBox="0 0 1080 {rk.LAYOUT['stage_h']}"><path d="{pin_path}" fill="none" stroke="{T['green']}" stroke-width="6" stroke-linecap="round"/></svg>
{counters}
{queue}
<div id="qmarks" class="disp">? ? ?</div>
<div id="guard2" class="guard"><span class="lab disp">LB2</span></div>
<div id="guard" class="guard"><span class="lab a">GUARD</span><span class="lab b disp">LB</span></div>
<div class="gtag" id="tagActive">ACTIVE</div>
<div class="gtag sb" id="tagStandby">STANDBY</div>
<div id="userA">{user_svg}<b>User A</b></div>
<div id="stTag">A</div>
{beat_html}
{dots}
{rr}
{lc}
{sticky}
<div id="reqlab"><i></i> = request</div>
<div id="hc">HEALTH CHECK {rk.ICONS['check']}</div>
</div>"""
    return {"id": "stage", "lines": (2, 10), "html": html, "css": css, "js": js, "sfx": sfx}


def recap(tm):
    ticks = [tm.at(10, f) - .15 for f in (.32, .58, .86)]
    return {
        "id": "recap", "lines": (11, 11),
        "html": "\n".join(
            f'<div class="rc" id="rc{k}"><span class="ck">{rk.ICONS["check"]}</span>{t}</div>'
            for k, t in enumerate(["Traffic baant-ta hai", "Down servers hataata hai", "System ko scale karta hai"])),
        "css": f"""
#recap .rc {{ position:absolute; left:90px; right:130px; height:140px; display:flex; align-items:center; gap:30px; padding:0 36px;
  font-size:50px; font-weight:700; border-radius:30px; background:{T['panel']}; border:5px solid {T['line']}; }}
#recap .ck {{ flex:none; width:80px; height:80px; border-radius:50%; background:{T['green']}; color:{T['navy900']};
  display:flex; align-items:center; justify-content:center; font-size:52px; }}
#rc0 {{ top:520px; }} #rc1 {{ top:700px; }} #rc2 {{ top:880px; }}
""",
        "js": f"""
tl.from("#recap .rc", {{ x: -80, opacity: 0, duration: .4, stagger: .12, ease: "power3.out" }}, S[10] + .05);
tl.set("#recap .ck", {{ background: TOK.line, color: TOK.line }}, 0);
{json.dumps(ticks)}.forEach((t, k) => {{     // each point ticks green as it is said
  tl.to("#rc" + k + " .ck", {{ background: TOK.green, color: TOK.navy900, duration: .2 }}, t)
    .fromTo("#rc" + k + " .ck", {{ scale: .5 }}, {{ scale: 1, duration: .35, ease: "back.out(3)" }}, t)
    .to("#rc" + k, {{ borderColor: TOK.green, scale: 1.03, duration: .2 }}, t)
    .to("#rc" + k, {{ scale: 1, duration: .25 }}, t + .25);
}});
P.face({ticks[0]:.3f}, "ok", {tm.E[10] - ticks[0] - .1:.3f}); P.glow({ticks[2]:.3f}, TOK.green, .8);
""",
        "sfx": [(t, "ding") for t in ticks],
    }


REEL = {
    "title": "Load Balancer in 1 minute",
    "hook": hook,
    "cta": {"save": "SAVE KAR LO", "sub": "Roz 1 System Design concept", "next": "Next: *Caching*", "follow_at": .5},
}


def build(voice=None, target=TARGET, out="index.html", prefix=""):
    return rk.build(ROOT, reel=REEL, lines=LINES, scenes=[stage, recap], voice_dir=voice or VOICE,
                    target=target, out_name=out, prefix=prefix, defaults=[5.0] * len(LINES))


if __name__ == "__main__":
    rk.cli(build)
