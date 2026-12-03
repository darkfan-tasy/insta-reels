#!/usr/bin/env python3
"""Reel 02 — Caching in 1 minute (ghar ka fridge vs sabzi mandi). Built on template/reelkit.py.

  bash make_voice_aman.sh                             -> Parler "Aman" energetic takes A/C per line
  python3 ../template/pick_takes.py "…"               -> copy picks into voice/aman-energetic/
  python3 build.py                                    -> index.html (render source)
  python3 build.py --preview voice/aman-energetic     -> preview/reel-aman-energetic.html
  npx --yes hyperframes@0.8.162 render --fps=30 --quality=high --output=out/reel02.mp4
"""
import json, pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parent / "template"))
sys.path.insert(0, str(ROOT))
import reelkit as rk  # noqa: E402
from script import SCRIPT  # noqa: E402

TARGET = None
# v2 pacing (review 16 Oct): keep real sentence breaks and give each concept a beat before the scene changes.
rk.PAUSE_KEEP = 0.21   # kit default 0.14 squashed sentence boundaries (L1 0.47 s -> 0.14 s) and made lines sound rushed
rk.GAP = 0.30          # kit default 0.14: scenes switched 0.14 s after the last word
VOICE = "voice/aman-energetic"
LINES = [{k: v for k, v in s.items() if k in ("caption", "title")} for s in SCRIPT]
T = rk.T
SY = rk.LAYOUT["stage_y"]

# ───────────── stage geometry (stage-box coords: x 0..1080, y 0..650) ─────────────
UX, UY = 120, 300                     # home / app centre (request dots start here)
FX, FY, FW, FH = 280, 64, 280, 500    # fridge / cache box
FCX = FX + FW // 2
SLOT_Y = [FY + 90 + k * 98 for k in range(4)]   # slot tops (inside fridge, absolute in stage)
SLOT_H = 82
MX, MY, MS = 650, 170, 290            # mandi / database box (left, top, size)
MCX, MCY = MX + MS // 2, MY + MS // 2
DOT = 44
# relative dot targets (from the home centre)
PF = [FX + 40 - UX, SLOT_Y[0] + SLOT_H // 2 - UY]   # at the top shelf (left edge of the fridge)
PM = [MX + 30 - UX, MY + 90 - UY]     # at the mandi's left edge, under the awning (keeps the name readable)
ITEMS = ["Doodh", "Dahi", "Paneer", "Anda"]


def hook(tm):
    """Line 1 — mid-chaos: the database is drowning in requests, everything slow."""
    Q = 9
    piles = "\n".join(
        f'<div class="hq" id="hq{j}" style="left:{560 - 52 * (j % 5) - 26 * (j // 5)}px;top:{835 - 52 * (j // 5)}px;'
        f'background:{[T["cyan"], T["body"], T["ear"]][j % 3]}"></div>' for j in range(Q))
    t_stuck = tm.at(0, .42)
    return {
        "title": ["*CACHING*"], "size": 104, "chip": "INTERVIEW KA #1 SAWAAL",
        "ping": {"x": 70, "y": 700, "scale": .58},
        "html": f"""<div id="hdb"><div class="nm">DATABASE</div><div class="cpu"><i></i></div><div class="pct">SLOW · 2.4 s</div></div>
{piles}""",
        "css": f"""
#hdb {{ position:absolute; left:620px; top:700px; width:300px; height:250px; border-radius:30px; background:#3A1220;
  border:6px solid {T['red']}; box-shadow:0 0 80px rgba(244,63,94,.55); }}
#hdb .nm {{ position:absolute; top:34px; width:100%; text-align:center; font-size:44px; font-weight:700; color:#FDA4AF; letter-spacing:.04em; }}
#hdb .cpu {{ position:absolute; left:34px; right:34px; top:118px; height:30px; border-radius:15px; background:rgba(255,255,255,.12); overflow:hidden; }}
#hdb .cpu i {{ position:absolute; left:0; top:0; bottom:0; width:100%; background:{T['red']}; transform-origin:0 50%; }}
#hdb .pct {{ position:absolute; top:168px; width:100%; text-align:center; font-size:38px; font-weight:700; color:{T['red']}; }}
.hq {{ position:absolute; width:{DOT}px; height:{DOT}px; border-radius:50%; box-shadow:0 0 14px rgba(238,242,247,.3); }}
""",
        "js": f"""
P.face(0, "q", E[0] - .7);
tl.fromTo("#hdb .cpu i", {{ scaleX: .8 }}, {{ scaleX: 1, duration: .5, ease: "power2.out" }}, 0)
  .to("#hdb", {{ x: 7, duration: .05, yoyo: true, repeat: 11 }}, .15)
  .to("#hdb", {{ boxShadow: "0 0 130px rgba(244,63,94,.85)", duration: .35, yoyo: true, repeat: 5 }}, 0)
  .to("#hdb", {{ x: 7, duration: .05, yoyo: true, repeat: 11 }}, {t_stuck:.3f});
document.querySelectorAll(".hq").forEach((el, j) => {{
  tl.fromTo(el, {{ x: -260 - 40 * j, opacity: j < 6 ? 1 : 0 }}, {{ x: 0, opacity: 1, duration: .5 + .07 * j, ease: "power2.out" }}, j < 6 ? 0 : .25 * j)
    .to(el, {{ y: -10, duration: .14, yoyo: true, repeat: 7, ease: "sine.inOut" }}, 1.2 + .05 * j);
}});
P.flick(.3); P.shake({t_stuck:.3f}); P.flick({t_stuck + .4:.3f});
""",
        "sfx": [(.15, "buzz"), (t_stuck, "buzz")] + [(.25 * j + .5 + .07 * j, "pop") for j in range(6, Q)],
    }


def stage(tm):
    at, S, E, D = tm.at, tm.S, tm.E, tm.D
    sfx = []
    K = {}                                   # key times handed to JS

    # 2 · mandi trips (slow), then faster, then "thak gaye na?"
    K["trip2"] = [at(1, .36)]
    K["trip3"] = [at(1, .6), at(1, .68), at(1, .76)]
    K["tired"] = at(1, .91)
    sfx += [(K["trip2"][0] + 1.1, "pop"), (K["tired"], "buzz")]
    # 3 · fridge arrives
    K["fridge"] = S[2] + .2
    K["aha"] = tm.last_pause(2, .75)
    sfx += [(K["fridge"] + .2, "whoosh"), (K["aha"], "ding")]
    # 4 · relabel
    K["map"] = [S[3] + .15, at(3, .2), at(3, .33), at(3, .84)]
    K["redis"] = at(3, .47)
    # 5 · hit, then miss -> database -> fill cache
    K["hit"] = at(4, .27) - .45
    K["miss"] = at(4, .55) - .45
    K["missdb"] = round(at(4, .75) - at(4, .55), 3)
    K["missback"] = round(at(4, .9) - at(4, .75), 3)
    sfx += [(K["hit"] + .45, "ding"), (K["miss"] + .45, "buzz"), (at(4, .75), "pop"), (at(4, .9), "pop")]
    # 6 · cache-aside read flow: chips on "pehle cache" / "miss pe database" / "cache mein save"
    K["steps"] = [at(5, .5), at(5, .6), at(5, .82)]
    K["ca"] = K["steps"][0] - .45
    sfx += [(t, "tick") for t in K["steps"]]
    # 7 · TTL on the items that change (Doodh, Dahi)
    K["ttl"] = S[6] + .15
    K["expire"] = at(6, .19)
    K["ttlok"] = tm.last_pause(6, .82)
    sfx += [(K["expire"], "buzz"), (K["ttlok"], "ding")]
    # 8 · LRU
    K["full"] = at(7, .05)
    K["lru"] = S[7] + .1
    K["evict"] = at(7, .6)
    K["lured"] = at(7, .45)
    K["lruok"] = at(7, .7)
    sfx += [(K["full"], "buzz"), (K["evict"], "whoosh"), (K["evict"] + .7, "pop"), (K["lruok"], "ding")]
    # 9 · problem: price changes in the DB, cache still has 55
    K["price"] = at(8, .25)
    K["stale"] = at(8, .5)
    K["staletag"] = at(8, .66)
    sfx += [(K["price"], "tick"), (K["stale"], "buzz")]
    # 10 · solution: invalidate on update, next request reads fresh
    K["inval"] = at(9, .55)
    K["fresh"] = at(9, .71)
    sfx += [(K["inval"], "ding"), (K["fresh"] + .4, "buzz"), (K["fresh"] + .9, "pop"), (K["fresh"] + 1.4, "ding")]
    K = {k: ([round(x, 3) for x in v] if isinstance(v, list) else round(v, 3)) for k, v in K.items()}

    slots = "\n".join(
        f'<div class="slot" id="s{k}" style="top:{y - FY}px"><div class="it" id="it{k}"><b>{n}</b>'
        f'<span class="pr" id="pr{k}"></span><span class="lu" id="lu{k}"></span>'
        f'<span class="tt"><i id="tt{k}"></i></span></div></div>'
        for k, (y, n) in enumerate(zip(SLOT_Y, ITEMS)))
    user_svg = (f'<svg viewBox="0 0 100 100"><circle cx="50" cy="32" r="20" fill="{T["green"]}"/>'
                f'<path d="M14 92 Q14 58 50 58 Q86 58 86 92 Z" fill="{T["green"]}"/></svg>')
    html = f"""<div id="sbox">
<div id="home">{user_svg}<b class="la">Ghar</b><b class="lb">App</b></div>
<div id="fridge"><div class="hd"><span class="la">FRIDGE</span><span class="lb">CACHE</span></div>{slots}
  <div class="tag" id="tHit">HIT</div><div class="tag red" id="tMiss">MISS</div><div class="tag red" id="tFull">FULL</div></div>
<div id="redis">Redis · RAM</div>
<div id="mandi"><div class="awn"></div><div class="nm"><span class="la">MANDI</span><span class="lb">DATABASE</span></div>
  <div id="mprice">Doodh <span class="p0">₹55</span><span class="p1">₹60</span></div></div>
<div id="clock">20 min</div>
<div id="trips">Trip #<span class="n">1</span></div>
<div class="spd" id="spdF">~1 ms</div><div class="spd slow" id="spdM">~50 ms</div>
<div class="step" id="st0"><i>1</i>Cache?</div><div class="step" id="st1"><i>2</i>Miss → DB</div><div class="step" id="st2"><i>3</i>Cache mein save</div>
<div class="chip" id="cTTL">TTL {rk.ICONS['check']}</div>
<div class="chip" id="cLRU">LRU eviction</div>
<div class="chip red" id="cStale">STALE</div>
<div class="chip" id="cInv">INVALIDATE {rk.ICONS['check']}</div>
<div class="new" id="butter"><b>Butter</b></div>
<div class="dot" id="d0"></div><div class="dot" id="d1"></div><div class="dot" id="d2"></div><div class="dot" id="d3"></div>
</div>"""

    css = f"""
#sbox {{ position:absolute; left:0; top:{SY}px; width:1080px; height:{rk.LAYOUT['stage_h']}px; transform-origin:50% 50%; }}
#home {{ position:absolute; left:{UX - 70}px; top:{UY - 80}px; width:140px; text-align:center; }}
#home svg {{ width:120px; height:120px; }}
#home b {{ display:block; font-size:40px; color:{T['green']}; }}
.lb {{ display:none; }}
#home .lb, #fridge .hd .lb, #mandi .nm .lb {{ display:block; opacity:0; position:absolute; left:0; right:0; }}
#home {{ height:200px; }} #home b {{ position:absolute; left:0; right:0; top:130px; }}
#fridge {{ position:absolute; left:{FX}px; top:{FY}px; width:{FW}px; height:{FH}px; border-radius:30px; background:{T['panel']};
  border:6px solid {T['cyan']}; box-shadow:0 0 40px rgba(56,189,248,.25); }}
#fridge .hd {{ position:absolute; left:0; right:0; top:18px; height:56px; text-align:center; font-size:44px; font-weight:700; color:{T['cyan']}; letter-spacing:.06em; }}
#fridge .hd span {{ position:absolute; left:0; right:0; }}
.slot {{ position:absolute; left:18px; right:18px; height:{SLOT_H}px; border-radius:16px; border:3px dashed {T['line']}; }}
.slot .it {{ position:absolute; inset:-3px; border-radius:16px; background:{T['navy700']}; border:3px solid {T['ear']}; opacity:0;
  display:flex; align-items:center; padding:0 18px; }}
.slot .it b {{ font-size:37px; color:{T['body']}; }}
.slot .pr {{ margin-left:auto; font-size:34px; font-weight:700; color:{T['ear']}; }}
.slot .lu {{ position:absolute; right:12px; top:22px; font-size:28px; font-weight:700; color:{T['cyan']}; opacity:0; white-space:nowrap; background:{T['navy700']}; padding-left:10px; }}
.slot .tt {{ position:absolute; left:14px; right:14px; bottom:8px; height:8px; border-radius:4px; background:rgba(255,255,255,.1); opacity:0; overflow:hidden; }}
.slot .tt i {{ position:absolute; inset:0; background:{T['cyan']}; transform-origin:0 50%; }}
.tag {{ position:absolute; left:50%; top:-34px; transform:translateX(-50%); padding:6px 22px; border-radius:12px; font-size:34px; font-weight:700;
  letter-spacing:.08em; background:{T['green']}; color:{T['navy900']}; opacity:0; }}
.tag.red {{ background:{T['red']}; color:#fff; }}
#redis {{ position:absolute; left:{FX}px; width:{FW}px; top:{FY + FH + 14}px; text-align:center; font-size:34px; font-weight:700; color:{T['cyan']}; opacity:0; }}
#mandi {{ position:absolute; left:{MX}px; top:{MY}px; width:{MS}px; height:{MS}px; border-radius:30px; background:{T['panel']};
  border:6px solid {T['ear']}; overflow:hidden; }}
#mandi .awn {{ position:absolute; left:0; right:0; top:0; height:70px;
  background:repeating-linear-gradient(90deg,{T['cyan']} 0 36px,{T['navy700']} 36px 72px); opacity:.85; }}
#mandi .nm {{ position:absolute; left:0; right:0; top:110px; height:60px; text-align:center; font-size:44px; font-weight:700; color:{T['body']}; letter-spacing:.04em; }}
#mandi .nm span {{ position:absolute; left:0; right:0; }}
#mprice {{ position:absolute; left:0; right:0; top:196px; text-align:center; font-size:40px; font-weight:700; color:{T['ear']}; opacity:0; }}
#mprice .p1 {{ display:none; color:{T['green']}; }}
#clock {{ position:absolute; left:{(UX + MCX) // 2 - 110}px; top:110px; width:220px; text-align:center; font-size:44px; font-weight:700;
  color:{T['red']}; border:4px solid {T['red']}; border-radius:18px; padding:6px 0; opacity:0; background:rgba(244,63,94,.1); }}
#trips {{ position:absolute; left:{UX - 90}px; top:{UY + 140}px; width:180px; text-align:center; font-size:36px; font-weight:700; color:{T['red']}; opacity:0; }}
.spd {{ position:absolute; top:{FY + FH + 14}px; width:220px; text-align:center; font-size:38px; font-weight:700; color:{T['green']}; opacity:0; }}
#spdF {{ left:{FCX - 110 + 170}px; top:{FY + FH - 50}px; }} #spdM {{ left:{MCX - 110}px; top:{MY + MS + 20}px; color:{T['ear']}; }}
.step {{ position:absolute; top:{FY + FH + 20}px; width:296px; height:66px; border-radius:16px; background:{T['panel']}; border:4px solid {T['line']};
  font-size:28px; font-weight:700; color:{T['ear']}; display:flex; align-items:center; gap:8px; padding:0 10px; opacity:0; white-space:nowrap; }}
.step i {{ font-style:normal; width:42px; height:42px; border-radius:50%; background:{T['line']}; color:{T['body']}; display:flex; align-items:center; justify-content:center; }}
#st0 {{ left:40px; }} #st1 {{ left:{40 + 304}px; }} #st2 {{ left:{40 + 608}px; }}
.chip {{ position:absolute; left:{MX}px; width:{MS}px; top:{MY + MS + 24}px; text-align:center; font-size:40px; font-weight:700; color:{T['green']};
  border:4px solid {T['green']}; border-radius:16px; padding:8px 0; background:rgba(34,197,94,.1); opacity:0; }}
.chip.red {{ color:{T['red']}; border-color:{T['red']}; background:rgba(244,63,94,.1); }}
#cStale {{ top:{MY + MS + 24}px; }} #cInv {{ top:{MY + MS + 24}px; }}
.new {{ position:absolute; left:{MX + 20}px; top:{MY - 100}px; width:{FW - 36}px; height:{SLOT_H}px; border-radius:16px; background:{T['navy700']};
  border:3px solid {T['green']}; display:flex; align-items:center; padding:0 18px; opacity:0; }}
.new b {{ font-size:40px; color:{T['body']}; }}
.dot {{ position:absolute; left:{UX - DOT // 2}px; top:{UY - DOT // 2}px; width:{DOT}px; height:{DOT}px; border-radius:50%;
  background:{T['cyan']}; box-shadow:0 0 18px rgba(56,189,248,.6); opacity:0; z-index:5; }}
"""

    js = f"""
const K = {json.dumps(K)};
const PF = {json.dumps(PF)}, PM = {json.dumps(PM)};
const glowOK = "0 0 70px rgba(34,197,94,.65)", glowCy = "0 0 40px rgba(56,189,248,.25)", glowRed = "0 0 60px rgba(244,63,94,.6)";
function trip(sel, pts, t0, durs) {{            // dot hops through pts (relative to home), then fades at home
  tl.set(sel, {{ x: 0, y: 0, opacity: 1, scale: 1 }}, t0);
  let t = t0;
  pts.forEach((p, j) => {{ tl.to(sel, {{ x: p[0], y: p[1], duration: durs[j], ease: "power1.inOut" }}, t); t += durs[j]; }});
  tl.to(sel, {{ opacity: 0, scale: .4, duration: .2 }}, t);
  return t;
}}
function pulse(sel, color, glow, t) {{
  tl.to(sel, {{ borderColor: color, boxShadow: glow, scale: 1.04, duration: .12 }}, t)
    .to(sel, {{ scale: 1, duration: .25 }}, t + .15);
}}
function tagIn(sel, t, hold) {{
  tl.to(sel, {{ opacity: 1, duration: .15 }}, t).fromTo(sel, {{ scale: .4 }}, {{ scale: 1, duration: .3, ease: "back.out(3)" }}, t)
    .to(sel, {{ opacity: 0, duration: .2 }}, t + hold);
}}
function fill(k, t) {{
  tl.to("#it" + k, {{ opacity: 1, duration: .2 }}, t).fromTo("#it" + k, {{ x: 120 }}, {{ x: 0, duration: .35, ease: "back.out(2)" }}, t);
}}

// initial state
tl.set("#fridge, #redis", {{ opacity: 0 }}, 0).set("#sbox", {{ scale: 1.05, x: 20, y: -10 }}, 0);

// 2 · har baar mandi jaoge? — slow trip with a 20-min badge, faster trips, counter climbs, "thak gaye na?"
tl.from("#home", {{ x: -160, opacity: 0, duration: .45, ease: "power3.out" }}, S[1] + .05)
  .from("#mandi", {{ x: 200, opacity: 0, duration: .45, ease: "power3.out" }}, S[1] + .2);
trip("#d0", [PM, [0, 0]], K.trip2[0], [1.1, 1.1]); pulse("#mandi", TOK.cyan, glowCy, K.trip2[0] + 1.1);
tagIn("#clock", K.trip2[0] + .2, 99);
K.trip3.forEach((t0, j) => trip("#d" + (j + 1), [PM, [0, 0]], t0, [.6, .6]));
tl.to("#trips", {{ opacity: 1, duration: .2 }}, K.trip3[0]);
["2", "3", "4"].forEach((n, j) => tl.set("#trips .n", {{ textContent: n }}, K.trip3[j] + .6));
cam("#sbox", K.trip3[0], {{ scale: 1, x: 0, y: 0 }}, .8);
tl.to("#home b", {{ color: TOK.red, duration: .3 }}, K.tired).to("#home svg", {{ x: 6, duration: .05, yoyo: true, repeat: 9 }}, K.tired);
P.face(K.tired, "x", 1.0); P.shake(K.tired);
tl.to("#trips, #clock", {{ opacity: 0, duration: .2 }}, E[1] - .25).to("#home b", {{ color: TOK.green, duration: .3 }}, E[1] - .2);

// 3 · fridge appears between home and mandi, stocked → Caching (green)
tl.to("#fridge", {{ opacity: 1, duration: .2 }}, K.fridge).from("#fridge", {{ scale: 0, duration: .5, ease: "back.out(2.2)" }}, K.fridge);
fill(0, K.fridge + .6); fill(1, K.fridge + .9);
tl.set("#pr0", {{ textContent: "₹55" }}, 0);
P.hop(K.fridge + .2);
tl.to("#fridge", {{ borderColor: TOK.green, boxShadow: glowOK, duration: .2 }}, K.aha)
  .to("#fridge", {{ borderColor: TOK.cyan, boxShadow: glowCy, duration: .4 }}, E[2] - .1);
P.glow(K.aha, TOK.green, 1.0); P.face(K.aha, "ok", .9);

// 4 · ghar → website relabel + speed
const RL = (a, b, t) => tl.to(a, {{ opacity: 0, duration: .2 }}, t).to(b, {{ opacity: 1, duration: .25 }}, t + .1)
                          .fromTo(b, {{ scale: .5 }}, {{ scale: 1, duration: .35, ease: "back.out(3)" }}, t + .1);
RL("#home .la", "#home .lb", K.map[0]);
RL("#mandi .nm .la", "#mandi .nm .lb", K.map[1]);
RL("#fridge .hd .la", "#fridge .hd .lb", K.map[2]);
tl.to("#mandi", {{ borderColor: TOK.cyan, duration: .3 }}, K.map[1]);
tagIn("#redis", K.redis, 99);
tl.to("#spdF", {{ opacity: 1, duration: .25 }}, K.map[3]).to("#spdM", {{ opacity: 1, duration: .25 }}, K.map[3] + .15)
  .to("#spdF, #spdM", {{ opacity: 0, duration: .25 }}, E[3] - .3);
P.flick(K.map[3]);

// 5 · hit (Doodh) then miss (Paneer → database → into the cache → back to the app)
cam("#sbox", S[4], {{ scale: 1.04, x: 10, y: -8 }}, 1.2);
trip("#d0", [PF, [0, 0]], K.hit, [.45, .35]);
pulse("#it0", TOK.green, glowOK, K.hit + .45); pulse("#fridge", TOK.green, glowOK, K.hit + .45);
tl.to("#fridge", {{ borderColor: TOK.cyan, boxShadow: glowCy, duration: .3 }}, K.hit + 1.1);
tagIn("#tHit", K.hit + .45, 1.0);
trip("#d1", [PF, PM, PF, [0, 0]], K.miss, [.45, K.missdb, K.missback, .4]);
pulse("#fridge", TOK.red, glowRed, K.miss + .45); tagIn("#tMiss", K.miss + .45, 1.0);
pulse("#mandi", TOK.cyan, glowCy, K.miss + .45 + K.missdb);
tl.to("#fridge", {{ borderColor: TOK.cyan, boxShadow: glowCy, duration: .3 }}, K.miss + 1.2);
fill(2, K.miss + .45 + K.missdb + K.missback);
P.face(K.miss + .45, "x", .8);
cam("#sbox", E[4] - .4, {{ scale: 1, x: 0, y: 0 }}, .6);

// 6 · cache-aside read flow: each step lights up as it is said, while a request (Anda) plays it out
tl.to("#redis", {{ opacity: 0, duration: .2 }}, S[5]).to(".step", {{ opacity: 1, duration: .25, stagger: .1 }}, S[5] + .1);
const STEPC = (k, t) => tl.to("#st" + k, {{ borderColor: TOK.cyan, color: TOK.body, duration: .15 }}, t)
  .to("#st" + k + " i", {{ background: TOK.cyan, color: TOK.navy900, duration: .15 }}, t)
  .fromTo("#st" + k, {{ scale: 1.08 }}, {{ scale: 1, duration: .3 }}, t);
const SA = K.steps;
tl.set("#d2", {{ x: 0, y: 0, opacity: 1, scale: 1 }}, K.ca)
  .to("#d2", {{ x: PF[0], y: PF[1], duration: .45, ease: "power1.inOut" }}, K.ca)
  .to("#d2", {{ x: PM[0], y: PM[1], duration: Math.max(.3, SA[1] - SA[0]), ease: "power1.inOut" }}, SA[0])
  .to("#d2", {{ x: PF[0], y: PF[1], duration: Math.max(.3, SA[2] - SA[1]), ease: "power1.inOut" }}, SA[1])
  .to("#d2", {{ x: 0, y: 0, duration: .4, ease: "power1.inOut" }}, SA[2] + .1)
  .to("#d2", {{ opacity: 0, scale: .4, duration: .2 }}, SA[2] + .5);
STEPC(0, SA[0]); STEPC(1, SA[1]); STEPC(2, SA[2]);
pulse("#fridge", TOK.red, glowRed, SA[0]);
tl.to("#fridge", {{ borderColor: TOK.cyan, boxShadow: glowCy, duration: .3 }}, SA[0] + .5);
fill(3, SA[2]);
tl.to("#st2", {{ borderColor: TOK.green, duration: .2 }}, SA[2] + .4).to("#st2 i", {{ background: TOK.green, duration: .2 }}, SA[2] + .4);
P.flick(SA[0]);
tl.to(".step", {{ opacity: 0, duration: .25 }}, E[5] - .3).to("#redis", {{ opacity: 1, duration: .25 }}, E[5] - .1);

// 7 · TTL — expiry only on data that changes (Doodh, Dahi); Doodh expires and leaves
cam("#sbox", S[6], {{ scale: 1.05, x: 60, y: 0 }}, 1.0);
tl.to("#s0 .tt, #s1 .tt", {{ opacity: 1, duration: .2 }}, K.ttl)
  .fromTo("#tt0", {{ scaleX: 1 }}, {{ scaleX: 0, duration: K.expire - K.ttl, ease: "none" }}, K.ttl)
  .fromTo("#tt1", {{ scaleX: 1 }}, {{ scaleX: .4, duration: E[6] - K.ttl - .4, ease: "none" }}, K.ttl)
  .to("#it0", {{ borderColor: TOK.red, backgroundColor: "#3A1220", duration: .2 }}, K.expire)
  .to("#it0", {{ x: 8, duration: .05, yoyo: true, repeat: 7 }}, K.expire)
  .to("#it0", {{ opacity: 0, x: 140, duration: .4 }}, K.expire + .6);
tagIn("#cTTL", K.ttlok, 99);
P.glow(K.ttlok, TOK.green, .9);
tl.to(".slot .tt", {{ opacity: 0, duration: .2 }}, E[6] - .3).to("#cTTL", {{ opacity: 0, duration: .2 }}, E[6] - .3);
cam("#sbox", E[6] - .5, {{ scale: 1, x: 0, y: 0 }}, .5);

// 8 · LRU — fridge full, Butter needs space → the item unused for the longest time (Dahi, 5 din) goes
tl.set("#it0", {{ x: 0, borderColor: TOK.ear, backgroundColor: TOK.navy700 }}, S[7] - .05);
fill(0, S[7]);
const LU = ["abhi", "5 din", "2 din", "1 din"];
LU.forEach((s, k) => tl.set("#lu" + k, {{ textContent: s }}, 0));
tl.to("#butter", {{ opacity: 1, duration: .2 }}, K.full - .2).from("#butter", {{ y: -40, duration: .35, ease: "back.out(2)" }}, K.full - .2);
pulse("#fridge", TOK.red, glowRed, K.full); tagIn("#tFull", K.full, .9);
tl.to("#pr0", {{ opacity: 0, duration: .15 }}, K.full + .2).to(".slot .lu", {{ opacity: 1, duration: .2, stagger: .08 }}, K.full + .3)
  .to("#lu1", {{ color: TOK.red, duration: .2 }}, K.lured)
  .to("#it1", {{ x: 200, opacity: 0, duration: .45, ease: "power2.in" }}, K.evict)
  .to("#lu1", {{ opacity: 0, duration: .2 }}, K.evict)
  .to("#butter", {{ x: {FX + 18 - (MX + 20)}, y: {SLOT_Y[1] - (MY - 100)}, duration: .6, ease: "power2.inOut" }}, K.evict + .2)
  .to("#fridge", {{ borderColor: TOK.cyan, boxShadow: glowCy, duration: .3 }}, K.evict + .2);
tagIn("#cLRU", K.lruok, 99);
P.face(K.full, "x", .8); P.glow(K.lruok, TOK.green, .8);
tl.to(".slot .lu, #cLRU", {{ opacity: 0, duration: .2 }}, E[7] - .3).to("#pr0", {{ opacity: 1, duration: .2 }}, E[7] - .2);

// 9 · problem — the database price changes, the cache still says ₹55
tl.to("#mprice", {{ opacity: 1, duration: .25 }}, S[8] + .1)
  .set("#mprice .p0", {{ display: "none" }}, K.price).set("#mprice .p1", {{ display: "inline" }}, K.price)
  .fromTo("#mprice", {{ scale: 1.25 }}, {{ scale: 1, duration: .35, ease: "back.out(3)" }}, K.price);
pulse("#mandi", TOK.green, glowOK, K.price);
tl.to("#pr0", {{ color: TOK.red, duration: .2 }}, K.stale).to("#it0", {{ borderColor: TOK.red, duration: .2 }}, K.stale)
  .to("#it0", {{ x: 8, duration: .05, yoyo: true, repeat: 7 }}, K.stale);
tagIn("#cStale", K.staletag, E[8] - K.staletag + .15);
P.face(K.stale, "x", 1.0);

// 10 · solution — invalidate the entry on update; the next request misses, reads ₹60, cache refilled
tl.to("#it0", {{ opacity: 0, x: 140, duration: .35 }}, K.inval)
  .set("#pr0", {{ textContent: "₹60", color: TOK.green }}, K.inval + .4)
  .set("#it0", {{ x: 0, borderColor: TOK.green, backgroundColor: TOK.navy700 }}, K.inval + .4);
tagIn("#cInv", K.inval, 99);
trip("#d3", [PF, PM, PF, [0, 0]], K.fresh, [.4, .5, .5, .35]);
pulse("#fridge", TOK.red, glowRed, K.fresh + .4);
tl.to("#fridge", {{ borderColor: TOK.cyan, boxShadow: glowCy, duration: .3 }}, K.fresh + .9);
fill(0, K.fresh + 1.4);
P.glow(K.fresh + 1.4, TOK.green, 1.0); P.face(K.fresh + 1.4, "ok", .9);
"""
    return {"id": "stage", "lines": (2, 10), "html": html, "css": css, "js": js, "sfx": sfx}


def recap(tm):
    ticks = [tm.at(10, f) - .15 for f in (.3, .55, .82)]
    return {
        "id": "recap", "lines": (11, 11),
        "html": "\n".join(
            f'<div class="rc" id="rc{k}"><span class="ck">{rk.ICONS["check"]}</span>{t}</div>'
            for k, t in enumerate(["Reads fast", "Database ka load kam", "Trade-off: speed vs freshness"])),
        "css": f"""
#recap .rc {{ position:absolute; left:90px; right:130px; height:140px; display:flex; align-items:center; gap:30px; padding:0 36px;
  font-size:46px; font-weight:700; border-radius:30px; background:{T['panel']}; border:5px solid {T['line']}; }}
#recap .ck {{ flex:none; width:80px; height:80px; border-radius:50%; background:{T['green']}; color:{T['navy900']};
  display:flex; align-items:center; justify-content:center; font-size:52px; }}
#rc0 {{ top:520px; }} #rc1 {{ top:700px; }} #rc2 {{ top:880px; }}
""",
        "js": f"""
tl.from("#recap .rc", {{ x: -80, opacity: 0, duration: .4, stagger: .12, ease: "power3.out" }}, S[10] + .05);
tl.set("#recap .ck", {{ background: TOK.line, color: TOK.line }}, 0);
{json.dumps(ticks)}.forEach((t, k) => {{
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
    "title": "Caching in 1 minute",
    "hook": hook,
    "cta": {"save": "SAVE KAR LO", "sub": "Roz 1 System Design concept", "next": "Next: *CAP Theorem*", "follow_at": .5},
}


def build(voice=None, target=TARGET, out="index.html", prefix=""):
    return rk.build(ROOT, reel=REEL, lines=LINES, scenes=[stage, recap], voice_dir=voice or VOICE,
                    target=target, out_name=out, prefix=prefix, defaults=[5.0] * len(LINES))


if __name__ == "__main__":
    rk.cli(build)
