#!/usr/bin/env python3
"""Reel 06 — Rate Limiting. Built on template/reelkit.py (see template/README.md).

Pipeline v2: voice = ElevenLabs v3 "Bunty" whole take split into voice/bunty-full/voNN.wav.
  python3 build.py                     -> index.html (render source)
  npx --yes hyperframes@0.8.162 render --fps=30 --quality=high --output=out/reel06.mp4
Beat fractions (F below) come from the ElevenLabs character timestamps (voice/bunty-full/align.json).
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
SAMOSA = "#E8B04B"

# word-start fractions per line (0-based line index), from align.json
F = {
    0: {"teen": .10, "try": .49, "kyun": .91},
    1: {"rate": .05, "canteen": .35, "limited": .56, "warna": .71, "saare": .82},
    2: {"bots": .12, "hazaar": .29, "slow": .81},
    3: {"fixed": .14, "ghante": .33, "badla": .70, "zero": .95},
    4: {"last": .25, "first": .53, "do": .76},
    5: {"sliding": .13, "ghadi": .38, "pichhle": .75},
    6: {"token": .11, "box": .41, "max": .56, "barah": .76},
    7: {"paanch": .13, "burst": .37, "dheere": .68, "avg": .86},
    8: {"khaali": .04, "four": .32, "retry": .69},
    9: {"api": .14, "user": .35, "redis": .65, "sab": .77},
    10: {"user": .11, "token": .51, "limit": .74},
}


def K_of(tm, i):
    return {k: round(tm.at(i, f), 3) for k, f in F[i].items()}


# ───────────────────────── hook: OTP locked ─────────────────────────
def hook(tm):
    k = K_of(tm, 0)
    boxes = "".join(f'<div class="ob" id="ob{j}">{d}</div>' for j, d in enumerate("4729"))
    return {
        "title": ["RATE", "*LIMITING*"], "size": 104, "chip": "INTERVIEW KA #1 SAWAAL",
        "ping": {"x": 70, "y": 700, "scale": .58},
        "html": f'''<div id="phone"><div id="pnotch"></div><div id="plab">Enter OTP</div>
<div id="orow">{boxes}</div><div id="patt">GALAT OTP 3/3</div>
<div id="toast"><b>Try again after</b><span id="cd">30s</span></div></div>''',
        "css": f"""
#phone {{ position:absolute; left:540px; top:640px; width:370px; height:440px; border-radius:46px; background:{T['panel']};
  border:6px solid {T['line']}; }}
#pnotch {{ position:absolute; left:135px; top:14px; width:100px; height:20px; border-radius:10px; background:{T['navy900']}; }}
#plab {{ position:absolute; left:0; right:0; top:62px; text-align:center; font-size:34px; font-weight:700; color:{T['muted']}; }}
#orow {{ position:absolute; left:33px; top:122px; display:flex; gap:16px; }}
.ob {{ width:66px; height:84px; border-radius:14px; border:4px solid {T['red']}; background:rgba(244,63,94,.15);
  display:flex; align-items:center; justify-content:center; font-size:44px; font-weight:800; color:{T['body']}; }}
#patt {{ position:absolute; left:0; right:0; top:236px; text-align:center; font-size:30px; font-weight:800; color:{T['red']}; }}
#toast {{ position:absolute; left:20px; right:20px; top:300px; height:110px; border-radius:22px; background:{T['red']}; color:#fff;
  display:flex; flex-direction:column; align-items:center; justify-content:center; font-size:30px; opacity:0; }}
#toast b {{ font-weight:700; }} #cd {{ font-size:44px; font-weight:800; }}
""",
        "js": f"""
P.face(0, "x", {k['try'] - .1:.3f});
tl.to("#orow", {{ x: 8, duration: .05, yoyo: true, repeat: 7 }}, .05);
[1, 2, 3].forEach((n, i) => {{ const t = {k['teen']:.3f} + .32 * i;
  tl.set("#patt", {{ textContent: "GALAT OTP " + n + "/3" }}, t).to("#orow", {{ x: 8, duration: .05, yoyo: true, repeat: 5 }}, t)
    .fromTo("#patt", {{ scale: 1.3 }}, {{ scale: 1, duration: .2 }}, t); }});
tl.to("#toast", {{ opacity: 1, duration: .2 }}, {k['try']:.3f}).fromTo("#toast", {{ y: 60 }}, {{ y: 0, duration: .35, ease: "back.out(2)" }}, {k['try']:.3f})
  .to(".ob", {{ opacity: .35, duration: .3 }}, {k['try']:.3f});
[29, 28, 27, 26].forEach((s, i) => tl.set("#cd", {{ textContent: s + "s" }}, {k['try']:.3f} + .6 + .5 * i));
P.shake({k['try']:.3f}); P.face({k['kyun']:.3f}, "q", E[0] - {k['kyun']:.3f} - .1); P.glow({k['kyun']:.3f}, TOK.cyan, .8);
""",
        "sfx": [(k["teen"], "buzz"), (k["teen"] + .32, "buzz"), (k["teen"] + .64, "buzz"), (k["try"], "pop")],
    }


# ───────────────────────── lines 2-3: canteen -> server overload ─────────────────────────
PX = [190, 370, 550, 730]   # person centres


def canteen(tm):
    a, b = K_of(tm, 1), K_of(tm, 2)
    sam = "".join(f'<div class="sm" id="sm{j}" style="left:{190 + 76 * j}px"></div>' for j in range(8))
    ppl = "".join(f'<div class="pp" id="pp{j}" style="left:{x - 50}px"><i></i><u></u><em id="pl{j}">BANDA</em></div>' for j, x in enumerate(PX))
    cps = "".join(f'<div class="cpn" id="cp{j}" style="left:{x - 58}px">COUPON</div>' for j, x in enumerate(PX[:3]))
    bots = "".join(f'<div class="bq" id="bq{j}"></div>' for j in range(14))
    html = f"""<div id="cbox">
<div id="ctr">CANTEEN</div>{sam}{ppl}{cps}{bots}
<div class="tg red" id="tGreedy">EK HI BANDA SAB LE GAYA</div>
<div class="tg red" id="tDown">SERVER SLOW / DOWN</div></div>"""
    css = f"""
#cbox {{ position:absolute; left:0; top:{SY}px; width:1080px; height:{rk.LAYOUT['stage_h']}px; }}
#ctr {{ position:absolute; left:150px; width:660px; top:10px; height:80px; border-radius:20px; background:{T['panel']};
  border:5px solid {T['line']}; text-align:center; line-height:80px; font-size:42px; font-weight:800; color:{T['body']}; opacity:0; }}
.sm {{ position:absolute; top:110px; width:62px; height:54px; background:{SAMOSA}; clip-path:polygon(50% 0,100% 100%,0 100%); opacity:0; }}
.pp {{ position:absolute; top:300px; width:100px; height:200px; opacity:0; }}
.pp i {{ position:absolute; left:28px; top:0; width:44px; height:44px; border-radius:50%; background:{T['body']}; }}
.pp u {{ position:absolute; left:10px; top:52px; width:80px; height:90px; border-radius:30px 30px 12px 12px; background:{T['ear']}; }}
.pp em {{ position:absolute; left:-30px; right:-30px; top:150px; text-align:center; font-style:normal; font-size:28px; font-weight:800; color:{T['muted']}; }}
#pp3 u {{ background:{T['red']}; }}
.cpn {{ position:absolute; top:470px; width:116px; height:46px; border-radius:10px; border:3px dashed {T['green']}; background:rgba(34,197,94,.15);
  text-align:center; line-height:40px; font-size:22px; font-weight:800; color:{T['green']}; opacity:0; }}
.bq {{ position:absolute; left:760px; top:430px; width:26px; height:26px; border-radius:50%; background:{T['red']}; opacity:0; }}
.tg {{ position:absolute; left:220px; width:640px; top:576px; text-align:center; font-size:36px; font-weight:800; color:{T['navy900']};
  background:{T['green']}; border-radius:14px; padding:8px 0; opacity:0; z-index:5; }}
.tg.red {{ background:{T['red']}; color:#fff; }}
"""
    js = "const qA = " + json.dumps(a) + ", qB = " + json.dumps(b) + ";\n" + """
function tagIn(sel, t, hold) { tl.to(sel, { opacity: 1, duration: .15 }, t).fromTo(sel, { scale: .4 }, { scale: 1, duration: .3, ease: "back.out(3)" }, t).to(sel, { opacity: 0, duration: .2 }, t + hold); }
// 2 · canteen: limited coupons, else one guy takes all the samosas
tl.to("#ctr", { opacity: 1, duration: .3 }, S[1] + .05).to(".sm", { opacity: 1, duration: .2, stagger: .05 }, S[1] + .15)
  .to(".pp", { opacity: 1, duration: .25, stagger: .1 }, qA.canteen)
  .to(".cpn", { opacity: 1, duration: .2, stagger: .12 }, qA.limited).fromTo(".cpn", { y: -40 }, { y: 0, duration: .3, stagger: .12, ease: "back.out(2)" }, qA.limited)
  .to("#pp3", { y: -150, duration: .4, ease: "power2.out" }, qA.warna)
  .to("#pp3", { x: 6, duration: .05, yoyo: true, repeat: 5 }, qA.warna + .4);
for (let j = 0; j < 8; j++) tl.to("#sm" + j, { x: 730 - 31 - (190 + 76 * j) + (j % 3) * 10, y: 60 + (j % 2) * 20, scale: .6, duration: .45, ease: "power2.in" }, qA.saare + .05 * j);
tagIn("#tGreedy", qA.saare + .2, E[1] - qA.saare - .2);
P.face(qA.saare, "x", 1.0);
// 3 · same on a server: bots flood it, real users suffer
tl.to(".sm, .cpn", { opacity: 0, duration: .25 }, S[2]).to("#pp3", { opacity: 0, duration: .25 }, S[2])
  .set("#ctr", { textContent: "SERVER", borderColor: TOK.cyan }, S[2] + .1)
  .set("#pl0, #pl1, #pl2", { textContent: "USER" }, S[2] + .1)
  .to("#ctr", { scale: 1.05, duration: .2, yoyo: true, repeat: 1 }, qB.bots);
for (let j = 0; j < 14; j++) {
  const t = qB.bots + .12 * j;
  tl.set("#bq" + j, { x: (j % 3) * 40, y: (j % 4) * 30, opacity: 1 }, t)
    .to("#bq" + j, { x: -300 + (j % 5) * 50, y: -380, duration: .55, ease: "power1.in" }, t)
    .set("#bq" + j, { opacity: 0 }, t + .55)
    .set("#bq" + j, { x: (j % 3) * 40, y: (j % 4) * 30, opacity: 1 }, t + 1.7)
    .to("#bq" + j, { x: -300 + (j % 5) * 50, y: -380, duration: .5, ease: "power1.in" }, t + 1.7)
    .set("#bq" + j, { opacity: 0 }, t + 2.2);
}
tl.to("#ctr", { borderColor: TOK.red, color: TOK.red, duration: .2 }, qB.slow).to("#ctr", { x: 8, duration: .05, yoyo: true, repeat: 9 }, qB.slow)
  .set("#ctr", { textContent: "SERVER ✕" }, qB.slow)
  .to("#pp0, #pp1, #pp2", { opacity: .4, duration: .3 }, qB.slow);
tagIn("#tDown", qB.slow, E[2] - qB.slow + .05);
P.face(qB.slow, "x", 1.0);
"""
    sfx = [(a["limited"], "pop"), (a["saare"], "buzz"), (b["hazaar"], "tick"), (b["slow"], "buzz")]
    return {"id": "canteen", "lines": (2, 3), "html": html, "css": css, "js": js, "sfx": sfx}


# ───────────────────────── lines 4-6: fixed window -> boundary burst -> sliding window ─────────────────────────
X0, XB, X1 = 90, 510, 930        # window edges (hour 1 | hour 2)
D1 = [150, 230, 300, 380, 450]   # line 4: spread coupons in hour 1
DL = [380, 405, 430, 455, 480]   # line 5: bunched at the end of hour 1
DR = [540, 565, 590, 615, 640]   # line 5: bunched at the start of hour 2


def windows(tm):
    c, d, e = K_of(tm, 3), K_of(tm, 4), K_of(tm, 5)
    dots = "".join(f'<div class="cd" id="d{j}" style="left:{x - 18}px"></div>' for j, x in enumerate(D1))
    dots2 = "".join(f'<div class="cd" id="e{j}" style="left:{x - 18}px"><s>✕</s></div>' for j, x in enumerate(DR))
    html = f"""<div id="wbox">
<div class="wc" id="wcF">FIXED WINDOW</div><div class="wc" id="wcS">SLIDING WINDOW</div>
<div class="win" id="w1"></div><div class="win" id="w2"></div><div id="bnd"></div>
<div class="wl" style="left:{X0}px">GHANTA 1</div><div class="wl" style="left:{XB}px">GHANTA 2</div>
<div class="cn" id="cn1" style="left:{X0 + 130}px">0/5</div><div class="cn" id="cn2" style="left:{XB + 130}px">0/5</div>
{dots}{dots2}
<div id="brk"><span>2 MIN</span></div>
<div id="sw"><span id="swc">60 MIN: 5/5</span></div>
<div class="tg red" id="tTen">DO MINUTE MEIN 10!</div>
<div class="tg" id="tSlide">HAMESHA PICHHLE 60 MIN</div></div>"""
    css = f"""
#wbox {{ position:absolute; left:0; top:{SY}px; width:1080px; height:{rk.LAYOUT['stage_h']}px; opacity:0; }}
.wc {{ position:absolute; left:290px; width:500px; top:20px; text-align:center; font-size:40px; font-weight:800; color:{T['navy900']};
  background:{T['cyan']}; border-radius:16px; padding:8px 0; opacity:0; }}
.win {{ position:absolute; top:250px; height:160px; background:rgba(19,33,61,.7); border:4px solid {T['line']}; }}
#w1 {{ left:{X0}px; width:{XB - X0}px; border-radius:22px 0 0 22px; }} #w2 {{ left:{XB}px; width:{X1 - XB}px; border-radius:0 22px 22px 0; }}
#bnd {{ position:absolute; left:{XB - 3}px; top:230px; width:6px; height:200px; background:{T['body']}; border-radius:3px; }}
.wl {{ position:absolute; top:425px; width:{XB - X0}px; text-align:center; font-size:30px; font-weight:800; color:{T['muted']}; }}
.cn {{ position:absolute; top:150px; width:160px; text-align:center; font-size:44px; font-weight:800; color:{T['body']};
  background:{T['panel']}; border:4px solid {T['line']}; border-radius:16px; padding:4px 0; }}
.cd {{ position:absolute; top:312px; width:36px; height:36px; border-radius:50%; background:{T['cyan']}; opacity:0; }}
.cd s {{ position:absolute; inset:0; text-decoration:none; text-align:center; line-height:36px; font-size:28px; font-weight:800; color:#fff; opacity:0; }}
#brk {{ position:absolute; left:{DL[0] - 30}px; width:{DR[-1] - DL[0] + 60}px; top:236px; height:188px; border:6px solid {T['red']};
  border-radius:20px; opacity:0; }}
#brk span {{ position:absolute; left:0; right:0; top:-54px; text-align:center; font-size:34px; font-weight:800; color:{T['red']}; }}
#sw {{ position:absolute; left:{X0 - 10}px; width:{XB - X0 + 20}px; top:236px; height:188px; border:6px dashed {T['cyan']};
  border-radius:22px; background:rgba(56,189,248,.10); opacity:0; }}
#sw span {{ position:absolute; left:0; right:0; top:12px; text-align:center; font-size:34px; font-weight:800; color:{T['cyan']}; }}
"""
    js = "const qC = " + json.dumps(c) + ", qD = " + json.dumps(d) + ", qG = " + json.dumps(e) + \
         ", DL = " + json.dumps(DL) + ", D1 = " + json.dumps(D1) + ";\n" + """
function tagIn(sel, t, hold) { tl.to(sel, { opacity: 1, duration: .15 }, t).fromTo(sel, { scale: .4 }, { scale: 1, duration: .3, ease: "back.out(3)" }, t).to(sel, { opacity: 0, duration: .2 }, t + hold); }
function pop(sel, t) { tl.to(sel, { opacity: 1, duration: .15 }, t).fromTo(sel, { scale: .3 }, { scale: 1, duration: .3, ease: "back.out(3)" }, t); }
tl.to("#canteen", { opacity: 0, duration: .25 }, S[3]).to("#wbox", { opacity: 1, duration: .3 }, S[3]);
// 4 · fixed window: 5 coupons per hour, counter resets when the hour changes
pop("#wcF", qC.fixed);
for (let j = 0; j < 5; j++) { const t = qC.ghante + .2 * j; pop("#d" + j, t); tl.set("#cn1", { textContent: (j + 1) + "/5" }, t); }
tl.to("#bnd", { background: TOK.cyan, scaleY: 1.15, duration: .2, yoyo: true, repeat: 3 }, qC.badla)
  .to("#cn2", { borderColor: TOK.green, color: TOK.green, duration: .2 }, qC.badla)
  .fromTo("#cn2", { scale: 1.3 }, { scale: 1, duration: .3, ease: "back.out(3)" }, qC.zero);
// 5 · problem: 5 at the end of hour 1 + 5 at the start of hour 2 = 10 in two minutes
tl.set("#cn1", { textContent: "0/5" }, S[4]).set("#cn2", { textContent: "0/5", borderColor: TOK.line, color: TOK.body }, S[4]);
for (let j = 0; j < 5; j++) { tl.to("#d" + j, { x: DL[j] - D1[j], duration: .4, ease: "power2.inOut" }, qD.last + .05 * j); tl.set("#cn1", { textContent: (j + 1) + "/5" }, qD.last + .1 * j); }
for (let j = 0; j < 5; j++) { const t = qD.first + .1 * j; pop("#e" + j, t); tl.set("#cn2", { textContent: (j + 1) + "/5" }, t); }
pop("#brk", qD.do); tl.to("#brk", { x: 6, duration: .05, yoyo: true, repeat: 7 }, qD.do + .2);
tagIn("#tTen", qD.do + .1, E[4] - qD.do);
P.face(qD.do, "x", 1.0);
// 6 · sliding window: always count the last 60 minutes -> the second burst is blocked
tl.to("#brk", { opacity: 0, duration: .2 }, S[5]).to("#wcF", { opacity: 0, duration: .15 }, qG.sliding);
pop("#wcS", qG.sliding);
tl.to("#sw", { opacity: 1, duration: .2 }, qG.sliding + .1)
  .to("#cn1, #cn2", { opacity: 0, duration: .2 }, qG.sliding).to("#bnd", { opacity: .3, duration: .3 }, qG.ghadi)
  .to("#sw", { x: 250, duration: Math.max(.6, qG.pichhle - qG.ghadi - .1), ease: "power1.inOut" }, qG.ghadi)
  .fromTo("#swc", { scale: 1.3 }, { scale: 1, duration: .3 }, qG.pichhle)
  .to("#e0, #e1, #e2, #e3, #e4", { background: TOK.red, duration: .2, stagger: .06 }, qG.pichhle + .1)
  .to(".cd s", { opacity: 1, duration: .15 }, qG.pichhle + .1);
tagIn("#tSlide", qG.pichhle + .3, E[5] - qG.pichhle - .25);
P.glow(qG.pichhle + .3, TOK.green, .8);
"""
    sfx = [(c["fixed"], "pop")] + [(c["ghante"] + .2 * j, "tick") for j in range(5)] + \
          [(c["badla"], "pop"), (d["first"], "tick"), (d["do"], "buzz"), (e["sliding"], "pop"), (e["pichhle"] + .1, "buzz"), (e["pichhle"] + .3, "ding")]
    return {"id": "windows", "lines": (4, 6), "html": html, "css": css, "js": js, "sfx": sfx}


# ───────────────────────── lines 7-10: token bucket -> 429 -> where it lives ─────────────────────────
def bucket(tm):
    g, h, m, n = K_of(tm, 6), K_of(tm, 7), K_of(tm, 8), K_of(tm, 9)
    toks = "".join(f'<div class="tk" id="tk{j}" style="top:{392 - 66 * j}px">COUPON</div>' for j in range(5))
    sams = "".join(f'<div class="sm2" id="s2{j}" style="left:{690 + 44 * (j % 3)}px;top:{120 + 50 * (j // 3)}px"></div>' for j in range(5))
    gws = "".join(f'<div class="gw" id="gw{j}" style="top:{70 + 150 * j}px">API GATEWAY</div>' for j in range(3))
    cls = "".join(f'<div class="cl" id="cl{j}" style="top:{90 + 150 * j}px">{t}</div>' for j, t in enumerate(["USER 42", "IP 10.0.0.7", "USER 99"]))
    html = f"""<div id="bbox">
<div class="bc" id="bcT">TOKEN BUCKET</div>
<div id="bkt">{toks}</div>
<div class="side" id="sMax">MAX 5</div>
<div class="side" id="sRef">+1 har 12 min</div><div class="tk drip" id="drip">COUPON</div>
<div id="eat"><i></i><u></u></div>{sams}
<div id="r429"><b>429</b><span>Too Many Requests</span><em id="rRa">Retry-After: 720</em></div>
<div class="tg" id="tBurst">BURST ALLOWED</div><div class="tg" id="tAvg">AVERAGE CAPPED</div>
<div class="tg red" id="tEmpty">BOX KHAALI</div>
<div id="arch">{cls}{gws}
<svg id="asvg" width="1080" height="650" viewBox="0 0 1080 650">
{''.join(f'<line class="al" x1="250" y1="{115 + 150 * j}" x2="360" y2="{105 + 150 * j}" stroke="{T["line"]}" stroke-width="6"/>' for j in range(3))}
{''.join(f'<line class="rl" id="rl{j}" x1="610" y1="{105 + 150 * j}" x2="720" y2="290" stroke="{T["green"]}" stroke-width="6" stroke-dasharray="14 10" opacity="0"/>' for j in range(3))}
</svg>
<div id="rds"><b>REDIS</b><div class="kv" id="kv0">user:42 → 3</div><div class="kv" id="kv1">ip:10.0.0.7 → 0</div></div>
<div class="tg" id="tOne">SAB KA EK HI COUNTER</div></div></div>"""
    css = f"""
#bbox {{ position:absolute; left:0; top:{SY}px; width:1080px; height:{rk.LAYOUT['stage_h']}px; opacity:0; }}
.bc {{ position:absolute; left:110px; width:380px; top:10px; text-align:center; font-size:38px; font-weight:800; color:{T['navy900']};
  background:{T['cyan']}; border-radius:16px; padding:8px 0; opacity:0; }}
#bkt {{ position:absolute; left:140px; top:80px; width:320px; height:400px; border:6px solid {T['cyan']}; border-top:none;
  border-radius:0 0 40px 40px; background:rgba(19,33,61,.6); opacity:0; }}
.tk {{ position:absolute; left:34px; width:240px; height:52px; border-radius:12px; border:3px dashed {T['green']}; background:#123A2A;
  text-align:center; line-height:46px; font-size:30px; font-weight:800; color:{T['green']}; opacity:0; }}
.tk.drip {{ left:174px; top:-20px; }}
.side {{ position:absolute; left:520px; width:300px; text-align:center; font-size:38px; font-weight:800; color:{T['cyan']};
  border:4px solid {T['cyan']}; border-radius:16px; padding:6px 0; opacity:0; }}
#sMax {{ top:110px; }} #sRef {{ top:250px; }}
#eat {{ position:absolute; left:760px; top:300px; width:100px; height:150px; opacity:0; }}
#eat i {{ position:absolute; left:28px; top:0; width:44px; height:44px; border-radius:50%; background:{T['body']}; }}
#eat u {{ position:absolute; left:10px; top:52px; width:80px; height:90px; border-radius:30px 30px 12px 12px; background:{T['ear']}; }}
.sm2 {{ position:absolute; width:40px; height:36px; background:{SAMOSA}; clip-path:polygon(50% 0,100% 100%,0 100%); opacity:0; }}
#r429 {{ position:absolute; left:520px; top:100px; width:410px; height:330px; border-radius:26px; background:{T['panel']};
  border:6px solid {T['red']}; opacity:0; }}
#r429 b {{ position:absolute; left:0; right:0; top:20px; text-align:center; font-size:110px; font-weight:800; color:{T['red']}; }}
#r429 span {{ position:absolute; left:0; right:0; top:170px; text-align:center; font-size:36px; font-weight:800; color:{T['body']}; }}
#r429 em {{ position:absolute; left:30px; right:30px; top:240px; text-align:center; font-style:normal; font-size:32px; font-weight:800;
  color:{T['muted']}; border-radius:12px; padding:8px 0; background:{T['navy900']}; }}
#arch {{ position:absolute; inset:0; opacity:0; }}
#asvg {{ position:absolute; left:0; top:0; }}
.cl {{ position:absolute; left:64px; width:190px; height:50px; border-radius:12px; background:{T['panel']}; border:3px solid {T['line']};
  text-align:center; line-height:44px; font-size:27px; font-weight:800; color:{T['body']}; opacity:0; }}
.gw {{ position:absolute; left:360px; width:250px; height:70px; border-radius:16px; background:{T['cyan']}; color:{T['navy900']};
  text-align:center; line-height:70px; font-size:32px; font-weight:800; opacity:0; }}
#rds {{ position:absolute; left:720px; top:170px; width:220px; height:240px; border-radius:30px / 20px; background:{T['panel']};
  border:5px solid {T['red']}; opacity:0; }}
#rds b {{ position:absolute; left:0; right:0; top:18px; text-align:center; font-size:38px; font-weight:800; color:{T['red']}; }}
.kv {{ position:absolute; left:12px; right:12px; height:44px; border-radius:10px; background:{T['navy900']}; text-align:center;
  line-height:44px; font-size:21px; font-weight:700; color:{T['body']}; opacity:0; }}
#kv0 {{ top:90px; }} #kv1 {{ top:150px; }}
"""
    js = "const qT = " + json.dumps(g) + ", qH = " + json.dumps(h) + ", qM = " + json.dumps(m) + ", qN = " + json.dumps(n) + ";\n" + """
function tagIn(sel, t, hold) { tl.to(sel, { opacity: 1, duration: .15 }, t).fromTo(sel, { scale: .4 }, { scale: 1, duration: .3, ease: "back.out(3)" }, t).to(sel, { opacity: 0, duration: .2 }, t + hold); }
function pop(sel, t) { tl.to(sel, { opacity: 1, duration: .15 }, t).fromTo(sel, { scale: .3 }, { scale: 1, duration: .3, ease: "back.out(3)" }, t); }
tl.to("#windows", { opacity: 0, duration: .25 }, S[6]).to("#bbox", { opacity: 1, duration: .3 }, S[6]);
// 7 · token bucket: box holds max 5 coupons, one new coupon every 12 minutes
pop("#bcT", qT.token); tl.to("#bkt", { opacity: 1, duration: .3 }, qT.token + .1);
for (let j = 0; j < 5; j++) tl.to("#tk" + j, { opacity: 1, duration: .15 }, qT.box + .12 * j).fromTo("#tk" + j, { y: -260 }, { y: 0, duration: .35, ease: "bounce.out" }, qT.box + .12 * j);
pop("#sMax", qT.max); pop("#sRef", qT.barah);
tl.to("#drip", { opacity: 1, duration: .1 }, qT.barah + .4).fromTo("#drip", { y: 0 }, { y: 40, duration: .4 }, qT.barah + .4).to("#drip", { opacity: 0, duration: .2 }, qT.barah + .8);
// 8 · grab 5 at once (burst) — but it refills slowly (average capped)
tl.to("#sMax", { opacity: 0, duration: .2 }, S[7]).to("#eat", { opacity: 1, duration: .25 }, S[7]);
for (let j = 0; j < 5; j++) tl.to("#tk" + (4 - j), { x: 600, y: 230 - 66 * (4 - j), scale: .5, opacity: 0, duration: .4, ease: "power2.in" }, qH.paanch + .08 * j);
tl.to(".sm2", { opacity: 1, duration: .2, stagger: .07 }, qH.paanch + .45);
tagIn("#tBurst", qH.burst, qH.avg - qH.burst - .1);
P.hop(qH.burst);
tl.to(".sm2", { opacity: 0, duration: .3 }, qH.dheere)
  .to("#sRef", { scale: 1.12, duration: .25, yoyo: true, repeat: 1 }, qH.dheere)
  .to("#tk0", { x: 0, y: -300, scale: 1, opacity: 0, duration: 0 }, qH.dheere - .05)
  .to("#tk0", { opacity: 1, duration: .1 }, qH.dheere).to("#tk0", { y: 0, duration: 1.0, ease: "power1.in" }, qH.dheere);
tagIn("#tAvg", qH.avg, E[7] - qH.avg + .05);
P.glow(qH.avg, TOK.green, .8);
// 9 · empty box -> 429 Too Many Requests + Retry-After
tl.to("#tk0", { opacity: 0, x: 600, duration: .3 }, S[8]).to("#sRef", { opacity: 0, duration: .2 }, S[8])
  .to("#bkt", { borderColor: TOK.red, duration: .2 }, qM.khaali).to("#bkt", { x: 8, duration: .05, yoyo: true, repeat: 7 }, qM.khaali + .1);
tagIn("#tEmpty", qM.khaali + .1, qM.four - qM.khaali - .2);
tl.to("#eat", { opacity: 0, duration: .2 }, qM.four - .2);
pop("#r429", qM.four);
tl.to("#rRa", { background: TOK.cyan, color: TOK.navy900, duration: .2 }, qM.retry).fromTo("#rRa", { scale: 1.15 }, { scale: 1, duration: .3 }, qM.retry);
P.face(qM.four, "x", 1.2);
// 10 · where it lives: API gateway, counter per user / IP in Redis, shared by every gateway instance
tl.to("#bcT, #bkt, #r429", { opacity: 0, duration: .25 }, S[9]).to("#arch", { opacity: 1, duration: .25 }, S[9]);
pop("#gw0", qN.api);
tl.to(".cl", { opacity: 1, duration: .2, stagger: .1 }, qN.user).to(".cl", { borderColor: TOK.cyan, duration: .2, stagger: .1 }, qN.user + .2);
pop("#rds", qN.redis); tl.to("#rl0", { opacity: 1, duration: .2 }, qN.redis + .2).to(".kv", { opacity: 1, duration: .2, stagger: .15 }, qN.redis + .2);
pop("#gw1", qN.sab); pop("#gw2", qN.sab + .12);
tl.to("#rl1, #rl2", { opacity: 1, duration: .2, stagger: .12 }, qN.sab + .25);
tagIn("#tOne", qN.sab + .4, E[9] - qN.sab - .35);
P.glow(qN.sab + .4, TOK.green, .8);
"""
    sfx = [(g["token"], "pop"), (g["box"], "tick"), (g["box"] + .36, "tick"), (h["paanch"], "pop"), (h["burst"], "ding"), (h["avg"], "ding"),
           (m["khaali"], "buzz"), (m["four"], "pop"), (n["api"], "pop"), (n["redis"], "pop"), (n["sab"] + .4, "ding")]
    return {"id": "bucket", "lines": (7, 10), "html": html, "css": css, "js": js, "sfx": sfx}


def recap(tm):
    ticks = [tm.at(10, f) - .05 for f in (F[10]["user"], F[10]["token"], F[10]["limit"])]
    rows = ["Har user / IP: requests cap", "Token bucket → burst OK", "Limit cross → 429 + Retry-After"]
    return {
        "id": "recap", "lines": (11, 11),
        "html": "\n".join(f'<div class="rc" id="rc{j}"><span class="ck">{rk.ICONS["check"]}</span>{t}</div>' for j, t in enumerate(rows)),
        "css": f"""
#recap .rc {{ position:absolute; left:90px; right:130px; height:140px; display:flex; align-items:center; gap:30px; padding:0 36px;
  font-size:42px; font-weight:700; border-radius:30px; background:{T['panel']}; border:5px solid {T['line']}; }}
#recap .ck {{ flex:none; width:80px; height:80px; border-radius:50%; display:flex; align-items:center; justify-content:center; font-size:52px; font-weight:800; }}
#rc0 {{ top:520px; }} #rc1 {{ top:700px; }} #rc2 {{ top:880px; }}
""",
        "js": f"""
tl.to("#bucket", {{ opacity: 0, duration: .25 }}, S[10]);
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
    "title": "Rate Limiting in 1 minute",
    "hook": hook,
    "cta": {"save": "SAVE KAR LO", "sub": "Roz 1 System Design concept", "next": "Next: *Message Queues*", "follow_at": .5},
}


def build(voice=None, target=TARGET, out="index.html", prefix=""):
    return rk.build(ROOT, reel=REEL, lines=LINES, scenes=[canteen, windows, bucket, recap], voice_dir=voice or VOICE,
                    target=target, out_name=out, prefix=prefix, defaults=[5.0] * len(LINES))


if __name__ == "__main__":
    rk.cli(build)
