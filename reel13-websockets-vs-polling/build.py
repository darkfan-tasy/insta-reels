#!/usr/bin/env python3
"""Reel 13 — WebSockets vs Polling (short format, 8 lines). Built on template/reelkit.py (pipeline v2, Bunty whole take).
  python3 build.py                       -> index.html (needs voice/bunty-full/vo01..08.wav)
  python3 build.py --preview             -> preview/reel-bunty-full.html with placeholder timing (no voice needed)
  npx --yes hyperframes@0.8.162 render --fps=30 --quality=high --output=out/reel13.mp4
Beats (reel09 recipe): BEATS = spoken word per beat, timed from the whole take's character timestamps; re-rolled lines
(no timestamps) get fractions in F_FIX from asr_words.py word stamps. Scene JS uses r13-prefixed names.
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
    0: {"turant": ["तुरंत"], "har": ["हर सेकंड"], "nahi": ["नहीं"], "dekho": ["देखो"]},
    1: {"polling": ["polling"], "baar": ["बार"], "naya": ["कुछ नया"], "car": ["कार"], "pahunch": ["पहुँच"]},
    2: {"nahi": ["नहीं"], "waste": ["वेस्ट"], "load": ["लोड"]},
    3: {"long": ["long polling"], "rok": ["रोक"], "naya": ["नया डेटा"], "kam": ["कम"]},
    4: {"ws": ["websocket"], "conn": ["connection"], "khud": ["ख़ुद"], "two": ["two-way"], "rt": ["real-time"]},
    5: {"chat": ["चैट"], "score": ["स्कोर"], "game": ["गेम"], "ws": ["मतलब websocket"], "kabhi": ["कभी"], "polling": ["simple polling"]},
    6: {"persistent": ["persistent"], "two": ["two-way"], "lakhon": ["लाखों"], "conn": ["open connections"]},
    7: {},
}
# line 8 = re-roll rb (Whisper word stamps 27 Dec, 5.6 s: follow 2.72)
F_FIX = {7: {"follow": .49}}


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
function r13tag(sel, t, hold) { tl.to(sel, { opacity: 1, duration: .15 }, t).fromTo(sel, { scale: .4 }, { scale: 1, duration: .3, ease: "back.out(3)" }, t).to(sel, { opacity: 0, duration: .2 }, t + hold); }
function r13pop(sel, t) { tl.to(sel, { opacity: 1, duration: .15 }, t).fromTo(sel, { scale: .3 }, { scale: 1, duration: .3, ease: "back.out(3)" }, t); }
function r13shake(sel, t) { tl.fromTo(sel, { x: -10 }, { x: 0, duration: .45, ease: "elastic.out(1,.25)" }, t); }
function r13stamp(sel, t) { tl.to(sel, { opacity: 1, duration: .1 }, t).fromTo(sel, { scale: 1.8 }, { scale: 1, duration: .3, ease: "back.out(2.5)" }, t); }
"""
STAMP_CSS = (f'font-family:"Unbounded",sans-serif; font-weight:900; color:#fff; background:{T["red"]}; border-radius:16px; '
             f'text-align:center; opacity:0; box-shadow:0 14px 40px rgba(244,63,94,.4);')
CYL_CSS = f"""
.r13cyl {{ position:absolute; }}
.r13cyl i {{ position:absolute; left:0; right:0; top:14%; bottom:0; background:{T['panel']}; border:6px solid {T['cyan']}; border-top:none;
  border-radius:0 0 50% 50% / 0 0 22% 22%; }}
.r13cyl b {{ position:absolute; left:0; right:0; top:0; height:28%; background:{T['line']}; border:6px solid {T['cyan']}; border-radius:50%; }}
.r13cyl em {{ position:absolute; left:-40px; right:-40px; top:50%; text-align:center; font-style:normal; font-weight:800; color:{T['body']}; }}
"""


def cyl(id_, x, y, w, h, label="", fs=34):
    return (f'<div class="r13cyl" id="{id_}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px"><i></i><b></b>'
            f'<em style="font-size:{fs}px">{label}</em></div>')


PHONE_CSS = f"""
.r13ph {{ position:absolute; border-radius:30px; background:{T['panel']}; border:6px solid {T['body']}; }}
.r13ph::before {{ content:""; position:absolute; left:50%; margin-left:-24px; top:12px; width:48px; height:8px; border-radius:4px; background:{T['line']}; }}
.r13sv {{ position:absolute; border-radius:24px; background:{T['panel']}; border:6px solid {T['cyan']}; }}
.r13sv i {{ display:block; margin:24px 22px 0; height:30px; border-radius:8px; background:{T['line']}; }}
.r13sv span, .r13ph span {{ position:absolute; left:0; right:0; bottom:16px; text-align:center; font-size:28px; font-weight:800; color:{T['body']}; }}
.r13bb {{ position:absolute; padding:8px 18px; border-radius:20px 20px 20px 6px; background:{T['body']}; color:{T['navy900']}; font-size:26px; font-weight:800;
  white-space:nowrap; opacity:0; }}
"""


# ───────────── hook: chat messages land instantly through one open pipe; "every 1 s?" clock is crossed out by ~1.2 s ─────────────
def hook(tm):
    k = K_of(tm, 0)
    x_t = min(k["har"], 1.2)
    return {
        "title": ["WEBSOCKET", "*vs POLLING*"], "size": 88, "chip": "CHAT MEIN TURANT KAISE?",
        "ping": {"x": 60, "y": 1010, "scale": .28},
        "html": f"""<div class="r13ph" id="h13ph" style="left:90px;top:620px;width:250px;height:400px"></div>
<div class="r13bb" id="h13b0" style="left:110px;top:680px">Hi!</div><div class="r13bb" id="h13b1" style="left:110px;top:750px">Kal milte?</div>
<div class="r13bb" id="h13b2" style="left:110px;top:820px">Done!</div>
<div id="h13pipe"></div>{''.join(f'<div class="h13dot" id="h13d{j}"></div>' for j in range(3))}
<div class="r13sv" id="h13sv" style="left:740px;top:640px;width:190px;height:240px"><i></i><i></i><span>SERVER</span></div>
<div id="h13clk"><i id="h13hand"></i><b>HAR 1 SEC?</b></div><div id="h13x"></div>""",
        "css": PHONE_CSS + f"""
#h13pipe {{ position:absolute; left:340px; top:745px; width:400px; height:26px; border-radius:13px; background:{T['green']}; opacity:.85; }}
.h13dot {{ position:absolute; left:715px; top:740px; width:36px; height:36px; border-radius:50%; background:{T['body']}; opacity:0; z-index:3; }}
#h13clk {{ position:absolute; left:500px; top:880px; width:120px; height:120px; border-radius:50%; border:9px solid {T['muted']}; background:{T['navy900']}; }}
#h13hand {{ position:absolute; left:51px; top:10px; width:10px; height:50px; border-radius:5px; background:{T['body']}; transform-origin:5px 50px; }}
#h13clk b {{ position:absolute; left:140px; top:28px; font-size:36px; font-weight:800; color:{T['muted']}; white-space:nowrap; }}
#h13x {{ position:absolute; left:480px; top:955px; width:360px; height:14px; border-radius:7px; background:{T['red']}; z-index:5; }}
""",
        "js": HELP + f"""
P.face(0, "q", E[0] - .6);
// messages fly server -> phone through the open pipe, landing as chat bubbles right away
[0, 1, 2].forEach(j => {{
  const t0 = j * .38;
  tl.fromTo("#h13d" + j, {{ x: 0, opacity: 1 }}, {{ x: -380, duration: .3, ease: "power1.in", immediateRender: j === 0 }}, t0).to("#h13d" + j, {{ opacity: 0, duration: .05 }}, t0 + .3);
  tl.to("#h13b" + j, {{ opacity: 1, duration: .1 }}, t0 + .3).fromTo("#h13b" + j, {{ scale: .4 }}, {{ scale: 1, duration: .3, ease: "back.out(3)" }}, t0 + .3);
}});
tl.to("#h13hand", {{ rotation: 360 * 4, duration: {k['nahi']:.3f}, ease: "none" }}, 0);
tl.fromTo("#h13x", {{ rotation: -5, scaleX: 0, transformOrigin: "0 50%" }}, {{ rotation: -5, scaleX: 1, duration: .25, ease: "power2.out" }}, {x_t:.3f});
tl.to("#h13clk", {{ borderColor: TOK.red, duration: .2 }}, {x_t:.3f}).to("#h13clk b", {{ color: TOK.red, duration: .2 }}, {x_t:.3f});
r13shake("#h13clk", {k['nahi']:.3f}); P.shake({k['nahi']:.3f});
tl.fromTo("#h13pipe", {{ scaleY: 1 }}, {{ scaleY: 1.5, duration: .25, yoyo: true, repeat: 1 }}, {k['dekho']:.3f});
""",
        "sfx": [(.32, "pop"), (.7, "pop"), (1.08, "pop"), (x_t, "buzz"), (k["dekho"], "ding")],
    }


def scenes(tm):
    k = [K_of(tm, i) for i in range(1, 6)]
    ask = "".join(f'<div class="r13rq" id="r13q{j}"></div><div class="r13rs" id="r13a{j}">NAHI</div>' for j in range(8))
    html = f"""<div id="r13box">
<div id="r13lane">
  <div class="r13ph" id="r13ph" style="left:70px;top:150px;width:210px;height:340px"><span>CLIENT</span></div>
  <div class="r13sv" id="r13sv" style="left:740px;top:160px;width:200px;height:320px"><i></i><i></i><i></i><span>SERVER</span></div>
  <div id="r13ld"><i id="r13ldB"></i></div><small id="r13ldL">LOAD</small>
  {ask}
  <div class="r13bb" id="r13kid" style="left:80px;top:70px">Pahunch gaye?</div>
  <div id="r13hold"></div><div id="r13hc"><i id="r13hh"></i></div><div id="r13new">NAYA MSG</div><div id="r13resp">JAWAB</div>
  <div id="r13pipe"></div>{''.join(f'<div class="r13fl" id="r13f{j}"></div>' for j in range(6))}
  <div id="r13two">[[arrow]]<span>TWO-WAY</span><b>[[arrow]]</b></div>
</div>
<div id="r13use">
  <div class="r13col" id="r13cW"><h5>WEBSOCKET</h5></div><div class="r13col" id="r13cP"><h5>POLLING</h5></div>
  <div class="r13ch" id="r13uChat" style="left:110px;top:190px">Chat</div><div class="r13ch" id="r13uScore" style="left:110px;top:300px">Live score</div>
  <div class="r13ch" id="r13uGame" style="left:110px;top:410px">Multiplayer game</div>
  <div class="r13ch n" id="r13uOrd" style="left:580px;top:190px">Order status</div><div class="r13ch n" id="r13uDash" style="left:580px;top:300px">Daily report</div>
</div>
<div class="r13tg" id="r13tPoll">POLLING: BAAR BAAR POOCHNA</div><div class="r13tg red" id="r13tWaste">REQUESTS WASTE + SERVER LOAD</div>
<div class="r13tg" id="r13tLong">LONG POLLING: JAWAB ROK KE</div><div class="r13tg" id="r13tWs">WEBSOCKET: CONNECTION KHULA</div>
</div>""".replace("[[arrow]]", rk.ICONS["arrow"])
    css = PHONE_CSS + f"""
#r13box {{ position:absolute; left:0; top:{SY}px; width:1080px; height:{rk.LAYOUT['stage_h']}px; }}
#r13lane, #r13use {{ position:absolute; inset:0; }}
#r13use {{ opacity:0; }}
#r13ph, #r13sv {{ opacity:0; }}
.r13rq {{ position:absolute; left:290px; top:250px; width:60px; height:16px; border-radius:8px; background:{T['cyan']}; opacity:0; }}
.r13rs {{ position:absolute; left:640px; top:330px; padding:4px 12px; border-radius:10px; background:{T['muted']}; color:{T['navy900']}; font-size:22px; font-weight:900; opacity:0; }}
#r13ld {{ position:absolute; left:760px; top:510px; width:160px; height:24px; border-radius:12px; background:{T['line']}; overflow:hidden; opacity:0; }}
#r13ldB {{ position:absolute; left:0; top:0; bottom:0; width:10%; background:{T['cyan']}; }}
#r13ldL {{ position:absolute; left:760px; top:545px; width:160px; text-align:center; font-size:24px; font-weight:800; color:{T['muted']}; opacity:0; }}
#r13hold {{ position:absolute; left:290px; top:300px; width:450px; height:16px; border-radius:8px; background:{T['cyan']}; }}
#r13hc {{ position:absolute; left:470px; top:350px; width:100px; height:100px; border-radius:50%; border:8px solid {T['cyan']}; background:{T['navy900']}; opacity:0; }}
#r13hh {{ position:absolute; left:42px; top:8px; width:8px; height:40px; border-radius:4px; background:{T['body']}; transform-origin:4px 40px; }}
#r13new {{ position:absolute; left:760px; top:70px; width:180px; text-align:center; padding:8px 0; border-radius:14px; background:#F5B942; color:{T['navy900']};
  font-size:26px; font-weight:900; opacity:0; }}
#r13resp {{ position:absolute; left:640px; top:290px; padding:6px 16px; border-radius:12px; background:{T['green']}; color:{T['navy900']}; font-size:26px; font-weight:900; opacity:0; z-index:3; }}
#r13pipe {{ position:absolute; left:280px; top:285px; width:460px; height:60px; border-radius:30px; background:{T['panel']}; border:6px solid {T['green']};
  box-sizing:border-box; }}
.r13fl {{ position:absolute; top:302px; width:28px; height:28px; border-radius:50%; background:{T['body']}; opacity:0; z-index:3; }}
#r13two {{ position:absolute; left:330px; top:390px; width:360px; height:70px; display:flex; align-items:center; justify-content:center; gap:16px; color:{T['green']};
  font-size:36px; font-weight:900; opacity:0; }}
#r13two .ico {{ width:50px; height:50px; }} #r13two > svg {{ transform:scaleX(-1); }}
.r13col {{ position:absolute; top:60px; width:420px; height:540px; border-radius:30px; background:{T['panel']}; border:6px solid {T['green']}; }}
#r13cW {{ left:70px; }} #r13cP {{ left:540px; border-color:{T['cyan']}; }}
.r13col h5 {{ position:absolute; left:0; right:0; top:28px; text-align:center; font-family:"Unbounded",sans-serif; font-size:40px; font-weight:900; color:{T['green']}; }}
#r13cP h5 {{ color:{T['cyan']}; }}
.r13ch {{ position:absolute; width:340px; text-align:center; font-size:36px; font-weight:800; padding:14px 0; border-radius:18px; background:{T['green']};
  color:{T['navy900']}; opacity:0; }}
.r13ch.n {{ background:{T['cyan']}; }}
.r13tg {{ position:absolute; left:90px; width:820px; top:0px; text-align:center; font-size:36px; font-weight:800; color:{T['navy900']};
  background:{T['green']}; border-radius:14px; padding:8px 0; opacity:0; z-index:8; }}
.r13tg.red {{ background:{T['red']}; color:#fff; }}
"""
    js = ("const r132 = " + json.dumps(k[0]) + ", r133 = " + json.dumps(k[1]) + ", r134 = " + json.dumps(k[2]) +
          ", r135 = " + json.dumps(k[3]) + ", r136 = " + json.dumps(k[4]) + ";\n" + HELP + """
// 2 · polling: the client asks again and again ("kuch naya?") like a kid in the car ("pahunch gaye?")
r13pop("#r13ph", S[1] + .05); r13pop("#r13sv", S[1] + .2);
r13tag("#r13tPoll", r132.polling, E[1] - r132.polling - .1);
const r13per = (E[2] - r132.baar) / 8;
for (let j = 0; j < 8; j++) {
  const t0 = r132.baar + j * r13per;
  tl.fromTo("#r13q" + j, { x: 0, opacity: 1 }, { x: 390, duration: .35, ease: "power1.in" }, t0).to("#r13q" + j, { opacity: 0, duration: .05 }, t0 + .35);
  tl.fromTo("#r13a" + j, { x: 0, opacity: 1 }, { x: -330, duration: .35, ease: "power1.in" }, t0 + .4).to("#r13a" + j, { opacity: 0, duration: .1 }, t0 + .75);
  tl.fromTo("#r13ph", { scale: 1.04 }, { scale: 1, duration: .2 }, t0);
}
tl.to("#r13kid", { opacity: 1, duration: .1 }, r132.car).fromTo("#r13kid", { scale: .4 }, { scale: 1, duration: .3, ease: "back.out(3)" }, r132.car);
tl.fromTo("#r13kid", { scale: 1.15 }, { scale: 1, duration: .3, ease: "back.out(3)", immediateRender: false }, r132.pahunch);
tl.to("#r13kid", { opacity: 0, duration: .2 }, E[1] - .1);
// 3 · most answers are "nahi": wasted requests, load on the server
r13tag("#r13tWaste", r133.waste - .1, E[2] - r133.waste);
tl.to("#r13ld, #r13ldL", { opacity: 1, duration: .2 }, S[2]);
tl.to("#r13ldB", { width: "92%", background: TOK.red, duration: E[2] - S[2] - .3, ease: "power1.in" }, S[2]);
tl.to("#r13sv", { borderColor: TOK.red, duration: .2 }, r133.load); r13shake("#r13sv", r133.load);
P.face(r133.nahi, "x", .9);
tl.to("#r13ld, #r13ldL", { opacity: 0, duration: .2 }, S[3]).to("#r13sv", { borderColor: TOK.cyan, duration: .2 }, S[3]);
// 4 · long polling: one request held open until new data, then answered
r13tag("#r13tLong", r134.long, E[3] - r134.long - .1);
tl.fromTo("#r13hold", { scaleX: 0, transformOrigin: "0 50%" }, { scaleX: 1, duration: .4, ease: "power2.out" }, r134.long + .2);
r13pop("#r13hc", r134.rok); tl.to("#r13hh", { rotation: 540, duration: r134.naya - r134.rok, ease: "none" }, r134.rok);
r13pop("#r13new", r134.naya - .2); tl.to("#r13new", { y: 120, opacity: 0, duration: .35 }, r134.naya + .3);
tl.to("#r13resp", { opacity: 1, duration: .1 }, r134.naya + .5).to("#r13resp", { x: -330, duration: .4, ease: "power2.in" }, r134.naya + .5)
  .to("#r13resp", { opacity: 0, duration: .1 }, r134.naya + .9);
tl.to("#r13hold", { background: TOK.green, duration: .2 }, r134.naya + .5);
tl.fromTo("#r13hold", { scaleY: 2 }, { scaleY: 1, duration: .3, immediateRender: false }, r134.kam);
tl.to("#r13hold, #r13hc", { opacity: 0, duration: .2 }, S[4]);
// 5 · WebSocket: one connection stays open, the server pushes by itself, two-way, real-time
r13tag("#r13tWs", r135.ws, E[4] - r135.ws - .1);
tl.fromTo("#r13pipe", { scaleX: 0, transformOrigin: "0 50%" }, { scaleX: 1, duration: .45, ease: "power2.out" }, r135.conn - .1);
[0, 1, 2].forEach(j => {
  const t0 = r135.khud + j * .45;
  tl.fromTo("#r13f" + j, { x: 700, opacity: 1 }, { x: 300, duration: .4, ease: "none" }, t0).to("#r13f" + j, { opacity: 0, duration: .05 }, t0 + .4);
});
[3, 4, 5].forEach((j, n) => {
  const t0 = r135.two + n * .4, back = n % 2;
  tl.fromTo("#r13f" + j, { x: back ? 700 : 300, opacity: 1 }, { x: back ? 300 : 700, duration: .4, ease: "none" }, t0).to("#r13f" + j, { opacity: 0, duration: .05 }, t0 + .4);
});
r13pop("#r13two", r135.two);
tl.to("#r13ph", { borderColor: TOK.green, duration: .2 }, r135.rt).to("#r13sv", { borderColor: TOK.green, duration: .2 }, r135.rt);
P.glow(r135.rt, TOK.green, .8);
tl.to("#r13lane", { opacity: 0, duration: .25 }, S[5]);
// 6 · chat / live score / multiplayer = WebSocket; rare updates = simple polling is enough
tl.to("#r13use", { opacity: 1, duration: .2 }, S[5]);
tl.from(".r13col", { scale: .6, opacity: 0, duration: .35, stagger: .12, ease: "back.out(2)" }, S[5] + .05);
[["#r13uChat", "chat"], ["#r13uScore", "score"], ["#r13uGame", "game"], ["#r13uOrd", "kabhi"], ["#r13uDash", "kabhi"]].forEach(([s, w], j) => {
  const t = r136[w] + (j === 4 ? .3 : 0);
  tl.to(s, { opacity: 1, duration: .1 }, t).fromTo(s, { y: -80 }, { y: 0, duration: .4, ease: "bounce.out" }, t);
});
tl.fromTo("#r13cW", { scale: 1.05 }, { scale: 1, duration: .3 }, r136.ws).fromTo("#r13cP", { scale: 1.05 }, { scale: 1, duration: .3 }, r136.kabhi);
""")
    sfx = [(k[0]["baar"], "pop"), (k[0]["pahunch"], "pop"), (k[1]["load"], "buzz"), (k[2]["naya"] + .5, "ding"), (k[3]["conn"], "pop"),
           (k[3]["two"], "ding"), (k[4]["ws"], "ding"), (k[4]["polling"], "ding")]
    return {"id": "r13main", "lines": (2, 6), "html": html, "css": css, "js": js, "sfx": sfx}


def recap(tm):
    ticks = [tm.at(6, F[6][k]) - .05 for k in ("persistent", "two", "conn")]
    rows = ["WebSocket = *persistent* connection", "*Two-way*, real-time", "Lakhon open connections sambhalo"]
    return {
        "id": "recap", "lines": (7, 7),
        "html": "\n".join(f'<div class="rc13" id="rc13{j}"><span class="ck13">{rk.ICONS["check"]}</span><span>{rk.rich(t)}</span></div>'
                          for j, t in enumerate(rows)),
        "css": f"""
#recap .rc13 {{ position:absolute; left:80px; right:130px; height:140px; display:flex; align-items:center; gap:26px; padding:0 30px;
  font-size:40px; font-weight:700; border-radius:30px; background:{T['panel']}; border:5px solid {T['line']}; }}
#recap .ck13 {{ flex:none; width:80px; height:80px; border-radius:50%; display:flex; align-items:center; justify-content:center; font-size:52px; font-weight:800; }}
#recap .ck13 .ico {{ color:inherit; }}
#rc130 {{ top:520px; }} #rc131 {{ top:700px; }} #rc132 {{ top:880px; }}
""",
        "js": f"""
tl.from("#recap .rc13", {{ x: -80, opacity: 0, duration: .4, stagger: .12, ease: "power3.out" }}, S[6] + .05);
tl.set("#recap .ck13", {{ background: TOK.line, color: TOK.line }}, 0);
{json.dumps(ticks)}.forEach((t, k) => {{
  tl.to("#rc13" + k + " .ck13", {{ background: TOK.green, color: TOK.navy900, duration: .2 }}, t)
    .fromTo("#rc13" + k + " .ck13", {{ scale: .5 }}, {{ scale: 1, duration: .35, ease: "back.out(3)" }}, t)
    .to("#rc13" + k, {{ borderColor: TOK.green, scale: 1.03, duration: .2 }}, t).to("#rc13" + k, {{ scale: 1, duration: .25 }}, t + .25);
}});
P.face({ticks[0]:.3f}, "ok", {tm.E[6] - ticks[0] - .1:.3f}); P.glow({ticks[2]:.3f}, TOK.green, .8);
document.querySelector("#cta .c0 svg path").setAttribute("d", "M2 13L22 3l-6 22-5-9z M11 16L22 3");
""",
        "sfx": [(t, "ding") for t in ticks],
    }


REEL = {
    "title": "WebSockets vs Polling in 45 seconds",
    "hook": hook,
    "cta": {"save": "DOST KO BHEJO", "sub": "Roz 1 System Design concept", "next": "Kal: *Retry ki galti*", "follow_at": F[7]["follow"]},
}

DEFAULTS = [round(len(VT[str(i + 1)].split()) / 2.75, 2) for i in range(len(SCRIPT))]


def build(voice=None, target=TARGET, out="index.html", prefix=""):
    return rk.build(ROOT, reel=REEL, lines=LINES, scenes=[scenes, recap], voice_dir=voice or VOICE,
                    target=target, out_name=out, prefix=prefix, defaults=DEFAULTS)


if __name__ == "__main__":
    rk.cli(build)
