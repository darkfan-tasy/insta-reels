"""P5 — AnalytixLabs "WHERE vs HAVING" (personalised, sent privately). python3 build.py -> index.html
Render: npx --yes hyperframes@0.8.162 render --fps=30 --quality=high --output=out/p5-analytixlabs.mp4
Look: their site's dark navy #09263F, cyan #07B3E7, mint #1DE5B5, pale blue-grey #C9D5E3. A data/dev look: faint grid, monospace
code cards, tables and bars; Space Grotesk + JetBrains Mono. "AnalytixLabs" plain-text wordmark (no copied logo art)."""
import pathlib, sys
HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent)]
from script import LINES, BRAND  # noqa: E402
from frame import Reel, H       # noqa: E402

R = Reel(HERE, LINES, lead=.15, gap=.26, tail=1.15, maxc=34)
S, E, at, d = R.S, R.E, R.at, R.durs
NV, CY, MT, PB, CARD, RED = "#09263F", "#07B3E7", "#1DE5B5", "#C9D5E3", "#0E3352", "#FF6B6B"

R.clip("top", 0, S[5], '<div class="top"><div class="wm">Analytix<b>Labs</b></div><div class="tg">-- SQL interview prep</div></div>', track=1)

# L1: the interview question
R.scene("ask", 0, 0, '<div class="bub"><div class="who">👔 Interviewer</div>Difference kya hai?</div>'
        '<div class="kw w1">WHERE</div><div class="vs">vs</div><div class="kw w2">HAVING</div>'
        '<div class="q q1">?</div><div class="q q2">?</div>')
R.js(f"""
tl.fromTo("#ask .bub", {{y:-40, opacity:0}}, {{y:0, opacity:1, duration:.35, ease:"back.out(2)"}}, .03)
  .fromTo("#ask .w1", {{x:-500}}, {{x:0, duration:.45, ease:"power3.out"}}, {at(0, .45)})
  .fromTo("#ask .w2", {{x:500}}, {{x:0, duration:.45, ease:"power3.out"}}, {at(0, .6)})
  .fromTo("#ask .vs", {{scale:0, rotation:-30}}, {{scale:1, rotation:0, duration:.3, ease:"back.out(3)"}}, {at(0, .75)})
  .fromTo("#ask .q", {{scale:0, opacity:0}}, {{scale:1, opacity:1, duration:.3, ease:"back.out(3)", stagger:.12}}, {at(0, .85)})
  .to("#ask .kw", {{y:-10, duration:.25, yoyo:true, repeat:3, stagger:.12, ease:"sine.inOut"}}, {at(0, .85)});
""")

# L2-L3: pipeline FROM -> WHERE -> GROUP BY -> HAVING; rows filtered, then groups filtered
ROWS = [("Delhi", 1200), ("Mumbai", 300), ("Delhi", 450), ("Pune", 900), ("Mumbai", 1500), ("Delhi", 800), ("Pune", 200), ("Mumbai", 700)]
rows = "".join(f'<div class="r{" out" if a < 500 else ""}"><span>{k+101}</span><span>{c}</span><span>₹{a:,}</span></div>'
               for k, (c, a) in enumerate(ROWS))
grp = {}
for c, a in ROWS:
    if a >= 500: grp[c] = grp.get(c, 0) + 1
gcards = "".join(f'<div class="g{" gout" if n < 2 else ""}"><div class="gc">{c}</div><div class="gn">COUNT = <b>{n}</b></div></div>' for c, n in grp.items())
steps = "".join(f'<span class="s s{k}">{t}</span>' + ('<i>→</i>' if k < 3 else '') for k, t in enumerate(["FROM", "WHERE", "GROUP BY", "HAVING"]))
R.scene("flow", 1, 2, f'<div class="steps">{steps}</div>'
        f'<div class="tbl"><div class="th"><span>id</span><span>city</span><span>amount</span></div>{rows}</div>'
        f'<div class="groups">{gcards}</div>'
        '<div class="pill p1"><b>WHERE</b> filters <u>rows</u> · amount ≥ 500</div>'
        '<div class="pill p2"><b>HAVING</b> filters <u>groups</u> · COUNT ≥ 2</div>')
R.js(f"""
tl.fromTo("#flow .steps", {{opacity:0, y:-20}}, {{opacity:1, y:0, duration:.3}}, {S[1]})
  .fromTo("#flow .tbl", {{opacity:0, y:40}}, {{opacity:1, y:0, duration:.35, ease:"power3.out"}}, {S[1]})
  .fromTo("#flow .r", {{opacity:0, x:-30}}, {{opacity:1, x:0, duration:.2, stagger:.04}}, {S[1]+.1})
  .to("#flow .s1", {{backgroundColor:"{CY}", color:"{NV}", duration:.2}}, {at(1, .2)})
  .fromTo("#flow .p1", {{scale:.6, opacity:0}}, {{scale:1, opacity:1, duration:.3, ease:"back.out(2)"}}, {at(1, .25)})
  .to("#flow .r.out", {{opacity:.18, duration:.3, stagger:.12}}, {at(1, .45)})
  .to("#flow .r.out span", {{textDecoration:"line-through", duration:.01}}, {at(1, .45)})
  // L3: GROUP BY then HAVING
  .to("#flow .s1", {{backgroundColor:"transparent", color:"{PB}", duration:.2}}, {S[2]})
  .to("#flow .s2", {{backgroundColor:"{PB}", color:"{NV}", duration:.2}}, {S[2]})
  .to("#flow .p1", {{opacity:0, duration:.2}}, {S[2]})
  .to("#flow .tbl", {{opacity:0, scale:.9, duration:.35, ease:"power2.in"}}, {S[2]+.1})
  .fromTo("#flow .g", {{opacity:0, y:60, scale:.8}}, {{opacity:1, y:0, scale:1, duration:.35, ease:"back.out(2)", stagger:.12}}, {S[2]+.35})
  .to("#flow .s2", {{backgroundColor:"transparent", color:"{PB}", duration:.2}}, {at(2, .5)})
  .to("#flow .s3", {{backgroundColor:"{MT}", color:"{NV}", duration:.2}}, {at(2, .5)})
  .fromTo("#flow .p2", {{scale:.6, opacity:0}}, {{scale:1, opacity:1, duration:.3, ease:"back.out(2)"}}, {at(2, .5)})
  .to("#flow .gout", {{opacity:.2, scale:.92, duration:.3}}, {at(2, .7)});
""")

# code card helper: characters appear one by one
def code(lines):
    out = []
    for ln in lines:
        h = ""
        for tok in ln.split(" "):
            cls = "k" if tok in ("SELECT", "FROM", "WHERE", "GROUP", "BY", "HAVING") else ("s" if tok.startswith("'") else ("n" if tok.strip(";").isdigit() else ""))
            h += "".join(f'<i class="{cls}">{c}</i>' for c in tok) + '<i> </i>'
        out.append(f'<div class="ln">{h}</div>')
    return '<div class="code"><div class="dots"><b></b><b></b><b></b><span>query.sql</span></div>' + "".join(out) + "</div>"

# L4: WHERE city = 'Delhi'
mini = "".join(f'<div class="r{" dl" if c == "Delhi" else ""}"><span>{c}</span><span>₹{a:,}</span></div>' for c, a in ROWS[:6])
R.scene("q1", 3, 3, code(["SELECT * FROM orders", "WHERE city = 'Delhi';"]) + f'<div class="mini">{mini}</div><div class="badge">3 rows</div>')
R.js(f"""
tl.fromTo("#q1 .code", {{opacity:0, y:30}}, {{opacity:1, y:0, duration:.3}}, {S[3]})
  .fromTo("#q1 .code .ln i", {{opacity:0}}, {{opacity:1, duration:.01, stagger:{d[3]*.45/41:.3f}}}, {S[3]+.15})
  .fromTo("#q1 .mini .r", {{opacity:0, x:40}}, {{opacity:1, x:0, duration:.2, stagger:.05}}, {at(3, .35)})
  .to("#q1 .mini .r:not(.dl)", {{opacity:.15, duration:.3}}, {at(3, .62)})
  .to("#q1 .mini .dl", {{backgroundColor:"rgba(7,179,231,.22)", borderColor:"{CY}", duration:.3}}, {at(3, .62)})
  .fromTo("#q1 .badge", {{scale:0}}, {{scale:1, duration:.3, ease:"back.out(3)"}}, {at(3, .75)});
""")

# L5: HAVING COUNT(*) > 100 over grouped bars
BARS = [("Delhi", 240), ("Mumbai", 180), ("Bengaluru", 130), ("Pune", 70), ("Jaipur", 45)]
bars = "".join(f'<div class="b{" lo" if n <= 100 else ""}"><span class="bc">{c}</span><div class="bt"><div class="bf" style="width:{n/260*100:.1f}%"></div></div>'
               f'<span class="bn">{n}</span></div>' for c, n in BARS)
R.scene("q2", 4, 4, code(["SELECT city, COUNT(*)", "FROM orders GROUP BY city", "HAVING COUNT(*) > 100;"])
        + f'<div class="chart">{bars}<div class="lim"><span>100</span></div></div>')
R.js(f"""
tl.fromTo("#q2 .code", {{opacity:0, y:30}}, {{opacity:1, y:0, duration:.3}}, {S[4]})
  .fromTo("#q2 .code .ln i", {{opacity:0}}, {{opacity:1, duration:.01, stagger:{d[4]*.5/66:.3f}}}, {S[4]+.1})
  .fromTo("#q2 .chart", {{opacity:0}}, {{opacity:1, duration:.3}}, {S[4]+.3})
  .fromTo("#q2 .bf", {{scaleX:0}}, {{scaleX:1, duration:.5, ease:"power3.out", stagger:.1}}, {S[4]+.4})
  .fromTo("#q2 .lim", {{scaleY:0}}, {{scaleY:1, duration:.35}}, {at(4, .55)})
  .to("#q2 .lo", {{opacity:.25, duration:.35, stagger:.1}}, {at(4, .72)})
  .to("#q2 .b:not(.lo) .bf", {{backgroundColor:"{MT}", duration:.3}}, {at(4, .72)});
""")

# L6 CTA
R.scene("cta", 5, 5, '<div class="flood"></div><div class="c0">Data analytics seekhna hai?</div>'
        '<div class="c1">Analytix<b>Labs</b></div><div class="c2">SELECT * FROM careers<br/>WHERE skill = \'data\';</div>'
        f'<div class="c3">FOLLOW</div><div class="c4">{BRAND["handle"]}</div>')
R.js(f"""
tl.fromTo("#cta .flood", {{clipPath:"inset(0 100% 0 0)"}}, {{clipPath:"inset(0 0% 0 0)", duration:.45, ease:"power3.inOut"}}, {S[5]})
  .fromTo("#cta .c0", {{opacity:0}}, {{opacity:1, duration:.3}}, {S[5]+.25})
  .fromTo("#cta .c1", {{scale:.6, opacity:0}}, {{scale:1, opacity:1, duration:.45, ease:"back.out(2)"}}, {S[5]+.35})
  .fromTo("#cta .c2", {{opacity:0, y:20}}, {{opacity:1, y:0, duration:.3}}, {S[5]+.6})
  .fromTo("#cta .c3", {{scale:.4, opacity:0}}, {{scale:1, opacity:1, duration:.4, ease:"back.out(2.4)"}}, {at(5, .5)})
  .to("#cta .c3", {{scale:1.07, duration:.3, yoyo:true, repeat:4, ease:"sine.inOut"}}, {at(5, .5)+.45})
  .fromTo("#cta .c4", {{opacity:0, y:20}}, {{opacity:1, y:0, duration:.3}}, {at(5, .5)+.2});
""")

CSS = f"""
@font-face {{ font-family: SG; src: url(assets/fonts/space-grotesk-latin-700-normal.woff2); font-weight: 700; }}
@font-face {{ font-family: SG; src: url(assets/fonts/space-grotesk-latin-500-normal.woff2); font-weight: 500; }}
@font-face {{ font-family: JB; src: local('JetBrains Mono ExtraBold'); font-weight: 800; }}
@font-face {{ font-family: JB; src: local('JetBrains Mono SemiBold'); font-weight: 600; }}
body {{ background:{NV}; font-family: SG, 'Noto Color Emoji', sans-serif; color:#fff; font-weight:700; }}
#root {{ background: radial-gradient(circle at 85% 20%, rgba(7,179,231,.18) 0, transparent 40%),
        radial-gradient(circle at 10% 80%, rgba(29,229,181,.12) 0, transparent 40%),
        linear-gradient(rgba(201,213,227,.06) 2px, transparent 2px) 0 0 / 60px 60px,
        linear-gradient(90deg, rgba(201,213,227,.06) 2px, transparent 2px) 0 0 / 60px 60px, {NV}; }}
.top .wm {{ position:absolute; left:64px; top:150px; font-weight:700; font-size:56px; letter-spacing:-1px; }}
.top .wm b {{ color:{CY}; }}
.top .tg {{ position:absolute; right:64px; top:170px; font-family:JB; font-weight:600; font-size:28px; color:{MT}; }}
.cap p {{ position:absolute; bottom:{H-1390}px; left:70px; right:70px; margin:0 auto; width:fit-content; max-width:920px; text-align:center;
         background:rgba(9,38,63,.92); color:#fff; font-weight:700; font-size:50px; line-height:1.22; padding:16px 30px;
         border:3px solid {CY}; border-radius:16px; box-shadow: 0 0 30px rgba(7,179,231,.35); }}
.hl {{ color:{CY}; }} .ok {{ color:{MT}; }}
#ask .bub {{ position:absolute; left:64px; right:160px; top:330px; background:#fff; color:{NV}; font-size:64px; padding:26px 40px 34px;
            border-radius:34px 34px 34px 8px; }}
#ask .bub .who {{ font-size:32px; color:#5B7490; margin-bottom:6px; font-weight:500; }}
#ask .kw {{ position:absolute; left:0; right:0; text-align:center; font-family:JB; font-weight:800; font-size:150px; letter-spacing:-4px; }}
#ask .w1 {{ top:640px; color:{CY}; text-shadow:0 0 40px rgba(7,179,231,.6); }}
#ask .w2 {{ top:930px; color:{MT}; text-shadow:0 0 40px rgba(29,229,181,.6); }}
#ask .vs {{ position:absolute; left:470px; top:845px; width:140px; height:80px; border-radius:40px; background:{PB}; color:{NV}; text-align:center;
           font-size:52px; line-height:78px; }}
#ask .q {{ position:absolute; font-family:JB; font-weight:800; font-size:120px; color:rgba(201,213,227,.5); }}
#ask .q1 {{ left:90px; top:870px; }} #ask .q2 {{ right:110px; top:860px; }}
#flow .steps {{ position:absolute; left:50px; right:50px; top:300px; text-align:center; font-family:JB; font-weight:800; font-size:34px; }}
#flow .steps .s {{ display:inline-block; color:{PB}; border:3px solid rgba(201,213,227,.4); border-radius:12px; padding:8px 16px; }}
#flow .steps i {{ font-style:normal; color:rgba(201,213,227,.5); margin:0 8px; }}
#flow .tbl {{ position:absolute; left:64px; right:64px; top:420px; background:{CARD}; border:3px solid rgba(201,213,227,.25); border-radius:22px; overflow:hidden; }}
#flow .th, #flow .r {{ display:grid; grid-template-columns: 180px 1fr 280px; padding:0 34px; height:72px; align-items:center; font-family:JB; font-size:40px; }}
#flow .th {{ background:rgba(201,213,227,.12); color:{PB}; font-weight:600; font-size:32px; }}
#flow .r {{ font-weight:600; border-top:2px solid rgba(201,213,227,.12); }}
#flow .r span:first-child {{ color:#6F8AA6; }} #flow .r span:last-child {{ text-align:right; color:{CY}; }}
#flow .th span:last-child {{ text-align:right; }}
#flow .groups {{ position:absolute; left:64px; right:64px; top:470px; }}
#flow .g {{ background:{CARD}; border:4px solid {MT}; border-radius:24px; padding:22px 36px; margin-bottom:28px; display:flex; justify-content:space-between; align-items:center; }}
#flow .gout {{ border-color:{RED}; }}
#flow .gc {{ font-size:64px; }} #flow .gn {{ font-family:JB; font-weight:600; font-size:40px; color:{PB}; }} #flow .gn b {{ color:{MT}; }}
#flow .gout .gn b {{ color:{RED}; }}
#flow .pill {{ position:absolute; left:64px; right:64px; top:1080px; text-align:center; font-size:44px; padding:16px 0; border-radius:40px; }}
#flow .p1 {{ background:rgba(7,179,231,.15); border:3px solid {CY}; }} #flow .p1 b {{ color:{CY}; font-family:JB; }}
#flow .p2 {{ background:rgba(29,229,181,.12); border:3px solid {MT}; }} #flow .p2 b {{ color:{MT}; font-family:JB; }}
.code {{ position:absolute; left:64px; right:64px; top:300px; background:#061A2C; border:3px solid rgba(7,179,231,.5); border-radius:22px; padding:22px 34px 30px;
        font-family:JB; font-weight:600; font-size:46px; line-height:1.5; box-shadow:0 20px 50px rgba(0,0,0,.35); }}
.code .dots {{ font-size:24px; color:#5B7490; margin-bottom:10px; }}
.code .dots b {{ display:inline-block; width:18px; height:18px; border-radius:50%; background:#2A4A69; margin-right:10px; }}
.code .dots span {{ margin-left:14px; }}
.code i {{ font-style:normal; white-space:pre; }} .code .k {{ color:{CY}; font-weight:800; }} .code .s {{ color:{MT}; }} .code .n {{ color:#FFC857; }}
#q1 .mini {{ position:absolute; left:64px; right:64px; top:620px; }}
#q1 .mini .r {{ display:flex; justify-content:space-between; font-family:JB; font-weight:600; font-size:44px; padding:14px 36px; margin-bottom:12px;
               background:{CARD}; border:3px solid transparent; border-radius:16px; }}
#q1 .badge {{ position:absolute; right:64px; top:1150px; font-family:JB; font-weight:800; font-size:40px; color:{NV}; background:{CY}; padding:8px 24px; border-radius:30px; }}
#q2 .chart {{ position:absolute; left:64px; right:64px; top:660px; height:560px; }}
#q2 .b {{ display:grid; grid-template-columns: 230px 1fr 110px; align-items:center; height:96px; margin-bottom:10px; }}
#q2 .bc {{ font-size:40px; }} #q2 .bn {{ font-family:JB; font-weight:800; font-size:40px; text-align:right; }}
#q2 .bt {{ height:56px; }} #q2 .bf {{ height:100%; background:{CY}; border-radius:0 12px 12px 0; transform-origin:0 50%; }}
#q2 .lim {{ position:absolute; left:{230 + (952-340)*100/260:.0f}px; top:-20px; bottom:0; border-left:5px dashed #FFC857; transform-origin:50% 0; }}
#q2 .lim span {{ position:absolute; left:-44px; top:-44px; font-family:JB; font-weight:800; font-size:32px; color:#FFC857; }}
#cta .flood {{ position:absolute; inset:0; background: linear-gradient(140deg, {NV} 0 55%, #0B3A5E 55% 100%); }}
#cta > div:not(.flood) {{ position:absolute; left:0; right:0; text-align:center; }}
#cta .c0 {{ top:390px; font-size:52px; color:{PB}; font-weight:500; }}
#cta .c1 {{ top:470px; font-size:140px; letter-spacing:-3px; }} #cta .c1 b {{ color:{CY}; }}
#cta .c2 {{ top:680px; left:150px !important; right:150px !important; font-family:JB; font-weight:600; font-size:36px; color:{MT}; background:#061A2C;
           border-radius:16px; padding:16px 0; line-height:1.4; }}
#cta .c3 {{ top:900px; left:320px !important; right:320px !important; font-size:64px; color:{NV}; background:{MT}; padding:16px 0; border-radius:16px; }}
#cta .c4 {{ top:1060px; font-family:JB; font-weight:800; font-size:50px; color:{CY}; }}
#cap6-1, #cap6-2 {{ display:none; }}
"""
R.write(CSS, "AnalytixLabs — WHERE vs HAVING (ExplainFrame Studio, private sample)")
