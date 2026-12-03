#!/usr/bin/env python3
"""Reel 08 — CDN (short format, 8 lines). Built on template/reelkit.py (pipeline v2, Bunty whole take + re-rolls 3, 6).
  python3 build.py   -> index.html
  npx --yes hyperframes@0.8.162 render --fps=30 --quality=high --output=out/reel08.mp4
Beat fractions (F): word starts from voice/bunty-full/align.json (lines 3 and 6: Whisper word stamps of the re-rolls).
Scene JS uses q-prefixed names (kit globals: S E V D PZ P TOK tl).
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
LINES = [{k: v for k, v in s.items() if k in ("caption", "title")} for s in SCRIPT]
T = rk.T
SY = rk.LAYOUT["stage_y"]

F = {
    0: {"usa": .06, "patna": .27, "samundar": .54, "slow": .87},
    1: {"cdn": .14, "godown": .65, "hafta": .91},
    2: {"shehar": .13, "godaam": .30, "edge": .62, "paas": .85},
    3: {"maangi": .20, "edge": .33, "origin": .46, "laata": .63, "copy": .76},
    4: {"hazaar": .13, "edge": .37, "turant": .57, "origin": .67, "load": .81},
    5: {"badli": .05, "purani": .24, "ttl": .39, "expire": .66, "purge": .84},
    6: {"cache": .48, "latency": .60, "load": .82},
}


def K_of(tm, i):
    return {k: round(tm.at(i, f), 3) for k, f in F[i].items()}


HELP = """
function tagIn(sel, t, hold) { tl.to(sel, { opacity: 1, duration: .15 }, t).fromTo(sel, { scale: .4 }, { scale: 1, duration: .3, ease: "back.out(3)" }, t).to(sel, { opacity: 0, duration: .2 }, t + hold); }
function pop(sel, t) { tl.to(sel, { opacity: 1, duration: .15 }, t).fromTo(sel, { scale: .3 }, { scale: 1, duration: .3, ease: "back.out(3)" }, t); }
"""

# a tiny "photo" glyph: frame + sun + mountain
PHOTO_CSS = f"""
.pic {{ position:absolute; width:64px; height:50px; border-radius:8px; background:{T['body']}; border:4px solid {T['cyan']}; overflow:hidden; opacity:0; }}
.pic i {{ position:absolute; right:8px; top:6px; width:12px; height:12px; border-radius:50%; background:#F5B942; }}
.pic b {{ position:absolute; left:6px; bottom:-14px; width:34px; height:34px; transform:rotate(45deg); background:{T['green']}; }}
.pic.v2 b {{ background:#A855F7; }}
"""


def pic(id_, x, y, v2=False):
    return f'<div class="pic{" v2" if v2 else ""}" id="{id_}" style="left:{x}px;top:{y}px"><i></i><b></b></div>'


# ───────────── hook: phone in Patna stuck loading a photo that crawls across the sea from a US server ─────────────
def hook(tm):
    k = K_of(tm, 0)
    return {
        "title": ["SITE", "*SLOW?*"], "size": 104, "chip": "CDN · INTERVIEW KA #1 SAWAAL",
        "ping": {"x": 70, "y": 700, "scale": .58},
        "html": f"""<div id="hph"><div id="hphN"></div><div id="hphT">Patna</div><div id="hphImg"><div id="hspn"></div></div>
<div id="hphC">0:01</div></div>
<div id="hsrv">SERVER<br><span>USA</span></div><div id="hsea"></div><div id="hseaL">~ samundar ~</div>
{pic("hpk", 210, 1052)}""",
        "css": f"""
#hph {{ position:absolute; left:560px; top:640px; width:340px; height:400px; border-radius:46px; background:{T['panel']}; border:6px solid {T['line']}; }}
#hphN {{ position:absolute; left:120px; top:14px; width:100px; height:20px; border-radius:10px; background:{T['navy900']}; }}
#hphT {{ position:absolute; left:0; right:0; top:50px; text-align:center; font-size:34px; font-weight:800; color:{T['body']}; }}
#hphImg {{ position:absolute; left:40px; right:40px; top:110px; height:180px; border-radius:18px; background:{T['line']}; }}
#hspn {{ position:absolute; left:95px; top:55px; width:60px; height:60px; border-radius:50%; border:8px solid {T['panel']}; border-top-color:{T['cyan']}; }}
#hphC {{ position:absolute; left:0; right:0; top:310px; text-align:center; font-size:42px; font-weight:800; color:{T['red']}; }}
#hsrv {{ position:absolute; left:80px; top:1010px; width:120px; height:110px; border-radius:18px; background:{T['panel']}; border:4px solid {T['cyan']};
  text-align:center; padding-top:22px; box-sizing:border-box; font-size:22px; font-weight:800; color:{T['body']}; opacity:0; }}
#hsrv span {{ color:{T['cyan']}; font-size:28px; }}
#hsea {{ position:absolute; left:210px; width:700px; top:1076px; height:0; border-top:6px dashed {T['line']}; opacity:0; }}
#hseaL {{ position:absolute; left:300px; width:500px; top:1094px; text-align:center; font-size:26px; font-weight:800; color:{T['cyan']}; opacity:0; }}
{PHOTO_CSS}
""",
        "js": HELP + f"""
P.face(0, "q", E[0] - .5);
tl.to("#hspn", {{ rotation: 360 * Math.ceil(E[0] * 1.5), duration: E[0], ease: "none" }}, 0);
for (let s = 2; s <= Math.floor(E[0]) + 1; s++) tl.set("#hphC", {{ textContent: "0:0" + s }}, (s - 1) * .9);
pop("#hsrv", {k['usa']:.3f});
tl.fromTo("#hph", {{ scale: 1.08 }}, {{ scale: 1, duration: .3 }}, {k['patna']:.3f});
tl.to("#hsea, #hseaL", {{ opacity: 1, duration: .3 }}, {k['samundar']:.3f} - .2);
tl.to("#hpk", {{ opacity: 1, duration: .2 }}, {k['samundar']:.3f})
  .to("#hpk", {{ x: 340, duration: E[0] - {k['samundar']:.3f}, ease: "none" }}, {k['samundar']:.3f});
tl.to("#hph", {{ x: 8, duration: .05, yoyo: true, repeat: 7 }}, {k['slow']:.3f})
  .to("#hph", {{ borderColor: TOK.red, duration: .2 }}, {k['slow']:.3f});
P.shake({k['slow']:.3f});
""",
        "sfx": [(k["usa"], "pop"), (k["samundar"], "tick"), (k["slow"], "buzz")],
    }


# ───────────── lines 2-6: one map — origin (USA) | sea | India with edge godowns ─────────────
ORG = (60, 210)                     # origin card (left, top) inside the stage box
CITIES = {"del": ("Delhi", 640, 90), "pat": ("Patna", 815, 200), "mum": ("Mumbai", 575, 290), "blr": ("Bengaluru", 665, 420)}
USER = (840, 360)                   # Patna user phone


def mapscene(tm):
    k = [K_of(tm, i) for i in range(1, 6)]
    godowns = "".join(f'<div class="gd" id="g{c}" style="left:{x}px;top:{y}px"><s></s><em>{n}</em></div>' for c, (n, x, y) in CITIES.items())
    users = "".join(f'<div class="ud" id="u{j}" style="left:{560 + (j % 10) * 38}px;top:{578 + (j // 10) * 36}px"></div>'
                    for j in range(20))
    html = f"""<div id="mbox">
<div class="chip8" id="cCDN">CDN = Content Delivery Network</div>
<div id="org"><b>ORIGIN</b><span>USA</span><div id="orgLoad"><i id="orgBar"></i></div></div>
<div id="sea"><i></i><i></i><i></i><em>samundar</em></div>
<div id="bigG"><s></s><em>EK HI GODOWN</em></div>
<div id="truck"></div>
{godowns}
<div id="uph"><span>Patna user</span></div>
{pic("pkO", ORG[0] + 78, ORG[1] + 98)}{pic("pkE", CITIES['pat'][1] + 23, CITIES['pat'][2] + 18)}{pic("pkN", ORG[0] + 78, ORG[1] + 98, True)}
<div id="ttl"><span id="ttlN">TTL 3</span></div>
<div id="sweep"></div>
{users}
<div class="tg8 red" id="tHafta">1 HAFTA DELIVERY</div><div class="tg8" id="tEdge">EDGE SERVERS = USER KE PAAS</div>
<div class="tg8 red" id="tMiss">MISS: EDGE KE PAAS NAHI</div><div class="tg8" id="tCopy">COPY SAVED ✓</div>
<div class="tg8" id="tHit">HIT: PAGE TURANT ✓</div><div class="tg8 red" id="tOld">PURANI COPY!</div>
<div class="tg8" id="tPurge">PURGE ✓ NAYI COPY</div>
<svg id="arr" width="1080" height="650"><path id="arrP" d="M {CITIES['pat'][1]} {CITIES['pat'][2] + 40} C 640 -80, 380 -40, {ORG[0] + 180} {ORG[1] + 60}"
  fill="none" stroke="{T['red']}" stroke-width="6" stroke-dasharray="14 12" /></svg>
</div>"""
    css = f"""
#mbox {{ position:absolute; left:0; top:{SY}px; width:1080px; height:{rk.LAYOUT['stage_h']}px; }}
.chip8 {{ position:absolute; left:140px; width:800px; top:0px; text-align:center; font-size:38px; font-weight:800; color:{T['navy900']};
  background:{T['cyan']}; border-radius:16px; padding:8px 0; opacity:0; }}
#org {{ position:absolute; left:{ORG[0]}px; top:{ORG[1]}px; width:220px; height:240px; border-radius:24px; background:{T['panel']}; border:5px solid {T['cyan']}; opacity:0; }}
#org b {{ position:absolute; left:0; right:0; top:22px; text-align:center; font-size:34px; font-weight:800; color:{T['body']}; }}
#org span {{ position:absolute; left:0; right:0; top:62px; text-align:center; font-size:26px; font-weight:800; color:{T['cyan']}; }}
#orgLoad {{ position:absolute; left:24px; right:24px; bottom:22px; height:18px; border-radius:9px; background:{T['line']}; overflow:hidden; }}
#orgBar {{ position:absolute; left:0; top:0; bottom:0; width:30%; background:{T['green']}; }}
#sea {{ position:absolute; left:300px; width:240px; top:210px; height:240px; opacity:0; }}
#sea i {{ position:absolute; left:0; right:0; height:0; border-top:6px dotted {T['cyan']}; opacity:.55; }}
#sea em {{ position:absolute; left:0; right:0; top:200px; text-align:center; font-style:normal; font-size:26px; font-weight:800; color:{T['cyan']}; }}
#sea i:nth-child(1) {{ top:60px; }} #sea i:nth-child(2) {{ top:120px; }} #sea i:nth-child(3) {{ top:180px; }}
#bigG {{ position:absolute; left:300px; top:150px; width:240px; height:200px; opacity:0; }}
#bigG s, .gd s {{ position:absolute; left:0; right:0; bottom:40px; top:30px; background:{T['ear']}; border-radius:6px 6px 0 0; }}
#bigG s::before, .gd s::before {{ content:""; position:absolute; left:-10px; right:-10px; top:-30px; height:34px; background:{T['muted']};
  clip-path:polygon(0 100%, 50% 0, 100% 100%); }}
#bigG em, .gd em {{ position:absolute; left:-40px; right:-40px; bottom:0; text-align:center; font-style:normal; font-size:30px; font-weight:800; color:{T['body']}; }}
#truck {{ position:absolute; left:560px; top:280px; width:70px; height:40px; border-radius:8px; background:{T['cyan']}; opacity:0; }}
.gd {{ position:absolute; width:120px; height:130px; opacity:0; }}
.gd em {{ font-size:28px; color:{T['cyan']}; }}
#uph {{ position:absolute; left:{USER[0]}px; top:{USER[1]}px; width:90px; height:130px; border-radius:18px; background:{T['panel']}; border:5px solid {T['body']}; opacity:0; }}
#uph span {{ position:absolute; left:-60px; right:-60px; top:136px; text-align:center; font-size:26px; font-weight:800; color:{T['body']}; }}
.ud {{ position:absolute; width:22px; height:22px; border-radius:50%; background:{T['ear']}; opacity:0; }}
#ttl {{ position:absolute; left:{CITIES['pat'][1] - 120}px; top:{CITIES['pat'][2] - 10}px; width:110px; height:110px; border-radius:50%;
  border:8px solid {T['cyan']}; background:{T['navy900']}; opacity:0; }}
#ttl span {{ position:absolute; left:0; right:0; top:32px; text-align:center; font-size:28px; font-weight:800; color:{T['body']}; }}
#sweep {{ position:absolute; left:560px; top:40px; width:30px; height:560px; border-radius:15px; background:{T['green']}; opacity:0; }}
#arr {{ position:absolute; left:0; top:0; opacity:0; }}
.tg8 {{ position:absolute; left:140px; width:800px; top:0px; text-align:center; font-size:36px; font-weight:800; color:{T['navy900']};
  background:{T['green']}; border-radius:14px; padding:8px 0; opacity:0; z-index:5; }}
.tg8.red {{ background:{T['red']}; color:#fff; }}
#tHafta {{ top:580px; }}
{PHOTO_CSS}
"""
    pat = CITIES["pat"]
    js = ("const q2 = " + json.dumps(k[0]) + ", q3 = " + json.dumps(k[1]) + ", q4 = " + json.dumps(k[2]) +
          ", q5 = " + json.dumps(k[3]) + ", q6 = " + json.dumps(k[4]) + ";\n" + HELP + f"""
// 2 · CDN named; one central godown -> a slow truck to Patna = a week
pop("#cCDN", q2.cdn);
tl.to("#org", {{ opacity: 1, duration: .3 }}, S[1] + .1);
pop("#bigG", q2.godown - .3);
tl.to("#truck", {{ opacity: 1, duration: .2 }}, q2.godown)
  .to("#truck", {{ x: 200, y: -60, duration: E[1] - q2.godown, ease: "none" }}, q2.godown);
pop("#uph", q2.godown + .2);
tagIn("#tHafta", q2.hafta - .1, E[1] - q2.hafta + .1);
P.face(q2.hafta, "x", .8);
// 3 · small godowns in every city = edge servers, next to the user
tl.to("#bigG, #truck, #cCDN", {{ opacity: 0, duration: .25 }}, S[2]).to("#sea", {{ opacity: 1, duration: .3 }}, S[2]);
["#gdel", "#gpat", "#gmum", "#gblr"].forEach((g, j) => pop(g, q3.shehar + j * .18));
tl.to(".gd em", {{ color: TOK.green, duration: .2 }}, q3.edge);
tl.fromTo("#gpat", {{ scale: 1.15 }}, {{ scale: 1, duration: .4 }}, q3.paas);
tagIn("#tEdge", q3.edge, E[2] - q3.edge + .05);
P.glow(q3.paas, TOK.green, .8);
// 4 · first request: edge is empty (miss) -> fetch from origin -> keep a copy
tl.fromTo("#uph", {{ y: -12 }}, {{ y: 0, duration: .3, ease: "bounce.out" }}, q4.maangi);
tagIn("#tMiss", q4.edge, q4.laata - q4.edge);
tl.to("#gpat s", {{ background: TOK.red, duration: .2 }}, q4.edge).fromTo("#gpat", {{ x: -6 }}, {{ x: 0, duration: .3, ease: "elastic.out(1,.3)" }}, q4.edge);
tl.to("#arr", {{ opacity: 1, duration: .2 }}, q4.origin).fromTo("#arrP", {{ strokeDashoffset: 200 }}, {{ strokeDashoffset: 0, duration: .6, ease: "none" }}, q4.origin);
tl.to("#pkO", {{ opacity: 1, duration: .15 }}, q4.origin + .2)
  .to("#pkO", {{ x: {pat[1] + 23 - ORG[0] - 78}, y: {pat[2] + 18 - ORG[1] - 98}, duration: q4.copy - q4.laata, ease: "power1.inOut" }}, q4.laata)
  .set("#pkO", {{ opacity: 0 }}, q4.copy).set("#pkE", {{ opacity: 1 }}, q4.copy)
  .to("#arr", {{ opacity: 0, duration: .2 }}, q4.copy);
tl.to("#gpat s", {{ background: TOK.green, duration: .25 }}, q4.copy);
tagIn("#tCopy", q4.copy, E[3] - q4.copy + .05);
P.face(q4.edge, "q", q4.copy - q4.edge);
// 5 · next thousand users served straight from the edge; origin load drops
tl.to(".ud", {{ opacity: 1, duration: .1, stagger: .03 }}, q5.hazaar);
tl.to(".ud", {{ background: TOK.green, duration: .1, stagger: .03 }}, q5.edge);
tagIn("#tHit", q5.turant, E[4] - q5.turant + .05);
tl.to("#orgBar", {{ width: "80%", duration: .2 }}, S[4]).to("#orgBar", {{ width: "12%", duration: .6 }}, q5.load - .2)
  .to("#org", {{ borderColor: TOK.green, duration: .3 }}, q5.load);
P.glow(q5.turant, TOK.green, .8);
// 6 · photo changed at the origin, edge still has the old copy -> TTL expires it, or purge now
tl.to(".ud", {{ opacity: 0, duration: .2 }}, S[5]);
pop("#pkN", q6.badli);
tl.to("#pkE", {{ borderColor: TOK.red, duration: .2 }}, q6.purani).to("#gpat s", {{ background: TOK.red, duration: .2 }}, q6.purani);
tagIn("#tOld", q6.purani, q6.ttl - q6.purani);
pop("#ttl", q6.ttl);
["TTL 2", "TTL 1", "TTL 0"].forEach((s, j) => tl.set("#ttlN", {{ textContent: s }}, q6.ttl + (q6.expire - q6.ttl) * (j + 1) / 3));
tl.to("#pkE", {{ opacity: .25, duration: .3 }}, q6.expire);
tl.to("#sweep", {{ opacity: .9, duration: .1 }}, q6.purge).to("#sweep", {{ x: 360, duration: .45, ease: "power2.in" }}, q6.purge)
  .to("#sweep", {{ opacity: 0, duration: .1 }}, q6.purge + .45)
  .to("#pkE", {{ opacity: 0, duration: .1 }}, q6.purge + .2)
  .to("#ttl", {{ opacity: 0, duration: .2 }}, q6.purge);
tl.to("#pkN", {{ x: {pat[1] + 23 - ORG[0] - 78}, y: {pat[2] + 18 - ORG[1] - 98}, duration: .5, ease: "power2.inOut" }}, q6.purge + .3)
  .to("#gpat s", {{ background: TOK.green, duration: .2 }}, q6.purge + .8);
tagIn("#tPurge", q6.purge + .2, E[5] - q6.purge);
P.face(q6.purani, "x", .9); P.glow(q6.purge + .4, TOK.green, .8);
""")
    sfx = [(k[0]["cdn"], "pop"), (k[0]["hafta"], "buzz"), (k[1]["edge"], "ding"), (k[2]["edge"], "buzz"), (k[2]["copy"], "ding"),
           (k[3]["turant"], "ding"), (k[4]["purani"], "buzz"), (k[4]["expire"], "tick"), (k[4]["purge"], "ding")]
    return {"id": "map", "lines": (2, 6), "html": html, "css": css, "js": js, "sfx": sfx}


def recap(tm):
    ticks = [tm.at(6, F[6][k]) - .05 for k in ("cache", "latency", "load")]
    rows = ["CDN = content user ke paas cache", "Latency kam", "Origin load kam"]
    return {
        "id": "recap", "lines": (7, 7),
        "html": "\n".join(f'<div class="rc" id="rc{j}"><span class="ck">{rk.ICONS["check"]}</span>{t}</div>' for j, t in enumerate(rows)),
        "css": f"""
#recap .rc {{ position:absolute; left:90px; right:130px; height:140px; display:flex; align-items:center; gap:30px; padding:0 36px;
  font-size:42px; font-weight:700; border-radius:30px; background:{T['panel']}; border:5px solid {T['line']}; }}
#recap .ck {{ flex:none; width:80px; height:80px; border-radius:50%; display:flex; align-items:center; justify-content:center; font-size:52px; font-weight:800; }}
#rc0 {{ top:520px; }} #rc1 {{ top:700px; }} #rc2 {{ top:880px; }}
""",
        "js": f"""
tl.from("#recap .rc", {{ x: -80, opacity: 0, duration: .4, stagger: .12, ease: "power3.out" }}, S[6] + .05);
tl.set("#recap .ck", {{ background: TOK.line, color: TOK.line }}, 0);
{json.dumps(ticks)}.forEach((t, k) => {{
  tl.to("#rc" + k + " .ck", {{ background: TOK.green, color: TOK.navy900, duration: .2 }}, t)
    .fromTo("#rc" + k + " .ck", {{ scale: .5 }}, {{ scale: 1, duration: .35, ease: "back.out(3)" }}, t)
    .to("#rc" + k, {{ borderColor: TOK.green, scale: 1.03, duration: .2 }}, t).to("#rc" + k, {{ scale: 1, duration: .25 }}, t + .25);
}});
P.face({ticks[0]:.3f}, "ok", {tm.E[6] - ticks[0] - .1:.3f}); P.glow({ticks[2]:.3f}, TOK.green, .8);
""",
        "sfx": [(t, "ding") for t in ticks],
    }


REEL = {
    "title": "CDN in 40 seconds",
    "hook": hook,
    "cta": {"save": "SAVE KAR LO", "sub": "Roz 1 System Design concept", "next": "Next: *DB Replication*", "follow_at": .5},
}


def build(voice=None, target=TARGET, out="index.html", prefix=""):
    return rk.build(ROOT, reel=REEL, lines=LINES, scenes=[mapscene, recap], voice_dir=voice or VOICE,
                    target=target, out_name=out, prefix=prefix, defaults=[5.0] * len(LINES))


if __name__ == "__main__":
    rk.cli(build)
