"""S4 — SkillSetu "AI vs ML vs Deep Learning" (CONCEPT SAMPLE, made-up brand). python3 build.py -> index.html
Render: npx --yes hyperframes@0.8.162 render --fps=30 --quality=high --output=out/s4-skillsetu.mp4
Look: clean flat — off-white, ink, ONE accent (teal), thin lines; Space Grotesk (OFL)."""
import pathlib, sys
HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent)]
from script import LINES, BRAND  # noqa: E402
from frame import Reel, H       # noqa: E402

R = Reel(HERE, LINES, lead=.15, gap=.30, tail=1.3, maxc=40)
S, E, at = R.S, R.E, R.at
BG, INK, AC, AC2, GR, LG = "#FAFAF7", "#141821", "#0FA58C", "#D7F2EC", "#8A8F99", "#E6E7EA"
TH = f'stroke="{INK}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"'

R.clip("chrome", 0, S[8], '<div class="wm"><span class="sq"></span>SkillSetu</div><div class="tag">AI · Data · Cloud</div>', track=1)

# L1 three words collide, separate
R.scene("hook", 0, 0, '<div class="w w1">AI</div><div class="w w2">ML</div><div class="w w3">Deep Learning</div>'
        '<div class="same">same thing?</div><div class="no">Nahi!</div>')
R.js(f"""
tl.fromTo("#hook .w1", {{x:-700}}, {{x:0, duration:.35, ease:"power3.in"}}, .1)
  .fromTo("#hook .w2", {{x:700}}, {{x:0, duration:.35, ease:"power3.in"}}, .25)
  .fromTo("#hook .w3", {{y:700}}, {{y:0, duration:.35, ease:"power3.in"}}, .4)
  .to("#hook .w", {{x:6, duration:.05, yoyo:true, repeat:5}}, .75)
  .fromTo("#hook .same", {{opacity:0}}, {{opacity:1, duration:.3}}, {at(0, .3)})
  .to("#hook .w1", {{y:-200, duration:.4, ease:"power2.out"}}, {at(0, .7)})
  .to("#hook .w3", {{y:200, duration:.4, ease:"power2.out"}}, {at(0, .7)})
  .to("#hook .same", {{opacity:0, duration:.2}}, {at(0, .7)})
  .fromTo("#hook .no", {{scale:0}}, {{scale:1, duration:.35, ease:"back.out(3)"}}, {at(0, .78)});
""")

# L2-L8 nested circles + chai panels
circles = (f'<g id="cg"><g id="cAI"><circle cx="540" cy="760" r="330" fill="{BG}" {TH}/><text x="540" y="500" text-anchor="middle" class="ct">AI</text></g>'
           f'<g id="cML"><circle cx="540" cy="830" r="225" fill="{BG}" {TH}/><text x="540" y="672" text-anchor="middle" class="ct">ML</text></g>'
           f'<g id="cDL"><circle cx="540" cy="910" r="120" fill="{BG}" {TH}/><text x="540" y="935" text-anchor="middle" class="ct">DL</text></g></g>')
machine = (f'<g id="mach"><rect x="140" y="760" width="260" height="360" rx="26" fill="#fff" {TH}/>'
           f'<rect x="180" y="800" width="180" height="90" rx="12" fill="{AC2}" {TH}/><text x="270" y="858" text-anchor="middle" class="sm">CHAI</text>'
           f'<path d="M260 930 L280 930 L280 990 L260 990 Z" fill="{INK}"/><path d="M220 1040 L320 1040 L310 1100 L230 1100 Z" fill="#fff" {TH}/>'
           f'<path id="pour" d="M270 990 L270 1040" stroke="#B5732F" stroke-width="8" stroke-linecap="round"/></g>')
recipe = ('<div class="card rec"><b>RECIPE (fixed rules)</b><p>1 cup paani</p><p>2 chammach patti</p><p>IF milk → boil 3 min</p>'
          '<p>THEN cheeni = 1</p><i class="x"></i></div>')
table = ('<div class="card dat"><b>DATA</b><table><tr><th>cheeni</th><th>patti</th><th>rating</th></tr>'
         '<tr><td>1</td><td>2</td><td>★★★</td></tr><tr><td>2</td><td>1</td><td>★★</td></tr><tr><td>1.5</td><td>2.5</td><td>★★★★★</td></tr>'
         '<tr><td>3</td><td>1</td><td>★</td></tr></table></div>')
cups = "".join(f'<div class="cup" style="left:{x}px"><span>☕</span><em>{"★" * s}</em></div>' for x, s in ((120, 3), (300, 5), (480, 2), (660, 4), (840, 5)))
sliders = ('<div class="sl s1"><label>cheeni</label><div class="tr"><div class="kn"></div></div><span class="v">1.5</span></div>'
           '<div class="sl s2"><label>patti</label><div class="tr"><div class="kn"></div></div><span class="v">2.5</span></div>')
lay = [(250, [820, 960, 1100]), (430, [760, 870, 980, 1090, 1200]), (610, [760, 870, 980, 1090, 1200]), (790, [890, 1050])]
lines_ = "".join(f'<line x1="{x1}" y1="{a}" x2="{x2}" y2="{b}" stroke="{LG}" stroke-width="3"/>'
                 for (x1, ys1), (x2, ys2) in zip(lay, lay[1:]) for a in ys1 for b in ys2)
nodes = "".join(f'<circle class="nd l{k}" cx="{x}" cy="{y}" r="22" fill="#fff" {TH}/>' for k, (x, ys) in enumerate(lay) for y in ys)
net = (f'<g id="net"><g transform="translate(0,-70)">{lines_}{nodes}<text x="250" y="1270" text-anchor="middle" class="sm2">input</text>'
       f'<text x="520" y="1270" text-anchor="middle" class="sm2">hidden layers</text><text x="790" y="1270" text-anchor="middle" class="sm2">output</text></g></g>')
R.scene("nest", 1, 7, f'<svg class="full" viewBox="0 0 1080 1920">{circles}{machine}{net}</svg>'
        f'<div class="hdr h2">AI = smart machine</div><div class="hdr h3">ML = learns from data</div><div class="hdr h5">DL = neural network</div>'
        f'{recipe}{table}<div class="cups">{cups}</div>{sliders}'
        '<div class="photo">☕<i>photo</i></div><div class="outp">STRONG ✓</div><div class="feat">features: colour, foam…</div>'
        '<div class="rule">DL ⊂ ML ⊂ AI</div><div class="rev">AI ⊂ DL <b>✗</b></div>')
mini = "scale:.36, x:320, y:-390"   # circles shrink to a top-right legend
R.js(f"""
tl.set(["#cAI circle", "#cML circle", "#cDL circle"], {{fill:"{BG}"}}, 0)
  .fromTo("#cAI", {{opacity:0, scale:.6, transformOrigin:"50% 50%"}}, {{opacity:1, scale:1, duration:.45, ease:"power2.out"}}, {S[1]})
  .fromTo("#cML", {{opacity:0, scale:.6, transformOrigin:"50% 50%"}}, {{opacity:1, scale:1, duration:.45, ease:"power2.out"}}, {S[1] + .25})
  .fromTo("#cDL", {{opacity:0, scale:.6, transformOrigin:"50% 50%"}}, {{opacity:1, scale:1, duration:.45, ease:"power2.out"}}, {S[1] + .5})
  .to("#cAI circle", {{fill:"{AC}", duration:.3}}, {at(1, .7)})
  .to("#cAI text", {{fill:"#fff", duration:.3}}, {at(1, .7)})
  .to("#cg", {{{mini}, transformOrigin:"50% 50%", duration:.5, ease:"power2.inOut"}}, {S[2]})
  .fromTo("#nest .h2", {{opacity:0, x:-40}}, {{opacity:1, x:0, duration:.35}}, {S[2] + .3})
  .fromTo("#mach", {{opacity:0, y:60}}, {{opacity:1, y:0, duration:.4, ease:"back.out(1.6)"}}, {at(2, .4)})
  .fromTo("#pour", {{opacity:0}}, {{opacity:1, duration:.15, yoyo:true, repeat:5}}, {at(2, .6)})
  .fromTo("#nest .rec", {{opacity:0, x:60}}, {{opacity:1, x:0, duration:.4}}, {at(2, .6)})
  .to("#cAI circle", {{fill:"{AC2}", duration:.3}}, {S[3]})
  .to("#cAI text", {{fill:"{INK}", duration:.3}}, {S[3]})
  .to("#cML circle", {{fill:"{AC}", duration:.3}}, {S[3]})
  .to("#cML text", {{fill:"#fff", duration:.3}}, {S[3]})
  .to("#nest .h2", {{opacity:0, duration:.2}}, {S[3]})
  .fromTo("#nest .h3", {{opacity:0, x:-40}}, {{opacity:1, x:0, duration:.35}}, {S[3] + .2})
  .fromTo("#nest .rec .x", {{scaleX:0}}, {{scaleX:1, duration:.3, ease:"power2.out"}}, {at(3, .35)})
  .to(["#nest .rec", "#mach"], {{opacity:0, x:-80, duration:.35}}, {at(3, .55)})
  .fromTo("#nest .dat", {{opacity:0, x:80}}, {{opacity:1, x:0, duration:.4}}, {at(3, .6)})
  .to("#nest .dat", {{opacity:0, duration:.3}}, {S[4]})
  .fromTo("#nest .cup", {{opacity:0, x:200}}, {{opacity:1, x:0, duration:.35, stagger:.15, ease:"power2.out"}}, {S[4] + .1})
  .fromTo("#nest .sl", {{opacity:0}}, {{opacity:1, duration:.3}}, {at(4, .35)})
  .fromTo("#nest .s1 .kn", {{left:"85%"}}, {{left:"8%", duration:.4, ease:"sine.inOut"}}, {at(4, .4)})
  .to("#nest .s1 .kn", {{left:"42%", duration:.6, ease:"back.out(1.4)"}}, {at(4, .4) + .4})
  .fromTo("#nest .s2 .kn", {{left:"5%"}}, {{left:"90%", duration:.45, ease:"sine.inOut"}}, {at(4, .45)})
  .to("#nest .s2 .kn", {{left:"62%", duration:.6, ease:"back.out(1.4)"}}, {at(4, .45) + .45})
  .fromTo("#nest .sl .v", {{opacity:0}}, {{opacity:1, duration:.3}}, {at(4, .85)})
  .to(["#nest .cups", "#nest .sl", "#nest .h3"], {{opacity:0, duration:.3}}, {S[5]})
  .to("#cML circle", {{fill:"{AC2}", duration:.3}}, {S[5]})
  .to("#cML text", {{fill:"{INK}", duration:.3}}, {S[5]})
  .to("#cDL circle", {{fill:"{AC}", duration:.3}}, {S[5]})
  .to("#cDL text", {{fill:"#fff", duration:.3}}, {S[5]})
  .fromTo("#nest .h5", {{opacity:0, x:-40}}, {{opacity:1, x:0, duration:.35}}, {S[5] + .2})
  .fromTo("#net", {{opacity:0}}, {{opacity:1, duration:.4}}, {at(5, .4)})
  .fromTo("#net .nd", {{scale:0, transformOrigin:"50% 50%"}}, {{scale:1, duration:.25, stagger:.03, ease:"back.out(2.5)"}}, {at(5, .4)})
  .to("#net", {{x:90, duration:.4}}, {S[6]})
  .fromTo("#nest .photo", {{opacity:0, x:-120}}, {{opacity:1, x:0, duration:.4, ease:"back.out(1.6)"}}, {S[6] + .1})
""" + "".join(f'  .to("#net .l{k}", {{fill:"{AC}", duration:.2}}, {at(6, .25 + .12 * k)})\n' for k in range(4)) + f"""
  .fromTo("#nest .outp", {{opacity:0, scale:.5}}, {{opacity:1, scale:1, duration:.35, ease:"back.out(2.6)"}}, {at(6, .7)})
  .fromTo("#nest .feat", {{opacity:0}}, {{opacity:1, duration:.3}}, {at(6, .7)})
  .to(["#net", "#nest .photo", "#nest .outp", "#nest .feat", "#nest .h5"], {{opacity:0, duration:.3}}, {S[7]})
  .to("#cg", {{scale:1, x:0, y:-90, duration:.55, ease:"power2.inOut"}}, {S[7]})
  .to(["#cDL circle"], {{fill:"{AC}", duration:.2}}, {at(7, .1)})
  .to(["#cML circle"], {{fill:"{AC2}", duration:.2}}, {at(7, .38)})
  .fromTo("#nest .rule", {{opacity:0, y:30}}, {{opacity:1, y:0, duration:.35}}, {at(7, .3)})
  .fromTo("#nest .rev", {{opacity:0, y:30}}, {{opacity:1, y:0, duration:.35}}, {at(7, .78)});
""")

# L9 CTA
R.scene("cta", 8, 8, '<div class="flood"></div><div class="c0"><span class="sq"></span></div><div class="c1">SkillSetu</div>'
        '<div class="c2">Tech skills, simple bhasha mein</div><div class="chips"><span>AI</span><span>Data</span><span>Cloud</span></div>'
        f'<div class="c3">FOLLOW</div><div class="c4">{BRAND["handle"]}</div>')
R.js(f"""
tl.fromTo("#cta .flood", {{clipPath:"inset(0 0 0 100%)"}}, {{clipPath:"inset(0 0 0 0%)", duration:.45, ease:"power3.inOut"}}, {S[8]})
  .fromTo("#cta .c0", {{scale:0, rotation:-90}}, {{scale:1, rotation:0, duration:.45, ease:"back.out(2)"}}, {S[8] + .3})
  .fromTo("#cta .c1", {{opacity:0, y:30}}, {{opacity:1, y:0, duration:.4}}, {S[8] + .4})
  .fromTo("#cta .c2", {{opacity:0}}, {{opacity:1, duration:.35}}, {at(8, .2)})
  .fromTo("#cta .chips span", {{opacity:0, y:20}}, {{opacity:1, y:0, duration:.3, stagger:.1}}, {at(8, .3)})
  .fromTo("#cta .c3", {{opacity:0, scale:.6}}, {{opacity:1, scale:1, duration:.35, ease:"back.out(2.4)"}}, {at(8, .6)})
  .to("#cta .c3", {{scale:1.06, duration:.3, yoyo:true, repeat:5, ease:"sine.inOut"}}, {at(8, .6) + .4})
  .fromTo("#cta .c4", {{opacity:0}}, {{opacity:1, duration:.3}}, {at(8, .7)});
""")

CSS = f"""
@font-face {{ font-family: SG; src: url(assets/fonts/space-grotesk-latin-700-normal.woff2); font-weight: 700; }}
@font-face {{ font-family: SG; src: url(assets/fonts/space-grotesk-latin-500-normal.woff2); font-weight: 500; }}
body {{ font-family: SG, 'Noto Color Emoji', sans-serif; color:{INK}; font-weight:700; }}
#root {{ background:{BG}; }}
text {{ font-family: SG; font-weight:700; }}
.ct {{ font-size:64px; fill:{INK}; }}
.sm {{ font-size:36px; fill:{INK}; }} .sm2 {{ font-size:32px; fill:{GR}; font-weight:500; }}
.scene > div {{ position:absolute; }}
.sq {{ display:inline-block; width:34px; height:34px; border-radius:8px; background:{AC}; margin-right:14px; vertical-align:-4px; transform:rotate(45deg); }}
#chrome .wm {{ position:absolute; left:70px; top:170px; font-size:46px; }}
#chrome .tag {{ position:absolute; right:70px; top:180px; font-size:30px; font-weight:500; color:{GR}; }}
.cap p {{ position:absolute; bottom:{H - 1390}px; left:70px; right:70px; margin:0 auto; width:fit-content; max-width:940px; text-align:center;
         background:{INK}; color:#fff; font-size:54px; line-height:1.2; padding:16px 32px; border-radius:16px; }}
.hl {{ color:#6FE3CD; }} .ok {{ color:#6FE3CD; }}
#hook .w {{ left:0; right:0; text-align:center; font-size:150px; letter-spacing:-3px; }}
#hook .w1 {{ top:520px; }} #hook .w2 {{ top:700px; color:{AC}; }} #hook .w3 {{ top:880px; font-size:120px; }}
#hook .same {{ left:0; right:0; top:380px; text-align:center; font-size:56px; font-weight:500; color:{GR}; }}
#hook .no {{ left:680px; top:690px; font-size:84px; color:#fff; background:#E5484D; padding:6px 30px; border-radius:16px; transform:rotate(-6deg); }}
.hdr {{ left:70px; top:330px; font-size:60px; }}
.card {{ background:#fff; border:4px solid {INK}; border-radius:22px; padding:26px 30px; }}
.card b {{ display:block; font-size:32px; color:{AC}; margin-bottom:12px; letter-spacing:1px; }}
.rec {{ left:460px; right:70px; top:760px; }}
.rec p {{ font-size:38px; font-weight:500; line-height:1.45; }}
.rec .x {{ position:absolute; left:20px; right:20px; top:50%; height:10px; background:#E5484D; transform-origin:0 50%; border-radius:6px; transform:rotate(-8deg); }}
.dat {{ left:170px; right:170px; top:720px; }}
.dat table {{ width:100%; border-collapse:collapse; font-size:42px; }}
.dat th {{ font-size:30px; color:{GR}; font-weight:500; text-align:left; padding:6px 0; border-bottom:3px solid {LG}; }}
.dat td {{ padding:12px 0; border-bottom:2px solid {LG}; }}
.dat tr:nth-child(4) td {{ color:{AC}; }}
.cups {{ left:0; right:0; top:620px; height:200px; }}
.cup {{ position:absolute; top:0; width:140px; text-align:center; }}
.cup span {{ display:block; font-size:90px; }} .cup em {{ font-style:normal; font-size:30px; color:#F5A524; }}
.sl {{ left:120px; right:120px; height:110px; }}
.s1 {{ top:880px; }} .s2 {{ top:1030px; }}
.sl label {{ position:absolute; left:0; top:20px; font-size:44px; }}
.sl .tr {{ position:absolute; left:200px; right:140px; top:46px; height:10px; background:{LG}; border-radius:6px; }}
.sl .kn {{ position:absolute; top:-22px; width:54px; height:54px; margin-left:-27px; border-radius:50%; background:{AC}; border:4px solid {INK}; }}
.sl .v {{ position:absolute; right:0; top:16px; font-size:48px; color:{AC}; }}
.photo {{ left:60px; top:810px; width:170px; height:170px; border:4px solid {INK}; border-radius:18px; background:#F3E3CF; text-align:center; font-size:90px; line-height:150px; }}
.photo i {{ position:absolute; left:0; right:0; bottom:-50px; font-style:normal; font-size:30px; line-height:1; color:{GR}; font-weight:500; }}
.outp {{ right:20px; top:860px; font-size:40px; color:#fff; background:{AC}; padding:12px 20px; border-radius:14px; }}
.feat {{ left:0; right:0; top:560px; text-align:center; font-size:40px; font-weight:500; color:{GR}; }}
.rule {{ left:0; right:0; top:1080px; text-align:center; font-size:76px; }}
.rev {{ left:0; right:0; top:1195px; text-align:center; font-size:50px; color:{GR}; text-decoration:line-through; }}
.rev b {{ color:#E5484D; }}
#cta .flood {{ position:absolute; inset:0; background:{INK}; }}
#cta > div:not(.flood) {{ left:0; right:0; text-align:center; color:#fff; }}
#cta .c0 {{ top:340px; }} #cta .c0 .sq {{ width:110px; height:110px; border-radius:22px; margin:0; }}
#cta .c1 {{ top:520px; font-size:150px; letter-spacing:-4px; }}
#cta .c2 {{ top:720px; font-size:50px; font-weight:500; color:#B9BFCA !important; }}
#cta .chips {{ top:830px; }}
#cta .chips span {{ display:inline-block; font-size:44px; padding:10px 30px; margin:0 8px; border:3px solid {AC}; border-radius:40px; color:#6FE3CD; }}
#cta .c3 {{ top:980px; left:330px !important; right:330px !important; font-size:62px; background:{AC}; padding:16px 0; border-radius:18px; }}
#cta .c4 {{ top:1120px; font-size:50px; font-weight:500; }}
"""
R.write(CSS, "SkillSetu — AI vs ML vs Deep Learning (ExplainFrame Studio concept sample)")
