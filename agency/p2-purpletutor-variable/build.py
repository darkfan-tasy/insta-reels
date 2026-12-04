"""P2 — PurpleTutor "What is a variable?" (personalised, sent privately). python3 build.py -> index.html
Render: npx --yes hyperframes@0.8.162 render --fps=30 --quality=high --output=out/p2-purpletutor.mp4
Look: purple/white, rounded friendly shapes (Fredoka, OFL), a kid character; "PurpleTutor" as plain text (no copied logo art)."""
import pathlib, sys
HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent)]
from script import LINES, BRAND  # noqa: E402
from frame import Reel, H       # noqa: E402

R = Reel(HERE, LINES, lead=.15, gap=.32, tail=1.3, maxc=62)
S, E, at, d = R.S, R.E, R.at, R.durs
P, P2, INK, BG, Y, PK, G, SK = "#6C3CE1", "#8E63F0", "#2A1B5C", "#F4EEFF", "#FFC83D", "#FF6FA8", "#22B573", "#F2B48C"
STK = f'stroke="{INK}" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"'

def kid(kid_id, x, y, s=1.0, wave=False):
    """kid with a laptop; feet/laptop base at (x, y). id on an untransformed outer <g>."""
    arm = (f'<g class="arm"><path d="M70 -190 Q120 -250 110 -310" fill="none" {STK} stroke-width="26"/>'
           f'<path d="M70 -190 Q120 -250 110 -310" fill="none" stroke="{SK}" stroke-width="13" stroke-linecap="round"/></g>') if wave else ""
    return (f'<g id="{kid_id}"><g transform="translate({x},{y}) scale({s})">'
            f'<path d="M-90 -40 Q-90 -200 0 -200 Q90 -200 90 -40 Z" fill="{P}" {STK}/>'          # body / t-shirt
            f'<circle cx="0" cy="-270" r="78" fill="{SK}" {STK}/>'                                   # head
            f'<path d="M-80 -282 Q-84 -360 -10 -356 Q60 -366 80 -300 Q40 -330 -20 -318 Q-50 -312 -80 -282 Z" fill="{INK}"/>'
            f'<circle cx="-26" cy="-270" r="8" fill="{INK}"/><circle cx="26" cy="-270" r="8" fill="{INK}"/>'
            f'<circle cx="-46" cy="-246" r="10" fill="{PK}" opacity=".6"/><circle cx="46" cy="-246" r="10" fill="{PK}" opacity=".6"/>'
            f'<path class="smile" d="M-22 -236 Q0 -218 22 -236" fill="none" {STK}/>'
            f'{arm}'
            f'<rect x="-130" y="-120" width="260" height="150" rx="18" fill="#DCD3F7" {STK}/>'       # laptop lid (back view)
            f'<circle cx="0" cy="-45" r="20" fill="{P}"/>'
            f'<rect x="-160" y="26" width="320" height="22" rx="11" fill="{INK}"/></g></g>')

def lunchbox(inner=""):
    return (f'<g id="lb"><rect x="330" y="560" width="420" height="80" rx="40" fill="none" {STK} stroke-width="16"/>'
            f'<rect x="250" y="620" width="580" height="420" rx="70" fill="{P}" {STK}/>'
            f'<rect x="300" y="680" width="480" height="230" rx="40" fill="#fff" {STK}/>'                  # window
            f'{inner}'
            f'<g id="stk"><rect x="380" y="935" width="320" height="84" rx="24" fill="{Y}" {STK}/>'
            f'<text x="540" y="993" text-anchor="middle" class="fr" font-size="52" fill="{INK}">snack</text></g></g>')

R.clip("chrome", 0, S[6], f'<div class="wm"><span class="dot"></span>PurpleTutor</div><div class="age">Kids coding · 6-15</div>', track=1)

# L1 hook: kid + the word
R.scene("hook", 0, 0, '<div class="k0">Your kid\'s first coding word</div><div class="k1"><span>variable</span></div>'
        '<div class="q">?</div>' + f'<svg class="full" viewBox="0 0 1080 1920">{kid("kid1", 540, 1120, 1.05)}</svg>')
R.js(f"""
tl.fromTo("#hook .k0", {{opacity:0, y:20}}, {{opacity:1, y:0, duration:.35}}, .05)
  .fromTo("#hook .k1", {{scale:.4, opacity:0, rotation:-6}}, {{scale:1, opacity:1, rotation:-3, duration:.45, ease:"back.out(2.6)"}}, {at(0, .45)})
  .fromTo("#kid1", {{y:300}}, {{y:0, duration:.5, ease:"back.out(1.6)"}}, .1)
  .fromTo("#hook .q", {{scale:0, rotation:-30}}, {{scale:1, rotation:10, duration:.4, ease:"back.out(3)"}}, {at(0, .72)})
  .to("#hook .q", {{rotation:-10, duration:.2, yoyo:true, repeat:3}}, {at(0, .72)+.4})
  .to("#kid1 .smile", {{attr:{{d:"M-26 -238 Q0 -206 26 -238"}}, duration:.2}}, {at(0, .5)});
""")

# L2-L3 lunch box: name sticker, contents swap
inner = ('<text id="sw" x="540" y="850" text-anchor="middle" font-size="150">🥪</text>'
         '<text id="ap" x="540" y="850" text-anchor="middle" font-size="150">🍎</text>')
R.scene("box", 1, 2, f'<div class="day d1">TODAY</div><div class="day d2">TOMORROW</div>'
        f'<svg class="full" viewBox="0 0 1080 1920">{lunchbox(inner)}'
        f'<g id="lab-n"><path d="M860 980 L740 980" {STK} fill="none"/><rect x="860" y="950" width="160" height="62" rx="31" fill="{G}" {STK}/>'
        f'<text x="940" y="993" text-anchor="middle" class="fr" font-size="36" fill="#fff">name</text></g>'
        f'<g id="lab-v"><path d="M860 790 L700 790" {STK} fill="none"/><rect x="860" y="760" width="160" height="62" rx="31" fill="{PK}" {STK}/>'
        f'<text x="940" y="803" text-anchor="middle" class="fr" font-size="36" fill="#fff">value</text></g></svg>')
sw_in, swap = at(2, .12), at(2, .42)
R.js(f"""
tl.fromTo("#lb", {{y:-900}}, {{y:0, duration:.6, ease:"bounce.out"}}, {S[1]})
  .fromTo("#stk", {{scale:2.2, opacity:0, rotation:-25, transformOrigin:"50% 50%"}}, {{scale:1, opacity:1, rotation:-4, duration:.35, ease:"back.out(2.4)"}}, {at(1, .62)})
  .fromTo("#sw", {{opacity:0, y:-60}}, {{opacity:0, y:-60, duration:.01}}, {S[1]})
  .fromTo("#ap", {{opacity:0, y:-60}}, {{opacity:0, y:-60, duration:.01}}, {S[1]})
  .fromTo("#box .d1", {{opacity:0, x:-40}}, {{opacity:1, x:0, duration:.3}}, {sw_in})
  .to("#sw", {{opacity:1, y:0, duration:.4, ease:"bounce.out"}}, {sw_in})
  .to("#box .d1", {{opacity:0, duration:.2}}, {swap})
  .fromTo("#box .d2", {{opacity:0, x:40}}, {{opacity:1, x:0, duration:.3}}, {swap})
  .to("#sw", {{y:-420, x:300, rotation:40, opacity:0, duration:.5, ease:"power2.in"}}, {swap})
  .to("#ap", {{opacity:1, y:0, duration:.45, ease:"bounce.out"}}, {swap+.3})
  .fromTo("#lab-n", {{opacity:0, x:40}}, {{opacity:1, x:0, duration:.3, ease:"back.out(2)"}}, {at(2, .72)})
  .fromTo("#lab-v", {{opacity:0, x:40}}, {{opacity:1, x:0, duration:.3, ease:"back.out(2)"}}, {at(2, .84)})
  .to("#lb", {{rotation:3, transformOrigin:"50% 100%", duration:.15, yoyo:true, repeat:3}}, {swap+.3});
""")

# L4 code: snack = "apple"; name stays, value changes
R.scene("code", 3, 3, '<div class="ed"><div class="bar"><i></i><i></i><i></i><span>lunch.py</span></div>'
        '<div class="ln"><span class="n">snack</span> <span class="op">=</span> <span class="v">"<span class="vt">apple</span>"</span><span class="cur"></span></div>'
        '<div class="tags"><div class="t1">🔒 name stays</div><div class="t2">🔄 value can change</div></div></div>'
        '<div class="mini">🍱 <b>snack</b> → 🍎</div>')
vals = ["apple", "mango", "dosa", "apple"]
R.js(f"""
tl.fromTo("#code .ed", {{y:80, opacity:0}}, {{y:0, opacity:1, duration:.4, ease:"back.out(1.6)"}}, {S[3]})
  .fromTo("#code .n", {{opacity:0}}, {{opacity:1, duration:.05}}, {at(3, .12)})
  .fromTo("#code .op", {{opacity:0}}, {{opacity:1, duration:.05}}, {at(3, .2)})
  .fromTo("#code .v", {{opacity:0}}, {{opacity:1, duration:.05}}, {at(3, .3)})
  .fromTo("#code .cur", {{opacity:1}}, {{opacity:0, duration:.25, yoyo:true, repeat:9}}, {S[3]})
  .fromTo("#code .t1", {{scale:0}}, {{scale:1, duration:.35, ease:"back.out(2.6)"}}, {at(3, .52)})
  .to("#code .n", {{backgroundColor:"{G}", color:"#fff", duration:.2}}, {at(3, .52)})
  .fromTo("#code .t2", {{scale:0}}, {{scale:1, duration:.35, ease:"back.out(2.6)"}}, {at(3, .72)})
  .to("#code .v", {{backgroundColor:"{PK}", color:"#fff", duration:.2}}, {at(3, .72)})
  .fromTo("#code .mini", {{opacity:0, y:20}}, {{opacity:1, y:0, duration:.3}}, {at(3, .3)});
""")
for k, v in enumerate(vals[1:]):
    R.js(f'tl.set("#code .vt", {{textContent:"{v}"}}, {at(3, .8) + k * .35:.2f});\n')

# L5 vari-able
R.scene("vary", 4, 4, '<div class="w"><span class="a">vari</span><span class="b">able</span></div>'
        '<div class="m"><span class="a2">vary</span> + <span class="b2">able</span></div><div class="res">= it can <b>vary!</b> 🔄</div>')
R.js(f"""
tl.fromTo("#vary .w", {{scale:.5, opacity:0}}, {{scale:1, opacity:1, duration:.4, ease:"back.out(2.4)"}}, {S[4]})
  .to("#vary .a", {{x:-30, duration:.3, ease:"power2.out"}}, {at(4, .4)})
  .to("#vary .b", {{x:30, duration:.3, ease:"power2.out"}}, {at(4, .4)})
  .fromTo("#vary .m", {{opacity:0, y:-20}}, {{opacity:1, y:0, duration:.3}}, {at(4, .45)})
  .fromTo("#vary .res", {{scale:0, rotation:-8}}, {{scale:1, rotation:-2, duration:.4, ease:"back.out(2.6)"}}, {at(4, .7)});
""")

# L6 game HUD
plat = "".join(f'<rect x="{x}" y="{y}" width="200" height="34" rx="17" fill="{G}" {STK} stroke-width="5"/>' for x, y in ((120, 520), (420, 420), (720, 330)))
R.scene("game", 5, 5, '<div class="scr"><div class="hud"><div class="h1">SCORE <b class="sc">120</b></div>'
        '<div class="h2">LIVES <b><span class="hz">♥</span><span class="hz">♥</span><span class="hz h3">♥</span></b></div><div class="h4">LEVEL <b class="lv">3</b></div></div>'
        f'<svg class="gsvg" viewBox="0 0 1000 640" width="900" height="576">{plat}'
        f'<g id="hero"><g transform="translate(220,520)"><rect x="-34" y="-80" width="68" height="80" rx="22" fill="{Y}" {STK} stroke-width="5"/>'
        f'<circle cx="-12" cy="-52" r="7" fill="{INK}"/><circle cx="12" cy="-52" r="7" fill="{INK}"/></g></g>'
        f'<g id="coin"><circle cx="820" cy="270" r="26" fill="{Y}" {STK} stroke-width="5"/></g></svg></div>'
        '<div class="vars"><span>score = 150</span><span>lives = 3</span><span>level = 3</span></div>')
R.js(f"""
tl.fromTo("#game .scr", {{y:100, opacity:0}}, {{y:0, opacity:1, duration:.4, ease:"back.out(1.6)"}}, {S[5]})
  .fromTo("#hero", {{x:0, y:0}}, {{x:300, y:-100, duration:.5, ease:"power1.inOut"}}, {S[5]+.4})
  .to("#hero", {{x:600, y:-190, duration:.5, ease:"power1.inOut"}}, {S[5]+1.0})
  .to("#coin", {{opacity:0, scale:2, transformOrigin:"50% 50%", duration:.3}}, {S[5]+1.45})
  .fromTo("#game .vars span", {{scale:0}}, {{scale:1, duration:.3, ease:"back.out(2.4)", stagger:.35}}, {at(5, .45)})
  .fromTo("#game .h1", {{scale:1}}, {{scale:1.15, duration:.18, yoyo:true, repeat:1}}, {at(5, .45)})
  .fromTo("#game .h3", {{opacity:1}}, {{opacity:.2, duration:.15, yoyo:true, repeat:3}}, {at(5, .62)})
  .fromTo("#game .h4", {{scale:1}}, {{scale:1.15, duration:.18, yoyo:true, repeat:1}}, {at(5, .82)});
""")
R.js(f'tl.set("#game .sc", {{textContent:"150"}}, {S[5]+1.45:.2f});\n')

# L7 CTA
R.scene("cta", 6, 6, '<div class="flood"></div><div class="c1">PurpleTutor</div><div class="c2">Live coding classes<br/>for ages <b>6–15</b></div>'
        f'<svg class="full" viewBox="0 0 1080 1920">{kid("kid2", 540, 1150, .7, wave=True)}</svg>'
        f'<div class="c3">FOLLOW</div><div class="c4">{BRAND["handle"]}</div>')
R.js(f"""
tl.fromTo("#cta .flood", {{clipPath:"circle(0% at 50% 50%)"}}, {{clipPath:"circle(120% at 50% 50%)", duration:.6, ease:"power2.in"}}, {S[6]})
  .fromTo("#cta .c1", {{scale:.5, opacity:0}}, {{scale:1, opacity:1, duration:.45, ease:"back.out(2.4)"}}, {S[6]+.3})
  .fromTo("#cta .c2", {{opacity:0, y:20}}, {{opacity:1, y:0, duration:.3}}, {S[6]+.5})
  .fromTo("#kid2", {{y:120, opacity:0}}, {{y:0, opacity:1, duration:.5, ease:"back.out(1.6)"}}, {S[6]+.4})
  .fromTo("#kid2 .arm", {{rotation:0}}, {{rotation:-18, transformOrigin:"0% 100%", duration:.25, yoyo:true, repeat:9}}, {S[6]+.8})
  .fromTo("#cta .c3", {{scale:.4, opacity:0}}, {{scale:1, opacity:1, duration:.4, ease:"back.out(2.4)"}}, {at(6, .6)})
  .to("#cta .c3", {{scale:1.07, duration:.3, yoyo:true, repeat:4, ease:"sine.inOut"}}, {at(6, .6)+.45})
  .fromTo("#cta .c4", {{opacity:0, y:20}}, {{opacity:1, y:0, duration:.3}}, {at(6, .6)+.2});
""")

CSS = f"""
@font-face {{ font-family: FR; src: url(assets/fonts/fredoka-latin-700-normal.woff2); font-weight: 700; }}
@font-face {{ font-family: FR; src: url(assets/fonts/fredoka-latin-600-normal.woff2); font-weight: 600; }}
@font-face {{ font-family: FR; src: url(assets/fonts/fredoka-latin-500-normal.woff2); font-weight: 500; }}
body {{ font-family: FR, 'Noto Color Emoji', sans-serif; color:{INK}; font-weight:600; }}
#root {{ background: radial-gradient(circle at 15% 20%, #E7DCFF 0, transparent 40%), radial-gradient(circle at 90% 75%, #FFE3F0 0, transparent 40%), {BG}; }}
.fr {{ font-family: FR; font-weight:700; }}
text {{ font-family: FR, 'Noto Color Emoji'; }}
.mono {{ font-family: 'DejaVu Sans Mono', monospace; }}
#chrome .wm {{ position:absolute; left:64px; top:170px; font-weight:700; font-size:46px; color:#fff; background:{P}; padding:10px 30px 10px 20px; border-radius:40px; border:5px solid {INK}; }}
#chrome .dot {{ display:inline-block; width:30px; height:30px; border-radius:50%; background:{Y}; border:4px solid {INK}; margin-right:12px; vertical-align:-3px; }}
#chrome .age {{ position:absolute; right:64px; top:186px; font-weight:600; font-size:32px; color:{P}; }}
.cap p {{ position:absolute; bottom:{H-1360}px; left:64px; right:64px; margin:0 auto; width:fit-content; max-width:900px; text-align:center;
         background:#fff; color:{INK}; font-weight:700; font-size:54px; line-height:1.2; padding:16px 32px; border-radius:40px; border:6px solid {INK}; }}
.hl {{ color:{P}; }} .ok {{ color:{P}; }}
#hook .k0 {{ position:absolute; left:0; right:0; top:330px; text-align:center; font-weight:600; font-size:56px; }}
#hook .k1 {{ position:absolute; left:0; right:0; top:440px; text-align:center; }}
#hook .k1 span {{ display:inline-block; font-weight:700; font-size:170px; color:#fff; background:{P}; padding:0 50px 16px; border-radius:60px; border:8px solid {INK}; box-shadow:0 16px 0 {INK}; }}
#hook .q {{ position:absolute; right:110px; top:690px; width:150px; height:150px; border-radius:50%; background:{Y}; border:7px solid {INK};
           font-weight:700; font-size:110px; text-align:center; line-height:140px; }}
#box .day {{ position:absolute; left:0; right:0; top:390px; text-align:center; }}
#box .day {{ font-weight:700; font-size:60px; }}
#box .d1 {{ color:{G}; }} #box .d2 {{ color:{PK}; }}
#code .ed {{ position:absolute; left:64px; right:64px; top:420px; background:#1E1440; border-radius:40px; border:7px solid {INK}; box-shadow:0 16px 0 {INK}; padding:0 0 40px; overflow:hidden; }}
#code .bar {{ background:#2F2260; padding:20px 28px; }}
#code .bar i {{ display:inline-block; width:22px; height:22px; border-radius:50%; background:{PK}; margin-right:10px; }}
#code .bar i:nth-child(2) {{ background:{Y}; }} #code .bar i:nth-child(3) {{ background:{G}; }}
#code .bar span {{ color:#B9A8F5; font-size:32px; margin-left:20px; vertical-align:3px; }}
#code .ln {{ font-family:'DejaVu Sans Mono', monospace; font-weight:700; font-size:76px; color:#fff; padding:56px 50px 20px; white-space:nowrap; }}
#code .n, #code .v {{ padding:2px 10px; border-radius:16px; }}
#code .n {{ color:#9EE6FF; }} #code .op {{ color:{Y}; }} #code .v {{ color:#B8F28E; }}
#code .cur {{ display:inline-block; width:8px; height:76px; background:#fff; vertical-align:-10px; margin-left:8px; }}
#code .tags {{ display:flex; gap:24px; padding:20px 50px 0; }}
#code .tags div {{ font-weight:700; font-size:42px; color:#fff; padding:12px 28px; border-radius:36px; border:5px solid #fff; }}
#code .t1 {{ background:{G}; }} #code .t2 {{ background:{PK}; }}
#code .mini {{ position:absolute; left:0; right:0; top:960px; text-align:center; font-size:64px; font-weight:600; }}
#vary .w {{ position:absolute; left:0; right:0; top:470px; text-align:center; font-weight:700; font-size:190px; }}
#vary .w span {{ display:inline-block; padding:0 20px; border-radius:40px; border:8px solid {INK}; }}
#vary .a {{ background:{Y}; }} #vary .b {{ background:#fff; color:{P}; }}
#vary .m {{ position:absolute; left:0; right:0; top:760px; text-align:center; font-size:64px; font-weight:600; }}
#vary .m span {{ font-weight:700; }} #vary .a2 {{ color:#C79100; }} #vary .b2 {{ color:{P}; }}
#vary .res {{ position:absolute; left:140px; right:140px; top:900px; text-align:center; font-weight:700; font-size:80px; color:#fff; background:{P}; padding:20px; border-radius:60px; border:7px solid {INK}; box-shadow:0 14px 0 {INK}; }}
#vary .res b {{ color:{Y}; }}
#game .scr {{ position:absolute; left:64px; right:64px; top:330px; height:720px; background:#2F2260; border-radius:44px; border:7px solid {INK}; box-shadow:0 16px 0 {INK}; overflow:hidden; }}
#game .hud {{ display:flex; justify-content:space-between; padding:24px 34px; font-weight:700; font-size:40px; color:#B9A8F5; }}
#game .hud b {{ color:#fff; font-size:50px; margin-left:8px; display:inline-block; }}
#game .hud > div {{ display:inline-block; }}
#game .hz {{ color:{PK}; display:inline-block; }}
#game .gsvg {{ position:absolute; left:20px; top:110px; }}
#game .vars {{ position:absolute; left:0; right:0; top:1090px; text-align:center; }}
#game .vars span {{ display:inline-block; font-family:'DejaVu Sans Mono', monospace; font-weight:700; font-size:36px; color:#fff; background:{P}; padding:10px 20px; border-radius:24px; margin:0 6px; border:4px solid {INK}; }}
#cta .flood {{ position:absolute; inset:0; background:{P}; }}
#cta > div:not(.flood) {{ position:absolute; left:0; right:0; text-align:center; }}
#cta .c1 {{ top:300px; font-weight:700; font-size:140px; color:#fff; }}
#cta .c2 {{ top:490px; font-weight:600; font-size:58px; color:#E7DCFF; line-height:1.2; }}
#cta .c2 b {{ color:{Y}; }}
#cta .c3 {{ top:680px; left:330px !important; right:330px !important; font-weight:700; font-size:64px; color:{INK}; background:{Y}; padding:16px 0; border-radius:60px; border:7px solid {INK}; }}
#cta .c4 {{ top:810px; font-weight:700; font-size:52px; color:#fff; }}
"""
R.write(CSS, "PurpleTutor — What is a variable? (ExplainFrame Studio, private sample)")
