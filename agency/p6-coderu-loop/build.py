"""P6 — CoderU "What is a loop?" (personalised, sent privately). python3 build.py -> index.html
Render: npx --yes hyperframes@0.8.162 render --fps=30 --quality=high --output=out/p6-coderu.mp4
Look: their site's deep navy #112337 + warm cream #EEEADD + white, with one playful accent (coral #FF6F59, yellow #FFC93C) for the
robot. Rounded Fredoka type, chunky block-code pieces (own design, Scratch-like but not copied). "CoderU" plain-text wordmark."""
import pathlib, sys
HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent)]
from script import LINES, BRAND  # noqa: E402
from frame import Reel, H       # noqa: E402

R = Reel(HERE, LINES, lead=.15, gap=.32, tail=1.3, maxc=32)
S, E, at, d = R.S, R.E, R.at, R.durs
NV, CR, CO, YE, TE = "#112337", "#EEEADD", "#FF6F59", "#FFC93C", "#2EC4B6"

R.clip("top", 0, S[5], f'<div class="top"><div class="wm">Coder<b>U</b></div><div class="tg">AI · Robotics · Coding</div></div>', track=1)

# the robot (shoulders at 100,235 / 300,235; arms drawn pointing UP, rotated into pose)
def arm(gid, x):
    return (f'<g id="{gid}"><rect x="{x-14}" y="5" width="28" height="235" rx="14" fill="{CR}" stroke="{NV}" stroke-width="8"/>'
            f'<circle cx="{x}" cy="18" r="30" fill="{YE}" stroke="{NV}" stroke-width="8"/></g>')
cnt = "".join(f'<tspan class="k k{n}" x="200" y="318">{n}</tspan>' for n in range(1, 11))
ROBOT = (f'<svg class="robot" viewBox="0 -30 400 520" width="400" height="520">'
         f'{arm("armL", 100)}{arm("armR", 300)}'
         f'<rect x="150" y="380" width="36" height="80" rx="14" fill="{NV}"/><rect x="214" y="380" width="36" height="80" rx="14" fill="{NV}"/>'
         f'<rect x="95" y="210" width="210" height="180" rx="38" fill="{CO}" stroke="{NV}" stroke-width="10"/>'
         f'<rect x="140" y="250" width="120" height="96" rx="18" fill="{NV}"/><text class="cnt" text-anchor="middle">{cnt}</text>'
         f'<rect x="120" y="60" width="160" height="140" rx="40" fill="#fff" stroke="{NV}" stroke-width="10"/>'
         f'<circle cx="112" cy="130" r="14" fill="{TE}" stroke="{NV}" stroke-width="6"/><circle cx="288" cy="130" r="14" fill="{TE}" stroke="{NV}" stroke-width="6"/>'
         f'<g id="eyes"><circle cx="168" cy="122" r="15" fill="{NV}"/><circle cx="232" cy="122" r="15" fill="{NV}"/></g>'
         f'<path d="M172 162 q28 22 56 0" stroke="{NV}" stroke-width="9" fill="none" stroke-linecap="round"/></svg>')
REST_L, REST_R = -158, 158

def blk(txt, cls="b"):
    return f'<div class="{cls}"><span>{txt}</span></div>'

stack = "".join(blk("👏 clap", f"b s s{k}") for k in range(10))
ring = ('<svg class="ring" viewBox="0 0 200 200" width="560" height="560"><circle cx="100" cy="100" r="88" fill="none" stroke="'
        + TE + '" stroke-width="7" stroke-dasharray="40 14" stroke-linecap="round"/><path d="M184 86 l4 26 l-24 -8 z" fill="' + TE + '"/></svg>')
R.scene("main", 0, 3, f'<div class="rb">{ROBOT}</div><div class="title">What is a <b>LOOP</b>?</div>'
        f'<div class="stack">{stack}</div><div class="silly">😵 10 lines!</div>'
        f'<div class="loop">{ring}<div class="rep"><div class="rh">repeat <b>10</b> times</div><div class="in">{blk("👏 clap")}</div><div class="rf"></div></div></div>'
        '<div class="again">again &amp; again 🔁</div>')
R.js(f"""
tl.set("#armL", {{rotation:{REST_L}, svgOrigin:"100 235"}}, 0).set("#armR", {{rotation:{REST_R}, svgOrigin:"300 235"}}, 0)
  .fromTo("#main .rb", {{y:80, opacity:0, scale:.8}}, {{y:0, opacity:1, scale:1, duration:.45, ease:"back.out(2)"}}, .02)
  .fromTo("#main .title", {{scale:.5, opacity:0}}, {{scale:1, opacity:1, duration:.4, ease:"back.out(2.4)"}}, .2)
  .to("#armR", {{rotation:40, duration:.35, ease:"back.out(2)"}}, .45)
  .to("#armR", {{rotation:70, duration:.22, yoyo:true, repeat:{int(d[0]/.5)}, ease:"sine.inOut"}}, .8)
  .to("#main .title b", {{color:"{CO}", scale:1.15, duration:.2, yoyo:true, repeat:1}}, {at(0, .3)})
  .to("#armR", {{rotation:{REST_R}, duration:.3}}, {S[1]})
  // L2: robot steps aside, ten clap blocks pile up
  .to("#main .title", {{opacity:0, y:-30, duration:.25}}, {S[1]})
  .to("#main .rb", {{x:-250, y:90, scale:.78, duration:.45, ease:"power3.inOut"}}, {S[1]})
  .fromTo("#main .s", {{y:-260, opacity:0}}, {{y:0, opacity:1, duration:.22, ease:"bounce.out", stagger:{d[1]*.62/10:.3f}}}, {S[1]+.2})
  .fromTo("#main .silly", {{scale:0, rotation:-12}}, {{scale:1, rotation:-6, duration:.3, ease:"back.out(3)"}}, {at(1, .82)})
  .to("#main .stack", {{rotation:3, duration:.12, yoyo:true, repeat:3, transformOrigin:"50% 100%"}}, {at(1, .82)})
  // L3: the pile collapses into ONE repeat block; robot claps 10 times
  .to("#main .silly", {{opacity:0, duration:.15}}, {S[2]})
  .to("#main .s", {{y:(i) => -i*86 + 140, opacity:0, scale:.8, duration:.35, ease:"power2.in", stagger:.02}}, {S[2]})
  .fromTo("#main .loop", {{scale:.4, opacity:0}}, {{scale:1, opacity:1, duration:.4, ease:"back.out(2)"}}, {S[2]+.35})
  .fromTo("#main .ring", {{opacity:0}}, {{opacity:0, duration:.01}}, {S[2]})
  .to("#armL", {{rotation:-8, duration:.25}}, {S[2]+.4}).to("#armR", {{rotation:8, duration:.25}}, {S[2]+.4})
""")
cl = S[2] + .7
step = max(.1, min(.14, (E[2] - cl - .1) / 20))
for k in range(10):
    t = cl + k * 2 * step
    R.js(f'tl.to("#armL", {{rotation:25, duration:{step:.3f}, ease:"power2.in"}}, {t:.3f}).to("#armR", {{rotation:-25, duration:{step:.3f}, ease:"power2.in"}}, {t:.3f})'
         f'.to("#armL", {{rotation:-8, duration:{step:.3f}}}, {t+step:.3f}).to("#armR", {{rotation:8, duration:{step:.3f}}}, {t+step:.3f})'
         f'.set("#main .k{k+1}", {{opacity:1}}, {t+step:.3f})' + (f'.set("#main .k{k}", {{opacity:0}}, {t+step:.3f})' if k else "") +
         f'.fromTo("#main .in .b", {{scale:1}}, {{scale:1.08, duration:{step:.3f}, yoyo:true, repeat:1}}, {t:.3f});\n')
R.js(f"""
tl.to("#armL", {{rotation:{REST_L}, duration:.3}}, {S[3]}).to("#armR", {{rotation:{REST_R}, duration:.3}}, {S[3]})
  .to("#main .ring", {{opacity:1, duration:.3}}, {S[3]})
  .fromTo("#main .ring", {{rotation:0}}, {{rotation:720, duration:{E[3]-S[3]:.2f}, ease:"none", transformOrigin:"50% 50%"}}, {S[3]})
  .fromTo("#main .again", {{y:30, opacity:0}}, {{y:0, opacity:1, duration:.3, ease:"back.out(2)"}}, {at(3, .35)})
  .to("#eyes", {{y:-6, duration:.2, yoyo:true, repeat:5}}, {S[3]});
""")

# L5: a mini game: the character moves every frame, driven by a forever loop
R.scene("game", 4, 4, '<div class="win"><div class="hud">⭐ SCORE <b>120</b></div><div class="hero">🤖</div><div class="coin c1">🪙</div>'
        '<div class="coin c2">🪙</div><div class="ground"></div><div class="fr">frame ' + "".join(f'<b class="f f{n}">{n}</b>' for n in range(1, 17)) + '</div></div>'
        f'<div class="code"><div class="rep"><div class="rh">forever 🔁</div><div class="in">{blk("➡️ move 10 steps")}{blk("🔄 next frame")}</div><div class="rf"></div></div></div>')
R.js(f"""
tl.fromTo("#game .win", {{scale:.85, opacity:0}}, {{scale:1, opacity:1, duration:.35, ease:"back.out(2)"}}, {S[4]})
  .fromTo("#game .code", {{y:60, opacity:0}}, {{y:0, opacity:1, duration:.35, ease:"back.out(2)"}}, {S[4]+.15})
  .fromTo("#game .hero", {{x:0}}, {{x:640, duration:{d[4]+.2:.2f}, ease:"steps(16)"}}, {S[4]+.3})
  .fromTo("#game .hero", {{y:0}}, {{y:-26, duration:.12, yoyo:true, repeat:{int((d[4]+.2)/.12)}}}, {S[4]+.3})
  .to("#game .c1", {{scale:0, duration:.15}}, {S[4]+.3+(d[4]+.2)*.33:.2f})
  .to("#game .c2", {{scale:0, duration:.15}}, {S[4]+.3+(d[4]+.2)*.72:.2f})
  .fromTo("#game .code .in .b", {{backgroundColor:"{CO}"}}, {{backgroundColor:"{YE}", duration:.12, yoyo:true, repeat:{int(d[4]/.24)}, stagger:.12}}, {S[4]+.3});
""")

for n in range(2, 17):
    t = S[4] + .3 + (d[4] + .2) * (n - 1) / 16
    R.js(f'tl.set("#game .f{n-1}", {{display:"none"}}, {t:.3f}).set("#game .f{n}", {{display:"inline"}}, {t:.3f});\n')

# L6 CTA: navy flood
R.scene("cta", 5, 5, '<div class="flood"></div><div class="c0">Kids learn live with</div><div class="c1">Coder<b>U</b></div>'
        '<div class="chips"><span>🤖 AI</span><span>⚙️ Robotics</span><span>💻 Coding</span></div>'
        f'<div class="c3">FOLLOW</div><div class="c4">{BRAND["handle"]}</div>')
R.js(f"""
tl.fromTo("#cta .flood", {{clipPath:"circle(0% at 50% 100%)"}}, {{clipPath:"circle(150% at 50% 100%)", duration:.6, ease:"power2.in"}}, {S[5]})
  .fromTo("#cta .c0", {{opacity:0}}, {{opacity:1, duration:.3}}, {S[5]+.35})
  .fromTo("#cta .c1", {{scale:.4, opacity:0, rotation:-8}}, {{scale:1, opacity:1, rotation:0, duration:.5, ease:"back.out(2.4)"}}, {S[5]+.4})
  .fromTo("#cta .chips span", {{y:40, opacity:0}}, {{y:0, opacity:1, duration:.3, ease:"back.out(2.4)", stagger:.15}}, {S[5]+.75})
  .fromTo("#cta .c3", {{scale:.4, opacity:0}}, {{scale:1, opacity:1, duration:.4, ease:"back.out(2.4)"}}, {at(5, .55)})
  .to("#cta .c3", {{scale:1.07, duration:.3, yoyo:true, repeat:5, ease:"sine.inOut"}}, {at(5, .55)+.45})
  .fromTo("#cta .c4", {{opacity:0, y:20}}, {{opacity:1, y:0, duration:.3}}, {at(5, .55)+.2});
""")

CSS = f"""
@font-face {{ font-family: FR; src: url(assets/fonts/fredoka-latin-700-normal.woff2); font-weight: 700; }}
@font-face {{ font-family: FR; src: url(assets/fonts/fredoka-latin-600-normal.woff2); font-weight: 600; }}
@font-face {{ font-family: FR; src: url(assets/fonts/fredoka-latin-500-normal.woff2); font-weight: 500; }}
body {{ background:{CR}; font-family: FR, 'Noto Color Emoji', sans-serif; color:{NV}; font-weight:700; }}
#root {{ background: radial-gradient(circle, rgba(17,35,55,.07) 3px, transparent 4px) 0 0 / 48px 48px, {CR}; }}
.top .wm {{ position:absolute; left:64px; top:146px; font-weight:700; font-size:64px; letter-spacing:-1px; }}
.top .wm b {{ display:inline-block; color:#fff; background:{CO}; border-radius:16px; padding:0 14px; margin-left:4px; transform:rotate(-6deg); }}
.top .tg {{ position:absolute; right:64px; top:168px; font-weight:600; font-size:28px; color:{CR}; background:{NV}; padding:8px 20px; border-radius:30px; }}
.cap p {{ position:absolute; bottom:{H-1390}px; left:70px; right:70px; margin:0 auto; width:fit-content; max-width:900px; text-align:center;
         background:{NV}; color:#fff; font-weight:600; font-size:52px; line-height:1.2; padding:16px 34px; border-radius:40px; }}
.hl {{ color:{YE}; }} .ok {{ color:{YE}; }}
#main .rb {{ position:absolute; left:340px; top:330px; width:400px; height:520px; transform-origin:50% 50%; }}
#main .cnt {{ font-family:FR; font-weight:700; font-size:72px; fill:{YE}; }}
#main .cnt .k {{ opacity:0; }}
#main .title {{ position:absolute; left:0; right:0; top:920px; text-align:center; font-size:104px; letter-spacing:-1px; }}
#main .title b {{ display:inline-block; color:{CO}; }}
.b {{ display:inline-block; position:relative; background:{CO}; color:#fff; font-weight:600; font-size:44px; padding:10px 30px 12px 26px; border-radius:14px;
     border:5px solid {NV}; box-shadow: 0 6px 0 {NV}; white-space:nowrap; }}
.b::before {{ content:""; position:absolute; left:30px; top:-5px; width:44px; height:12px; background:{CR}; border:5px solid {NV}; border-top:none; border-radius:0 0 10px 10px; }}
#main .stack {{ position:absolute; left:560px; top:320px; width:400px; }}
#main .s {{ display:block; width:290px; margin-bottom:4px; height:82px; }}
#main .silly {{ position:absolute; left:90px; top:930px; font-size:56px; background:#fff; border:5px solid {NV}; padding:10px 28px; border-radius:30px; }}
#main .loop {{ position:absolute; left:470px; top:420px; width:560px; height:560px; }}
#main .ring {{ position:absolute; left:0; top:0; }}
.rep {{ position:absolute; background:{YE}; border:5px solid {NV}; border-radius:20px; box-shadow: 0 7px 0 {NV}; }}
#main .rep {{ left:70px; top:150px; width:420px; height:260px; }}
.rep .rh {{ font-size:46px; padding:14px 26px; }} .rep .rh b {{ color:{CO}; font-size:56px; }}
.rep .in {{ position:absolute; left:46px; right:-5px; top:96px; background:{CR}; border:5px solid {NV}; border-right:none; border-radius:16px 0 0 16px; padding:14px 16px; }}
#main .rep .in {{ height:120px; }}
#main .again {{ position:absolute; left:470px; top:1010px; width:560px; text-align:center; font-size:54px; color:{NV}; }}
#game .win {{ position:absolute; left:64px; right:64px; top:300px; height:560px; background:linear-gradient({NV}, #1E3A5C); border-radius:34px; overflow:hidden;
             border:6px solid {NV}; box-shadow: 0 12px 0 rgba(17,35,55,.25); }}
#game .hud {{ position:absolute; left:30px; top:24px; font-size:40px; color:#fff; }} #game .hud b {{ color:{YE}; }}
#game .fr {{ position:absolute; right:30px; top:24px; font-size:36px; color:{TE}; }} #game .fr b {{ color:#fff; display:none; }} #game .fr .f1 {{ display:inline; }}
#game .hero {{ position:absolute; left:60px; top:330px; font-size:120px; }}
#game .coin {{ position:absolute; top:340px; font-size:70px; }} #game .c1 {{ left:330px; }} #game .c2 {{ left:620px; }}
#game .ground {{ position:absolute; left:0; right:0; bottom:0; height:80px; background: repeating-linear-gradient(90deg, {TE} 0 60px, #27A99D 60px 120px); }}
#game .code {{ position:absolute; left:64px; top:920px; width:620px; height:320px; }}
#game .rep {{ left:0; top:0; width:620px; height:300px; }}
#game .rep .in {{ height:170px; display:flex; flex-direction:column; gap:6px; align-items:flex-start; }}
#game .rep .in .b {{ font-size:38px; padding:6px 22px 8px; }}
#cta .flood {{ position:absolute; inset:0; background:{NV}; }}
#cta > div:not(.flood) {{ position:absolute; left:0; right:0; text-align:center; color:{CR}; }}
#cta .c0 {{ top:390px; font-size:50px; font-weight:500; }}
#cta .c1 {{ top:450px; font-size:190px; letter-spacing:-3px; color:#fff !important; }}
#cta .c1 b {{ display:inline-block; color:#fff; background:{CO}; border-radius:30px; padding:0 30px; margin-left:8px; transform:rotate(-6deg); }}
#cta .chips {{ top:740px; }}
#cta .chips span {{ display:inline-block; font-size:42px; background:{CR}; color:{NV}; padding:10px 26px; border-radius:30px; margin:0 8px; }}
#cta .c3 {{ top:880px; left:320px !important; right:320px !important; font-size:66px; background:{YE}; color:{NV} !important; padding:14px 0; border-radius:50px; box-shadow:0 8px 0 {CO}; }}
#cta .c4 {{ top:1050px; font-size:52px; }}
#cap6-1, #cap6-2 {{ display:none; }}
"""
R.write(CSS, "CoderU — What is a loop? (ExplainFrame Studio, private sample)")
