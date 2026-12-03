#!/usr/bin/env python3
"""Reel 05 — Consistent Hashing. Built on template/reelkit.py (see template/README.md).

  bash make_voice_aman.sh                             -> Parler "Aman" energetic takes A/C per line
  python3 ../template/pick_takes.py all-A             -> copy picks into voice/aman-energetic/
  python3 build.py voice/<name>                       -> index.html (render source)
  python3 build.py --preview voice/a voice/b          -> preview/reel-<name>.html
  npx --yes hyperframes@0.8.162 render --fps=30 --quality=high --output=out/reel05.mp4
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
import json, math  # noqa: E402

# ---- modulo demo (lines 2-3) ----
COLX = [150, 370, 590, 810]               # office column centres (A..D), right edge <= 950
KEYS = list(range(12))
def slot(k, n):                           # (x, y) of key k under office k % n
    col = k % n; row = k // n
    return COLX[col] - 32, 250 + row * 64
# ---- ring (lines 4-10) ----
RCX, RCY, RR = 520, 330, 220
OFF = {"A": 30, "B": 150, "C": 270}       # office angles (deg, clockwise from top)
D_ANG = 330
KANG = [10, 60, 100, 140, 190, 230, 290, 310, 350]
MOVED = [290, 310]                        # keys that move A -> D when D opens
CLUSTER = {"A": 20, "B": 60, "C": 100}    # line 9: bunched offices
VN = [("A", 140), ("B", 180), ("C", 220), ("A", 260), ("B", 300), ("C", 340)]
COL = {"A": T["cyan"], "B": T["body"], "C": T["ear"], "D": T["green"]}


def arc(a0, a1, r=RR):
    """SVG arc path from angle a0 to a1 clockwise (deg from top)."""
    def pt(a):
        t = math.radians(a); return RCX + r * math.sin(t), RCY - r * math.cos(t)
    (x0, y0), (x1, y1) = pt(a0), pt(a1)
    large = 1 if ((a1 - a0) % 360) > 180 else 0
    return f"M {x0:.1f} {y0:.1f} A {r} {r} 0 {large} 1 {x1:.1f} {y1:.1f}"


def hook(tm):
    """Line 1 — a server is added and most cache cells flip to MISS."""
    t_add = tm.at(0, 0.08); t_miss = tm.at(0, 0.41); t_name = tm.at(0, 0.81)
    cells = "\n".join(f'<div class="hc" id="hc{j}" style="left:{420 + 92 * (j % 5)}px;top:{700 + 70 * (j // 5)}px">HIT</div>' for j in range(15))
    miss = [j for j in range(15) if j % 4 != 0]
    return {
        "title": ["CONSISTENT", "*HASHING*"], "size": 92, "chip": "INTERVIEW KA #1 SAWAAL",
        "ping": {"x": 70, "y": 700, "scale": .58},
        "html": f'{cells}<div id="hsv">+ SERVER</div>',
        "css": f"""
.hc {{ position:absolute; width:80px; height:56px; border-radius:12px; background:rgba(34,197,94,.18); border:3px solid {T['green']};
  display:flex; align-items:center; justify-content:center; font-size:24px; font-weight:800; color:{T['green']}; }}
#hsv {{ position:absolute; left:560px; top:930px; width:260px; text-align:center; font-size:36px; font-weight:800; color:{T['navy900']};
  background:{T['cyan']}; border-radius:14px; padding:8px 0; opacity:0; }}
""",
        "js": f"""
P.face(0, "q", E[0] - .7);
const MISS = {json.dumps(miss)};
tl.set(MISS.map(j => "#hc" + j).join(","), {{ textContent: "MISS", background: "rgba(244,63,94,.22)", borderColor: TOK.red, color: TOK.red }}, 0)
  .to(".hc", {{ x: 4, duration: .05, yoyo: true, repeat: 7 }}, .1)
  .set(MISS.map(j => "#hc" + j).join(","), {{ textContent: "HIT", background: "rgba(34,197,94,.18)", borderColor: TOK.green, color: TOK.green }}, {t_add - .25:.3f})
  .to("#hsv", {{ opacity: 1, duration: .2 }}, {t_add:.3f}).fromTo("#hsv", {{ y: 40 }}, {{ y: 0, duration: .35, ease: "back.out(2)" }}, {t_add:.3f});
MISS.forEach((j, i) => tl.set("#hc" + j, {{ textContent: "MISS", background: "rgba(244,63,94,.22)", borderColor: TOK.red, color: TOK.red }}, {t_miss:.3f} + .04 * i)
  .fromTo("#hc" + j, {{ scale: 1.3 }}, {{ scale: 1, duration: .2 }}, {t_miss:.3f} + .04 * i));
P.shake({t_miss:.3f}); P.glow({t_name:.3f}, TOK.green, .8); P.face({t_name:.3f}, "ok", E[0] - {t_name:.3f} - .4);
""",
        "sfx": [(.1, "buzz"), (t_add, "pop"), (t_miss + .2, "buzz"), (t_name, "ding")],
    }


def stage(tm):
    at, S, E = tm.at, tm.S, tm.E
    sfx = []; K = {}
    K["mod3"] = at(1, 0.31); K["d"] = at(1, 0.59); K["mod4"] = at(1, 0.89)
    sfx += [(K["d"], "pop")]
    K["shift"] = at(2, 0.07); K["count"] = at(2, 0.42); K["bad"] = at(2, 0.89)
    sfx += [(K["shift"] + .6, "buzz")]
    K["ring"] = at(3, 0.04); K["place"] = at(3, 0.51)
    sfx += [(K["ring"], "whoosh"), (K["place"] + .3, "tick")]
    K["map"] = [at(4, 0.31), at(4, 0.64), at(4, 0.93)]
    K["walk"] = at(5, 0.21); K["arrive"] = at(5, 0.59)
    sfx += [(K["arrive"], "ding")]
    K["newD"] = at(6, 0.0); K["move"] = at(6, 0.48); K["stay"] = at(6, 0.89)
    sfx += [(K["newD"], "pop"), (K["move"] + .6, "pop"), (K["stay"], "ding")]
    K["only"] = at(7, 0.38); K["rest"] = at(7, 0.71)
    K["bunch"] = at(8, 0.09); K["big"] = at(8, 0.52)
    sfx += [(K["big"], "buzz")]
    K["vn"] = at(9, 0.13); K["vnp"] = at(9, 0.52); K["even"] = at(9, 0.82)
    sfx += [(K["even"], "ding")]
    K = {k: ([round(x, 3) for x in v] if isinstance(v, list) else round(v, 3)) for k, v in K.items()}

    chips = "\n".join(f'<div class="kc" id="k{k}" style="left:{slot(k,3)[0]}px;top:{slot(k,3)[1]}px">{k}</div>' for k in KEYS)
    cols = "\n".join(f'<div class="col" id="c{n}" style="left:{x - 90}px"><b>{n}</b></div>' for n, x in zip("ABCD", COLX))
    moved4 = [k for k in KEYS if k % 3 != k % 4]
    pos4 = {k: [slot(k, 4)[0] - slot(k, 3)[0], slot(k, 4)[1] - slot(k, 3)[1]] for k in KEYS}
    def wrap(id_, ang, cls, label=""):
        return (f'<div class="rw" id="{id_}" style="transform:rotate({ang}deg)"><div class="{cls}" id="{id_}i">'
                f'<span id="{id_}t" style="display:inline-block;transform:rotate({-ang}deg)">{label}</span></div></div>')
    ring_off = "\n".join(wrap(f"o{n}", a, "ro", n) for n, a in OFF.items()) + wrap("oD", D_ANG, "ro d", "D")
    ring_vn = "\n".join(wrap(f"v{i}", a, "ro vn", n) for i, (n, a) in enumerate(VN))
    ring_keys = "\n".join(wrap(f"q{i}", a, "rk") for i, a in enumerate(KANG))
    html = f"""<div id="sbox">
<div id="mod">{cols}{chips}<div class="fchip" id="f3">hash % 3</div><div class="fchip" id="f4">hash % 4</div>
<div class="tag red" id="tCnt">9 / 12 letters badle ≈ 75%</div></div>
<div id="ringbox">
<svg id="rsvg" viewBox="0 0 1080 650" width="1080" height="650">
  <circle cx="{RCX}" cy="{RCY}" r="{RR}" fill="none" stroke="{T['line']}" stroke-width="16"/>
  <circle id="rline" cx="{RCX}" cy="{RCY}" r="{RR}" fill="none" stroke="{T['cyan']}" stroke-width="6" stroke-dasharray="1400" stroke-dashoffset="1400"/>
  <path id="aMove" d="{arc(270, 330)}" fill="none" stroke="{T['green']}" stroke-width="18" stroke-linecap="round" opacity="0"/>
  <path id="aBig" d="{arc(100, 20 + 360)}" fill="none" stroke="{T['red']}" stroke-width="18" stroke-linecap="round" opacity="0"/>
</svg>
<div id="rlab"><span class="la">RING ROAD</span><span class="lb">HASH SPACE</span></div>
{ring_keys}{ring_off}{ring_vn}
<div class="walker rw" id="wk" style="transform:rotate(240deg)"><div class="rk hot"></div></div>
<div class="tag" id="tStay">BAAKI SAB WAHIN</div>
<div class="tag" id="tOnly">SIRF EK HISSA MOVE</div>
<div class="tag red" id="tBig">EK OFFICE PE BAHUT ZYADA</div>
<div class="tag" id="tEven">ZYADA BARABAR, PERFECT NAHI</div>
</div></div>"""
    css = f"""
#sbox {{ position:absolute; left:0; top:{SY}px; width:1080px; height:{rk.LAYOUT['stage_h']}px; }}
#mod, #ringbox {{ position:absolute; inset:0; }}
#ringbox {{ opacity:0; }}
.lb {{ opacity:0; }}
.col {{ position:absolute; top:110px; width:180px; height:540px; border-radius:22px; background:rgba(19,33,61,.6); border:4px solid {T['line']}; opacity:0; }}
.col b {{ position:absolute; top:24px; width:100%; text-align:center; font-size:46px; font-weight:800; color:{T['body']}; }}
#cD {{ border-color:{T['green']}; }}
.kc {{ position:absolute; width:64px; height:50px; border-radius:10px; background:{T['panel']}; border:3px solid {T['cyan']}; display:flex;
  align-items:center; justify-content:center; font-size:30px; font-weight:800; color:{T['body']}; opacity:0; }}
.fchip {{ position:absolute; left:340px; width:400px; top:30px; text-align:center; font-size:40px; font-weight:800; color:{T['navy900']};
  background:{T['cyan']}; border-radius:16px; padding:8px 0; opacity:0; }}
.tag {{ position:absolute; left:260px; width:560px; top:586px; text-align:center; font-size:36px; font-weight:800; color:{T['navy900']};
  background:{T['green']}; border-radius:14px; padding:8px 0; opacity:0; z-index:5; }}
.tag.red {{ background:{T['red']}; color:#fff; }}
#tCnt {{ top:586px; }}
#rsvg {{ position:absolute; left:0; top:0; }}
#rlab {{ position:absolute; left:{RCX - 150}px; width:300px; top:{RCY - 24}px; height:48px; text-align:center; font-size:36px; font-weight:800; color:{T['cyan']}; }}
#rlab span {{ position:absolute; left:0; right:0; }}
.rw {{ position:absolute; left:{RCX}px; top:{RCY}px; width:0; height:0; }}
.ro {{ position:absolute; left:-40px; top:{-RR - 40}px; width:80px; height:80px; border-radius:50%; background:{T['panel']}; border:6px solid {T['cyan']};
  display:flex; align-items:center; justify-content:center; font-size:40px; font-weight:800; color:{T['body']}; opacity:0; }}
.ro.d {{ border-color:{T['green']}; }}
.ro.vn {{ width:60px; height:60px; left:-30px; top:{-RR - 30}px; font-size:30px; border-width:4px; border-style:dashed; }}
.rk {{ position:absolute; left:-14px; top:{-RR - 14}px; width:28px; height:28px; border-radius:6px; background:{T['ear']}; opacity:0; }}
.rk.hot {{ background:{T['body']}; box-shadow:0 0 18px {T['cyan']}; }}
"""
    js = f"""
const K = {json.dumps(K)}, MOVED4 = {json.dumps(moved4)}, POS4 = {json.dumps(pos4)};
const KANG = {json.dumps(KANG)}, MOVED = {json.dumps([KANG.index(a) for a in MOVED])}, OFF = {json.dumps(OFF)}, CL = {json.dumps(CLUSTER)};
const COL = {json.dumps(COL)};
function tagIn(sel, t, hold) {{ tl.to(sel, {{ opacity: 1, duration: .15 }}, t).fromTo(sel, {{ scale: .4 }}, {{ scale: 1, duration: .3, ease: "back.out(3)" }}, t).to(sel, {{ opacity: 0, duration: .2 }}, t + hold); }}
function owner(a, offs) {{ const list = Object.entries(offs).sort((x, y) => x[1] - y[1]); for (const [n, b] of list) if (b >= a) return n; return list[0][0]; }}
function rot(id, ang, t, d) {{ tl.to("#" + id, {{ rotation: ang, duration: d, ease: "power2.inOut" }}, t).to("#" + id + "t", {{ rotation: -ang, duration: d, ease: "power2.inOut" }}, t); }}

// 2 · modulo routing: hash % 3 -> office D opens -> hash % 4
tl.to("#cA, #cB, #cC", {{ opacity: 1, duration: .3, stagger: .1 }}, S[1] + .05)
  .to("#f3", {{ opacity: 1, duration: .2 }}, K.mod3)
  .to(".kc", {{ opacity: 1, duration: .2, stagger: .05 }}, K.mod3)
  .to("#cD", {{ opacity: 1, duration: .3 }}, K.d).fromTo("#cD", {{ scale: .6 }}, {{ scale: 1, duration: .4, ease: "back.out(2)" }}, K.d)
  .to("#f3", {{ opacity: 0, duration: .15 }}, K.mod4).to("#f4", {{ opacity: 1, duration: .2 }}, K.mod4)
  .fromTo("#f4", {{ scale: 1.3 }}, {{ scale: 1, duration: .3, ease: "back.out(3)" }}, K.mod4);
P.flick(K.d);

// 3 · re-sort with % 4: 9 of 12 letters change office
Object.entries(POS4).forEach(([k, p], i) => tl.to("#k" + k, {{ x: p[0], y: p[1], duration: .5, ease: "power2.inOut" }}, K.shift + .04 * i));
MOVED4.forEach(k => tl.to("#k" + k, {{ borderColor: TOK.red, background: "#3A1220", duration: .2 }}, K.shift + .6));
tagIn("#tCnt", K.count, E[2] - K.count + .05);
P.face(K.shift + .6, "x", 1.0); P.shake(K.bad);

// 4 · Ring Road: hash places offices and letters on the ring
tl.to("#mod", {{ opacity: 0, duration: .3 }}, K.ring).to("#ringbox", {{ opacity: 1, duration: .3 }}, K.ring)
  .to("#rline", {{ attr: {{ "stroke-dashoffset": 0 }}, duration: .9, ease: "power2.inOut" }}, K.ring)
  .to("#oAi, #oBi, #oCi", {{ opacity: 1, duration: .25, stagger: .15 }}, K.place)
  .to(".rk:not(.hot)", {{ opacity: 1, duration: .2, stagger: .06 }}, K.place + .4);
KANG.forEach((a, i) => tl.set("#q" + i + "i", {{ background: COL[owner(a, OFF)] }}, K.place + .4));

// 5 · ring = hash space, office = server, letter = key
tl.to("#rlab .la", {{ opacity: 0, duration: .2 }}, K.map[0]).to("#rlab .lb", {{ opacity: 1, duration: .25 }}, K.map[0] + .1)
  .to(".ro:not(.d):not(.vn)", {{ scale: 1.15, duration: .2, yoyo: true, repeat: 1 }}, K.map[1])
  .to(".rk:not(.hot)", {{ scale: 1.4, duration: .2, yoyo: true, repeat: 1 }}, K.map[2]);

// 6 · a letter walks clockwise to the first office it meets (240° -> C at 270°)
tl.to("#wk .rk", {{ opacity: 1, duration: .2 }}, K.walk)
  .to("#wk", {{ rotation: 268, duration: K.arrive - K.walk, ease: "power1.inOut" }}, K.walk)
  .to("#oCi", {{ borderColor: TOK.green, scale: 1.2, duration: .2 }}, K.arrive).to("#oCi", {{ borderColor: TOK.cyan, scale: 1, duration: .3 }}, K.arrive + .4)
  .to("#wk .rk", {{ opacity: 0, duration: .2 }}, E[5] - .3);
P.flick(K.walk);

// 7 · office D opens between C and A: only the C→D stretch moves (from A to D)
tl.to("#oDi", {{ opacity: 1, duration: .2 }}, K.newD).fromTo("#oDi", {{ scale: .3 }}, {{ scale: 1, duration: .4, ease: "back.out(2.5)" }}, K.newD)
  .to("#aMove", {{ opacity: 1, duration: .3 }}, K.move);
MOVED.forEach(i => tl.to("#q" + i + "i", {{ background: COL.D, scale: 1.4, duration: .3 }}, K.move + .4).to("#q" + i + "i", {{ scale: 1, duration: .2 }}, K.move + .75));
tagIn("#tStay", K.stay, E[6] - K.stay + .05);
P.glow(K.stay, TOK.green, .8);

// 8 · only that stretch moves
tagIn("#tOnly", K.only, E[7] - K.only - .05);
tl.to("#aMove", {{ opacity: 0, duration: .3 }}, E[7] - .3);

// 9 · bunched offices: one office owns a huge stretch
tl.to("#oDi, .rk:not(.hot)", {{ opacity: 0, duration: .3 }}, S[8]);
Object.entries(CL).forEach(([n, a]) => rot("o" + n, a, K.bunch, .8));
tl.to("#aBig", {{ opacity: 1, duration: .3 }}, K.big).to("#oAi", {{ borderColor: TOK.red, duration: .2 }}, K.big)
  .to("#oA", {{ x: 6, duration: .05, yoyo: true, repeat: 9 }}, K.big);
tagIn("#tBig", K.big + .2, E[8] - K.big - .15);
P.face(K.big, "x", 1.0);

// 10 · virtual nodes: each office sits at several places → more even, not perfect
tl.to("#aBig", {{ opacity: 0, duration: .3 }}, K.vn).to("#oAi", {{ borderColor: TOK.cyan, duration: .2 }}, K.vn)
  .to(".ro.vn", {{ opacity: 1, duration: .25, stagger: .12 }}, K.vnp)
  .fromTo(".ro.vn", {{ scale: .3 }}, {{ scale: 1, duration: .35, stagger: .12, ease: "back.out(2)" }}, K.vnp);
tagIn("#tEven", K.even, E[9] - K.even + .05);
P.glow(K.even, TOK.green, .8);
"""
    return {"id": "stage", "lines": (2, 10), "html": html, "css": css, "js": js, "sfx": sfx}


def recap(tm):
    ticks = [tm.at(10, f) - .05 for f in (0.2, 0.61, 0.75)]
    rows = [("ck", "Key → clockwise next server"), ("ck", "Server badle → kam keys move"), ("ck", "Virtual nodes → better balance")]
    return {
        "id": "recap", "lines": (11, 11),
        "html": "\n".join(f'<div class="rc" id="rc{j}"><span class="ck">{rk.ICONS["check"]}</span>{t}</div>' for j, (k, t) in enumerate(rows)),
        "css": f"""
#recap .rc {{ position:absolute; left:90px; right:130px; height:140px; display:flex; align-items:center; gap:30px; padding:0 36px;
  font-size:42px; font-weight:700; border-radius:30px; background:{T['panel']}; border:5px solid {T['line']}; }}
#recap .ck {{ flex:none; width:80px; height:80px; border-radius:50%; display:flex; align-items:center; justify-content:center; font-size:52px; font-weight:800; }}
#rc0 {{ top:520px; }} #rc1 {{ top:700px; }} #rc2 {{ top:880px; }}
""",
        "js": f"""
tl.from("#recap .rc", {{ x: -80, opacity: 0, duration: .4, stagger: .12, ease: "power3.out" }}, S[10] + .05);
tl.set("#recap .ck", {{ background: TOK.line, color: TOK.line }}, 0);
{json.dumps(ticks)}.forEach((t, k) => {{
  tl.to("#rc" + k + " .ck", {{ background: TOK.green, color: TOK.navy900, duration: .2 }}, t)
    .fromTo("#rc" + k + " .ck", {{ scale: .5 }}, {{ scale: 1, duration: .35, ease: "back.out(3)" }}, t)
    .to("#rc" + k, {{ borderColor: TOK.green, scale: 1.03, duration: .2 }}, t).to("#rc" + k, {{ scale: 1, duration: .25 }}, t + .25);
}});
P.face({ticks[0]:.3f}, "ok", {tm.E[10] - ticks[0] - .1:.3f}); P.glow({ticks[2]:.3f}, TOK.green, .8);
""",
        "sfx": [(t, "ding") for t in ticks],
    }


REEL = {
    "title": "Consistent Hashing in 1 minute",
    "hook": hook,
    "cta": {"save": "SAVE KAR LO", "sub": "Roz 1 System Design concept", "next": "Next: *Rate Limiting*", "follow_at": .5},
}


def build(voice=None, target=TARGET, out="index.html", prefix=""):
    return rk.build(ROOT, reel=REEL, lines=LINES, scenes=[stage, recap], voice_dir=voice or VOICE,
                    target=target, out_name=out, prefix=prefix, defaults=[5.0] * len(LINES))


if __name__ == "__main__":
    rk.cli(build)
