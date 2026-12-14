"""S6 — Botbuddy Labs "How does a robot 'see'? (sensors)" (CONCEPT SAMPLE, made-up brand). python3 build.py -> index.html
Render: npx --yes hyperframes@0.8.162 render --fps=30 --quality=high --output=out/s6-botbuddy.mp4
Look: colourful character — a cute robot "Bolt", sky blue / yellow / orange, thick outlines; Fredoka (OFL)."""
import math, pathlib, sys
HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent)]
from script import LINES, BRAND  # noqa: E402
from frame import Reel, H       # noqa: E402

R = Reel(HERE, LINES, lead=.15, gap=.30, tail=1.3, maxc=40)
S, E, at = R.S, R.E, R.at
INK, BL, BL2, Y, OR, GR, PK, BG, SCR = "#17304D", "#3AA0FF", "#9AD2FF", "#FFC83D", "#FF7A45", "#2FBF71", "#FF6FA8", "#E8F6FF", "#0E2236"
K = f'stroke="{INK}" stroke-width="8" stroke-linejoin="round" stroke-linecap="round"'


def bolt(bid, x, y, s=1.0, chest=""):
    """Bolt the robot, wheels at (x, y). Eyes are .eye rects (blink with scaleY), arm .armR waves."""
    return (f'<g id="{bid}"><g transform="translate({x},{y}) scale({s})">'
            f'<path d="M0 -470 L0 -520" {K}/><circle class="ant" cx="0" cy="-532" r="18" fill="{OR}" {K}/>'
            f'<rect x="-150" y="-470" width="300" height="210" rx="56" fill="{BL}" {K}/>'
            f'<rect x="-112" y="-436" width="224" height="142" rx="40" fill="{SCR}"/>'
            f'<rect class="eye" x="-74" y="-400" width="44" height="64" rx="22" fill="#5CF2FF"/>'
            f'<rect class="eye" x="30" y="-400" width="44" height="64" rx="22" fill="#5CF2FF"/>'
            f'<path class="mouth" d="M-30 -318 Q0 -300 30 -318" fill="none" stroke="#5CF2FF" stroke-width="8" stroke-linecap="round"/>'
            f'<rect x="-170" y="-400" width="26" height="70" rx="12" fill="{Y}" {K}/><rect x="144" y="-400" width="26" height="70" rx="12" fill="{Y}" {K}/>'
            f'<rect x="-120" y="-250" width="240" height="200" rx="40" fill="{BL}" {K}/>'
            f'<rect x="-82" y="-222" width="164" height="110" rx="20" fill="{SCR}"/>{chest}'
            f'<path d="M-120 -200 Q-190 -170 -190 -100" fill="none" {K} stroke-width="22"/>'
            f'<path d="M-120 -200 Q-190 -170 -190 -100" fill="none" stroke="{BL2}" stroke-width="10" stroke-linecap="round"/>'
            f'<g class="armR"><path d="M120 -200 Q190 -170 190 -100" fill="none" {K} stroke-width="22"/>'
            f'<path d="M120 -200 Q190 -170 190 -100" fill="none" stroke="{BL2}" stroke-width="10" stroke-linecap="round"/></g>'
            f'<circle cx="-70" cy="-26" r="34" fill="{INK}"/><circle cx="70" cy="-26" r="34" fill="{INK}"/>'
            f'<circle cx="-70" cy="-26" r="12" fill="{Y}"/><circle cx="70" cy="-26" r="12" fill="{Y}"/></g></g>')


def blink(sel, t):
    return f'  .to("{sel} .eye", {{scaleY:.1, transformOrigin:"50% 50%", duration:.08, yoyo:true, repeat:1}}, {t:.2f})\n'


R.clip("chrome", 0, S[8], '<div class="wm"><span class="lg">⚙</span>Botbuddy <b>Labs</b></div><div class="age">Robotics · 8–14</div>', track=1)

# L1 how does a robot see?
R.scene("hook", 0, 0, f'<svg class="full" viewBox="0 0 1080 1920">{bolt("b1", 540, 1180, 1.25)}</svg><div class="q">?</div>'
        '<div class="ttl">How does a robot <b>see</b>?</div>')
R.js("tl" + f'.fromTo("#b1", {{y:500}}, {{y:0, duration:.55, ease:"back.out(1.5)"}}, .05)\n'
     f'  .fromTo("#hook .ttl", {{opacity:0, y:-20}}, {{opacity:1, y:0, duration:.35}}, .2)\n'
     f'  .to("#b1 .eye", {{opacity:.15, duration:.2}}, {at(0, .1)})\n'
     + blink("#b1", at(0, .4)) + blink("#b1", at(0, .6)) +
     f'  .fromTo("#hook .q", {{scale:0, rotation:-25}}, {{scale:1, rotation:10, duration:.4, ease:"back.out(3)"}}, {at(0, .55)})\n'
     f'  .to("#hook .q", {{rotation:-10, duration:.22, yoyo:true, repeat:3}}, {at(0, .55) + .4});\n')

# L2 three sensors
cards = [("🔊", "Ultrasonic", BL, -10), ("🔦", "Infrared", OR, 0), ("📷", "Camera", PK, 10)]
R.scene("sens", 1, 1, '<div class="sw">With <b>sensors!</b></div>' + "".join(
    f'<div class="card c{k}" style="background:{c}"><span>{e}</span><i>{n}</i></div>' for k, (e, n, c, _) in enumerate(cards)))
R.js(f'tl.fromTo("#sens .sw", {{scale:.4, opacity:0}}, {{scale:1, opacity:1, duration:.35, ease:"back.out(2.5)"}}, {S[1]})\n' +
     "".join(f'  .fromTo("#sens .c{k}", {{y:500, rotation:0, opacity:0}}, {{y:0, rotation:{r}, opacity:1, duration:.4, ease:"back.out(1.8)"}}, {at(1, .35 + .15 * k)})\n'
             for k, (_, _, _, r) in enumerate(cards)) + ";\n")

# L3-L4 ultrasonic: rings to the wall and back; bat does the same
rings = "".join(f'<path class="rg r{k}" d="M0 -90 Q60 0 0 90" fill="none" stroke="{BL}" stroke-width="12" stroke-linecap="round"/>' for k in range(3))
echo = "".join(f'<path class="ec e{k}" d="M0 -90 Q-60 0 0 90" fill="none" stroke="{OR}" stroke-width="12" stroke-linecap="round"/>' for k in range(3))
R.scene("ultra", 2, 3, f'<svg class="full" viewBox="0 0 1080 1920">'
        f'<rect x="880" y="560" width="160" height="640" fill="#C9A27A" {K}/>'
        + "".join(f'<path d="M880 {y} L1040 {y}" {K} stroke-width="5"/>' for y in range(640, 1200, 80)) +
        f'{bolt("b2", 260, 1200, .8)}<g id="wv" transform="translate(400,880)">{rings}{echo}</g></svg>'
        '<div class="hd">🔊 Ultrasonic</div><div class="note">too high for us to hear</div>'
        '<div class="tm"><span>echo time</span><b>0.002 s</b></div><div class="close">CLOSE!</div><div class="bat">🦇<i>bats do it too!</i></div>')
u0, u1 = S[2], S[3]
R.js(f'tl.fromTo("#b2", {{x:-400}}, {{x:0, duration:.5, ease:"power2.out"}}, {u0})\n'
     f'  .fromTo("#ultra .hd", {{opacity:0, y:-20}}, {{opacity:1, y:0, duration:.3}}, {u0 + .1})\n'
     f'  .fromTo("#ultra .note", {{opacity:0}}, {{opacity:1, duration:.3}}, {at(2, .3)})\n' +
     "".join(f'  .fromTo("#ultra .r{k}", {{x:0, opacity:0}}, {{keyframes:[{{opacity:1, duration:.05}}, {{x:450, duration:.7, ease:"none"}}, {{opacity:0, duration:.05}}]}}, {at(2, .2) + k * .9 + .0:.2f})\n'
             f'  .fromTo("#ultra .e{k}", {{x:460, opacity:0}}, {{keyframes:[{{opacity:1, duration:.05}}, {{x:10, duration:.7, ease:"none"}}, {{opacity:0, duration:.05}}]}}, {at(2, .2) + k * .9 + .75:.2f})\n'
             for k in range(3)) +
     f'  .fromTo("#ultra .tm", {{opacity:0, scale:.6}}, {{opacity:1, scale:1, duration:.3, ease:"back.out(2.4)"}}, {u1 + .1})\n'
     f'  .fromTo("#ultra .close", {{opacity:0, scale:.3, rotation:-10}}, {{opacity:1, scale:1, rotation:-5, duration:.35, ease:"back.out(3)"}}, {at(3, .4)})\n'
     f'  .fromTo("#ultra .bat", {{opacity:0, x:-200}}, {{opacity:1, x:0, duration:.45, ease:"back.out(1.6)"}}, {at(3, .62)})\n'
     f'  .to("#ultra .bat", {{y:-20, duration:.2, yoyo:true, repeat:5}}, {at(3, .62) + .45});\n')

# L5 infrared: beams on white bounce, on black vanish;  L6 top view line following
beams = (f'<g id="bw"><path d="M380 700 L380 1000" stroke="{OR}" stroke-width="14" stroke-dasharray="20 14"/>'
         f'<path d="M420 1000 L420 700" stroke="{OR}" stroke-width="14" stroke-dasharray="20 14" class="up"/></g>'
         f'<g id="bb"><path d="M700 700 L700 1000" stroke="{OR}" stroke-width="14" stroke-dasharray="20 14"/></g>')
pts = [(540 + 300 * math.sin(k / 24 * 2 * math.pi), 1170 - k * 640 / 24) for k in range(25)]
track = "M" + " L".join(f"{x:.0f} {y:.0f}" for x, y in pts)
kf = []
for k in range(1, 25):
    x, y = pts[k]; px, py = pts[k - 1]
    kf.append(f'{{x:{x - pts[0][0]:.0f}, y:{y - pts[0][1]:.0f}, rotation:{math.degrees(math.atan2(x - px, -(y - py))):.0f}, duration:{(R.durs[5] * .85) / 24:.3f}, ease:"none"}}')
topbot = (f'<g id="tb"><g transform="translate({pts[0][0]:.0f},{pts[0][1]:.0f})"><g id="tbr">'
          f'<rect x="-60" y="-70" width="120" height="140" rx="36" fill="{BL}" {K}/><rect x="-44" y="-84" width="88" height="22" rx="10" fill="{OR}" {K} stroke-width="5"/>'
          f'<circle cx="-22" cy="-20" r="10" fill="#5CF2FF"/><circle cx="22" cy="-20" r="10" fill="#5CF2FF"/></g></g></g>')
R.scene("ir", 4, 5, f'<svg class="full" viewBox="0 0 1080 1920"><g id="under">'
        f'<rect x="80" y="1000" width="460" height="200" fill="#fff" {K}/><rect x="540" y="1000" width="460" height="200" fill="#1A1A1A" {K}/>'
        f'<rect x="300" y="610" width="480" height="90" rx="30" fill="{BL}" {K}/><text x="540" y="672" text-anchor="middle" class="fr" font-size="40" fill="#fff">IR sensor</text>'
        f'{beams}<text x="310" y="1270" text-anchor="middle" class="fr" font-size="46" fill="{GR}">WHITE: bounces ↑</text>'
        f'<text x="770" y="1270" text-anchor="middle" class="fr" font-size="46" fill="{INK}">BLACK: soaked up</text></g>'
        f'<g id="top"><rect x="60" y="430" width="960" height="800" rx="40" fill="#FFF8E6" {K}/>'
        f'<path d="{track}" fill="none" stroke="#1A1A1A" stroke-width="44" stroke-linecap="round" stroke-linejoin="round"/>{topbot}</g></svg>'
        '<div class="hd">🔦 Infrared</div><div class="hd2">Line follower!</div>')
i0, i1 = S[4], S[5]
R.js(f'tl.fromTo("#ir .hd", {{opacity:0, y:-20}}, {{opacity:1, y:0, duration:.3}}, {i0 + .05})\n'
     f'  .fromTo("#under", {{opacity:0}}, {{opacity:1, duration:.3}}, {i0})\n'
     f'  .fromTo(["#bw", "#bb"], {{opacity:0}}, {{opacity:1, duration:.2}}, {at(4, .25)})\n'
     f'  .fromTo("#bw .up", {{opacity:0}}, {{opacity:1, duration:.15, yoyo:true, repeat:7}}, {at(4, .55)})\n'
     f'  .fromTo("#bb", {{opacity:1}}, {{opacity:.15, duration:.2, yoyo:true, repeat:5}}, {at(4, .75)})\n'
     f'  .fromTo("#ir text", {{opacity:0}}, {{opacity:1, duration:.3, stagger:.0}}, {at(4, .55)})\n'
     f'  .to(["#under", "#ir .hd"], {{opacity:0, duration:.3}}, {i1})\n'
     f'  .fromTo("#top", {{opacity:0}}, {{opacity:1, duration:.3}}, {i1})\n'
     f'  .fromTo("#ir .hd2", {{opacity:0, scale:.5}}, {{opacity:1, scale:1, duration:.35, ease:"back.out(2.5)"}}, {i1 + .1})\n'
     f'  .fromTo("#tb", {{x:0, y:0, rotation:0}}, {{keyframes:[{", ".join(kf)}]}}, {i1 + .15});\n')
R.js(f'tl.set("#top", {{opacity:0}}, 0);\n')

# L7 camera: pixels + AI finds shapes
N, P0, PX = 14, (162, 470), 54
def colour(c, r):
    dx, dy = c - 4, r - 7
    if dx * dx + dy * dy <= 9: return "#FF7A45" if (c + r) % 3 else "#FF9C6E"          # ball
    fx, fy = c - 10.5, r - 7
    if fx * fx + fy * fy <= 7.5:
        if (c, r) in ((9, 6), (12, 6)): return INK
        if r == 8 and 9 <= c <= 12: return INK
        return Y                                                                          # face
    return "#CFE8FF" if (c + r) % 2 else "#BFDFFF"
px = "".join(f'<rect x="{P0[0] + c * PX}" y="{P0[1] + r * PX}" width="{PX - 4}" height="{PX - 4}" rx="6" fill="{colour(c, r)}"/>' for r in range(N) for c in range(N))
R.scene("cam", 6, 6, f'<svg class="full" viewBox="0 0 1080 1920"><g id="px">{px}</g>'
        f'<g id="bx1"><rect x="{P0[0] + 0.5 * PX}" y="{P0[1] + 3.5 * PX}" width="{8 * PX}" height="{8 * PX}" rx="10" fill="none" stroke="{GR}" stroke-width="10"/>'
        f'<rect x="{P0[0] + 0.5 * PX}" y="{P0[1] + 2.4 * PX}" width="250" height="60" rx="10" fill="{GR}"/><text x="{P0[0] + 0.5 * PX + 125}" y="{P0[1] + 2.4 * PX + 44}" text-anchor="middle" class="fr" font-size="38" fill="#fff">ball 97%</text></g>'
        f'<g id="bx2"><rect x="{P0[0] + 7.6 * PX}" y="{P0[1] + 4 * PX}" width="{6.2 * PX}" height="{6.4 * PX}" rx="10" fill="none" stroke="{PK}" stroke-width="10"/>'
        f'<rect x="{P0[0] + 7.6 * PX}" y="{P0[1] + 10.6 * PX}" width="250" height="60" rx="10" fill="{PK}"/><text x="{P0[0] + 7.6 * PX + 125}" y="{P0[1] + 10.6 * PX + 44}" text-anchor="middle" class="fr" font-size="38" fill="#fff">face 92%</text></g></svg>'
        '<div class="hd">📷 Camera</div><div class="pxl">tiny dots = <b>pixels</b></div>')
R.js(f'tl.fromTo("#cam .hd", {{opacity:0, y:-20}}, {{opacity:1, y:0, duration:.3}}, {S[6] + .05})\n'
     f'  .fromTo("#px rect", {{scale:0, transformOrigin:"50% 50%"}}, {{scale:1, duration:.25, stagger:{{each:.004, from:"random"}}}}, {S[6] + .1})\n'
     f'  .fromTo("#cam .pxl", {{opacity:0}}, {{opacity:1, duration:.3}}, {at(6, .25)})\n'
     f'  .fromTo("#bx1", {{opacity:0, scale:1.4, transformOrigin:"50% 50%"}}, {{opacity:1, scale:1, duration:.3, ease:"back.out(2)"}}, {at(6, .62)})\n'
     f'  .fromTo("#bx2", {{opacity:0, scale:1.4, transformOrigin:"50% 50%"}}, {{opacity:1, scale:1, duration:.3, ease:"back.out(2)"}}, {at(6, .82)});\n')

# L8 brain decides: wall ahead? turn left
chest = ('<text class="cht" x="0" y="-180" text-anchor="middle" font-size="26" fill="#5CF2FF">IF wall &lt; 20cm</text>'
         '<text class="cht" x="0" y="-140" text-anchor="middle" font-size="26" fill="#FFC83D">→ TURN LEFT</text>')
R.scene("brain", 7, 7, f'<svg class="full" viewBox="0 0 1080 1920"><rect x="900" y="480" width="150" height="760" fill="#C9A27A" {K}/>'
        f'{bolt("b3", 560, 1220, 1.0, chest)}</svg><div class="big">IF wall &lt; 20 cm<br/><b>→ TURN LEFT ↰</b></div>')
R.js(f'tl.fromTo("#b3", {{x:-300}}, {{x:0, duration:.6, ease:"power1.out"}}, {S[7]})\n'
     f'  .fromTo("#brain .big", {{opacity:0, scale:.6}}, {{opacity:1, scale:1, duration:.35, ease:"back.out(2.4)"}}, {at(7, .3)})\n'
     f'  .to("#b3 .eye", {{fill:"#FF5C5C", duration:.15}}, {at(7, .3)})\n'
     f'  .to("#b3 .cht", {{opacity:0, duration:.15}}, {at(7, .7) - .15})\n'
     f'  .to("#b3", {{scaleX:-1, transformOrigin:"52% 80%", duration:.35, ease:"power2.inOut"}}, {at(7, .7)})\n'
     f'  .to("#b3", {{x:-330, duration:.6, ease:"power2.in"}}, {at(7, .7) + .3});\n')

# L9 CTA
R.scene("cta", 8, 8, f'<div class="flood"></div><div class="c1">Botbuddy<br/><b>Labs</b></div>'
        f'<svg class="full" viewBox="0 0 1080 1920">{bolt("b4", 540, 1010, .62)}</svg>'
        f'<div class="c3">FOLLOW</div><div class="c4">{BRAND["handle"]}</div><div class="c5">Build your own robot 🤖</div>')
R.js(f'tl.fromTo("#cta .flood", {{clipPath:"circle(0% at 50% 50%)"}}, {{clipPath:"circle(120% at 50% 50%)", duration:.55, ease:"power2.in"}}, {S[8]})\n'
     f'  .fromTo("#cta .c1", {{scale:.4, opacity:0}}, {{scale:1, opacity:1, duration:.45, ease:"back.out(2.4)"}}, {S[8] + .3})\n'
     f'  .fromTo("#cta .c5", {{opacity:0}}, {{opacity:1, duration:.3}}, {S[8] + .5})\n'
     f'  .fromTo("#b4", {{y:300, opacity:0}}, {{y:0, opacity:1, duration:.5, ease:"back.out(1.6)"}}, {S[8] + .4})\n'
     f'  .fromTo("#b4 .armR", {{rotation:0}}, {{rotation:-40, transformOrigin:"0% 0%", duration:.25, yoyo:true, repeat:9}}, {S[8] + .8})\n'
     f'  .fromTo("#cta .c3", {{scale:.4, opacity:0}}, {{scale:1, opacity:1, duration:.4, ease:"back.out(2.4)"}}, {at(8, .55)})\n'
     f'  .to("#cta .c3", {{scale:1.07, duration:.3, yoyo:true, repeat:5, ease:"sine.inOut"}}, {at(8, .55) + .45})\n'
     f'  .fromTo("#cta .c4", {{opacity:0, y:20}}, {{opacity:1, y:0, duration:.3}}, {at(8, .65)});\n')

CSS = f"""
@font-face {{ font-family: FR; src: url(assets/fonts/fredoka-latin-700-normal.woff2); font-weight: 700; }}
@font-face {{ font-family: FR; src: url(assets/fonts/fredoka-latin-600-normal.woff2); font-weight: 600; }}
body {{ font-family: FR, 'Noto Color Emoji', sans-serif; color:{INK}; font-weight:700; }}
#root {{ background: radial-gradient(circle at 80% 15%, #FFF1C9 0, transparent 30%), radial-gradient(circle at 10% 80%, #FFE0EE 0, transparent 30%), {BG}; }}
.fr, text {{ font-family: FR, 'Noto Color Emoji'; font-weight:700; }}
.scene > div {{ position:absolute; }}
#chrome .wm {{ position:absolute; left:60px; top:160px; font-size:50px; color:{INK}; }}
#chrome .wm b {{ color:{OR}; }}
#chrome .lg {{ display:inline-block; width:66px; height:66px; border-radius:20px; background:{Y}; border:5px solid {INK}; text-align:center; line-height:56px; margin-right:14px; font-size:44px; }}
#chrome .age {{ position:absolute; right:60px; top:178px; font-size:34px; color:#fff; background:{BL}; padding:6px 22px; border-radius:30px; border:4px solid {INK}; }}
.cap p {{ position:absolute; bottom:{H - 1400}px; left:64px; right:64px; margin:0 auto; width:fit-content; max-width:930px; text-align:center;
         background:#fff; color:{INK}; font-size:54px; line-height:1.2; padding:14px 30px; border-radius:36px; border:6px solid {INK}; }}
.hl {{ color:{OR}; }} .ok {{ color:{OR}; }}
#hook .ttl {{ left:0; right:0; top:300px; text-align:center; font-size:84px; }}
#hook .ttl b {{ color:{OR}; }}
#hook .q {{ left:760px; top:430px; width:150px; height:150px; border-radius:50%; background:{Y}; border:7px solid {INK}; font-size:110px; text-align:center; line-height:140px; }}
#sens .sw {{ left:0; right:0; top:320px; text-align:center; font-size:100px; }}
#sens .sw b {{ color:{OR}; }}
#sens .card {{ top:560px; width:300px; height:420px; border-radius:40px; border:7px solid {INK}; box-shadow:0 14px 0 {INK}; text-align:center; }}
#sens .card span {{ display:block; font-size:150px; margin-top:60px; }}
#sens .card i {{ display:block; font-style:normal; font-size:50px; color:#fff; margin-top:30px; }}
#sens .c0 {{ left:50px; }} #sens .c1 {{ left:390px; top:530px; }} #sens .c2 {{ left:730px; }}
.hd {{ left:60px; top:300px; font-size:72px; }}
.hd2 {{ left:0; right:0; top:300px; text-align:center; font-size:80px; color:{OR}; }}
#ultra .note {{ left:60px; top:400px; font-size:44px; color:#5B7590; font-weight:600; }}
#ultra .tm {{ left:420px; top:1090px; background:#fff; border:6px solid {INK}; border-radius:24px; padding:8px 22px; font-size:38px; }}
#ultra .tm span {{ color:#5B7590; margin-right:14px; font-weight:600; }}
#ultra .close {{ left:500px; top:560px; font-size:90px; color:#fff; background:{OR}; border:7px solid {INK}; border-radius:30px; padding:0 30px; }}
#ultra .bat {{ left:540px; top:410px; font-size:110px; }}
#ultra .bat i {{ font-style:normal; font-size:40px; vertical-align:30px; margin-left:12px; }}
#cam .pxl {{ left:0; right:0; top:390px; text-align:center; font-size:50px; color:#5B7590; font-weight:600; }}
#cam .pxl b {{ color:{INK}; }}
#cam .hd {{ top:290px; }}
#brain .big {{ left:60px; top:330px; font-size:72px; line-height:1.15; background:{SCR}; color:#5CF2FF; padding:24px 36px; border-radius:36px; border:7px solid {INK}; }}
#brain .big b {{ color:{Y}; }}
#cta .flood {{ position:absolute; inset:0; background:{BL}; }}
#cta > div:not(.flood) {{ left:0; right:0; text-align:center; color:#fff; }}
#cta .c1 {{ top:270px; font-size:150px; line-height:.95; -webkit-text-stroke:0; }}
#cta .c1 b {{ color:{Y}; }}
#cta .c5 {{ top:590px; font-size:54px; }}
#cta .c3 {{ top:1050px; left:330px !important; right:330px !important; font-size:66px; color:{INK} !important; background:{Y}; padding:14px 0; border-radius:50px; border:7px solid {INK}; }}
#cta .c4 {{ top:1190px; font-size:52px; }}
"""
R.write(CSS, "Botbuddy Labs — How does a robot see? (ExplainFrame Studio concept sample)")
