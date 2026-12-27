#!/usr/bin/env python3
"""Reel 11 — DB Indexing (short format, 8 lines). Built on template/reelkit.py (pipeline v2, Bunty whole take).
  python3 build.py                       -> index.html (needs voice/bunty-full/vo01..08.wav)
  python3 build.py --preview             -> preview/reel-bunty-full.html with placeholder timing (no voice needed)
  npx --yes hyperframes@0.8.162 render --fps=30 --quality=high --output=out/reel11.mp4
Beats (reel09 recipe): BEATS = spoken word per beat, timed from the whole take's character timestamps; re-rolled lines
(no timestamps) get fractions in F_FIX from asr_words.py word stamps. Scene JS uses r11-prefixed names.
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
    0: {},
    1: {"bina": ["बिना"], "row": ["row"], "scan": ["full table scan"], "hazaar": ["हज़ार"], "naam": ["नाम"], "pbp": ["पेज बाय"]},
    2: {"idx": ["इंडेक्स पेज"], "naam": ["नाम"], "pnum": ["पेज नंबर"]},
    3: {},
    4: {"free": ["फ़्री"], "insert": ["insert"], "update": ["update"], "writes": ["राइट्स"], "storage": ["स्टोरेज"]},
    5: {"lagao": ["लगाओ"], "where": ["where"], "join": ["join"], "order": ["order by"], "baar": ["बार"]},
    6: {"index": ["इंडेक्स"], "cost": ["कॉस्ट"], "qp": ["query plan"]},
    7: {"bhejo": ["भेजो"], "kal": ["कल"]},
}
# re-rolls (Whisper word stamps 27 Dec): line 1 = ra (5.76 s: query 1.52, das 1.88, kya 3.02, jawab 4.14, index 4.98);
# line 4 = re (5.60 s: B-tree 1.14, sorted 2.60, lakhon 3.78, steps 5.12)
F_FIX = {0: {"query": .26, "das": .33, "kya": .52, "jawab": .72, "index": .86},
         3: {"btree": .20, "sorted": .46, "lakhon": .67, "steps": .91}}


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
function r11tag(sel, t, hold) { tl.to(sel, { opacity: 1, duration: .15 }, t).fromTo(sel, { scale: .4 }, { scale: 1, duration: .3, ease: "back.out(3)" }, t).to(sel, { opacity: 0, duration: .2 }, t + hold); }
function r11pop(sel, t) { tl.to(sel, { opacity: 1, duration: .15 }, t).fromTo(sel, { scale: .3 }, { scale: 1, duration: .3, ease: "back.out(3)" }, t); }
function r11shake(sel, t) { tl.fromTo(sel, { x: -10 }, { x: 0, duration: .45, ease: "elastic.out(1,.25)" }, t); }
function r11stamp(sel, t) { tl.to(sel, { opacity: 1, duration: .1 }, t).fromTo(sel, { scale: 1.8 }, { scale: 1, duration: .3, ease: "back.out(2.5)" }, t); }
"""
STAMP_CSS = (f'font-family:"Unbounded",sans-serif; font-weight:900; color:#fff; background:{T["red"]}; border-radius:16px; '
             f'text-align:center; opacity:0; box-shadow:0 14px 40px rgba(244,63,94,.4);')
CYL_CSS = f"""
.r11cyl {{ position:absolute; }}
.r11cyl i {{ position:absolute; left:0; right:0; top:14%; bottom:0; background:{T['panel']}; border:6px solid {T['cyan']}; border-top:none;
  border-radius:0 0 50% 50% / 0 0 22% 22%; }}
.r11cyl b {{ position:absolute; left:0; right:0; top:0; height:28%; background:{T['line']}; border:6px solid {T['cyan']}; border-radius:50%; }}
.r11cyl em {{ position:absolute; left:-40px; right:-40px; top:50%; text-align:center; font-style:normal; font-weight:800; color:{T['body']}; }}
"""


def cyl(id_, x, y, w, h, label="", fs=34):
    return (f'<div class="r11cyl" id="{id_}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px"><i></i><b></b>'
            f'<em style="font-size:{fs}px">{label}</em></div>')


# ───────────── hook: a query timer racing to 10 s over a DB (red SLOW QUERY by ~1 s); "Jawab: index" -> 0.01 s green ─────────────
def hook(tm):
    k = K_of(tm, 0)
    slow_t = min(k["query"], 1.0)
    sets = "".join(f'tl.set("#h11num", {{ textContent: "{v / 10:.1f} s" }}, {v * slow_t / 100:.3f});' for v in range(0, 101, 4))
    creep = "".join(f'tl.set("#h11num", {{ textContent: "{10 + v / 10:.1f} s" }}, {slow_t + v * .25:.3f});'
                    for v in range(1, int((k["index"] - slow_t) / .25)))
    return {
        "title": ["DB", "*INDEXING*"], "size": 104, "chip": "QUERY 10 SEC? JAWAB:",
        "ping": {"x": 60, "y": 1000, "scale": .3},
        "html": f"""{cyl("h11db", 120, 680, 300, 270, "DATABASE", 36)}
<div id="h11spin"></div>
<div id="h11tm"><small>QUERY TIME</small><b id="h11num">0.0 s</b></div>
<div id="h11slow">SLOW QUERY</div>
<div id="h11idx">INDEX</div>""",
        "css": CYL_CSS + f"""
#h11spin {{ position:absolute; left:210px; top:790px; width:120px; height:120px; border-radius:50%; border:12px solid {T['line']};
  border-top-color:{T['cyan']}; z-index:3; }}
#h11tm {{ position:absolute; left:500px; top:700px; width:430px; height:210px; border-radius:30px; background:{T['panel']}; border:6px solid {T['line']}; }}
#h11tm small {{ position:absolute; left:0; right:0; top:22px; text-align:center; font-size:30px; font-weight:800; letter-spacing:.1em; color:{T['muted']}; }}
#h11num {{ position:absolute; left:0; right:0; top:70px; text-align:center; font-family:"Unbounded",sans-serif; font-size:84px; font-weight:900; color:{T['body']}; }}
#h11slow {{ position:absolute; left:470px; top:930px; width:490px; font-size:54px; padding:8px 0; transform:rotate(-6deg); z-index:6; {STAMP_CSS} }}
#h11idx {{ position:absolute; left:110px; top:610px; width:320px; text-align:center; font-family:"Unbounded",sans-serif; font-size:64px; font-weight:900;
  color:{T['navy900']}; background:{T['green']}; border-radius:20px; padding:8px 0; opacity:0; z-index:7; box-shadow:0 14px 40px rgba(34,197,94,.45); }}
""",
        "js": HELP + f"""
P.face(0, "q", E[0] - .6);
tl.to("#h11spin", {{ rotation: 360 * {k['index']:.3f} * 1.4, duration: {k['index']:.3f}, ease: "none" }}, 0);
{sets}
tl.to("#h11num", {{ color: TOK.red, duration: .2 }}, {slow_t:.3f} - .4).to("#h11tm", {{ borderColor: TOK.red, duration: .2 }}, {slow_t:.3f} - .2);
tl.to("#h11db i, #h11db b", {{ borderColor: TOK.red, duration: .2 }}, {slow_t:.3f} - .2);
r11stamp("#h11slow", {slow_t:.3f} + .1); r11shake("#h11tm", {k['das']:.3f});
{creep}
P.face({k['kya']:.3f}, "q", .9);
// "Jawab: index" -> INDEX slams on the DB, timer drops to 0.01 s (green)
tl.to("#h11slow, #h11spin", {{ opacity: 0, duration: .2 }}, {k['index']:.3f});
r11stamp("#h11idx", {k['index']:.3f});
tl.set("#h11num", {{ textContent: "0.01 s" }}, {k['index']:.3f} + .15).to("#h11num", {{ color: TOK.green, duration: .2 }}, {k['index']:.3f} + .15)
  .to("#h11tm", {{ borderColor: TOK.green, duration: .2 }}, {k['index']:.3f} + .15).to("#h11db i, #h11db b", {{ borderColor: TOK.green, duration: .2 }}, {k['index']:.3f} + .15);
tl.fromTo("#h11tm", {{ scale: 1.08 }}, {{ scale: 1, duration: .35, ease: "back.out(2)" }}, {k['index']:.3f} + .15);
P.glow({k['index']:.3f}, TOK.green, .6);
""",
        "sfx": [(.05, "tick"), (slow_t + .1, "buzz"), (k["index"], "ding")],
    }


# ───────────── lines 2-6: table + book (scan), the index page, a B-tree, the write cost, where to put it ─────────────
NODES = {"r": (520, 120, "M"), "a": (290, 300, "D · H"), "b": (750, 300, "R · W"),
         "a1": (170, 470, "A–C"), "a2": (410, 470, "E–G"), "b1": (630, 470, "N–Q"), "b2": (870, 470, "X–Z")}
EDGES = [("r", "a"), ("r", "b"), ("a", "a1"), ("a", "a2"), ("b", "b1"), ("b", "b2")]
SQL = [("SELECT * FROM orders o", ""),
       ("JOIN users u ON u.id = <c id='r11cj'>o.user_id</c>", "join"),
       ("WHERE <c id='r11cw'>o.status</c> = 'PAID'", "where"),
       ("ORDER BY <c id='r11co'>o.created_at</c>", "order")]


def scenes(tm):
    k = [K_of(tm, i) for i in range(1, 6)]
    rows = "".join(f'<div class="r11row" style="top:{80 + j * 44}px"><u style="width:{80 + (j * 47) % 90}px"></u><u style="width:{60 + (j * 31) % 70}px"></u></div>'
                   for j in range(10))
    nodes = "".join(f'<div class="r11nd" id="r11n{n}" style="left:{x - 95}px;top:{y - 40}px">{lab}</div>' for n, (x, y, lab) in NODES.items())
    edges = "".join(f'<path class="r11e" id="r11e{a}{b}" d="M{NODES[a][0]},{NODES[a][1] + 40} L{NODES[b][0]},{NODES[b][1] - 40}"/>' for a, b in EDGES)
    kw = {"where": "WHERE", "join": "JOIN", "order": "ORDER BY"}
    sql = "".join(f'<div class="r11sq" id="r11sq{j}">' + ln.replace(kw.get(w, "#"), f'<k id="r11k{w}">{kw[w]}</k>' if w else "")
                  .replace("<c ", "<span class='r11col' ").replace("</c>", "</span>") + '</div>' for j, (ln, w) in enumerate(SQL))
    html = f"""<div id="r11box">
<div id="r11a">
  <div id="r11tbl"><h5>orders · 10 lakh rows</h5>{rows}<i id="r11scan"></i></div>
  <div id="r11book"><b>KITAAB</b><span id="r11pg">PAGE 1</span><em>1000 pages</em></div>
</div>
<div id="r11ix"><h5>INDEX</h5>
  <div class="r11ir" id="r11ir0"><span>Anita</span><i></i><b>112</b></div>
  <div class="r11ir" id="r11ir1"><span>Rahul</span><i></i><b>742</b></div>
  <div class="r11ir" id="r11ir2"><span>Zoya</span><i></i><b>981</b></div>
</div>
<div id="r11jump">PAGE 742</div><div id="r11arr"></div>
<div id="r11tree"><svg width="1080" height="650" viewBox="0 0 1080 650">{edges}</svg>{nodes}
  <div id="r11steps">10 LAKH ROWS <span>[[arrow]]</span> ~3-4 STEPS</div></div>
<div id="r11cost">
  <div id="r11ins">INSERT</div>
  <div class="r11tg2" id="r11ct">TABLE</div><div class="r11tg2" id="r11ci">INDEX</div>
  <svg width="1080" height="650" viewBox="0 0 1080 650"><path class="r11ca" id="r11ca0" d="M290,320 L560,180"/><path class="r11ca" id="r11ca1" d="M290,330 L560,470"/></svg>
  <div id="r11slow">WRITES SLOW</div><div id="r11disk">+ STORAGE</div>
</div>
<div id="r11sql">{sql}</div>
<div class="r11tg" id="r11tScan">FULL TABLE SCAN</div><div class="r11tg" id="r11tIdx">INDEX = SEEDHA PAGE</div>
<div class="r11tg" id="r11tTree">B-TREE: SORTED</div><div class="r11tg red" id="r11tCost">FREE NAHI</div>
<div class="r11tg" id="r11tWhere">INDEX YAHAN LAGAO</div>
</div>""".replace("[[arrow]]", rk.ICONS["arrow"])
    css = f"""
#r11box {{ position:absolute; left:0; top:{SY}px; width:1080px; height:{rk.LAYOUT['stage_h']}px; }}
#r11a, #r11tree, #r11cost {{ position:absolute; inset:0; }}
#r11tree svg, #r11cost svg {{ position:absolute; left:0; top:0; }}
#r11tbl {{ position:absolute; left:70px; top:80px; width:420px; height:540px; border-radius:24px; background:{T['panel']}; border:5px solid {T['line']}; overflow:hidden; opacity:0; }}
#r11tbl h5 {{ position:absolute; left:0; right:0; top:18px; text-align:center; font-size:30px; font-weight:800; color:{T['cyan']}; }}
.r11row {{ position:absolute; left:26px; right:26px; height:30px; display:flex; gap:22px; align-items:center; border-bottom:2px solid {T['line']}; }}
.r11row u {{ display:block; height:12px; border-radius:6px; background:{T['muted']}; opacity:.7; }}
#r11scan {{ position:absolute; left:10px; right:10px; top:76px; height:38px; border-radius:8px; background:rgba(244,63,94,.35); border:3px solid {T['red']}; opacity:0; }}
#r11book {{ position:absolute; left:560px; top:120px; width:340px; height:440px; border-radius:12px 28px 28px 12px; background:{T['body']};
  border-left:22px solid {T['cyan']}; opacity:0; }}
#r11book b {{ position:absolute; left:0; right:0; top:50px; text-align:center; font-family:"Unbounded",sans-serif; font-size:40px; font-weight:900; color:{T['navy900']}; }}
#r11pg {{ position:absolute; left:0; right:0; top:180px; text-align:center; font-family:"Unbounded",sans-serif; font-size:52px; font-weight:900; color:{T['red']}; }}
#r11book em {{ position:absolute; left:0; right:0; bottom:40px; text-align:center; font-size:30px; font-weight:700; font-style:normal; color:{T['muted']}; }}
#r11ix {{ position:absolute; left:110px; top:90px; width:480px; height:470px; border-radius:24px; background:{T['body']}; opacity:0; }}
#r11ix h5 {{ position:absolute; left:0; right:0; top:26px; text-align:center; font-family:"Unbounded",sans-serif; font-size:48px; font-weight:900; color:{T['navy900']}; }}
.r11ir {{ position:absolute; left:30px; right:30px; height:80px; border-radius:16px; display:flex; align-items:center; gap:14px; padding:0 20px;
  font-size:40px; font-weight:800; color:{T['navy900']}; }}
.r11ir i {{ flex:1; border-bottom:5px dotted {T['muted']}; }}
#r11ir0 {{ top:130px; }} #r11ir1 {{ top:240px; }} #r11ir2 {{ top:350px; }}
#r11jump {{ position:absolute; left:680px; top:250px; width:250px; text-align:center; font-family:"Unbounded",sans-serif; font-size:42px; font-weight:900;
  color:{T['navy900']}; background:{T['green']}; border-radius:18px; padding:18px 0; opacity:0; z-index:5; }}
#r11arr {{ position:absolute; left:590px; top:285px; width:0; height:12px; border-radius:6px; background:{T['green']}; z-index:4; }}
.r11e {{ fill:none; stroke:{T['line']}; stroke-width:8; stroke-linecap:round; }}
.r11nd {{ position:absolute; width:190px; height:80px; border-radius:18px; background:{T['panel']}; border:5px solid {T['cyan']}; display:flex; align-items:center;
  justify-content:center; font-family:"Unbounded",sans-serif; font-size:34px; font-weight:800; color:{T['body']}; opacity:0; }}
#r11steps {{ position:absolute; left:140px; width:800px; top:570px; text-align:center; font-size:38px; font-weight:800; color:{T['navy900']}; background:{T['green']};
  border-radius:16px; padding:8px 0; opacity:0; display:flex; align-items:center; justify-content:center; gap:14px; }}
#r11steps .ico {{ width:38px; height:38px; }}
#r11tree, #r11cost {{ opacity:0; }}
#r11ins {{ position:absolute; left:70px; top:270px; width:220px; height:110px; border-radius:22px; background:{T['cyan']}; color:{T['navy900']};
  font-family:"Unbounded",sans-serif; font-size:38px; font-weight:900; display:flex; align-items:center; justify-content:center; }}
.r11tg2 {{ position:absolute; left:560px; width:300px; height:110px; border-radius:22px; background:{T['panel']}; border:5px solid {T['line']};
  font-family:"Unbounded",sans-serif; font-size:40px; font-weight:900; color:{T['body']}; display:flex; align-items:center; justify-content:center; }}
#r11ct {{ top:120px; }} #r11ci {{ top:420px; }}
.r11ca {{ fill:none; stroke:{T['cyan']}; stroke-width:8; stroke-linecap:round; stroke-dasharray:320; stroke-dashoffset:320; }}
#r11slow {{ position:absolute; left:80px; top:450px; width:360px; font-size:38px; padding:8px 0; transform:rotate(-5deg); {STAMP_CSS} }}
#r11disk {{ position:absolute; left:600px; top:570px; width:240px; text-align:center; font-size:34px; font-weight:800; padding:6px 0; border-radius:999px;
  background:{T['muted']}; color:{T['navy900']}; opacity:0; }}
#r11sql {{ position:absolute; left:70px; top:110px; width:870px; height:440px; border-radius:24px; background:#0B1324; border:5px solid {T['line']}; opacity:0;
  padding:50px 36px; box-sizing:border-box; }}
.r11sq {{ font-family:"DejaVu Sans Mono",monospace; font-size:34px; line-height:2.6; color:{T['body']}; white-space:nowrap; }}
.r11sq k {{ color:{T['cyan']}; font-weight:700; border-radius:8px; padding:2px 6px; }}
.r11col {{ border-radius:8px; padding:2px 6px; }}
.r11tg {{ position:absolute; left:90px; width:820px; top:0px; text-align:center; font-size:36px; font-weight:800; color:{T['navy900']};
  background:{T['green']}; border-radius:14px; padding:8px 0; opacity:0; z-index:8; }}
.r11tg.red {{ background:{T['red']}; color:#fff; }}
"""
    js = ("const r112 = " + json.dumps(k[0]) + ", r113 = " + json.dumps(k[1]) + ", r114 = " + json.dumps(k[2]) +
          ", r115 = " + json.dumps(k[3]) + ", r116 = " + json.dumps(k[4]) + ";\n" + HELP + """
// 2 · without an index the DB reads every row = full table scan; like a 1000-page book searched page by page
r11pop("#r11tbl", S[1] + .1); r11pop("#r11book", S[1] + .3);
tl.to("#r11scan", { opacity: 1, duration: .1 }, r112.row - .1);
tl.fromTo("#r11scan", { y: 0 }, { y: 396, duration: .9, ease: "none", repeat: Math.max(1, Math.floor((E[1] - r112.row) / .9)) - 1 }, r112.row);
r11tag("#r11tScan", r112.scan, E[1] - r112.scan - .1);
P.face(r112.scan, "x", .8);
for (let p = 1, t = r112.hazaar; t < E[1] - .1; p += 37, t += .12) tl.set("#r11pg", { textContent: "PAGE " + p }, t);
tl.fromTo("#r11book", { rotation: -3 }, { rotation: 3, duration: .12, yoyo: true, repeat: Math.max(1, Math.floor((E[1] - r112.pbp) / .12)), ease: "none" }, r112.pbp);
tl.to("#r11a", { opacity: 0, duration: .25 }, S[2]);
// 3 · the index page at the back of the book: name -> straight to the page number
r11pop("#r11ix", S[2] + .05);
r11tag("#r11tIdx", r113.idx, E[2] - r113.idx - .1);
tl.to("#r11ir1", { background: TOK.cyan, duration: .2 }, r113.naam);
tl.to("#r11arr", { width: 90, duration: .3 }, r113.pnum - .2);
r11pop("#r11jump", r113.pnum);
P.glow(r113.pnum, TOK.green, .8);
tl.to("#r11ix, #r11jump, #r11arr", { opacity: 0, duration: .25 }, S[3]);
// 4 · in a database it's usually a B-tree: sorted, so even lakhs of rows take only a few hops
tl.to("#r11tree", { opacity: 1, duration: .2 }, S[3]);
tl.to(".r11nd", { opacity: 1, duration: .25, stagger: .07 }, r114.btree - .15);
tl.from(".r11nd", { scale: .4, duration: .3, stagger: .07, ease: "back.out(2.5)" }, r114.btree - .15);
r11tag("#r11tTree", r114.btree, E[3] - r114.btree - .1);
tl.fromTo(".r11nd", { y: -10 }, { y: 0, duration: .3, stagger: .05, ease: "bounce.out" }, r114.sorted);
const r11hop = [["#r11nr", null], ["#r11na", "#r11era"], ["#r11na2", "#r11eaa2"]];
r11hop.forEach(([n, e], j) => {
  const t = r114.lakhon + j * (r114.steps - r114.lakhon) / 2.4;
  if (e) tl.to(e, { stroke: TOK.green, duration: .2 }, t - .1);
  tl.to(n, { borderColor: TOK.green, background: TOK.green, color: TOK.navy900, duration: .2 }, t);
});
r11pop("#r11steps", r114.steps);
tl.to("#r11tree", { opacity: 0, duration: .25 }, S[4]);
// 5 · not free: every insert/update also updates the index -> slower writes + extra storage
tl.to("#r11cost", { opacity: 1, duration: .25 }, S[4] + .05);
r11tag("#r11tCost", r115.free, r115.insert - r115.free + .4);
tl.fromTo("#r11ins", { scale: 1.15 }, { scale: 1, duration: .3, ease: "back.out(2)" }, r115.insert);
tl.to("#r11ca0", { strokeDashoffset: 0, duration: .35 }, r115.insert + .1).to("#r11ct", { borderColor: TOK.cyan, duration: .2 }, r115.insert + .4);
tl.to("#r11ca1", { strokeDashoffset: 0, duration: .35 }, r115.update).to("#r11ci", { borderColor: TOK.cyan, duration: .2 }, r115.update + .3);
tl.fromTo("#r11ci", { scale: 1.08 }, { scale: 1, duration: .3 }, r115.update + .3);
r11stamp("#r11slow", r115.writes);
r11pop("#r11disk", r115.storage);
P.face(r115.writes, "x", .8);
tl.to("#r11cost", { opacity: 0, duration: .25 }, S[5]);
// 6 · put the index on columns used again and again in WHERE / JOIN / ORDER BY
r11pop("#r11sql", S[5] + .05);
r11tag("#r11tWhere", r116.lagao, E[5] - r116.lagao - .1);
[["where", "#r11cw"], ["join", "#r11cj"], ["order", "#r11co"]].forEach(([w, c]) => {
  tl.to("#r11k" + w, { background: TOK.cyan, color: TOK.navy900, duration: .2 }, r116[w]);
  tl.to(c, { background: TOK.green, color: TOK.navy900, duration: .2 }, r116.baar);
});
tl.fromTo("#r11sql", { scale: 1.03 }, { scale: 1, duration: .3 }, r116.baar);
P.glow(r116.baar, TOK.green, .8);
""")
    sfx = [(k[0]["scan"], "buzz"), (k[1]["pnum"], "ding"), (k[2]["steps"], "ding"), (k[3]["insert"], "pop"), (k[3]["update"] + .3, "pop"),
           (k[3]["writes"], "buzz"), (k[4]["where"], "tick"), (k[4]["join"], "tick"), (k[4]["order"], "tick"), (k[4]["baar"], "ding")]
    return {"id": "r11main", "lines": (2, 6), "html": html, "css": css, "js": js, "sfx": sfx}


def recap(tm):
    ticks = [tm.at(6, F[6][k]) - .05 for k in ("index", "cost", "qp")]
    rows = ["Index = *fast reads*", "Cost: slow writes + storage", "Query plan (*EXPLAIN*) se check"]
    return {
        "id": "recap", "lines": (7, 7),
        "html": "\n".join(f'<div class="rc11" id="rc11{j}"><span class="ck11">{rk.ICONS["check"]}</span><span>{rk.rich(t)}</span></div>'
                          for j, t in enumerate(rows)),
        "css": f"""
#recap .rc11 {{ position:absolute; left:80px; right:130px; height:140px; display:flex; align-items:center; gap:26px; padding:0 30px;
  font-size:40px; font-weight:700; border-radius:30px; background:{T['panel']}; border:5px solid {T['line']}; }}
#recap .ck11 {{ flex:none; width:80px; height:80px; border-radius:50%; display:flex; align-items:center; justify-content:center; font-size:52px; font-weight:800; }}
#recap .ck11 .ico {{ color:inherit; }}
#rc110 {{ top:520px; }} #rc111 {{ top:700px; }} #rc112 {{ top:880px; }}
""",
        "js": f"""
tl.from("#recap .rc11", {{ x: -80, opacity: 0, duration: .4, stagger: .12, ease: "power3.out" }}, S[6] + .05);
tl.set("#recap .ck11", {{ background: TOK.line, color: TOK.line }}, 0);
{json.dumps(ticks)}.forEach((t, k) => {{
  tl.to("#rc11" + k + " .ck11", {{ background: TOK.green, color: TOK.navy900, duration: .2 }}, t)
    .fromTo("#rc11" + k + " .ck11", {{ scale: .5 }}, {{ scale: 1, duration: .35, ease: "back.out(3)" }}, t)
    .to("#rc11" + k, {{ borderColor: TOK.green, scale: 1.03, duration: .2 }}, t).to("#rc11" + k, {{ scale: 1, duration: .25 }}, t + .25);
}});
P.face({ticks[0]:.3f}, "ok", {tm.E[6] - ticks[0] - .1:.3f}); P.glow({ticks[2]:.3f}, TOK.green, .8);
""",
        "sfx": [(t, "ding") for t in ticks],
    }


REEL = {
    "title": "DB Indexing in 45 seconds",
    "hook": hook,
    "cta": {"save": "SAVE KAR LO", "sub": "Roz 1 System Design concept", "next": "Kal: *SQL vs NoSQL*", "follow_at": F[7]["bhejo"]},
}

DEFAULTS = [round(len(VT[str(i + 1)].split()) / 2.75, 2) for i in range(len(SCRIPT))]


def build(voice=None, target=TARGET, out="index.html", prefix=""):
    return rk.build(ROOT, reel=REEL, lines=LINES, scenes=[scenes, recap], voice_dir=voice or VOICE,
                    target=target, out_name=out, prefix=prefix, defaults=DEFAULTS)


if __name__ == "__main__":
    rk.cli(build)
