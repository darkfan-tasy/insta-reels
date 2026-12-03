#!/usr/bin/env python3
"""Reel 07 — Message Queues. Built on template/reelkit.py (pipeline v2, Bunty whole take).
  python3 build.py   -> index.html ;  render: reel03-cap-theorem/"R07 3 render.command"
Beat fractions (F) = word starts from voice/bunty-full/align.json. Scene JS uses q-prefixed names (kit globals: S E V D PZ P TOK tl).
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
PAPER = "#F4E9C8"

F = {
    0: {"atak": .30, "email": .55, "invoice": .70},
    1: {"mq": .09, "parchi": .54, "agle": .88},
    2: {"uthata": .23, "waiter": .37, "wait": .88},
    3: {"prod": .25, "msg": .44, "queue": .71, "cons": .92},
    4: {"sau": .10, "line": .35, "kitchen": .65},
    5: {"chef": .13, "cons": .68, "baant": .92},
    6: {"uthake": .15, "gir": .45, "order": .80},
    7: {"ack": .11, "hogaya": .37, "gaya": .68, "wapas": .88},
    8: {"dobaar": .20, "idcheck": .45, "skip": .65, "idem": .85},
    9: {"rabbit": .10, "ack": .34, "kafka": .46, "log": .60, "jagah": .82},
    10: {"decouple": .23, "ack": .49, "uniq": .71},
}


def K_of(tm, i):
    return {k: round(tm.at(i, f), 3) for k, f in F[i].items()}


HELP = """
function tagIn(sel, t, hold) { tl.to(sel, { opacity: 1, duration: .15 }, t).fromTo(sel, { scale: .4 }, { scale: 1, duration: .3, ease: "back.out(3)" }, t).to(sel, { opacity: 0, duration: .2 }, t + hold); }
function pop(sel, t) { tl.to(sel, { opacity: 1, duration: .15 }, t).fromTo(sel, { scale: .3 }, { scale: 1, duration: .3, ease: "back.out(3)" }, t); }
"""

PERSON_CSS = f"""
.pr {{ position:absolute; width:110px; height:190px; opacity:0; }}
.pr i {{ position:absolute; left:31px; top:0; width:48px; height:48px; border-radius:50%; background:{T['body']}; }}
.pr u {{ position:absolute; left:10px; top:56px; width:90px; height:90px; border-radius:30px 30px 12px 12px; background:{T['ear']}; }}
.pr.chef u {{ background:{T['body']}; }}
.pr.chef b {{ position:absolute; left:27px; top:-26px; width:56px; height:34px; border-radius:16px 16px 4px 4px; background:{T['body']}; }}
.pr em {{ position:absolute; left:-50px; right:-50px; top:154px; text-align:center; font-style:normal; font-size:24px; font-weight:800; color:{T['cyan']}; }}
.sl {{ position:absolute; width:70px; height:84px; border-radius:8px; background:{PAPER}; box-shadow:0 4px 0 rgba(0,0,0,.25);
  text-align:center; font-size:22px; font-weight:800; color:{T['navy900']}; line-height:84px; opacity:0; }}
.tg {{ position:absolute; left:220px; width:640px; top:590px; text-align:center; font-size:36px; font-weight:800; color:{T['navy900']};
  background:{T['green']}; border-radius:14px; padding:8px 0; opacity:0; z-index:5; }}
.tg.red {{ background:{T['red']}; color:#fff; }}
.chip {{ position:absolute; left:290px; width:500px; top:0px; text-align:center; font-size:40px; font-weight:800; color:{T['navy900']};
  background:{T['cyan']}; border-radius:16px; padding:8px 0; opacity:0; }}
"""


def person(id_, x, y, label, chef=False):
    return (f'<div class="pr{" chef" if chef else ""}" id="{id_}" style="left:{x}px;top:{y}px">'
            f'{"<b></b>" if chef else ""}<i></i><u></u><em id="{id_}L">{label}</em></div>')


# ───────────── hook: checkout spinner stuck while email / SMS / invoice run inline ─────────────
def hook(tm):
    k = K_of(tm, 0)
    rows = "".join(f'<div class="hr" id="hr{j}"><span class="hd"></span>{t}</div>' for j, t in enumerate(["Email", "SMS", "Invoice"]))
    return {
        "title": ["MESSAGE", "*QUEUES*"], "size": 100, "chip": "INTERVIEW KA #1 SAWAAL",
        "ping": {"x": 70, "y": 700, "scale": .58},
        "html": f'<div id="ph7"><div id="ph7n"></div><div id="ph7t">Placing order…</div><div id="spn"></div>{rows}<div id="ph7c">0:01</div></div>',
        "css": f"""
#ph7 {{ position:absolute; left:540px; top:640px; width:370px; height:440px; border-radius:46px; background:{T['panel']}; border:6px solid {T['line']}; }}
#ph7n {{ position:absolute; left:135px; top:14px; width:100px; height:20px; border-radius:10px; background:{T['navy900']}; }}
#ph7t {{ position:absolute; left:0; right:0; top:56px; text-align:center; font-size:34px; font-weight:800; color:{T['body']}; }}
#spn {{ position:absolute; left:155px; top:110px; width:60px; height:60px; border-radius:50%; border:8px solid {T['line']}; border-top-color:{T['cyan']}; }}
.hr {{ position:absolute; left:40px; right:40px; height:52px; display:flex; align-items:center; gap:16px; font-size:30px; font-weight:700; color:{T['muted']}; }}
#hr0 {{ top:196px; }} #hr1 {{ top:252px; }} #hr2 {{ top:308px; }}
.hd {{ width:26px; height:26px; border-radius:50%; border:4px solid {T['line']}; }}
#ph7c {{ position:absolute; left:0; right:0; top:372px; text-align:center; font-size:38px; font-weight:800; color:{T['red']}; }}
""",
        "js": f"""
P.face(0, "x", E[0] - .5);
tl.to("#spn", {{ rotation: 360 * Math.ceil(E[0] * 1.5), duration: E[0], ease: "none" }}, 0);
for (let s = 2; s <= Math.floor(E[0]) + 1; s++) tl.set("#ph7c", {{ textContent: "0:0" + s }}, (s - 1) * .8);
tl.to("#ph7", {{ x: 8, duration: .05, yoyo: true, repeat: 7 }}, {k['atak']:.3f});
[{k['email']:.3f}, {k['email']:.3f} + .45, {k['invoice']:.3f}].forEach((t, j) => tl.to("#hr" + j, {{ color: TOK.body, duration: .15 }}, t)
  .to("#hr" + j + " .hd", {{ borderColor: TOK.cyan, background: TOK.cyan, duration: .15 }}, t).fromTo("#hr" + j, {{ scale: 1.15 }}, {{ scale: 1, duration: .25 }}, t));
P.shake({k['atak']:.3f});
""",
        "sfx": [(k["atak"], "buzz"), (k["email"], "tick"), (k["email"] + .45, "tick"), (k["invoice"], "tick")],
    }


# ───────────── lines 2-6: restaurant rail ─────────────
RAIL_Y = 120
CHEFS = [(580, 300), (710, 300), (840, 300)]


def rest(tm):
    k = [K_of(tm, i) for i in range(1, 6)]
    slips = "".join(f'<div class="sl" id="r{j}" style="left:{180 + 58 * (j % 12)}px;top:{RAIL_Y + 20}px">#{40 + j}</div>' for j in range(14))
    chefs = "".join(person(f"cf{j}", x, y, "CHEF", True) for j, (x, y) in enumerate(CHEFS))
    html = f"""<div id="rbox">
<div class="chip" id="cMQ">MESSAGE QUEUE</div>
<div id="rail"></div><div id="railL">KITCHEN COUNTER: PARCHIYON KI LINE</div>
<div id="kit">KITCHEN</div>
{person("wt", 70, 300, "WAITER")}{chefs}{slips}
<div id="cnt7">100 orders</div>
<div class="tg" id="tNoWait">ORDER TURANT CONFIRM ✓</div><div class="tg" id="tSafe">KITCHEN APNI SPEED SE</div>
<div class="tg" id="tScale">SCALE OUT: KAAM BAANTO</div></div>"""
    css = f"""
#rbox {{ position:absolute; left:0; top:{SY}px; width:1080px; height:{rk.LAYOUT['stage_h']}px; }}
#rail {{ position:absolute; left:150px; width:780px; top:{RAIL_Y}px; height:14px; border-radius:7px; background:{T['ear']}; opacity:0; }}
#railL {{ position:absolute; left:150px; width:780px; top:{RAIL_Y - 52}px; text-align:center; font-size:30px; font-weight:800; color:{T['muted']}; opacity:0; }}
#kit {{ position:absolute; left:560px; width:410px; top:250px; height:330px; border-radius:24px; border:4px dashed {T['line']};
  text-align:center; padding-top:6px; font-size:26px; font-weight:800; color:{T['muted']}; opacity:0; }}
#cnt7 {{ position:absolute; left:180px; width:300px; top:260px; text-align:center; font-size:40px; font-weight:800; color:{T['red']}; opacity:0; }}
{PERSON_CSS}
"""
    js = "const q1 = " + json.dumps(k[0]) + ", q3 = " + json.dumps(k[1]) + ", q4 = " + json.dumps(k[2]) + \
         ", q5 = " + json.dumps(k[3]) + ", qCF = " + json.dumps(CHEFS) + ";\n" + HELP + """
function take(j, c, t) {   // slip j flies from the rail to chef c
  const el = document.getElementById("r" + j), x0 = parseFloat(el.style.left), y0 = parseFloat(el.style.top);
  tl.to("#r" + j, { x: qCF[c][0] + 20 - x0, y: qCF[c][1] + 60 - y0, scale: .6, duration: .35, ease: "power2.in" }, t).to("#r" + j, { opacity: 0, duration: .15 }, t + .35);
}
// 2 · waiter pins the slip on the rail and walks to the next table
pop("#cMQ", q1.mq);
tl.to("#rail, #railL", { opacity: 1, duration: .3 }, S[1] + .1).to("#wt", { opacity: 1, duration: .3 }, S[1] + .1).to("#kit", { opacity: 1, duration: .3 }, S[1] + .3)
  .to("#r0", { opacity: 1, duration: .1 }, q1.parchi).fromTo("#r0", { x: -80, y: 200 }, { x: 0, y: 0, duration: .45, ease: "power2.out" }, q1.parchi)
  .to("#wt", { x: -40, duration: .4, yoyo: true, repeat: 1 }, q1.agle);
P.flick(q1.parchi);
// 3 · chef picks it up when free; waiter never waits
pop("#cf0", S[2] + .05); take(0, 0, q3.uthata);
tl.to("#wt", { y: -20, duration: .15, yoyo: true, repeat: 3 }, q3.waiter);
tagIn("#tNoWait", q3.wait, E[2] - q3.wait + .05);
P.glow(q3.wait, TOK.green, .8);
// 4 · mapping
tl.set("#wtL", { textContent: "PRODUCER" }, q4.prod).fromTo("#wt", { scale: 1.2 }, { scale: 1, duration: .3 }, q4.prod)
  .to("#r1", { opacity: 1, duration: .2 }, q4.msg).fromTo("#r1", { scale: 1.5 }, { scale: 1, duration: .3, ease: "back.out(3)" }, q4.msg)
  .set("#r1", { textContent: "MSG" }, q4.msg)
  .set("#railL", { textContent: "QUEUE", color: TOK.cyan }, q4.queue).to("#rail", { background: TOK.cyan, duration: .2 }, q4.queue)
  .set("#cf0L", { textContent: "CONSUMER" }, q4.cons).fromTo("#cf0", { scale: 1.2 }, { scale: 1, duration: .3 }, q4.cons);
// 5 · lunch rush: slips pile up on the rail, kitchen keeps its own pace
tl.set("#r1", { textContent: "#41" }, S[4]).to("#cnt7", { opacity: 1, duration: .2 }, q5.sau);
for (let j = 2; j < 14; j++) tl.to("#r" + j, { opacity: 1, duration: .1 }, q5.sau + .08 * j).fromTo("#r" + j, { y: -80 }, { y: 0, duration: .25 }, q5.sau + .08 * j);
tl.to("#rail", { scaleY: 1.6, duration: .15, yoyo: true, repeat: 3 }, q5.line);
take(1, 0, q5.kitchen); take(2, 0, q5.kitchen + .9);
tagIn("#tSafe", q5.kitchen + .1, E[4] - q5.kitchen);
// 6 · more chefs = more consumers, the work is shared
pop("#cf1", q6.chef); pop("#cf2", q6.chef + .15);
for (let j = 3; j < 12; j++) take(j, j % 3, q6.cons + .18 * (j - 3));
tl.to("#cnt7", { opacity: 0, duration: .2 }, q6.cons);
tagIn("#tScale", q6.baant, E[5] - q6.baant + .05);
P.hop(q6.baant);
"""
    js = js.replace("q6.", "q6x.").replace("const q1 =", "const q6x = " + json.dumps(K_of(tm, 5)) + ", q1 =")
    sfx = [(k[0]["parchi"], "pop"), (k[1]["uthata"], "pop"), (k[1]["wait"], "ding"), (k[2]["queue"], "tick"),
           (k[3]["sau"], "tick"), (k[3]["kitchen"] + .1, "ding"), (K_of(tm, 5)["chef"], "pop"), (K_of(tm, 5)["baant"], "ding")]
    return {"id": "rest", "lines": (2, 6), "html": html, "css": css, "js": js, "sfx": sfx}


# ───────────── lines 7-10: chef leaves -> ack / redelivery -> order-ID dedupe -> RabbitMQ vs Kafka ─────────────
def ack(tm):
    a, b, c, d = K_of(tm, 6), K_of(tm, 7), K_of(tm, 8), K_of(tm, 9)
    cells = "".join(f'<div class="lc" id="lc{j}" style="left:{40 + 46 * j}px">{j}</div>' for j in range(8))
    html = f"""<div id="abox">
<div class="chip" id="cAck">ACKNOWLEDGEMENT</div>
<div id="rail2"></div><div id="rail2L">QUEUE</div>
{person("c1", 600, 300, "CHEF 1", True)}{person("c2", 800, 300, "CHEF 2", True)}
<div class="sl" id="s42" style="left:300px;top:{RAIL_Y + 20}px">#42</div>
<div id="pend">PENDING</div>
<div id="bub">"Ho gaya" = ACK ✓</div>
<div class="plate" id="pl0">#42</div><div class="plate" id="pl1">#42<s>SKIP</s></div>
<div id="idc">order ID #42: <b>pehle bana ✓</b></div>
<div class="tg red" id="tGone">ORDER GAYAB?</div><div class="tg" id="tBack">ACK NAHI = ORDER WAPAS LINE MEIN</div>
<div class="tg red" id="tDup">DO BAAR BAN SAKTA HAI!</div><div class="tg" id="tIdem">IDEMPOTENT: ASAR EK HI BAAR</div>
<div id="real">
 <div class="pn" id="pRb"><b>RABBITMQ</b><div class="mq" id="rbm">MSG</div><div class="rk2" id="rbc">CONSUMER</div><div class="ok2" id="rbok">ACK ✓ → hata do</div></div>
 <div class="pn" id="pKf"><b>KAFKA</b><div id="logL">LOG (messages rehte hain)</div>{cells}<div id="ofs">▲<span>consumer yahan tak</span></div></div>
</div></div>"""
    css = f"""
#abox {{ position:absolute; left:0; top:{SY}px; width:1080px; height:{rk.LAYOUT['stage_h']}px; opacity:0; }}
#rail2 {{ position:absolute; left:150px; width:780px; top:{RAIL_Y}px; height:14px; border-radius:7px; background:{T['cyan']}; }}
#rail2L {{ position:absolute; left:150px; width:780px; top:{RAIL_Y - 52}px; text-align:center; font-size:30px; font-weight:800; color:{T['cyan']}; }}
#s42 {{ opacity:1; }}
#pend {{ position:absolute; left:560px; width:190px; top:240px; text-align:center; font-size:28px; font-weight:800; color:{T['navy900']};
  background:{T['cyan']}; border-radius:10px; padding:4px 0; opacity:0; }}
#bub {{ position:absolute; left:130px; width:380px; top:300px; text-align:center; font-size:32px; font-weight:800; color:{T['green']};
  background:{T['panel']}; border:3px solid {T['green']}; border-radius:20px; padding:10px 0; opacity:0; }}
.plate {{ position:absolute; top:330px; width:200px; height:110px; border-radius:50%; background:{T['body']}; color:{T['navy900']};
  text-align:center; padding-top:18px; box-sizing:border-box; font-size:38px; font-weight:800; opacity:0; }}
.plate s {{ display:block; text-decoration:none; font-size:24px; color:{T['red']}; opacity:0; }}
#pl0 {{ left:120px; }} #pl1 {{ left:360px; }}
#idc {{ position:absolute; left:110px; width:470px; top:200px; text-align:center; font-size:30px; font-weight:800; color:{T['body']};
  background:{T['panel']}; border:4px solid {T['cyan']}; border-radius:16px; padding:10px 0; opacity:0; }}
#idc b {{ color:{T['green']}; }}
#real {{ position:absolute; inset:0; opacity:0; }}
.pn {{ position:absolute; top:70px; width:420px; height:420px; border-radius:26px; background:rgba(19,33,61,.7); border:4px solid {T['line']}; opacity:0; }}
#pRb {{ left:64px; }} #pKf {{ left:520px; }}
.pn > b {{ position:absolute; left:0; right:0; top:18px; text-align:center; font-size:38px; font-weight:800; color:{T['cyan']}; }}
.mq {{ position:absolute; left:40px; top:150px; width:90px; height:70px; border-radius:10px; background:{PAPER}; color:{T['navy900']};
  text-align:center; line-height:70px; font-size:26px; font-weight:800; }}
.rk2 {{ position:absolute; right:30px; top:150px; width:170px; height:70px; border-radius:14px; border:4px solid {T['body']};
  text-align:center; line-height:62px; font-size:24px; font-weight:800; color:{T['body']}; }}
.ok2 {{ position:absolute; left:20px; right:20px; top:280px; text-align:center; font-size:30px; font-weight:800; color:{T['green']}; opacity:0; }}
#logL {{ position:absolute; left:0; right:0; top:100px; text-align:center; font-size:24px; font-weight:800; color:{T['muted']}; }}
.lc {{ position:absolute; top:160px; width:40px; height:70px; border-radius:8px; background:{PAPER}; color:{T['navy900']};
  text-align:center; line-height:70px; font-size:24px; font-weight:800; opacity:0; }}
#ofs {{ position:absolute; left:40px; top:240px; width:40px; text-align:center; font-size:40px; color:{T['green']}; opacity:0; }}
#ofs span {{ position:absolute; left:-20px; top:52px; white-space:nowrap; font-size:24px; font-weight:800; }}
{PERSON_CSS}
"""
    js = "const qa = " + json.dumps(a) + ", qb = " + json.dumps(b) + ", qc = " + json.dumps(c) + ", qd = " + json.dumps(d) + ";\n" + HELP + """
tl.to("#rest", { opacity: 0, duration: .25 }, S[6]).to("#abox", { opacity: 1, duration: .3 }, S[6]);
tl.to("#c1, #c2", { opacity: 1, duration: .25 }, S[6] + .1);
// 7 · chef 1 takes #42, then leaves it half-done: is the order lost?
tl.to("#s42", { x: 320, y: 230, scale: .7, duration: .35, ease: "power2.in" }, qa.uthake)
  .to("#c1", { x: -480, duration: .9, ease: "power1.in" }, qa.gir).to("#c1", { opacity: 0, duration: .3 }, qa.gir + .6)
  .to("#s42", { opacity: .35, duration: .3 }, qa.order);
tagIn("#tGone", qa.order, E[6] - qa.order + .05);
P.face(qa.gir, "x", 1.2);
// 8 · ack: done only when the chef says "ho gaya"; chef gone without ack -> order back in the line
tl.to("#tGone", { opacity: 0, duration: .1 }, S[7]).to("#s42", { opacity: 1, duration: .2 }, S[7]);
pop("#cAck", qb.ack); pop("#pend", qb.ack + .2); pop("#bub", qb.hogaya);
tl.to("#bub", { opacity: 0, duration: .2 }, qb.gaya - .15).to("#pend", { opacity: 0, duration: .2 }, qb.gaya)
  .to("#s42", { x: 0, y: 0, scale: 1, duration: .5, ease: "power2.out" }, qb.gaya)
  .to("#s42", { x: 520, y: 230, scale: .7, duration: .4, ease: "power2.in" }, E[7] - .35);
tagIn("#tBack", qb.wapas - .15, E[7] - qb.wapas + .2);
P.glow(qb.wapas, TOK.green, .8);
// 9 · duplicate -> check the order ID: already made -> skip (idempotent)
tl.to("#cAck, #s42, #c2", { opacity: 0, duration: .2 }, S[8]);
pop("#pl0", qc.dobaar); pop("#pl1", qc.dobaar + .25);
tagIn("#tDup", qc.dobaar + .3, qc.idcheck - qc.dobaar - .3);
tl.to("#pl0, #pl1", { y: 120, duration: .3 }, qc.idcheck);
pop("#idc", qc.idcheck);
tl.to("#pl1", { background: TOK.line, color: TOK.muted, duration: .3 }, qc.skip).to("#pl1 s", { opacity: 1, duration: .2 }, qc.skip);
tagIn("#tIdem", qc.idem, E[8] - qc.idem + .05);
P.face(qc.dobaar + .3, "x", .9); P.glow(qc.idem, TOK.green, .8);
// 10 · RabbitMQ: ack per message, then removed  |  Kafka: messages stay in a log, consumer remembers its offset
tl.to("#pl0, #pl1, #idc, #rail2, #rail2L", { opacity: 0, duration: .25 }, S[9]).to("#real", { opacity: 1, duration: .25 }, S[9]);
pop("#pRb", qd.rabbit);
tl.to("#rbm", { x: 120, duration: .4, ease: "power2.inOut" }, qd.ack - .3);
pop("#rbok", qd.ack);
tl.to("#rbm", { opacity: 0, scale: .4, duration: .3 }, qd.ack + .3);
pop("#pKf", qd.kafka);
tl.to(".lc", { opacity: 1, duration: .15, stagger: .08 }, qd.log);
pop("#ofs", qd.jagah);
tl.to("#ofs", { x: 46 * 5, duration: .9, ease: "power1.inOut" }, qd.jagah + .2);
P.glow(qd.jagah + .4, TOK.green, .8);
"""
    sfx = [(a["gir"], "buzz"), (b["ack"], "pop"), (b["hogaya"], "ding"), (b["wapas"], "ding"), (c["dobaar"], "buzz"), (c["skip"], "tick"), (c["idem"], "ding"),
           (d["rabbit"], "pop"), (d["ack"], "ding"), (d["kafka"], "pop"), (d["jagah"], "tick")]
    return {"id": "ack", "lines": (7, 10), "html": html, "css": css, "js": js, "sfx": sfx}


def recap(tm):
    ticks = [tm.at(10, F[10][k]) - .05 for k in ("decouple", "ack", "uniq")]
    rows = ["Queue = decouple + rush buffer", "Ack → order safe", "Unique ID → duplicate skip"]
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
    "title": "Message Queues in 1 minute",
    "hook": hook,
    "cta": {"save": "SAVE KAR LO", "sub": "Roz 1 System Design concept", "next": "Next: *CDN*", "follow_at": .5},
}


def build(voice=None, target=TARGET, out="index.html", prefix=""):
    return rk.build(ROOT, reel=REEL, lines=LINES, scenes=[rest, ack, recap], voice_dir=voice or VOICE,
                    target=target, out_name=out, prefix=prefix, defaults=[5.0] * len(LINES))


if __name__ == "__main__":
    rk.cli(build)
