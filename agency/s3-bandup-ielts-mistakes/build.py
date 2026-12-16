"""S3 — Bandora IELTS "3 IELTS Speaking mistakes that cost you a band" (CONCEPT SAMPLE, made-up brand). python3 build.py -> index.html
Render: npx --yes hyperframes@0.8.162 render --fps=30 --quality=high --output=out/s3-bandora.mp4
Look: bold kinetic typography — black, signal yellow, white; Unbounded 900 + Space Grotesk (OFL)."""
import pathlib, sys
HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent)]
from script import LINES, BRAND  # noqa: E402
from frame import Reel, H       # noqa: E402

R = Reel(HERE, LINES, lead=.15, gap=.28, tail=1.3, maxc=34)
S, E, at = R.S, R.E, R.at
BK, Y, WH, RED, GR, MU = "#0E0E10", "#FFD60A", "#FFFFFF", "#FF3B3B", "#2BD47D", "#6E6E78"

R.clip("chrome", 0, S[7], '<div class="wm">Band<span>ora</span><i>IELTS</i></div><div class="pg"></div>', track=1)
R.js(f'tl.fromTo("#chrome .pg", {{scaleX:0}}, {{scaleX:1, duration:{S[7]:.2f}, ease:"none"}}, 0);\n')

# L1 hook
R.scene("hook", 0, 0, '<div class="three">3</div><div class="t1">IELTS SPEAKING</div><div class="t2">MISTAKES</div>'
        '<div class="band"><span class="bl">BAND</span><span class="flap"><b class="n7">7</b><b class="n6">6</b></span></div>')
R.js(f"""
tl.fromTo("#hook .three", {{scale:4, opacity:0}}, {{scale:1, opacity:1, duration:.3, ease:"power4.in"}}, .05)
  .fromTo("#hook .three", {{x:0}}, {{x:14, duration:.05, yoyo:true, repeat:5}}, .35)
  .fromTo("#hook .t1", {{x:-1100}}, {{x:0, duration:.35, ease:"power3.out"}}, {at(0, .15)})
  .fromTo("#hook .t2", {{x:1100}}, {{x:0, duration:.35, ease:"power3.out"}}, {at(0, .3)})
  .fromTo("#hook .band", {{y:200, opacity:0}}, {{y:0, opacity:1, duration:.35, ease:"back.out(2)"}}, {at(0, .55)})
  .fromTo("#hook .n7", {{rotationX:0}}, {{rotationX:-90, duration:.18, ease:"power2.in"}}, {at(0, .82)})
  .fromTo("#hook .n6", {{rotationX:90}}, {{rotationX:0, duration:.22, ease:"back.out(2)"}}, {at(0, .82) + .18})
  .to("#hook .flap", {{backgroundColor:"{RED}", duration:.1}}, {at(0, .82) + .18});
""")

# L2 #1 one-word answers
R.scene("m1", 1, 1, '<div class="num">#1</div><div class="hd">ONE-WORD<br/>ANSWERS</div>'
        '<div class="qq">“Do you like music?”</div><div class="yes">Yes.</div><div class="thats">THAT\'S IT?</div>')
R.js(f"""
tl.fromTo("#m1 .num", {{scale:3, opacity:0}}, {{scale:1, opacity:1, duration:.25, ease:"power4.in"}}, {S[1]})
  .fromTo("#m1 .hd", {{clipPath:"inset(0 100% 0 0)"}}, {{clipPath:"inset(0 0% 0 0)", duration:.35, ease:"power2.out"}}, {S[1] + .2})
  .fromTo("#m1 .qq", {{opacity:0, y:30}}, {{opacity:1, y:0, duration:.3}}, {at(1, .4)})
  .fromTo("#m1 .yes", {{opacity:0, scale:.3}}, {{opacity:1, scale:1, duration:.25, ease:"back.out(3)"}}, {at(1, .62)})
  .to(["#m1 .num", "#m1 .hd", "#m1 .qq"], {{opacity:.12, duration:.3}}, {at(1, .7)})
  .fromTo("#m1 .thats", {{opacity:0, y:60}}, {{opacity:1, y:0, duration:.3, ease:"back.out(2)"}}, {at(1, .82)});
""")

# L3 extend it: what / why / example
R.scene("fix1", 2, 2, '<div class="ext">EXTEND IT</div>'
        '<div class="blk b1"><i>WHAT</i>Yes, I love music —</div>'
        '<div class="blk b2"><i>WHY</i>it helps me relax after work.</div>'
        '<div class="blk b3"><i>EXAMPLE</i>Old Bollywood songs, every evening.</div>'
        '<div class="cnt">2–3 SENTENCES ✓</div>')
R.js(f"""
tl.fromTo("#fix1 .ext", {{scale:2, opacity:0}}, {{scale:1, opacity:1, duration:.3, ease:"power3.in"}}, {S[2]})
  .fromTo("#fix1 .b1", {{x:-1000}}, {{x:0, duration:.35, ease:"power3.out"}}, {at(2, .2)})
  .fromTo("#fix1 .b2", {{x:1000}}, {{x:0, duration:.35, ease:"power3.out"}}, {at(2, .38)})
  .fromTo("#fix1 .b3", {{x:-1000}}, {{x:0, duration:.35, ease:"power3.out"}}, {at(2, .55)})
  .fromTo("#fix1 .cnt", {{scale:0, rotation:-6}}, {{scale:1, rotation:-3, duration:.35, ease:"back.out(3)"}}, {at(2, .78)});
""")

# L4 #2 memorised — teleprompter + next question
tele = "".join(f"<p>{t}</p>" for t in ["In my opinion, music is a", "very important part of", "everyone's life because it", "brings joy and happiness", "to all people of all ages", "in today's modern world and", "it is a universal language", "that connects us all and…"])
R.scene("m2", 3, 3, '<div class="num">#2</div><div class="hd">MEMORISED<br/>ANSWERS</div>'
        f'<div class="tp"><div class="roll">{tele}</div><div class="eye">👀 examiner</div></div><div class="nq">NEXT QUESTION →</div>')
R.js(f"""
tl.fromTo("#m2 .num", {{scale:3, opacity:0}}, {{scale:1, opacity:1, duration:.25, ease:"power4.in"}}, {S[3]})
  .fromTo("#m2 .hd", {{clipPath:"inset(0 100% 0 0)"}}, {{clipPath:"inset(0 0% 0 0)", duration:.35}}, {S[3] + .2})
  .fromTo("#m2 .tp", {{opacity:0}}, {{opacity:1, duration:.3}}, {at(3, .25)})
  .fromTo("#m2 .roll", {{y:260}}, {{y:-330, duration:{(at(3, .95) - at(3, .25)):.2f}, ease:"none"}}, {at(3, .25)})
  .fromTo("#m2 .eye", {{opacity:0, scale:.5}}, {{opacity:1, scale:1, duration:.3, ease:"back.out(2.4)"}}, {at(3, .45)})
  .fromTo("#m2 .nq", {{x:1100, rotation:0}}, {{x:0, rotation:-4, duration:.3, ease:"power4.out"}}, {at(3, .72)});
""")

# L5 natural > perfect
R.scene("fix2", 4, 4, '<div class="np"><span class="a">NATURAL</span><span class="gt">&gt;</span><span class="b">PERFECT</span></div>'
        '<div class="pz"><span>“Hmm, let me think</span><span class="d">.</span><span class="d">.</span><span class="d">.</span><span>”</span></div><div class="ok">a short pause = FINE ✓</div>')
R.js(f"""
tl.fromTo("#fix2 .a", {{y:-300, opacity:0}}, {{y:0, opacity:1, duration:.3, ease:"power4.in"}}, {S[4]})
  .fromTo("#fix2 .gt", {{scale:0}}, {{scale:1, duration:.25, ease:"back.out(3)"}}, {S[4] + .3})
  .fromTo("#fix2 .b", {{y:300, opacity:0}}, {{y:0, opacity:.35, duration:.3, ease:"power4.in"}}, {S[4] + .45})
  .fromTo("#fix2 .pz", {{opacity:0}}, {{opacity:1, duration:.3}}, {at(4, .45)})
  .fromTo("#fix2 .d", {{opacity:0}}, {{opacity:1, duration:.15, stagger:.3}}, {at(4, .5)})
  .fromTo("#fix2 .ok", {{scale:0}}, {{scale:1, duration:.3, ease:"back.out(3)"}}, {at(4, .78)});
""")

# L6 #3 very everything
very = "".join(f'<span class="v" style="left:{x}px;top:{y}px;transform:rotate({r}deg);font-size:{s}px">VERY</span>'
               for x, y, r, s in ((60, 778, -8, 120), (560, 820, 6, 96), (180, 932, 4, 140), (640, 960, -6, 110), (40, 1072, -3, 90),
                                  (420, 1058, 8, 130), (760, 1100, -10, 80), (240, 1156, 2, 100), (600, 743, -2, 80), (820, 862, 12, 70)))
R.scene("m3", 5, 5, f'<div class="num">#3</div><div class="hd">VERY<br/>EVERYTHING</div>{very}')
R.js(f"""
tl.fromTo("#m3 .num", {{scale:3, opacity:0}}, {{scale:1, opacity:1, duration:.25, ease:"power4.in"}}, {S[5]})
  .fromTo("#m3 .hd", {{clipPath:"inset(0 100% 0 0)"}}, {{clipPath:"inset(0 0% 0 0)", duration:.35}}, {S[5] + .2})
  .fromTo("#m3 .v", {{scale:0, opacity:0}}, {{scale:1, opacity:1, duration:.2, ease:"back.out(3)", stagger:{(R.durs[5] * .6 / 10):.3f}}}, {at(5, .3)});
""")

# L7 upgrade
rows = [("very good", "excellent"), ("very bad", "terrible"), ("very big", "enormous")]
R.scene("fix3", 6, 6, '<div class="up">UPGRADE IT</div>' + "".join(
        f'<div class="row r{k}"><span class="o">{a}</span><span class="ar">→</span><span class="n">{b}</span></div>' for k, (a, b) in enumerate(rows))
        + '<div class="lr">= LEXICAL RESOURCE</div>')
R.js(f"""
tl.fromTo("#fix3 .up", {{scale:2, opacity:0}}, {{scale:1, opacity:1, duration:.3, ease:"power3.in"}}, {S[6]})
  .fromTo("#fix3 .row", {{opacity:0, x:-200}}, {{opacity:1, x:0, duration:.25, stagger:.12}}, {S[6] + .2})
""" + "".join(f"""  .fromTo("#fix3 .r{k} .n", {{opacity:0, scale:.4}}, {{opacity:1, scale:1, duration:.25, ease:"back.out(3)"}}, {at(6, .2 + .17 * k)})
  .to("#fix3 .r{k} .o", {{opacity:.35, textDecoration:"line-through", duration:.15}}, {at(6, .2 + .17 * k)})
""" for k in range(3)) + f"""  .fromTo("#fix3 .lr", {{y:80, opacity:0}}, {{y:0, opacity:1, duration:.3, ease:"back.out(2)"}}, {at(6, .72)});
""")

# L8 CTA band climbs
R.scene("cta", 7, 7, '<div class="flood"></div><div class="bn"><span class="lb">BAND</span><b class="c c6">6</b><b class="c c7">7</b><b class="c c75">7.5</b></div>'
        f'<div class="c1">Band<span>ora</span></div><div class="c2">IELTS</div><div class="c3">FOLLOW</div><div class="c4">{BRAND["handle"]}</div>')
R.js(f"""
tl.fromTo("#cta .flood", {{clipPath:"inset(100% 0 0 0)"}}, {{clipPath:"inset(0% 0 0 0)", duration:.35, ease:"power3.out"}}, {S[7]})
  .fromTo("#cta .bn", {{opacity:0}}, {{opacity:1, duration:.2}}, {S[7] + .2})
  .fromTo("#cta .c6", {{y:0, opacity:1}}, {{y:-120, opacity:0, duration:.2}}, {at(7, .25)})
  .fromTo("#cta .c7", {{y:120, opacity:0}}, {{y:0, opacity:1, duration:.2}}, {at(7, .25)})
  .to("#cta .c7", {{y:-120, opacity:0, duration:.2}}, {at(7, .45)})
  .fromTo("#cta .c75", {{y:120, opacity:0}}, {{y:0, opacity:1, duration:.25, ease:"back.out(2.5)"}}, {at(7, .45)})
  .fromTo("#cta .c1", {{scale:3, opacity:0}}, {{scale:1, opacity:1, duration:.3, ease:"power4.in"}}, {at(7, .55)})
  .fromTo("#cta .c2", {{opacity:0}}, {{opacity:1, duration:.3}}, {at(7, .65)})
  .fromTo("#cta .c3", {{scale:.3, opacity:0}}, {{scale:1, opacity:1, duration:.3, ease:"back.out(2.5)"}}, {at(7, .72)})
  .to("#cta .c3", {{scale:1.07, duration:.3, yoyo:true, repeat:5, ease:"sine.inOut"}}, {at(7, .72) + .35})
  .fromTo("#cta .c4", {{opacity:0, y:20}}, {{opacity:1, y:0, duration:.3}}, {at(7, .8)});
""")

CSS = f"""
@font-face {{ font-family: UB; src: url(assets/fonts/unbounded-latin-900-normal.woff2); font-weight: 900; }}
@font-face {{ font-family: SG; src: url(assets/fonts/space-grotesk-latin-700-normal.woff2); font-weight: 700; }}
@font-face {{ font-family: SG; src: url(assets/fonts/space-grotesk-latin-500-normal.woff2); font-weight: 500; }}
body {{ font-family: SG, 'Noto Color Emoji', sans-serif; color:{WH}; font-weight:700; }}
#root {{ background:{BK}; }}
.scene > div {{ position:absolute; }}
.num {{ left:70px; top:300px; font-family:UB; font-weight:900; font-size:120px; color:{BK}; background:{Y}; padding:0 24px; line-height:1.25; }}
.hd {{ left:70px; top:470px; font-family:UB; font-weight:900; font-size:96px; line-height:1.02; color:{WH}; }}
#chrome .wm {{ position:absolute; left:70px; top:170px; font-family:UB; font-weight:900; font-size:46px; color:{WH}; }}
#chrome .wm span {{ color:{Y}; }}
#chrome .wm i {{ font-style:normal; font-family:SG; font-weight:700; font-size:26px; color:{BK}; background:{Y}; padding:2px 10px; margin-left:14px; vertical-align:8px; }}
#chrome .pg {{ position:absolute; left:0; right:0; top:0; height:10px; background:{Y}; transform-origin:0 50%; }}
.cap p {{ position:absolute; bottom:{H - 1400}px; left:70px; right:70px; margin:0 auto; width:fit-content; max-width:940px; text-align:center;
         background:{WH}; color:{BK}; font-size:58px; line-height:1.15; padding:14px 30px; }}
.hl {{ background:{Y}; }} .ok {{ background:{Y}; }}
#hook .three {{ left:0; right:0; top:240px; text-align:center; font-family:UB; font-weight:900; font-size:520px; line-height:1; color:{Y}; }}
#hook .t1, #hook .t2 {{ left:0; right:0; text-align:center; font-family:UB; font-weight:900; font-size:92px; line-height:1; }}
#hook .t1 {{ top:790px; }} #hook .t2 {{ top:900px; color:{Y}; }}
#hook .band {{ left:0; right:0; top:1040px; text-align:center; perspective:600px; }}
#hook .bl {{ font-family:UB; font-weight:900; font-size:70px; vertical-align:middle; margin-right:20px; }}
#hook .flap {{ position:relative; display:inline-block; width:150px; height:170px; background:#26262C; vertical-align:middle; border-radius:10px; }}
#hook .flap b {{ position:absolute; inset:0; font-family:UB; font-weight:900; font-size:130px; line-height:170px; text-align:center; }}
#m1 .qq {{ left:70px; right:70px; top:760px; font-size:64px; font-weight:500; color:#CFCFD6; }}
#m1 .yes {{ left:0; right:0; top:900px; text-align:center; font-size:44px; color:{WH}; }}
#m1 .thats {{ left:0; right:0; top:1000px; text-align:center; font-family:UB; font-weight:900; font-size:120px; color:{Y}; }}
#fix1 .ext {{ left:70px; top:300px; font-family:UB; font-weight:900; font-size:110px; color:{Y}; }}
#fix1 .blk {{ left:70px; right:70px; font-size:56px; color:{BK}; background:{WH}; padding:22px 28px; line-height:1.1; }}
#fix1 .blk i {{ display:block; font-style:normal; font-family:UB; font-weight:900; font-size:34px; color:{MU}; margin-bottom:6px; }}
#fix1 .b1 {{ top:470px; }} #fix1 .b2 {{ top:660px; background:{Y}; }} #fix1 .b3 {{ top:850px; }}
#fix1 .cnt {{ left:250px; right:250px; top:1070px; text-align:center; font-family:UB; font-weight:900; font-size:46px; color:{BK}; background:{GR}; padding:16px 0; }}
#m2 .tp {{ left:70px; right:70px; top:720px; height:400px; overflow:hidden; border:6px solid #333; background:#18181C; }}
#m2 .roll p {{ font-size:52px; font-weight:500; color:#8C8C96; padding:4px 30px; white-space:nowrap; }}
#m2 .eye {{ right:20px; top:20px; position:absolute !important; font-size:40px; background:{Y}; color:{BK}; padding:6px 16px; }}
#m2 .nq {{ left:90px; right:90px; top:1000px; text-align:center; font-family:UB; font-weight:900; font-size:66px; color:{WH}; background:{RED}; padding:26px 0; }}
#fix2 .np {{ left:0; right:0; top:360px; text-align:center; font-family:UB; font-weight:900; line-height:1.05; }}
#fix2 .np span {{ display:block; }}
#fix2 .a {{ font-size:140px; color:{Y}; }} #fix2 .gt {{ font-size:110px; }} #fix2 .b {{ font-size:110px; color:{WH}; }}
#fix2 .pz {{ left:0; right:0; top:900px; text-align:center; font-size:64px; font-weight:500; }}
#fix2 .pz span {{ display:inline-block; }}
#fix2 .ok {{ left:200px; right:200px; top:1030px; text-align:center; font-size:50px; color:{BK}; background:{GR}; padding:14px 0; }}
#m3 .v {{ position:absolute; font-family:UB; font-weight:900; color:{Y}; }}
#m3 .v:nth-child(odd) {{ color:{WH}; }}
#fix3 .up {{ left:70px; top:300px; font-family:UB; font-weight:900; font-size:110px; color:{Y}; }}
#fix3 .row {{ left:70px; right:70px; font-size:64px; }}
#fix3 .r0 {{ top:500px; }} #fix3 .r1 {{ top:660px; }} #fix3 .r2 {{ top:820px; }}
#fix3 .o {{ display:inline-block; width:330px; color:#9A9AA4; font-weight:500; }}
#fix3 .ar {{ color:{Y}; margin:0 24px; }}
#fix3 .n {{ display:inline-block; font-family:UB; font-weight:900; font-size:58px; color:{BK}; background:{Y}; padding:6px 18px; }}
#fix3 .lr {{ left:70px; right:70px; top:1020px; text-align:center; font-family:UB; font-weight:900; font-size:52px; color:{WH}; border:6px solid {WH}; padding:18px 0; }}
#cta .flood {{ position:absolute; inset:0; background:{Y}; }}
#cta > div:not(.flood) {{ left:0; right:0; text-align:center; color:{BK}; }}
#cta .bn {{ top:260px; height:300px; overflow:hidden; font-family:UB; font-weight:900; }}
#cta .bn .lb {{ position:absolute; left:0; right:0; top:0; font-size:60px; }}
#cta .bn .c {{ position:absolute; left:0; right:0; top:70px; font-size:220px; line-height:1; }}
#cta .c1 {{ top:600px; font-family:UB; font-weight:900; font-size:170px; }}
#cta .c1 span {{ color:{WH}; background:{BK}; padding:0 20px; }}
#cta .c2 {{ top:820px; font-family:UB; font-weight:900; font-size:60px; letter-spacing:20px; }}
#cta .c3 {{ top:950px; left:300px !important; right:300px !important; font-family:UB; font-weight:900; font-size:66px; color:{Y} !important; background:{BK}; padding:22px 0; }}
#cta .c4 {{ top:1110px; font-size:54px; }}
"""
R.write(CSS, "Bandora IELTS — 3 Speaking mistakes (ExplainFrame Studio concept sample)")
