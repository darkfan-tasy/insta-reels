"""P7 — Xcellent Academy "'discuss about' wali galti" (personalised, sent privately). python3 build.py -> index.html
Render: npx --yes hyperframes@0.8.162 render --fps=30 --quality=high --output=out/p7-xcellent.mp4
Look (INTERIM, colours not yet checked on their Instagram; site was down 28 Dec): saffron #FF9933 + green #138808 accents with a red
heart, from their bio's flag + hearts. A classroom whiteboard in marker (Kalam), sticky-note captions. "Xcellent Academy" plain text.
When their real colours are known, change SA/GR/RD below and rebuild; nothing else depends on them."""
import pathlib, sys
HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent)]
from script import LINES, BRAND  # noqa: E402
from frame import Reel, H       # noqa: E402

R = Reel(HERE, LINES, lead=.2, gap=.45, tail=1.8, maxc=34)
S, E, at, d = R.S, R.E, R.at, R.durs
SA, SAD, GR, RD, BLU, INK, WALL = "#FF9933", "#E07A10", "#138808", "#D7263D", "#1F4FB5", "#22252B", "#F7F1E6"

R.clip("top", 0, S[5], '<div class="top"><div class="wm"><b>Xcellent</b> <i>Academy</i></div><div class="tg">Spoken English ❤️</div>'
       '<div class="tri"><span></span><span></span><span></span></div></div>', track=1)

scr = lambda cls: (f'<svg class="scr {cls}" viewBox="0 0 300 100" preserveAspectRatio="none"><path d="M5 60 L60 30 L90 70 L150 25 L190 72 L250 28 L295 62" '
                   f'pathLength="1"/></svg>')
check = '<svg class="tk" viewBox="0 0 100 100"><path d="M12 55 L40 82 L90 18" pathLength="1"/></svg>'
R.scene("board", 0, 4, '<div class="bd"><div class="tray"><i class="m1"></i><i class="m2"></i><i class="m3"></i></div>'
        '<div class="lbl">Galti #1 🤔</div>'
        f'<div class="ln a"><span class="w">Let\'s discuss <span class="ab">about{scr("s1")}</span> it</span></div>'
        '<div class="x x1">✗</div>'
        f'<div class="ln b"><span class="w">Let\'s discuss it.</span>{check}</div>'
        '<div class="lbl l2">Galti #2 🤔</div>'
        f'<div class="ln c"><span class="w">explain me</span></div><div class="x x2">✗</div>'
        f'<div class="ln e"><span class="w">explain <span class="to">to<i>^</i></span> me</span>{check}</div>'
        '<div class="er"></div>'
        '<div class="imp"><div class="sm">Chhoti galti…</div><div class="bg">BADA impression</div><div class="st">✨</div><div class="st s2">⭐</div>'
        '<div class="kid">😎</div></div></div>')
R.js(f"""
tl.fromTo("#board .bd", {{y:60, opacity:0}}, {{y:0, opacity:1, duration:.4, ease:"back.out(1.5)"}}, .02)
  .fromTo("#board .lbl:not(.l2)", {{opacity:0, x:-20}}, {{opacity:1, x:0, duration:.25}}, .2)
  .fromTo("#board .a .w", {{clipPath:"inset(0 100% 0 0)"}}, {{clipPath:"inset(0 0% 0 0)", duration:{d[0]*.45:.2f}, ease:"none"}}, .25)
  // L2: strike 'about'
  .fromTo("#board .s1 path", {{strokeDashoffset:1}}, {{strokeDashoffset:0, duration:.35, ease:"power1.inOut"}}, {at(1, .3)})
  .fromTo("#board .x1", {{scale:2.4, opacity:0, rotation:-20}}, {{scale:1, opacity:1, rotation:-6, duration:.3, ease:"back.out(2.5)"}}, {at(1, .5)})
  .to("#board .a .w", {{x:8, duration:.05, yoyo:true, repeat:3}}, {at(1, .5)})
  // L3: correct line
  .fromTo("#board .b .w", {{clipPath:"inset(0 100% 0 0)"}}, {{clipPath:"inset(0 0% 0 0)", duration:{d[2]*.55:.2f}, ease:"none"}}, {S[2]+.05})
  .fromTo("#board .b .tk path", {{strokeDashoffset:1}}, {{strokeDashoffset:0, duration:.3}}, {at(2, .7)})
  // L4: second pair
  .fromTo("#board .l2", {{opacity:0, x:-20}}, {{opacity:1, x:0, duration:.25}}, {S[3]})
  .fromTo("#board .c .w", {{clipPath:"inset(0 100% 0 0)"}}, {{clipPath:"inset(0 0% 0 0)", duration:.45, ease:"none"}}, {S[3]+.1})
  .fromTo("#board .x2", {{scale:2.4, opacity:0, rotation:-20}}, {{scale:1, opacity:1, rotation:-6, duration:.3, ease:"back.out(2.5)"}}, {at(3, .32)})
  .fromTo("#board .e .w", {{clipPath:"inset(0 100% 0 0)"}}, {{clipPath:"inset(0 0% 0 0)", duration:.6, ease:"none"}}, {at(3, .55)})
  .fromTo("#board .to", {{y:-60, opacity:0, scale:1.6}}, {{y:0, opacity:1, scale:1, duration:.35, ease:"back.out(2.5)"}}, {at(3, .72)})
  .fromTo("#board .e .tk path", {{strokeDashoffset:1}}, {{strokeDashoffset:0, duration:.3}}, {at(3, .85)})
  // L5: eraser wipes, big impression
  .fromTo("#board .er", {{x:-1100}}, {{x:1100, duration:.5, ease:"power1.inOut"}}, {S[4]-.15})
  .to("#board .ln, #board .x, #board .lbl", {{opacity:0, duration:.1}}, {S[4]+.05})
  .fromTo("#board .imp", {{opacity:0}}, {{opacity:1, duration:.01}}, {S[4]+.1})
  .fromTo("#board .sm", {{opacity:0, y:20}}, {{opacity:1, y:0, duration:.25}}, {S[4]+.1})
  .fromTo("#board .bg", {{scale:.3, opacity:0}}, {{scale:1, opacity:1, duration:.45, ease:"back.out(2.4)"}}, {at(4, .4)})
  .fromTo("#board .kid", {{scale:0, rotation:-30}}, {{scale:1, rotation:0, duration:.4, ease:"back.out(3)"}}, {at(4, .5)})
  .fromTo("#board .st", {{scale:0, rotation:-90}}, {{scale:1, rotation:0, duration:.4, ease:"back.out(3)", stagger:.12}}, {at(4, .55)});
""")

R.scene("cta", 5, 5, '<div class="flood"><span></span><span></span><span></span></div><div class="c0">Roz ek nayi seekh</div>'
        '<div class="c1"><b>Xcellent</b><br/><i>Academy</i></div><div class="heart">❤️</div>'
        f'<div class="c3">FOLLOW</div><div class="c4">{BRAND["handle"]}</div>')
R.js(f"""
tl.fromTo("#cta .flood span", {{scaleX:0}}, {{scaleX:1, duration:.4, ease:"power3.out", stagger:.1}}, {S[5]})
  .fromTo("#cta .c0", {{opacity:0, y:-20}}, {{opacity:1, y:0, duration:.3}}, {S[5]+.35})
  .fromTo("#cta .c1", {{scale:.5, opacity:0, rotation:-6}}, {{scale:1, opacity:1, rotation:-2, duration:.45, ease:"back.out(2.4)"}}, {S[5]+.4})
  .fromTo("#cta .heart", {{scale:0}}, {{scale:1, duration:.35, ease:"back.out(3)"}}, {S[5]+.7})
  .to("#cta .heart", {{scale:1.18, duration:.22, yoyo:true, repeat:9, ease:"sine.inOut"}}, {S[5]+1.05})
  .fromTo("#cta .c3", {{scale:.4, opacity:0}}, {{scale:1, opacity:1, duration:.4, ease:"back.out(2.4)"}}, {at(5, .5)})
  .fromTo("#cta .c4", {{opacity:0, y:20}}, {{opacity:1, y:0, duration:.3}}, {at(5, .5)+.2});
""")

CSS = f"""
@font-face {{ font-family: KL; src: url(assets/fonts/kalam-latin-700-normal.woff2); font-weight: 700; }}
@font-face {{ font-family: KL; src: url(assets/fonts/kalam-latin-400-normal.woff2); font-weight: 400; }}
body {{ background:{WALL}; font-family: KL, 'Noto Color Emoji', sans-serif; color:{INK}; font-weight:700; }}
#root {{ background: repeating-linear-gradient(90deg, rgba(0,0,0,.018) 0 3px, transparent 3px 90px), {WALL}; }}
.top .wm {{ position:absolute; left:64px; top:142px; font-size:60px; line-height:1; }}
.top .wm b {{ color:{SAD}; }} .top .wm i {{ font-style:normal; color:{GR}; }}
.top .tg {{ position:absolute; right:64px; top:156px; font-size:34px; color:{INK}; background:#fff; border:3px solid {INK}; border-radius:30px; padding:4px 20px 0; }}
.top .tri {{ position:absolute; left:66px; top:222px; width:330px; height:10px; display:flex; border-radius:5px; overflow:hidden; }}
.top .tri span {{ flex:1; }} .top .tri span:nth-child(1) {{ background:{SA}; }} .top .tri span:nth-child(2) {{ background:#fff; border:1px solid #ddd; }}
.top .tri span:nth-child(3) {{ background:{GR}; }}
.cap p {{ position:absolute; bottom:{H-1410}px; left:80px; right:80px; margin:0 auto; width:fit-content; max-width:880px; text-align:center;
         background:#FFE58A; color:{INK}; font-weight:700; font-size:50px; line-height:1.2; padding:18px 32px 10px; transform:rotate(-1deg);
         box-shadow: 6px 8px 0 rgba(0,0,0,.12); }}
.hl {{ color:{RD}; }} .ok {{ color:{GR}; }}
#board .bd {{ position:absolute; left:50px; right:50px; top:290px; height:900px; background:#fff; border:18px solid #C9CED6; border-radius:14px;
             box-shadow: inset 0 0 40px rgba(0,0,0,.06), 0 14px 0 #A9AFB9; overflow:hidden; }}
#board .tray {{ position:absolute; left:40px; bottom:14px; }}
#board .tray i {{ display:inline-block; width:90px; height:22px; border-radius:11px; margin-right:14px; }}
#board .m1 {{ background:{BLU}; }} #board .m2 {{ background:{RD}; }} #board .m3 {{ background:{GR}; }}
#board .lbl {{ position:absolute; left:46px; top:26px; font-size:44px; color:{SAD}; font-weight:700; }}
#board .l2 {{ top:446px; }}
#board .ln {{ position:absolute; left:46px; font-size:80px; line-height:1.15; white-space:nowrap; }}
#board .ln .w {{ display:inline-block; }}
#board .a {{ top:96px; color:{BLU}; }} #board .b {{ top:250px; color:{GR}; }}
#board .c {{ top:520px; color:{BLU}; }} #board .e {{ top:670px; color:{GR}; }}
#board .ab {{ position:relative; display:inline-block; }}
#board .scr {{ position:absolute; left:-10px; top:-6px; width:calc(100% + 20px); height:110%; overflow:visible; }}
#board .scr path {{ fill:none; stroke:{RD}; stroke-width:9; stroke-linecap:round; stroke-linejoin:round; stroke-dasharray:1; stroke-dashoffset:1; vector-effect:non-scaling-stroke; }}
#board .x {{ position:absolute; font-size:120px; color:{RD}; line-height:1; }}
#board .x1 {{ left:845px; top:92px; }} #board .x2 {{ left:500px; top:505px; }}
#board .tk {{ display:inline-block; width:96px; height:96px; vertical-align:middle; margin-left:24px; }}
#board .tk path {{ fill:none; stroke:{GR}; stroke-width:12; stroke-linecap:round; stroke-linejoin:round; stroke-dasharray:1; stroke-dashoffset:1; }}
#board .to {{ position:relative; display:inline-block; color:{SAD}; }}
#board .to i {{ position:absolute; left:18px; top:70px; font-style:normal; font-size:70px; color:{SAD}; }}
#board .er {{ position:absolute; left:0; top:0; width:900px; height:100%; background: linear-gradient(90deg, transparent, #fff 20%, #fff 80%, transparent); }}
#board .imp {{ position:absolute; inset:0; opacity:0; }}
#board .sm {{ position:absolute; left:0; right:0; top:120px; text-align:center; font-size:84px; color:{BLU}; }}
#board .bg {{ position:absolute; left:0; right:0; top:270px; text-align:center; font-size:132px; line-height:1.05; color:{RD}; }}
#board .kid {{ position:absolute; left:380px; top:500px; font-size:200px; }}
#board .st {{ position:absolute; left:140px; top:520px; font-size:110px; }} #board .s2 {{ left:690px; top:560px; }}
#cta .flood {{ position:absolute; inset:0; display:flex; flex-direction:column; }}
#cta .flood span {{ flex:1; transform-origin:0 50%; }}
#cta .flood span:nth-child(1) {{ background:{SA}; }} #cta .flood span:nth-child(2) {{ background:#fff; }} #cta .flood span:nth-child(3) {{ background:{GR}; }}
#cta > div:not(.flood) {{ position:absolute; left:0; right:0; text-align:center; }}
#cta .c0 {{ top:440px; font-size:66px; color:#fff; }}
#cta .c1 {{ top:675px; font-size:150px; line-height:.95; }} #cta .c1 b {{ color:{SAD}; }} #cta .c1 i {{ font-style:normal; color:{GR}; }}
#cta .heart {{ top:540px; font-size:90px; left:830px !important; right:auto !important; }}
#cta .c3 {{ top:1030px; left:320px !important; right:320px !important; font-size:70px; color:#fff; background:{RD}; padding:14px 0 4px; border-radius:50px; }}
#cta .c4 {{ top:1165px; font-size:56px; color:{INK}; }}
#cap6-1, #cap6-2 {{ display:none; }}
"""
R.write(CSS, "Xcellent Academy — 'discuss about' galti (ExplainFrame Studio, private sample)")
