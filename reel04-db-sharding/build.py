#!/usr/bin/env python3
"""Reel 04 — Database Sharding. Built on template/reelkit.py (see template/README.md).

  bash make_voice_aman.sh                             -> Parler "Aman" energetic takes A/C per line
  python3 ../template/pick_takes.py all-A             -> copy picks into voice/aman-energetic/
  python3 build.py voice/<name>                       -> index.html (render source)
  python3 build.py --preview voice/a voice/b          -> preview/reel-<name>.html
  npx --yes hyperframes@0.8.162 render --fps=30 --quality=high --output=out/reel04.mp4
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
VOICE = "voice/bunty-full"   # ElevenLabs v3 Bunty whole take (pipeline v2)

LINES = [{k: v for k, v in s.items() if k in ("caption", "title")} for s in SCRIPT]
T = rk.T
SY = rk.LAYOUT["stage_y"]
import json  # noqa: E402

# stage geometry (stage-box coords: x 0..1080, y 0..650; keep x <= 950)
OX, OW, OY, OH = [64, 377, 690], 260, 170, 240
CX = [x + OW // 2 for x in OX]          # office centres
RX, RY = 520, 92                         # router / key chip centre (letters start here)


def hook(tm):
    """Line 1 — mid-chaos: one database drowning in users; on "tukde" it splits into 3 pieces."""
    t_split = tm.at(0, .72); t_name = tm.at(0, .9)
    users = "\n".join(f'<div class="hu" id="hu{j}" style="left:{430 - 40 * (j % 4)}px;top:{700 + 46 * (j // 4)}px"></div>' for j in range(12))
    return {
        "title": ["DATABASE", "*SHARDING*"], "size": 96, "chip": "INTERVIEW KA #1 SAWAAL",
        "ping": {"x": 70, "y": 700, "scale": .58},
        "html": f"""{users}<div id="hdb"><div class="dbt">DB</div><div class="pct">99% CPU</div></div>
<div class="hp" id="hp0">DB 1</div><div class="hp" id="hp1">DB 2</div><div class="hp" id="hp2">DB 3</div>""",
        "css": f"""
#hdb {{ position:absolute; left:560px; top:700px; width:300px; height:250px; border-radius:30px; background:#3A1220; border:6px solid {T['red']};
  box-shadow:0 0 90px rgba(244,63,94,.6); }}
#hdb .dbt {{ position:absolute; top:48px; width:100%; text-align:center; font-size:76px; font-weight:800; color:#FDA4AF; }}
#hdb .pct {{ position:absolute; top:160px; width:100%; text-align:center; font-size:40px; font-weight:700; color:{T['red']}; }}
.hu {{ position:absolute; width:32px; height:32px; border-radius:50%; background:{T['cyan']}; box-shadow:0 0 12px rgba(56,189,248,.5); }}
.hp {{ position:absolute; top:760px; width:130px; height:130px; border-radius:24px; background:{T['panel']}; border:5px solid {T['green']};
  display:flex; align-items:center; justify-content:center; font-size:34px; font-weight:800; color:{T['body']}; opacity:0; }}
#hp0 {{ left:530px; }} #hp1 {{ left:675px; }} #hp2 {{ left:820px; }}
""",
        "js": f"""
P.face(0, "q", E[0] - .7);
tl.to("#hdb", {{ x: 7, duration: .05, yoyo: true, repeat: 15 }}, .1)
  .to("#hdb", {{ boxShadow: "0 0 140px rgba(244,63,94,.9)", duration: .3, yoyo: true, repeat: 5 }}, 0);
document.querySelectorAll(".hu").forEach((el, j) => tl.fromTo(el, {{ x: -220 - 30 * j, opacity: j < 8 ? 1 : 0 }}, {{ x: 0, opacity: 1, duration: .45 + .05 * j, ease: "power2.out" }}, j < 8 ? 0 : .2 * j));
tl.to("#hdb", {{ opacity: 0, scale: .6, duration: .25 }}, {t_split:.3f})
  .to(".hp", {{ opacity: 1, duration: .2, stagger: .08 }}, {t_split:.3f})
  .fromTo(".hp", {{ scale: .3, x: -120 }}, {{ scale: 1, x: 0, duration: .4, stagger: .08, ease: "back.out(2)" }}, {t_split:.3f})
  .to(".hu", {{ opacity: .25, duration: .3 }}, {t_split:.3f});
P.shake(.3); P.glow({t_name:.3f}, TOK.green, .8); P.face({t_name:.3f}, "ok", E[0] - {t_name:.3f} - .4);
""",
        "sfx": [(.1, "buzz"), (t_split, "pop"), (t_name, "ding")],
    }


def stage(tm):
    at, S, E = tm.at, tm.S, tm.E
    sfx = []; K = {}
    K["queue"] = at(1, .24); K["long"] = at(1, .86)
    sfx += [(K["long"], "buzz")]
    K["split"] = at(2, .24); K["fast"] = at(2, .9)
    sfx += [(K["split"], "pop"), (K["fast"], "ding")]
    K["map"] = [at(3, .29), at(3, .58), at(3, .88)]
    K["new"] = at(4, .02); K["route"] = at(4, .4); K["skip"] = at(4, .68)
    sfx += [(K["route"] + .5, "pop")]
    K["r13"] = at(5, .42); K["r46"] = at(5, .65)
    sfx += [(K["r13"] + .5, "pop"), (K["r46"] + .5, "pop")]
    K["hash"] = at(6, .06); K["spread"] = at(6, .43); K["even"] = at(6, .88)
    sfx += [(K["even"], "ding")]
    K["flood"] = at(7, .25); K["drown"] = at(7, .51); K["hot"] = at(7, .87)
    sfx += [(K["drown"], "buzz")]
    K["newkey"] = at(8, .52); K["risk"] = at(8, .76)
    sfx += [(K["newkey"] + .6, "ding")]
    K["ask"] = at(9, .53); K["join"] = at(9, .73); K["cost"] = at(9, .92)
    sfx += [(K["ask"] + .5, "tick"), (K["join"], "pop"), (K["cost"], "buzz")]
    K = {k: ([round(x, 3) for x in v] if isinstance(v, list) else round(v, 3)) for k, v in K.items()}

    offs = "\n".join(
        f'<div class="off" id="o{k}" style="left:{x}px"><div class="awn"></div>'
        f'<div class="nm"><span class="la">OFFICE {k}</span><span class="lb">SHARD {k}</span></div>'
        f'<div class="pin" id="pin{k}"></div><div class="mt"><i id="m{k}"></i></div><div class="sk" id="sk{k}">skip</div></div>'
        for k, x in zip("ABC", OX))
    dots = "\n".join(f'<div class="lt" id="d{j}"></div>' for j in range(10))
    qd = "\n".join(f'<div class="qd" style="left:{40 + 34 * j}px"></div>' for j in range(10))
    html = f"""<div id="sbox">
<div id="big"><div class="awn"></div><div class="nm">POST OFFICE</div><div class="sub">Poora India</div></div>
<div id="queue">{qd}</div><div class="tag red" id="tLong">LINE: 2 KM</div>
{offs}
<div class="chip" id="key">PIN code = shard key</div>
<div class="chip" id="hashf">hash(PIN) % 3</div>
<div class="chip" id="key2">hash(user ID)</div>
<div class="chip red" id="qry">Sender: Rahul?</div>
<div class="lbl" id="lab">PIN 4xxxxx</div>
{dots}
<div class="tag" id="tFast">FAST {rk.ICONS['check']}</div>
<div class="tag" id="tEven">ZYADA BARABAR</div>
<div class="tag red" id="tHot">HOT SHARD</div>
<div class="tag" id="tRisk">RISK KAM, KHATAM NAHI</div>
<div class="tag red" id="tCost">MEHENGA: 3x KAAM</div>
</div>"""
    css = f"""
#sbox {{ position:absolute; left:0; top:{SY}px; width:1080px; height:{rk.LAYOUT['stage_h']}px; transform-origin:50% 50%; }}
.lb {{ opacity:0; }}
#big {{ position:absolute; left:{RX - 160}px; top:150px; width:320px; height:250px; border-radius:28px; background:{T['panel']}; border:6px solid {T['red']}; overflow:hidden; }}
.awn {{ position:absolute; left:0; right:0; top:0; height:40px; background:repeating-linear-gradient(90deg,{T['cyan']} 0 30px,{T['navy700']} 30px 60px); opacity:.8; }}
#big .nm {{ position:absolute; top:80px; width:100%; text-align:center; font-size:42px; font-weight:800; color:{T['body']}; }}
#big .sub {{ position:absolute; top:150px; width:100%; text-align:center; font-size:32px; font-weight:700; color:{T['muted']}; }}
#queue {{ position:absolute; left:0; top:440px; width:1080px; height:40px; }}
.qd {{ position:absolute; top:0; width:28px; height:28px; border-radius:6px; background:{T['ear']}; }}
.off {{ position:absolute; top:{OY}px; width:{OW}px; height:{OH}px; border-radius:26px; background:{T['panel']}; border:5px solid {T['cyan']}; overflow:hidden; opacity:0; }}
.off .nm {{ position:absolute; top:58px; left:0; right:0; height:48px; text-align:center; font-size:38px; font-weight:800; color:{T['body']}; }}
.off .nm span {{ position:absolute; left:0; right:0; }}
.off .pin {{ position:absolute; top:116px; width:100%; text-align:center; font-size:40px; font-weight:800; color:{T['cyan']}; }}
.off .mt {{ position:absolute; left:24px; right:24px; bottom:26px; height:22px; border-radius:11px; background:rgba(255,255,255,.1); overflow:hidden; }}
.off .mt i {{ position:absolute; inset:0; background:{T['cyan']}; transform-origin:0 50%; transform:scaleX(0); }}
.off .sk {{ position:absolute; top:160px; width:100%; text-align:center; font-size:30px; font-weight:700; color:{T['muted']}; opacity:0; }}
.chip {{ position:absolute; left:{RX - 210}px; width:420px; top:{RY - 34}px; text-align:center; font-size:36px; font-weight:800; color:{T['navy900']};
  background:{T['cyan']}; border-radius:16px; padding:10px 0; opacity:0; }}
.chip.red {{ background:{T['red']}; color:#fff; }}
.lbl {{ position:absolute; left:{RX + 40}px; top:{RY + 20}px; font-size:28px; font-weight:800; color:{T['ear']}; opacity:0; }}
.lt {{ position:absolute; left:{RX - 18}px; top:{RY + 30}px; width:36px; height:26px; border-radius:5px; background:{T['body']}; box-shadow:0 0 14px rgba(238,242,247,.5); opacity:0; z-index:5; }}
.tag {{ position:absolute; left:{RX - 230}px; width:460px; top:470px; text-align:center; font-size:38px; font-weight:800; color:{T['navy900']};
  background:{T['green']}; border-radius:14px; padding:8px 0; opacity:0; z-index:4; }}
.tag.red {{ background:{T['red']}; color:#fff; }}
#tLong {{ top:60px; }}
"""
    js = f"""
const K = {json.dumps(K)}, CX = {json.dumps(CX)}, RX = {RX}, OY = {OY}, OH = {OH}, RY = {RY};
const glowCy = "0 0 30px rgba(56,189,248,.2)", glowOK = "0 0 60px rgba(34,197,94,.6)", glowRed = "0 0 60px rgba(244,63,94,.7)";
function tagIn(sel, t, hold) {{ tl.to(sel, {{ opacity: 1, duration: .15 }}, t).fromTo(sel, {{ scale: .4 }}, {{ scale: 1, duration: .3, ease: "back.out(3)" }}, t).to(sel, {{ opacity: 0, duration: .2 }}, t + hold); }}
function chipIn(sel, t, out) {{ tl.to(sel, {{ opacity: 1, duration: .2 }}, t).fromTo(sel, {{ y: -20 }}, {{ y: 0, duration: .3, ease: "back.out(2)" }}, t); if (out) tl.to(sel, {{ opacity: 0, duration: .2 }}, out); }}
function send(j, k, t, d = .5) {{   // letter j from the router to office k (0..2)
  tl.set("#d" + j, {{ x: 0, y: 0, opacity: 1, scale: 1 }}, t)
    .to("#d" + j, {{ x: CX[k] - RX, y: OY + 60 - RY - 30, duration: d, ease: "power2.in" }}, t)
    .to("#d" + j, {{ opacity: 0, scale: .4, duration: .15 }}, t + d);
}}
function meter(k, v, t, col) {{ tl.to("#m" + "ABC"[k], {{ scaleX: v, background: col || TOK.cyan, duration: .4 }}, t); }}
function pulse(sel, col, glow, t) {{ tl.to(sel, {{ borderColor: col, boxShadow: glow, scale: 1.04, duration: .12 }}, t).to(sel, {{ scale: 1, duration: .25 }}, t + .15); }}

tl.set("#sbox", {{ scale: 1.04, y: -8 }}, 0);
// 2 · one post office for all of India — queue piles up
tl.from("#big", {{ scale: .6, opacity: 0, duration: .45, ease: "back.out(2)" }}, S[1] + .05)
  .from(".qd", {{ x: -500, opacity: 0, duration: .6, stagger: .12, ease: "power2.out" }}, K.queue)
  .to("#big", {{ x: 6, duration: .05, yoyo: true, repeat: 9 }}, K.long);
tagIn("#tLong", K.long, E[1] - K.long + .05);
P.face(K.long, "x", .9); P.shake(K.long);
cam("#sbox", S[1] + .3, {{ scale: 1, y: 0 }}, 1.2);

// 3 · split by PIN code: three offices, queue drains
tl.to("#big, #queue", {{ opacity: 0, duration: .3 }}, K.split)
  .to(".off", {{ opacity: 1, duration: .25, stagger: .1 }}, K.split)
  .fromTo(".off", {{ scale: .5, x: (i) => [180, 0, -180][i] }}, {{ scale: 1, x: 0, duration: .5, stagger: .1, ease: "back.out(1.8)" }}, K.split);
[0, 1, 2].forEach(k => {{ send(k, k, K.split + .6 + .15 * k, .45); meter(k, .3, K.split + 1.1 + .15 * k); }});
tl.to(".off", {{ borderColor: TOK.green, boxShadow: glowOK, duration: .2 }}, K.fast).to(".off", {{ borderColor: TOK.cyan, boxShadow: glowCy, duration: .4 }}, E[2] - .2);
tagIn("#tFast", K.fast, E[2] - K.fast + .05);
P.glow(K.fast, TOK.green, .8);

// 4 · post → database: office → shard, PIN code → shard key
const RL = (a, b, t) => tl.to(a, {{ opacity: 0, duration: .2 }}, t).to(b, {{ opacity: 1, duration: .25 }}, t + .1).fromTo(b, {{ scale: .5 }}, {{ scale: 1, duration: .35, ease: "back.out(3)" }}, t + .1);
["A", "B", "C"].forEach((k, i) => RL("#o" + k + " .nm .la", "#o" + k + " .nm .lb", K.map[1] + .1 * i));
chipIn("#key", K.map[2], E[3] - .2);
P.flick(K.map[1]);

// 5 · new data: look at its key, go straight to the right shard; the others are not asked
tl.to("#lab", {{ opacity: 1, duration: .2 }}, K.new).set("#lab", {{ textContent: "PIN 4xxxxx" }}, 0);
tl.set("#d3", {{ x: 0, y: 0, opacity: 1 }}, K.new);
tl.to("#d3", {{ x: CX[1] - RX, y: OY + 60 - RY - 30, duration: .5, ease: "power2.in" }}, K.route).to("#d3", {{ opacity: 0, duration: .15 }}, K.route + .5)
  .to("#lab", {{ opacity: 0, duration: .2 }}, K.route);
pulse("#oB", TOK.green, glowOK, K.route + .5); meter(1, .45, K.route + .5);
tl.to("#oA, #oC", {{ opacity: .35, duration: .25 }}, K.skip).to("#skA, #skC", {{ opacity: 1, duration: .2 }}, K.skip)
  .to("#oA, #oC", {{ opacity: 1, duration: .25 }}, E[4] - .2).to("#skA, #skC", {{ opacity: 0, duration: .2 }}, E[4] - .2)
  .to("#oB", {{ borderColor: TOK.cyan, boxShadow: glowCy, duration: .3 }}, E[4] - .2);

// 6 · range sharding: first digit 1-3 → A, 4-6 → B
tl.set("#pinA", {{ textContent: "1-3" }}, 0).set("#pinB", {{ textContent: "4-6" }}, 0).set("#pinC", {{ textContent: "7-9" }}, 0)
  .from("#pinA, #pinB, #pinC", {{ opacity: 0, scale: .4, duration: .3, stagger: .1 }}, S[5] + .3);
send(4, 0, K.r13, .5); send(5, 1, K.r46, .5);
pulse("#oA", TOK.green, glowOK, K.r13 + .5); pulse("#oB", TOK.green, glowOK, K.r46 + .5);
tl.to("#oA, #oB", {{ borderColor: TOK.cyan, boxShadow: glowCy, duration: .3 }}, E[5] - .2);

// 7 · hash sharding: a formula picks the office, data spreads more evenly
tl.to("#pinA, #pinB, #pinC", {{ opacity: 0, duration: .2 }}, K.hash);
chipIn("#hashf", K.hash, E[6] - .2);
[0, 2, 1, 0, 1, 2].forEach((k, j) => send(j % 6, k, K.spread + .22 * j, .45));
[0, 1, 2].forEach(k => meter(k, .5, K.spread + 1.4));
tagIn("#tEven", K.even, E[6] - K.even + .05);

// 8 · hot shard: Diwali flood on one PIN area → its office drowns, the others idle
tl.set("#pinB", {{ textContent: "Diwali!" }}, K.flood).to("#pinB", {{ opacity: 1, color: TOK.red, duration: .2 }}, K.flood);
[0, 1, 2, 3, 4, 5, 6].forEach(j => send(j, 1, K.flood + .12 * j, .4));
meter(1, 1, K.drown, TOK.red); meter(0, .12, K.drown); meter(2, .12, K.drown);
tl.to("#oB", {{ borderColor: TOK.red, boxShadow: glowRed, duration: .2 }}, K.drown).to("#oB", {{ x: 8, duration: .05, yoyo: true, repeat: 11 }}, K.drown)
  .to("#skA, #skC", {{ opacity: 1, duration: .2 }}, K.drown).set("#skA, #skC", {{ textContent: "khaali" }}, 0);
tagIn("#tHot", K.hot, E[7] - K.hot + .05);
P.face(K.drown, "x", 1.0); P.shake(K.drown);

// 9 · better key: hash(user ID) spreads the load; risk lower, not zero
tl.to("#skA, #skC, #pinB", {{ opacity: 0, duration: .2 }}, S[8]).to("#oB", {{ borderColor: TOK.cyan, boxShadow: glowCy, x: 0, duration: .3 }}, S[8]);
chipIn("#key2", K.newkey, E[8] - .2);
meter(0, .55, K.newkey + .4); meter(1, .62, K.newkey + .4, TOK.cyan); meter(2, .5, K.newkey + .4);
tagIn("#tRisk", K.risk, E[8] - K.risk + .05);
P.glow(K.newkey + .6, TOK.green, .8);

// 10 · scatter-gather: no shard key → ask every office, then combine
chipIn("#qry", S[9] + .1, E[9] - .2);
[0, 1, 2].forEach(k => {{
  tl.set("#d" + (7 + k), {{ x: 0, y: 0, opacity: 1, scale: 1, background: TOK.red }}, K.ask)
    .to("#d" + (7 + k), {{ x: CX[k] - RX, y: OY + 60 - RY - 30, duration: .5, ease: "power2.out" }}, K.ask)
    .to("#d" + (7 + k), {{ x: 0, y: 0, background: TOK.green, duration: .5, ease: "power2.in" }}, K.join - .5)
    .to("#d" + (7 + k), {{ opacity: 0, duration: .15 }}, K.join);
  pulse("#o" + "ABC"[k], TOK.red, glowRed, K.ask + .5);
}});
tl.to(".off", {{ borderColor: TOK.cyan, boxShadow: glowCy, duration: .3 }}, K.join);
tagIn("#tCost", K.cost, E[9] - K.cost + .05);
P.face(K.cost, "x", .8);
"""
    return {"id": "stage", "lines": (2, 10), "html": html, "css": css, "js": js, "sfx": sfx}


def recap(tm):
    ticks = [tm.at(10, f) - .12 for f in (.38, .59, .86)]
    rows = [("ck", "Data ko shard key se baanto"), ("ck", "Achhi key: behtar load"), ("x", "Galat key: hot shard ka risk")]
    return {
        "id": "recap", "lines": (11, 11),
        "html": "\n".join(f'<div class="rc" id="rc{j}"><span class="ck">{rk.ICONS["check"] if k == "ck" else "!"}</span>{t}</div>' for j, (k, t) in enumerate(rows)),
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
  const bad = k === 2, col = bad ? TOK.red : TOK.green;
  tl.to("#rc" + k + " .ck", {{ background: col, color: bad ? "#fff" : TOK.navy900, duration: .2 }}, t)
    .fromTo("#rc" + k + " .ck", {{ scale: .5 }}, {{ scale: 1, duration: .35, ease: "back.out(3)" }}, t)
    .to("#rc" + k, {{ borderColor: col, scale: 1.03, duration: .2 }}, t).to("#rc" + k, {{ scale: 1, duration: .25 }}, t + .25);
}});
P.face(RT[0], "ok", {tm.E[10] - ticks[0] - .1:.3f}); P.glow(RT[1], TOK.green, .8);
""",
        "sfx": [(ticks[0], "ding"), (ticks[1], "ding"), (ticks[2], "buzz")],
    }


REEL = {
    "title": "Database Sharding in 1 minute",
    "hook": hook,
    "cta": {"save": "SAVE KAR LO", "sub": "Roz 1 System Design concept", "next": "Next: *Consistent Hashing*", "follow_at": .5},
}


def build(voice=None, target=TARGET, out="index.html", prefix=""):
    return rk.build(ROOT, reel=REEL, lines=LINES, scenes=[stage, recap], voice_dir=voice or VOICE,
                    target=target, out_name=out, prefix=prefix, defaults=[5.0] * len(LINES))


if __name__ == "__main__":
    rk.cli(build)
