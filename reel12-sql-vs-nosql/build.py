#!/usr/bin/env python3
"""Reel 12 — SQL vs NoSQL (short format, 8 lines). Built on template/reelkit.py (pipeline v2, Bunty whole take).
  python3 build.py                       -> index.html (needs voice/bunty-full/vo01..08.wav)
  python3 build.py --preview             -> preview/reel-bunty-full.html with placeholder timing (no voice needed)
  npx --yes hyperframes@0.8.162 render --fps=30 --quality=high --output=out/reel12.mp4
Beats (reel09 recipe): BEATS = spoken word per beat, timed from the whole take's character timestamps; re-rolled lines
(no timestamps) get fractions in F_FIX from asr_words.py word stamps. Scene JS uses r12-prefixed names.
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
VT = json.loads((ROOT / "voice/voice_text.json").read_text())

BEATS = {
    0: {"sql": ["sql"], "galat": ["ग़लत"], "migration": ["migration"], "dard": ["दर्द"], "chalis": ["चालीस"]},
    1: {"tables": ["टेबल्स"], "fixed": ["fixed"], "joins": ["joins"], "passbook": ["पासबुक"], "entry": ["एंट्री"]},
    2: {"acid": ["एसिड"], "paisa": ["पैसा"], "dusre": ["दूसरे"], "kuch": ["कुछ नहीं"]},
    3: {"flexible": ["flexible"], "docs": ["documents"], "kv": ["key-value"], "diary": ["डायरी"], "alag": ["अलग"]},
    4: {"scale": ["scale out"], "servers": ["सर्वर्स"], "traffic": ["ट्रैफ़िक"]},
    5: {"payments": ["payments"], "orders": ["orders"], "sql": ["मतलब sql"], "feed": ["feed"], "logs": ["logs"], "catalog": ["catalog"],
        "nosql": ["मतलब nosql"]},
    6: {"choice": ["choice"], "pattern": ["access pattern"], "trend": ["ट्रेंड"], "dono": ["दोनों"]},
    7: {"follow": ["फ़ॉलो"]},
}
F_FIX = {}   # no re-rolls: every line has ElevenLabs timestamps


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
function r12tag(sel, t, hold) { tl.to(sel, { opacity: 1, duration: .15 }, t).fromTo(sel, { scale: .4 }, { scale: 1, duration: .3, ease: "back.out(3)" }, t).to(sel, { opacity: 0, duration: .2 }, t + hold); }
function r12pop(sel, t) { tl.to(sel, { opacity: 1, duration: .15 }, t).fromTo(sel, { scale: .3 }, { scale: 1, duration: .3, ease: "back.out(3)" }, t); }
function r12shake(sel, t) { tl.fromTo(sel, { x: -10 }, { x: 0, duration: .45, ease: "elastic.out(1,.25)" }, t); }
function r12stamp(sel, t) { tl.to(sel, { opacity: 1, duration: .1 }, t).fromTo(sel, { scale: 1.8 }, { scale: 1, duration: .3, ease: "back.out(2.5)" }, t); }
"""
STAMP_CSS = (f'font-family:"Unbounded",sans-serif; font-weight:900; color:#fff; background:{T["red"]}; border-radius:16px; '
             f'text-align:center; opacity:0; box-shadow:0 14px 40px rgba(244,63,94,.4);')
CYL_CSS = f"""
.r12cyl {{ position:absolute; }}
.r12cyl i {{ position:absolute; left:0; right:0; top:14%; bottom:0; background:{T['panel']}; border:6px solid {T['cyan']}; border-top:none;
  border-radius:0 0 50% 50% / 0 0 22% 22%; }}
.r12cyl b {{ position:absolute; left:0; right:0; top:0; height:28%; background:{T['line']}; border:6px solid {T['cyan']}; border-radius:50%; }}
.r12cyl em {{ position:absolute; left:-40px; right:-40px; top:50%; text-align:center; font-style:normal; font-weight:800; color:{T['body']}; }}
"""


def cyl(id_, x, y, w, h, label="", fs=34):
    return (f'<div class="r12cyl" id="{id_}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px"><i></i><b></b>'
            f'<em style="font-size:{fs}px">{label}</em></div>')


SQL_CSS = f"""
.r12grid {{ position:absolute; border-radius:18px; background:{T['panel']}; border:5px solid {T['cyan']}; overflow:hidden; }}
.r12grid div {{ display:flex; border-bottom:3px solid {T['line']}; }}
.r12grid div span {{ flex:1; height:44px; border-right:3px solid {T['line']}; font-size:24px; font-weight:700; color:{T['body']};
  display:flex; align-items:center; justify-content:center; white-space:nowrap; }}
.r12grid div:first-child span {{ background:{T['line']}; color:{T['cyan']}; font-weight:800; }}
.r12doc {{ position:absolute; border-radius:16px; background:{T['panel']}; border:4px solid {T['body']}; padding:10px 16px; box-sizing:border-box;
  font-family:"DejaVu Sans Mono",monospace; font-size:24px; line-height:1.45; color:{T['body']}; white-space:pre; }}
.r12doc b {{ color:{T['cyan']}; font-weight:700; }}
"""


def grid(id_, x, y, w, rows, style=""):
    body = "".join("<div>" + "".join(f"<span>{c}</span>" for c in r) + "</div>" for r in rows)
    return f'<div class="r12grid" id="{id_}" style="left:{x}px;top:{y}px;width:{w}px;{style}">{body}</div>'


def doc(id_, x, y, w, text, style=""):
    import re as _re
    text = _re.sub(r'"(\w+)":', r'"<b>\1</b>":', text)
    return f'<div class="r12doc" id="{id_}" style="left:{x}px;top:{y}px;width:{w}px;{style}">{text}</div>'


# ───────────── hook: SQL table | VS | NoSQL docs, a migration arrow between them cracks red ("dard") by ~1.2 s ─────────────
def hook(tm):
    k = K_of(tm, 0)
    crack_t = min(k["migration"], 1.1)
    return {
        "title": ["SQL vs", "*NoSQL*"], "size": 104, "chip": "40 SEC MEIN CLEAR",
        "ping": {"x": 60, "y": 1010, "scale": .28},
        "html": grid("h12t", 80, 650, 360, [["id", "name", "city"], ["1", "Asha", "Pune"], ["2", "Ravi", "Delhi"], ["3", "Neha", "Goa"]])
        + doc("h12d1", 640, 630, 300, '{"id": 7,\n "tags": [..]}') + doc("h12d2", 660, 760, 280, '{"name": "Ravi"}')
        + doc("h12d3", 620, 860, 320, '{"likes": 42,\n "photo": ".."}')
        + f"""<div id="h12vs">VS</div><div id="h12mig"><i></i><span>MIGRATION</span></div><div id="h12crk"></div><div id="h12dard">DARD!</div>""",
        "css": SQL_CSS + f"""
#h12vs {{ position:absolute; left:470px; top:730px; width:140px; height:140px; border-radius:50%; background:{T['body']}; color:{T['navy900']};
  font-family:"Unbounded",sans-serif; font-size:52px; font-weight:900; display:flex; align-items:center; justify-content:center; z-index:4; }}
#h12mig {{ position:absolute; left:170px; top:960px; width:700px; height:70px; z-index:3; }}
#h12mig i {{ position:absolute; left:0; right:30px; top:26px; height:18px; border-radius:9px; background:{T['cyan']}; }}
#h12mig i::after {{ content:""; position:absolute; right:-34px; top:-17px; border-left:36px solid {T['cyan']}; border-top:26px solid transparent; border-bottom:26px solid transparent; }}
#h12mig span {{ position:absolute; left:0; right:0; top:-34px; text-align:center; font-size:28px; font-weight:800; letter-spacing:.12em; color:{T['muted']}; }}
#h12crk {{ position:absolute; left:500px; top:965px; width:16px; height:60px; background:{T['navy900']}; transform:skewX(-25deg); opacity:0; z-index:4; }}
#h12dard {{ position:absolute; left:610px; top:880px; width:300px; font-size:60px; padding:8px 0; transform:rotate(-8deg); z-index:6; {STAMP_CSS} }}
""",
        "js": HELP + f"""
P.face(0, "q", E[0] - .6);
tl.fromTo("#h12vs", {{ scale: .6, rotation: -20 }}, {{ scale: 1, rotation: 0, duration: .4, ease: "back.out(3)" }}, 0);
tl.fromTo("#h12mig i", {{ scaleX: .2, transformOrigin: "0 50%" }}, {{ scaleX: 1, duration: .6, ease: "power2.out" }}, .05);
tl.to("#h12mig i", {{ background: TOK.red, duration: .2 }}, {crack_t:.3f} - .2);
tl.set("#h12mig i", {{ className: "" }}, 0);
tl.to("#h12crk", {{ opacity: 1, duration: .05 }}, {crack_t:.3f});
r12shake("#h12mig", {crack_t:.3f});
r12stamp("#h12dard", {crack_t:.3f} + .15);
tl.fromTo("#h12t", {{ rotation: 0 }}, {{ rotation: -3, duration: .2, yoyo: true, repeat: 3 }}, {crack_t:.3f});
r12shake("#h12dard", {k['dard']:.3f}); P.shake({k['dard']:.3f});
tl.to("#h12dard", {{ opacity: 0, duration: .2 }}, {k['chalis']:.3f} - .1);
tl.fromTo("#h12vs", {{ scale: 1.15 }}, {{ scale: 1, duration: .35, ease: "back.out(2)" }}, {k['chalis']:.3f});
""",
        "sfx": [(.05, "pop"), (crack_t, "buzz"), (k["dard"], "buzz"), (k["chalis"], "tick")],
    }


def scenes(tm):
    k = [K_of(tm, i) for i in range(1, 6)]
    html = f"""<div id="r12box">
<div id="r12s2">
  {grid("r12pb", 70, 90, 560, [["DATE", "DETAIL", "AMOUNT"], ["01 Dec", "Salary", "+50,000"], ["03 Dec", "Rent", "-15,000"], ["07 Dec", "UPI", "-450"], ["09 Dec", "ATM", "-2,000"]])}
  {grid("r12us", 690, 120, 250, [["id", "name"], ["1", "Asha"], ["2", "Ravi"]])}
  <svg width="1080" height="650" viewBox="0 0 1080 650" style="position:absolute;left:0;top:0"><path id="r12jn" d="M630,200 C660,200 660,190 690,190"/></svg>
  <div id="r12pbL">PASSBOOK</div><div id="r12jL">JOIN</div>
</div>
<div id="r12s3">
  <div class="r12ac" id="r12A"><small>ACCOUNT A</small><b id="r12Ab">Rs 1,000</b></div>
  <div class="r12ac" id="r12B"><small>ACCOUNT B</small><b id="r12Bb">Rs 0</b></div>
  <div id="r12coin">Rs 500</div><div id="r12ok">{rk.ICONS['check']}</div><div id="r12no">ROLLBACK</div>
</div>
<div id="r12s4">
  {doc("r12d1", 90, 110, 330, '{"name": "Asha",\n "city": "Pune"}')}
  {doc("r12d2", 470, 90, 420, '{"name": "Ravi",\n "tags": ["dev", "gym"],\n "pets": 2}')}
  {doc("r12d3", 140, 330, 360, '{"id": 7,\n "photo": "a.jpg",\n "likes": 42}')}
  <div id="r12kv"><b>user:7</b><span>[[arrow]]</span><b>"online"</b></div>
  <div id="r12dy">DIARY: HAR PAGE ALAG</div>
</div>
<div id="r12s5">{''.join(f'<div class="r12sv" id="r12sv{j}" style="left:{110 + j * 215}px"><i></i><i></i><i></i><span>SERVER {j + 1}</span></div>' for j in range(4))}
  {''.join(f'<div class="r12tr" id="r12tr{j}" style="left:{140 + (j % 8) * 100}px"></div>' for j in range(16))}
</div>
<div id="r12s6">
  <div class="r12bk" id="r12bS"><h5>SQL</h5><p>strict data</p></div><div class="r12bk" id="r12bN"><h5>NoSQL</h5><p>flexible, huge</p></div>
  <div class="r12ch" id="r12cPay" style="left:110px;top:300px">Payments</div><div class="r12ch" id="r12cOrd" style="left:110px;top:400px">Orders</div>
  <div class="r12ch n" id="r12cFeed" style="left:600px;top:280px">Feed</div><div class="r12ch n" id="r12cLogs" style="left:600px;top:370px">Logs</div>
  <div class="r12ch n" id="r12cCat" style="left:600px;top:460px">Catalog</div>
</div>
<div class="r12tg" id="r12tSql">TABLES · FIXED COLUMNS · JOINS</div><div class="r12tg" id="r12tAcid">ACID: POORA YA KUCH NAHI</div>
<div class="r12tg" id="r12tNo">DOCUMENTS · KEY-VALUE</div><div class="r12tg" id="r12tScale">SCALE OUT: BAHUT SAARE SERVERS</div>
</div>""".replace("[[arrow]]", rk.ICONS["arrow"])
    css = f"""
#r12box {{ position:absolute; left:0; top:{SY}px; width:1080px; height:{rk.LAYOUT['stage_h']}px; }}
#r12s2, #r12s3, #r12s4, #r12s5, #r12s6 {{ position:absolute; inset:0; opacity:0; }}
#r12pb, #r12us {{ opacity:0; }}
#r12jn {{ fill:none; stroke:{T['green']}; stroke-width:8; stroke-linecap:round; stroke-dasharray:80; stroke-dashoffset:80; }}
#r12pbL {{ position:absolute; left:70px; top:390px; width:560px; text-align:center; font-family:"Unbounded",sans-serif; font-size:44px; font-weight:900;
  color:{T['navy900']}; background:{T['body']}; border-radius:16px; padding:10px 0; opacity:0; }}
#r12jL {{ position:absolute; left:690px; top:300px; width:250px; text-align:center; font-size:34px; font-weight:800; color:{T['navy900']};
  background:{T['green']}; border-radius:999px; padding:6px 0; opacity:0; }}
.r12ac {{ position:absolute; top:170px; width:340px; height:200px; border-radius:26px; background:{T['panel']}; border:5px solid {T['cyan']}; }}
#r12A {{ left:70px; }} #r12B {{ left:600px; }}
.r12ac small {{ position:absolute; left:0; right:0; top:26px; text-align:center; font-size:28px; font-weight:800; letter-spacing:.1em; color:{T['muted']}; }}
.r12ac b {{ position:absolute; left:0; right:0; top:84px; text-align:center; font-family:"Unbounded",sans-serif; font-size:54px; font-weight:900; color:{T['body']}; }}
#r12coin {{ position:absolute; left:160px; top:400px; width:160px; height:70px; border-radius:35px; background:#F5B942; color:{T['navy900']};
  font-size:32px; font-weight:900; display:flex; align-items:center; justify-content:center; opacity:0; z-index:4; }}
#r12ok {{ position:absolute; left:470px; top:220px; width:100px; height:100px; border-radius:50%; background:{T['green']}; color:{T['navy900']}; font-size:60px;
  display:flex; align-items:center; justify-content:center; opacity:0; }}
#r12no {{ position:absolute; left:340px; top:490px; width:380px; font-size:46px; padding:8px 0; transform:rotate(-5deg); {STAMP_CSS} }}
#r12kv {{ position:absolute; left:540px; top:400px; width:400px; height:100px; border-radius:20px; background:{T['panel']}; border:4px solid {T['cyan']};
  display:flex; align-items:center; justify-content:center; gap:14px; font-family:"DejaVu Sans Mono",monospace; font-size:30px; color:{T['body']}; opacity:0; }}
#r12kv b {{ font-weight:700; }} #r12kv .ico {{ width:34px; height:34px; color:{T['cyan']}; }}
#r12d1, #r12d2, #r12d3 {{ opacity:0; }}
#r12dy {{ position:absolute; left:90px; top:560px; width:850px; text-align:center; font-family:"Unbounded",sans-serif; font-size:40px; font-weight:900;
  color:{T['navy900']}; background:{T['body']}; border-radius:16px; padding:8px 0; opacity:0; }}
.r12sv {{ position:absolute; top:340px; width:180px; height:250px; border-radius:20px; background:{T['panel']}; border:5px solid {T['cyan']}; opacity:0; }}
.r12sv i {{ display:block; margin:22px 20px 0; height:34px; border-radius:8px; background:{T['line']}; }}
.r12sv span {{ position:absolute; left:0; right:0; bottom:18px; text-align:center; font-size:24px; font-weight:800; color:{T['body']}; }}
.r12tr {{ position:absolute; top:90px; width:24px; height:24px; border-radius:50%; background:{T['cyan']}; opacity:0; }}
.r12bk {{ position:absolute; top:90px; width:420px; height:520px; border-radius:30px; background:{T['panel']}; border:6px solid {T['cyan']}; }}
#r12bS {{ left:70px; }} #r12bN {{ left:540px; border-color:{T['body']}; }}
.r12bk h5 {{ position:absolute; left:0; right:0; top:26px; text-align:center; font-family:"Unbounded",sans-serif; font-size:50px; font-weight:900; color:{T['cyan']}; }}
#r12bN h5 {{ color:{T['body']}; }}
.r12bk p {{ position:absolute; left:0; right:0; top:100px; text-align:center; font-size:30px; font-weight:700; color:{T['muted']}; }}
.r12ch {{ position:absolute; width:340px; text-align:center; font-size:38px; font-weight:800; padding:14px 0; border-radius:18px; background:{T['cyan']};
  color:{T['navy900']}; opacity:0; }}
.r12ch.n {{ background:{T['body']}; }}
.r12tg {{ position:absolute; left:90px; width:820px; top:0px; text-align:center; font-size:36px; font-weight:800; color:{T['navy900']};
  background:{T['green']}; border-radius:14px; padding:8px 0; opacity:0; z-index:8; }}
"""
    js = ("const r122 = " + json.dumps(k[0]) + ", r123 = " + json.dumps(k[1]) + ", r124 = " + json.dumps(k[2]) +
          ", r125 = " + json.dumps(k[3]) + ", r126 = " + json.dumps(k[4]) + ";\n" + HELP + """
// 2 · SQL = tables, fixed columns, joins; like a bank passbook (every entry the same format)
tl.to("#r12s2", { opacity: 1, duration: .2 }, S[1]);
r12pop("#r12pb", r122.tables - .1);
tl.from("#r12pb div", { opacity: 0, x: -30, duration: .25, stagger: .08 }, r122.tables);
tl.fromTo("#r12pb div:first-child span", { background: TOK.line }, { background: TOK.cyan, color: TOK.navy900, duration: .2, yoyo: true, repeat: 1 }, r122.fixed);
r12pop("#r12us", r122.joins - .15); tl.to("#r12jn", { strokeDashoffset: 0, duration: .3 }, r122.joins); r12pop("#r12jL", r122.joins + .1);
r12tag("#r12tSql", r122.tables, r122.passbook - r122.tables - .1);
r12pop("#r12pbL", r122.passbook);
tl.fromTo("#r12pb div:not(:first-child)", { background: "rgba(0,0,0,0)" }, { background: "rgba(56,189,248,.22)", duration: .15, stagger: .12 }, r122.entry);
tl.to("#r12s2", { opacity: 0, duration: .25 }, S[2]);
// 3 · ACID: money leaves A -> arrives in B, or nothing happens (rollback)
tl.to("#r12s3", { opacity: 1, duration: .2 }, S[2] + .05);
tl.from(".r12ac", { scale: .5, opacity: 0, duration: .35, stagger: .12, ease: "back.out(2.5)" }, S[2] + .05);
r12tag("#r12tAcid", r12_3a = r123.acid, E[2] - r123.acid - .1);
tl.to("#r12coin", { opacity: 1, duration: .1 }, r123.paisa).set("#r12Ab", { textContent: "Rs 500" }, r123.paisa)
  .to("#r12coin", { x: 530, duration: r123.dusre - r123.paisa + .2, ease: "power2.inOut" }, r123.paisa)
  .set("#r12Bb", { textContent: "Rs 500" }, r123.dusre + .2).to("#r12coin", { opacity: 0, duration: .15 }, r123.dusre + .2);
r12pop("#r12ok", r123.dusre + .2); tl.to("#r12B", { borderColor: TOK.green, duration: .2 }, r123.dusre + .2);
// failure case: the transfer breaks midway -> both balances roll back
tl.to("#r12ok", { opacity: 0, duration: .15 }, r123.kuch - .35).set("#r12Ab", { textContent: "Rs 1,000" }, r123.kuch - .35).set("#r12Bb", { textContent: "Rs 0" }, r123.kuch - .35)
  .to("#r12B", { borderColor: TOK.cyan, duration: .1 }, r123.kuch - .35)
  .set("#r12coin", { x: 0 }, r123.kuch - .35).to("#r12coin", { opacity: 1, duration: .1 }, r123.kuch - .3)
  .to("#r12coin", { x: 250, duration: .3, ease: "power1.in" }, r123.kuch - .3).to("#r12coin", { background: TOK.red, rotation: 25, y: 30, duration: .2 }, r123.kuch);
r12stamp("#r12no", r123.kuch); r12shake(".r12ac", r123.kuch);
tl.to("#r12coin", { x: 0, y: 0, rotation: 0, opacity: 0, duration: .4 }, r123.kuch + .35);
P.face(r123.kuch, "x", .8);
tl.to("#r12s3", { opacity: 0, duration: .25 }, S[3]);
// 4 · NoSQL = flexible documents / key-value; like a diary, every page different
tl.to("#r12s4", { opacity: 1, duration: .2 }, S[3]);
tl.to("#r12d1", { opacity: 1, duration: .2 }, r125 ? r124.flexible : 0).fromTo("#r12d1", { y: 30 }, { y: 0, duration: .3 }, r124.flexible);
tl.to("#r12d2", { opacity: 1, duration: .2 }, r124.docs).fromTo("#r12d2", { y: 30 }, { y: 0, duration: .3 }, r124.docs);
tl.to("#r12d3", { opacity: 1, duration: .2 }, r124.docs + .25).fromTo("#r12d3", { y: 30 }, { y: 0, duration: .3 }, r124.docs + .25);
r12pop("#r12kv", r124.kv);
r12tag("#r12tNo", r124.docs, E[3] - r124.docs - .1);
r12pop("#r12dy", r124.diary);
tl.fromTo(".r12doc", { rotation: 0 }, { rotation: (i) => [-3, 2, -2][i % 3], duration: .3 }, r124.alag);
tl.to("#r12s4", { opacity: 0, duration: .25 }, S[4]);
// 5 · built to scale out: data over many servers, huge traffic spread
tl.to("#r12s5", { opacity: 1, duration: .2 }, S[4]);
r12tag("#r12tScale", r125.scale, E[4] - r125.scale - .1);
tl.to(".r12sv", { opacity: 1, duration: .2, stagger: .1 }, r125.scale + .1).from(".r12sv", { y: 40, duration: .3, stagger: .1 }, r125.scale + .1);
tl.from(".r12sv i", { scaleX: 0, transformOrigin: "0 50%", duration: .2, stagger: .04 }, r125.servers);
for (let c = 0; c < 3; c++) [...Array(16).keys()].forEach(j => {
  const t0 = r125.traffic - .3 + c * .5 + (j % 8) * .04, tx = 110 + (j % 4) * 215 + 78 - (140 + (j % 8) * 100);
  tl.fromTo("#r12tr" + j, { opacity: 1, x: 0, y: 0 }, { x: tx, y: 250, duration: .45, ease: "power2.in" }, t0).to("#r12tr" + j, { opacity: 0, duration: .05 }, t0 + .45);
});
tl.to(".r12sv", { borderColor: TOK.green, duration: .2 }, r125.traffic + .3);
P.glow(r125.traffic + .3, TOK.green, .8);
tl.to("#r12s5", { opacity: 0, duration: .25 }, S[5]);
// 6 · strict (payments, orders) = SQL; flexible + huge (feed, logs, catalog) = NoSQL
tl.to("#r12s6", { opacity: 1, duration: .2 }, S[5]);
tl.from(".r12bk", { scale: .6, opacity: 0, duration: .35, stagger: .12, ease: "back.out(2)" }, S[5] + .05);
[["#r12cPay", "payments"], ["#r12cOrd", "orders"], ["#r12cFeed", "feed"], ["#r12cLogs", "logs"], ["#r12cCat", "catalog"]].forEach(([s, w]) => {
  tl.to(s, { opacity: 1, duration: .1 }, r126[w]).fromTo(s, { y: -80 }, { y: 0, duration: .4, ease: "bounce.out" }, r126[w]);
});
tl.to("#r12bS", { borderColor: TOK.green, duration: .2 }, r126.sql).fromTo("#r12bS", { scale: 1.05 }, { scale: 1, duration: .3 }, r126.sql);
tl.to("#r12bN", { borderColor: TOK.green, duration: .2 }, r126.nosql).fromTo("#r12bN", { scale: 1.05 }, { scale: 1, duration: .3 }, r126.nosql);
""").replace("r12_3a = ", "").replace("r125 ? r124.flexible : 0", "r124.flexible")
    sfx = [(k[0]["tables"], "pop"), (k[0]["joins"], "tick"), (k[1]["dusre"] + .2, "ding"), (k[1]["kuch"], "buzz"), (k[2]["docs"], "pop"),
           (k[2]["kv"], "pop"), (k[3]["traffic"], "tick"), (k[4]["sql"], "ding"), (k[4]["nosql"], "ding")]
    return {"id": "r12main", "lines": (2, 6), "html": html, "css": css, "js": js, "sfx": sfx}


def recap(tm):
    ticks = [tm.at(6, F[6][k]) - .05 for k in ("pattern", "trend", "dono")]
    rows = ["Choice = data + *access pattern*", "Trend se nahi", "Aksar *SQL + NoSQL* saath"]
    return {
        "id": "recap", "lines": (7, 7),
        "html": "\n".join(f'<div class="rc12" id="rc12{j}"><span class="ck12">{rk.ICONS["check"]}</span><span>{rk.rich(t)}</span></div>'
                          for j, t in enumerate(rows)),
        "css": f"""
#recap .rc12 {{ position:absolute; left:80px; right:130px; height:140px; display:flex; align-items:center; gap:26px; padding:0 30px;
  font-size:40px; font-weight:700; border-radius:30px; background:{T['panel']}; border:5px solid {T['line']}; }}
#recap .ck12 {{ flex:none; width:80px; height:80px; border-radius:50%; display:flex; align-items:center; justify-content:center; font-size:52px; font-weight:800; }}
#recap .ck12 .ico {{ color:inherit; }}
#rc120 {{ top:520px; }} #rc121 {{ top:700px; }} #rc122 {{ top:880px; }}
""",
        "js": f"""
tl.from("#recap .rc12", {{ x: -80, opacity: 0, duration: .4, stagger: .12, ease: "power3.out" }}, S[6] + .05);
tl.set("#recap .ck12", {{ background: TOK.line, color: TOK.line }}, 0);
{json.dumps(ticks)}.forEach((t, k) => {{
  tl.to("#rc12" + k + " .ck12", {{ background: TOK.green, color: TOK.navy900, duration: .2 }}, t)
    .fromTo("#rc12" + k + " .ck12", {{ scale: .5 }}, {{ scale: 1, duration: .35, ease: "back.out(3)" }}, t)
    .to("#rc12" + k, {{ borderColor: TOK.green, scale: 1.03, duration: .2 }}, t).to("#rc12" + k, {{ scale: 1, duration: .25 }}, t + .25);
}});
P.face({ticks[0]:.3f}, "ok", {tm.E[6] - ticks[0] - .1:.3f}); P.glow({ticks[2]:.3f}, TOK.green, .8);
document.querySelector("#cta .c0 svg path").setAttribute("d", "M2 13L22 3l-6 22-5-9z M11 16L22 3");
""",
        "sfx": [(t, "ding") for t in ticks],
    }


REEL = {
    "title": "SQL vs NoSQL in 45 seconds",
    "hook": hook,
    "cta": {"save": "DOST KO BHEJO", "sub": "Roz 1 System Design concept", "next": "Kal: *WebSockets vs Polling*", "follow_at": F[7]["follow"]},
}

DEFAULTS = [round(len(VT[str(i + 1)].split()) / 2.75, 2) for i in range(len(SCRIPT))]


def build(voice=None, target=TARGET, out="index.html", prefix=""):
    return rk.build(ROOT, reel=REEL, lines=LINES, scenes=[scenes, recap], voice_dir=voice or VOICE,
                    target=target, out_name=out, prefix=prefix, defaults=DEFAULTS)


if __name__ == "__main__":
    rk.cli(build)
