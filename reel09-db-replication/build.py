#!/usr/bin/env python3
"""Reel 09 — DB Replication (short format, 8 lines). Built on template/reelkit.py (pipeline v2, Bunty whole take).
  python3 build.py                       -> index.html (needs voice/bunty-full/vo01..08.wav)
  python3 build.py --preview             -> preview/reel-bunty-full.html with placeholder timing (no voice needed)
  npx --yes hyperframes@0.8.162 render --fps=30 --quality=high --output=out/reel09.mp4
Beats: each visual lands on the word that names it. BEATS lists the spoken word per beat; its time comes from the
ElevenLabs character timestamps (voice/bunty-full/align.json + lines.json) as a fraction of the line. A re-rolled line
has no timestamps: put its fractions in F_FIX (from asr_words.py word stamps). No voice yet -> text position.
Scene JS uses r9-prefixed names (kit globals: S E V D PZ P TOK tl).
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

# beat name -> spoken word(s) to look for (first match in the line; Devanagari or Roman, whichever the take used)
BEATS = {
    0: {"db": ["डेटाबेस", "database"], "lakhon": ["लाखों"], "crash": ["क्रैश", "crash"], "band": ["बंद"],
        "fix": ["फ़िक्स", "fix"], "repl": ["रेप्लिकेशन", "replication"]},
    1: {"copies": ["कॉपीज़", "copies"], "servers": ["सर्वर्स", "servers"], "teacher": ["टीचर", "teacher"],
        "photo": ["फ़ोटोकॉपी", "photocopy"], "teen": ["तीन"]},
    2: {"likhta": ["लिखता"], "primary": ["प्राइमरी", "primary"], "writes": ["राइट्स", "writes"], "sawaal": ["सवाल"],
        "replicas": ["रेप्लिकाज़", "replicas"], "reads": ["रीड्स", "reads"], "baant": ["बाँट"]},
    3: {"badle": ["बदले"], "photo": ["फ़ोटोकॉपी", "photocopy"], "der": ["देर"], "lag": ["लैग", "lag"], "purana": ["पुराना"]},
    4: {"abhi": ["अभी"], "primary": ["प्राइमरी", "primary"], "sync": ["सिंक", "sync"], "wait": ["वेट", "wait"],
        "slow": ["स्लो", "slow"]},
    5: {"absent": ["एब्सेंट", "absent"], "monitor": ["मॉनिटर", "monitor"], "ban": ["बन "], "primary": ["प्राइमरी", "primary"],
        "failover": ["फ़ेलओवर", "failover"]},
    6: {"writes": ["राइट्स", "writes"], "lag": ["लैग", "lag"], "failover": ["फ़ेलओवर", "failover"]},
}
F_FIX = {5: {"absent": .06, "monitor": .25, "ban": .36, "primary": .62, "failover": .78}}   # {line_index: {beat: fraction}} for re-rolled lines (no ElevenLabs timestamps)
# line 6 = re-roll rb (Whisper word stamps 27 Dec: absent .38 s, monitor 1.78, ban 2.58, primary 4.44, fel-over 5.62 of ~7.2 s)


def _line_texts():
    """[(text, start_s|None per char)] per line: from the whole take's timestamps if present, else mix_c."""
    d = ROOT / VOICE
    try:
        al = json.loads((d / "align.json").read_text()); spans = json.loads((d / "lines.json").read_text())
        ch, st = al["characters"], al["character_start_times_seconds"]
        return [("".join(ch[a:b]), st[a:b]) for a, b in spans]
    except (OSError, KeyError, ValueError):
        return [((s.get("mix_c") or s["mix"]), None) for s in SCRIPT]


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
function r9tag(sel, t, hold) { tl.to(sel, { opacity: 1, duration: .15 }, t).fromTo(sel, { scale: .4 }, { scale: 1, duration: .3, ease: "back.out(3)" }, t).to(sel, { opacity: 0, duration: .2 }, t + hold); }
function r9pop(sel, t) { tl.to(sel, { opacity: 1, duration: .15 }, t).fromTo(sel, { scale: .3 }, { scale: 1, duration: .3, ease: "back.out(3)" }, t); }
function r9shake(sel, t) { tl.fromTo(sel, { x: -10 }, { x: 0, duration: .45, ease: "elastic.out(1,.25)" }, t); }
"""

# DB cylinder (used in the hook)
CYL_CSS = f"""
.r9cyl {{ position:absolute; }}
.r9cyl i {{ position:absolute; left:0; right:0; top:14%; bottom:0; background:{T['panel']}; border:6px solid {T['cyan']}; border-top:none;
  border-radius:0 0 50% 50% / 0 0 22% 22%; }}
.r9cyl b {{ position:absolute; left:0; right:0; top:0; height:28%; background:{T['line']}; border:6px solid {T['cyan']}; border-radius:50%; }}
.r9cyl em {{ position:absolute; left:-40px; right:-40px; top:50%; text-align:center; font-style:normal; font-weight:800; color:{T['body']}; }}
"""


def cyl(id_, x, y, w, h, label="", fs=34):
    return (f'<div class="r9cyl" id="{id_}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px"><i></i><b></b>'
            f'<em style="font-size:{fs}px">{label}</em></div>')


# ───────────── hook: one DB flooded with requests -> red "APP DOWN" by ~1 s; "Fix: DB Replication" -> copies appear ─────────────
HDB = (600, 790)          # DB centre (page coords)
H_SRC = [(110, 640), (90, 760), (330, 600), (520, 600), (700, 600), (880, 610), (920, 720), (930, 840), (920, 960),
         (800, 1060), (560, 1075), (380, 1040), (300, 930), (240, 690), (860, 1000), (420, 610)]


def hook(tm):
    k = K_of(tm, 0)
    red_t = min(k["crash"], 1.0)              # payoff visible in the first ~1 s, whatever the voice says
    import math
    arrows, users = [], []
    for j, (sx, sy) in enumerate(H_SRC):
        ang = math.degrees(math.atan2(HDB[1] - sy, HDB[0] - sx))
        arrows.append(f'<div class="har" id="har{j}" style="left:{sx - 23}px;top:{sy - 7}px;transform:rotate({ang:.1f}deg)"></div>')
        users.append(f'<div class="hu" style="left:{sx - 13}px;top:{sy - 13}px"></div>')
    src = json.dumps([[HDB[0] - sx, HDB[1] - sy] for sx, sy in H_SRC])
    return {
        "title": ["DB", "*CRASH?*"], "size": 104, "chip": "DB REPLICATION KYA HAI?",
        "ping": {"x": 50, "y": 930, "scale": .4},
        "html": f"""{''.join(users)}{cyl("hdb", HDB[0] - 150, HDB[1] - 130, 300, 260, "DATABASE", 36)}
<div id="hload"><i id="hloadB"></i></div>
{''.join(arrows)}
<div id="hdown">APP DOWN</div>
{cyl("hc1", 230, 720, 150, 140, "COPY", 26)}{cyl("hc2", 820, 720, 150, 140, "COPY", 26)}""",
        "css": CYL_CSS + f"""
.hu {{ position:absolute; width:26px; height:26px; border-radius:50%; background:{T['ear']}; }}
.har {{ position:absolute; width:46px; height:14px; border-radius:7px; background:{T['cyan']}; transform-origin:23px 7px; }}
.har::after {{ content:""; position:absolute; right:-12px; top:-7px; border-left:16px solid {T['cyan']}; border-top:14px solid transparent; border-bottom:14px solid transparent; }}
.har.r9red {{ background:{T['red']}; }} .har.r9red::after {{ border-left-color:{T['red']}; }}
#hload {{ position:absolute; left:{HDB[0] - 110}px; top:{HDB[1] + 150}px; width:220px; height:22px; border-radius:11px; background:{T['line']}; overflow:hidden; }}
#hloadB {{ position:absolute; left:0; top:0; bottom:0; width:70%; background:{T['cyan']}; }}
#hdown {{ position:absolute; left:{HDB[0] - 230}px; width:460px; top:{HDB[1] - 50}px; text-align:center; font-family:"Unbounded",sans-serif; font-weight:900;
  font-size:64px; color:#fff; background:{T['red']}; border-radius:20px; padding:10px 0; transform:rotate(-7deg); opacity:0; z-index:4;
  box-shadow:0 18px 50px rgba(244,63,94,.45); }}
#hc1, #hc2 {{ opacity:0; }}
#hc1 i, #hc1 b, #hc2 i, #hc2 b {{ border-color:{T['green']}; }}
""",
        "js": HELP + f"""
P.face(0, "x", E[0] - .6);
// requests fly into the DB the whole hook; at frame 0 they are already mid-flight
const r9src = {src}, r9per = .62;
r9src.forEach((d, j) => {{
  const sel = "#har" + j, len = Math.hypot(d[0], d[1]) - 150, ux = d[0] / Math.hypot(d[0], d[1]), uy = d[1] / Math.hypot(d[0], d[1]);
  for (let c = 0; c * r9per < {k['fix']:.3f} + r9per; c++) {{
    let st = c * r9per - (j / r9src.length) * r9per, f0 = 0;
    if (st < 0) {{ f0 = -st / r9per; st = 0; }}
    tl.fromTo(sel, {{ x: ux * len * f0, y: uy * len * f0, opacity: 1 }},
              {{ x: ux * len, y: uy * len, duration: r9per * (1 - f0), ease: "none", immediateRender: c === 0 }}, st);
  }}
}});
tl.to("#hloadB", {{ width: "100%", background: TOK.red, duration: .5 }}, .1);
tl.set(".har", {{ className: "har r9red" }}, {red_t:.3f} - .3);
tl.to("#hdb i, #hdb b", {{ borderColor: TOK.red, duration: .2 }}, {red_t:.3f} - .2);
r9shake("#hdb", {red_t:.3f} - .2);
tl.to("#hdown", {{ opacity: 1, duration: .1 }}, {red_t:.3f}).fromTo("#hdown", {{ scale: 2 }}, {{ scale: 1, duration: .35, ease: "back.out(2.5)" }}, {red_t:.3f});
r9shake("#hdown", {k['crash']:.3f}); r9shake("#hdb", {k['crash']:.3f});
P.shake({k['crash']:.3f});
// "Fix: DB Replication" -> requests stop, copies of the DB appear (green)
tl.to(".har, .hu, #hload", {{ opacity: 0, duration: .25 }}, {k['fix']:.3f}).to("#hdown", {{ opacity: 0, duration: .2 }}, {k['fix']:.3f});
tl.to("#hdb i, #hdb b", {{ borderColor: TOK.cyan, duration: .2 }}, {k['fix']:.3f});
r9pop("#hc1", {k['repl']:.3f}); r9pop("#hc2", {k['repl']:.3f} + .15);
""",
        "sfx": [(.05, "pop"), (red_t, "buzz"), (k["crash"], "buzz"), (k["repl"], "ding")],
    }


# ───────────── lines 2-6: one classroom — board + teacher (primary), three monitors with photocopies (replicas) ─────────────
MON_X = [190, 480, 770]          # monitor centres (stage coords)
MON_Y = 340                      # monitor head top
TCH = (650, 80)                  # teacher centre x, head top
STU_X = [150, 250, 350, 430, 530, 630, 720, 820]
PEN = '<svg viewBox="0 0 24 24"><path d="M4 20l1-5L16 4l4 4L9 19z M14 6l4 4" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linejoin="round"/></svg>'
EYE = ('<svg viewBox="0 0 24 24"><path d="M2 12s4-7 10-7 10 7 10 7-4 7-10 7S2 12 2 12z" fill="none" stroke="currentColor" stroke-width="2.6"/>'
       '<circle cx="12" cy="12" r="3.2" fill="currentColor"/></svg>')
CROWN = '<svg viewBox="0 0 24 16"><path d="M2 15h20L20 3l-5 6-3-8-3 8-5-6z" fill="#F5B942" stroke="#0A1222" stroke-width="1.2"/></svg>'


def page(id_, x, y, ver="v1", cls=""):
    return f'<div class="r9pg {cls}" id="{id_}" style="left:{x}px;top:{y}px"><u></u><u></u><span>{ver}</span></div>'


def person(id_, cx, top, label, head=56, body=(150, 86), extra=""):
    bw, bh = body
    return (f'<div class="r9p" id="{id_}" style="left:{cx - bw // 2}px;top:{top}px;width:{bw}px;height:{head + 6 + bh}px">'
            f'<s style="width:{head}px;height:{head}px;left:{(bw - head) // 2}px"></s>'
            f'<q style="top:{head + 6}px;height:{bh}px"></q>{extra}</div>'
            f'<div class="r9lb" id="{id_}L" style="left:{cx - 130}px;top:{top + head + bh + 14}px">{label}</div>')


def classroom(tm):
    k = [K_of(tm, i) for i in range(1, 6)]
    mons = "".join(person(f"r9m{j}", x, MON_Y, f'<s class="r9sv"></s><span>MONITOR</span>') for j, x in enumerate(MON_X))
    pages = "".join(page(f"r9c{j}", x - 27, MON_Y + 80) for j, x in enumerate(MON_X))          # v1 copies in hand
    newp = "".join(page(f"r9n{j}", 420, 200, "v2", "v2") for j in range(3))                      # v2 copies, start at the board
    eyes = "".join(f'<div class="r9bd r9eye" id="r9e{j}" style="left:{x + 34}px;top:{MON_Y - 12}px">{EYE}</div>' for j, x in enumerate(MON_X))
    studs = "".join(f'<div class="r9st" id="r9s{j}" style="left:{x - 16}px;top:578px"></div>' for j, x in enumerate(STU_X))
    qs = "".join(f'<div class="r9q" id="r9q{j}" style="left:{STU_X[j * 3 % 8] - 18}px;top:560px">?</div>' for j in range(6))
    html = f"""<div id="r9box"><div id="r9room">
<div id="r9board"><u></u><u></u><u></u><span id="r9bv">NOTES v1</span></div>
{person("r9t", TCH[0], TCH[1], '<span id="r9tl">TEACHER</span>', 64, (180, 100), f'<div id="r9crn0">{CROWN}</div>')}
<div class="r9bd r9pen" id="r9pen" style="left:{TCH[0] + 96}px;top:{TCH[1] + 10}px">{PEN}</div>
<div class="r9chip" id="r9wr" style="left:{TCH[0] + 70}px;top:{TCH[1] + 92}px">WRITES</div>
{mons}{pages}{newp}{eyes}
<div class="r9chip" id="r9rd" style="left:{MON_X[2] - 60}px;top:{MON_Y + 230}px">READS</div>
{studs}{qs}
<div id="r9old">OLD v1</div><div id="r9abs">ABSENT</div><div id="r9crn">{CROWN}</div>
</div>
<div class="r9fx" id="r9f1"><h4>Abhi likha?</h4><div class="r9mini"><div class="r9st r9on"></div><div class="r9ar"></div>
  <div class="r9mt">PRIMARY</div></div><p>PRIMARY SE PADHO</p><div class="r9ok">{rk.ICONS['check']}</div></div>
<div class="r9fx" id="r9f2"><h4>Sync replication</h4><div id="r9clk"><i id="r9hand"></i></div><p id="r9wt">COPY TAK WAIT</p>
  <p class="r9slow" id="r9sl">WRITES SLOW</p></div>
<div class="r9tg" id="r9tCopy">DATA KI 3 COPIES</div><div class="r9tg" id="r9tRW">PRIMARY = WRITES · REPLICAS = READS</div>
<div class="r9tg red" id="r9tLag">REPLICATION LAG</div><div class="r9tg" id="r9tFO">FAILOVER: REPLICA BANA PRIMARY</div>
</div>"""
    css = CYL_CSS + f"""
#r9box {{ position:absolute; left:0; top:{SY}px; width:1080px; height:{rk.LAYOUT['stage_h']}px; }}
#r9room {{ position:absolute; inset:0; }}
#r9board {{ position:absolute; left:70px; top:70px; width:430px; height:220px; border-radius:18px; background:#16302A; border:8px solid #7A5B3A; opacity:0; }}
#r9board u {{ position:absolute; left:34px; height:10px; border-radius:5px; background:{T['body']}; opacity:.85; }}
#r9board u:nth-child(1) {{ top:36px; width:250px; }} #r9board u:nth-child(2) {{ top:70px; width:320px; }} #r9board u:nth-child(3) {{ top:104px; width:200px; }}
#r9bv {{ position:absolute; left:34px; bottom:20px; font-family:"Unbounded",sans-serif; font-size:40px; font-weight:800; color:{T['body']}; }}
.r9p {{ position:absolute; opacity:0; }}
.r9p s {{ position:absolute; top:0; border-radius:50%; background:{T['ear']}; }}
.r9p q {{ position:absolute; left:0; right:0; border-radius:40px 40px 14px 14px; background:{T['muted']}; }}
#r9t s {{ background:{T['body']}; }} #r9t q {{ background:{T['cyan']}; }}
.r9lb {{ position:absolute; width:260px; text-align:center; font-size:34px; font-weight:800; color:{T['body']}; opacity:0;
  display:flex; align-items:center; justify-content:center; gap:10px; }}
.r9sv {{ display:inline-block; width:0; height:34px; border-radius:6px; overflow:hidden;
  background:repeating-linear-gradient(180deg, {T['cyan']} 0 8px, {T['navy900']} 8px 12px); }}
#r9tL {{ font-size:38px; }}
.r9pg {{ position:absolute; width:54px; height:68px; border-radius:6px; background:{T['body']}; opacity:0; z-index:3; box-shadow:0 6px 16px rgba(0,0,0,.4); }}
.r9pg u {{ position:absolute; left:9px; right:9px; height:5px; border-radius:3px; background:{T['muted']}; }}
.r9pg u:nth-child(1) {{ top:10px; }} .r9pg u:nth-child(2) {{ top:20px; }}
.r9pg span {{ position:absolute; left:0; right:0; bottom:6px; text-align:center; font-size:20px; font-weight:800; color:{T['navy900']}; }}
.r9pg.v2 {{ background:{T['green']}; }}
.r9bd {{ position:absolute; width:66px; height:66px; border-radius:50%; display:flex; align-items:center; justify-content:center; opacity:0; z-index:4;
  background:{T['navy900']}; border:4px solid {T['cyan']}; color:{T['cyan']}; }}
.r9bd svg {{ width:38px; height:38px; }}
.r9eye {{ width:56px; height:56px; border-color:{T['green']}; color:{T['green']}; }}
.r9eye svg {{ width:32px; height:32px; }}
.r9chip {{ position:absolute; width:130px; text-align:center; font-size:24px; font-weight:800; letter-spacing:.04em; padding:4px 0; border-radius:999px;
  background:{T['cyan']}; color:{T['navy900']}; opacity:0; z-index:4; }}
#r9rd {{ width:120px; background:{T['green']}; }}
.r9st {{ position:absolute; width:32px; height:32px; border-radius:50%; background:{T['ear']}; opacity:0; }}
.r9q {{ position:absolute; width:38px; height:38px; border-radius:50%; background:{T['body']}; color:{T['navy900']}; font-size:28px; font-weight:800;
  text-align:center; line-height:38px; opacity:0; z-index:5; }}
#r9old {{ position:absolute; left:{MON_X[2] - 120}px; top:500px; width:240px; text-align:center; font-family:"Unbounded",sans-serif; font-size:34px; font-weight:900;
  color:#fff; background:{T['red']}; border-radius:14px; padding:6px 0; transform:rotate(-6deg); opacity:0; z-index:6; }}
#r9abs {{ position:absolute; left:{TCH[0] - 130}px; top:{TCH[1] + 60}px; width:260px; text-align:center; font-family:"Unbounded",sans-serif; font-size:38px; font-weight:900;
  color:#fff; background:{T['red']}; border-radius:14px; padding:6px 0; transform:rotate(-8deg); opacity:0; z-index:6; }}
#r9crn, #r9crn0 {{ position:absolute; width:90px; height:60px; opacity:0; z-index:6; }}
#r9crn {{ left:{MON_X[1] - 45}px; top:{MON_Y - 52}px; }}
#r9crn0 {{ left:45px; top:-50px; }}
#r9crn svg, #r9crn0 svg {{ width:100%; height:100%; display:block; }}
.r9fx {{ position:absolute; top:80px; width:420px; height:470px; border-radius:30px; background:{T['panel']}; border:5px solid {T['line']}; opacity:0; z-index:7; }}
#r9f1 {{ left:70px; }} #r9f2 {{ left:530px; }}
.r9fx h4 {{ position:absolute; left:0; right:0; top:28px; text-align:center; font-size:38px; font-weight:800; color:{T['cyan']}; }}
.r9fx p {{ position:absolute; left:10px; right:10px; text-align:center; font-family:"Unbounded",sans-serif; font-size:34px; font-weight:800; line-height:1.15; }}
#r9f1 p {{ top:300px; }} #r9wt {{ top:300px; }} #r9sl {{ top:370px; color:{T['red']}; opacity:0; }}
.r9mini {{ position:absolute; left:40px; right:40px; top:130px; height:130px; }}
.r9mini .r9st {{ left:0; top:50px; opacity:1; width:40px; height:40px; }}
.r9ar {{ position:absolute; left:56px; top:66px; width:0; height:8px; border-radius:4px; background:{T['green']}; }}
.r9mt {{ position:absolute; right:0; top:30px; width:170px; height:80px; border-radius:18px; background:{T['cyan']}; color:{T['navy900']};
  font-size:30px; font-weight:800; display:flex; align-items:center; justify-content:center; }}
.r9ok {{ position:absolute; left:165px; top:385px; width:80px; height:80px; border-radius:50%; background:{T['green']}; color:{T['navy900']};
  font-size:50px; display:flex; align-items:center; justify-content:center; opacity:0; }}
#r9clk {{ position:absolute; left:135px; top:110px; width:150px; height:150px; border-radius:50%; border:10px solid {T['cyan']}; background:{T['navy900']}; }}
#r9hand {{ position:absolute; left:59px; top:15px; width:12px; height:60px; border-radius:6px; background:{T['body']}; transform-origin:6px 60px; }}
.r9tg {{ position:absolute; left:90px; width:820px; top:2px; text-align:center; font-size:34px; font-weight:800; color:{T['navy900']};
  background:{T['green']}; border-radius:14px; padding:8px 0; opacity:0; z-index:8; }}
.r9tg.red {{ background:{T['red']}; color:#fff; }}
"""
    js = ("const r92 = " + json.dumps(k[0]) + ", r93 = " + json.dumps(k[1]) + ", r94 = " + json.dumps(k[2]) +
          ", r95 = " + json.dumps(k[3]) + ", r96 = " + json.dumps(k[4]) + ";\n" + HELP + f"""
const r9MX = {json.dumps(MON_X)}, r9MY = {MON_Y};
// 2 · replication = copies on separate servers; teacher's notes photocopied to three monitors
tl.to("#r9board", {{ opacity: 1, duration: .3 }}, S[1] + .05);
r9pop("#r9t", S[1] + .15); tl.to("#r9tL", {{ opacity: 1, duration: .2 }}, S[1] + .25);
[0, 1, 2].forEach(j => {{ r9pop("#r9m" + j, S[1] + .25 + j * .1); tl.to("#r9m" + j + "L", {{ opacity: 1, duration: .2 }}, S[1] + .35 + j * .1); }});
[0, 1, 2].forEach(j => {{
  tl.set("#r9c" + j, {{ x: 160 - r9MX[j] + 27, y: 150 - r9MY - 80 }}, 0)
    .to("#r9c" + j, {{ opacity: 1, duration: .1 }}, r92.copies + j * .12)
    .to("#r9c" + j, {{ x: 0, y: 0, duration: .5, ease: "power2.out" }}, r92.copies + j * .12);
}});
r9tag("#r9tCopy", r92.copies + .1, r92.teacher - r92.copies - .1);
tl.to(".r9sv", {{ width: 26, duration: .25, stagger: .08 }}, r92.servers);
tl.fromTo("#r9t", {{ y: -14 }}, {{ y: 0, duration: .35, ease: "bounce.out" }}, r92.teacher);
tl.fromTo("#r9board", {{ scale: 1.05 }}, {{ scale: 1, duration: .35 }}, r92.photo);
[0, 1, 2].forEach(j => tl.fromTo("#r9m" + j, {{ y: -12 }}, {{ y: 0, duration: .3, ease: "bounce.out" }}, r92.teen + j * .12)
                       .to("#r9m" + j + " q", {{ background: TOK.cyan, duration: .2 }}, r92.teen + j * .12)
                       .to("#r9m" + j + " q", {{ background: TOK.muted, duration: .3 }}, r92.teen + j * .12 + .6));
P.flick(r92.teen);
// 3 · only the teacher writes = PRIMARY (all writes); questions go to the monitors = REPLICAS (reads spread out)
r9pop("#r9pen", r93.likhta);
tl.fromTo("#r9board u", {{ scaleX: 0, transformOrigin: "0 50%" }}, {{ scaleX: 1, duration: .5, stagger: .12 }}, r93.likhta);
tl.to("#r9tL", {{ opacity: 0, duration: .1 }}, r93.primary).set("#r9tl", {{ textContent: "PRIMARY" }}, r93.primary + .1)
  .to("#r9tL", {{ opacity: 1, color: TOK.cyan, duration: .2 }}, r93.primary + .1);
r9pop("#r9wr", r93.writes);
tl.to(".r9st", {{ opacity: 1, duration: .1, stagger: .04 }}, r93.sawaal - .3);
[0, 1, 2, 3, 4, 5].forEach(j => {{
  const m = j % 3, t0 = r93.sawaal + j * .09;
  tl.to("#r9q" + j, {{ opacity: 1, duration: .1 }}, t0)
    .to("#r9q" + j, {{ x: r9MX[m] - {json.dumps(STU_X)}[j * 3 % 8], y: -150, duration: .45, ease: "power2.out" }}, t0)
    .to("#r9q" + j, {{ opacity: 0, duration: .15 }}, t0 + .45);
}});
[0, 1, 2].forEach(j => {{
  tl.to("#r9m" + j + "L span", {{ opacity: 0, duration: .1 }}, r93.replicas + j * .08)
    .set("#r9m" + j + "L span", {{ textContent: "REPLICA" }}, r93.replicas + j * .08 + .1)
    .to("#r9m" + j + "L", {{ color: TOK.green, duration: .2 }}, r93.replicas + j * .08 + .1)
    .to("#r9m" + j + "L span", {{ opacity: 1, duration: .2 }}, r93.replicas + j * .08 + .1);
  r9pop("#r9e" + j, r93.reads + j * .1);
}});
r9pop("#r9rd", r93.reads + .2);
r9tag("#r9tRW", r93.baant, E[2] - r93.baant + .05);
P.glow(r93.baant, TOK.green, .8);
tl.to("#r9rd, #r9wr", {{ opacity: 0, duration: .2 }}, S[3]);
// 4 · teacher changes the notes; copies 1-2 arrive fast, copy 3 is late -> a student gets the OLD page
tl.set("#r9bv", {{ textContent: "NOTES v2" }}, r94.badle).to("#r9bv", {{ color: TOK.green, duration: .2 }}, r94.badle);
tl.fromTo("#r9board", {{ scale: 1.06 }}, {{ scale: 1, duration: .35 }}, r94.badle);
[0, 1].forEach(j => {{
  tl.to("#r9n" + j, {{ opacity: 1, duration: .1 }}, r94.photo + j * .15)
    .to("#r9n" + j, {{ x: r9MX[j] - 27 - 420, y: r9MY + 80 - 200, duration: .5, ease: "power2.out" }}, r94.photo + j * .15)
    .set("#r9c" + j, {{ opacity: 0 }}, r94.photo + j * .15 + .5);
}});
tl.to("#r9n2", {{ opacity: 1, duration: .1 }}, r94.der)
  .to("#r9n2", {{ x: (r9MX[2] - 27 - 420) * .45, y: (r9MY + 80 - 200) * .45, duration: E[3] - r94.der, ease: "none" }}, r94.der);
r9tag("#r9tLag", r94.lag, E[3] - r94.lag + .05);
r9pop("#r9s7", r94.purana - .35);
tl.to("#r9c2", {{ y: 150, x: 30, duration: .4, ease: "power2.inOut" }}, r94.purana - .3);
tl.to("#r9old", {{ opacity: 1, duration: .1 }}, r94.purana).fromTo("#r9old", {{ scale: 1.8 }}, {{ scale: 1, duration: .3, ease: "back.out(2.5)" }}, r94.purana);
tl.to("#r9c2", {{ background: TOK.red, duration: .2 }}, r94.purana);
P.face(r94.lag, "x", E[3] - r94.lag);
// 5 · two fixes: read-your-writes from the primary | sync replication = wait for the copy, writes slow
tl.to("#r9room", {{ opacity: .12, duration: .3 }}, S[4]).to("#r9old", {{ opacity: 0, duration: .2 }}, S[4]);
tl.to("#r9n2", {{ x: r9MX[2] - 27 - 420, y: r9MY + 80 - 200, duration: .2 }}, S[4]).set("#r9c2", {{ opacity: 0 }}, S[4] + .2);
r9pop("#r9f1", r95.abhi - .25);
tl.to("#r9f1 .r9ar", {{ width: 170, duration: .4, ease: "power2.out" }}, r95.primary - .2)
  .to("#r9f1", {{ borderColor: TOK.green, duration: .2 }}, r95.primary);
r9pop("#r9f1 .r9ok", r95.primary + .3);
r9pop("#r9f2", r95.sync - .2);
tl.to("#r9hand", {{ rotation: 720, duration: E[4] - r95.wait, ease: "none" }}, r95.wait);
tl.to("#r9clk", {{ borderColor: TOK.red, duration: .2 }}, r95.slow).to("#r9sl", {{ opacity: 1, duration: .2 }}, r95.slow);
r9shake("#r9sl", r95.slow);
P.glow(r95.primary + .3, TOK.green, .8);
// 6 · teacher absent -> one monitor becomes the teacher = failover
tl.to("#r9f1, #r9f2", {{ opacity: 0, duration: .25 }}, S[5]).to("#r9room", {{ opacity: 1, duration: .3 }}, S[5]);
tl.to(".r9st, #r9e0, #r9e1, #r9e2", {{ opacity: 0, duration: .2 }}, S[5]);
tl.to("#r9t, #r9pen", {{ opacity: .2, duration: .3 }}, r96.absent).to("#r9tL", {{ opacity: 0, duration: .2 }}, r96.absent);
tl.to("#r9abs", {{ opacity: 1, duration: .1 }}, r96.absent).fromTo("#r9abs", {{ scale: 1.8 }}, {{ scale: 1, duration: .3, ease: "back.out(2.5)" }}, r96.absent);
P.face(r96.absent, "x", .9);
tl.to("#r9t, #r9pen, #r9abs", {{ opacity: 0, duration: .25 }}, r96.ban - .1);
tl.to("#r9m1", {{ x: {TCH[0] - MON_X[1]}, y: {TCH[1] - MON_Y + 10}, duration: .6, ease: "power2.inOut" }}, r96.ban - .1)
  .to("#r9n1", {{ x: {MON_X[1] - 27 - 420 + TCH[0] - MON_X[1]}, y: {MON_Y + 80 - 200 + TCH[1] - MON_Y + 10}, duration: .6, ease: "power2.inOut" }}, r96.ban - .1)
  .to("#r9m1L", {{ x: {TCH[0] - MON_X[1]}, y: {TCH[1] - MON_Y + 10}, duration: .6, ease: "power2.inOut" }}, r96.ban - .1)
  .to("#r9m1 q", {{ background: TOK.cyan, duration: .3 }}, r96.ban + .3);
tl.set("#r9crn", {{ x: {TCH[0] - MON_X[1]}, y: {TCH[1] - MON_Y + 10} }}, 0);
r9pop("#r9crn", r96.ban + .45);
tl.to("#r9m1L span", {{ opacity: 0, duration: .1 }}, r96.primary).set("#r9m1L span", {{ textContent: "PRIMARY" }}, r96.primary + .1)
  .to("#r9m1L", {{ color: TOK.cyan, duration: .2 }}, r96.primary + .1).to("#r9m1L span", {{ opacity: 1, duration: .2 }}, r96.primary + .1);
tl.set("#r9pen", {{ left: {TCH[0] + 76} }}, r96.primary - .1);
r9pop("#r9pen", r96.primary);
r9tag("#r9tFO", r96.failover, E[5] - r96.failover + .05);
P.glow(r96.failover, TOK.green, .8);
""")
    sfx = [(k[0]["copies"], "pop"), (k[0]["teen"], "tick"), (k[1]["primary"], "pop"), (k[1]["replicas"], "pop"), (k[1]["baant"], "ding"),
           (k[2]["badle"], "pop"), (k[2]["lag"], "buzz"), (k[2]["purana"], "buzz"), (k[3]["primary"] + .3, "ding"), (k[3]["wait"], "tick"),
           (k[3]["slow"], "buzz"), (k[4]["absent"], "buzz"), (k[4]["failover"], "ding")]
    return {"id": "r9class", "lines": (2, 6), "html": html, "css": css, "js": js, "sfx": sfx}


def recap(tm):
    ticks = [tm.at(6, F[6][k]) - .05 for k in ("writes", "lag", "failover")]
    rows = ["Writes [[arrow]] primary, reads [[arrow]] replicas", "Replication lag ka dhyaan", "Crash pe failover"]
    return {
        "id": "recap", "lines": (7, 7),
        "html": "\n".join(f'<div class="rc9" id="rc9{j}"><span class="ck9">{rk.ICONS["check"]}</span><span>{rk.rich(t)}</span></div>'
                          for j, t in enumerate(rows)),
        "css": f"""
#recap .rc9 {{ position:absolute; left:80px; right:130px; height:140px; display:flex; align-items:center; gap:26px; padding:0 30px;
  font-size:40px; font-weight:700; border-radius:30px; background:{T['panel']}; border:5px solid {T['line']}; }}
#recap .rc9 .ico {{ color:{T['cyan']}; }}
#recap .ck9 {{ flex:none; width:80px; height:80px; border-radius:50%; display:flex; align-items:center; justify-content:center; font-size:52px; font-weight:800; }}
#recap .ck9 .ico {{ color:inherit; }}
#rc90 {{ top:520px; }} #rc91 {{ top:700px; }} #rc92 {{ top:880px; }}
""",
        "js": f"""
tl.from("#recap .rc9", {{ x: -80, opacity: 0, duration: .4, stagger: .12, ease: "power3.out" }}, S[6] + .05);
tl.set("#recap .ck9", {{ background: TOK.line, color: TOK.line }}, 0);
{json.dumps(ticks)}.forEach((t, k) => {{
  tl.to("#rc9" + k + " .ck9", {{ background: TOK.green, color: TOK.navy900, duration: .2 }}, t)
    .fromTo("#rc9" + k + " .ck9", {{ scale: .5 }}, {{ scale: 1, duration: .35, ease: "back.out(3)" }}, t)
    .to("#rc9" + k, {{ borderColor: TOK.green, scale: 1.03, duration: .2 }}, t).to("#rc9" + k, {{ scale: 1, duration: .25 }}, t + .25);
}});
P.face({ticks[0]:.3f}, "ok", {tm.E[6] - ticks[0] - .1:.3f}); P.glow({ticks[2]:.3f}, TOK.green, .8);
// CTA is a share ask: swap the kit's bookmark icon for a paper plane
document.querySelector("#cta .c0 svg path").setAttribute("d", "M2 13L22 3l-6 22-5-9z M11 16L22 3");
""",
        "sfx": [(t, "ding") for t in ticks],
    }


REEL = {
    "title": "DB Replication in 45 seconds",
    "hook": hook,
    "cta": {"save": "DOST KO BHEJO", "sub": "Roz 1 System Design concept", "next": "Next: *API Gateway*", "follow_at": .62},
}

# placeholder line lengths for --preview before the voice exists (~2.75 spoken words/s for Bunty)
DEFAULTS = [round(len((s.get("mix_c") or s["mix"]).split()) / 2.75, 2) for s in SCRIPT]


def build(voice=None, target=TARGET, out="index.html", prefix=""):
    return rk.build(ROOT, reel=REEL, lines=LINES, scenes=[classroom, recap], voice_dir=voice or VOICE,
                    target=target, out_name=out, prefix=prefix, defaults=DEFAULTS)


if __name__ == "__main__":
    rk.cli(build)
