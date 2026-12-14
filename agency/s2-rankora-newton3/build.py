"""S2 — Rankora Classes "Newton's 3rd law in 40 seconds" (CONCEPT SAMPLE, made-up brand). python3 build.py -> index.html
Render: npx --yes hyperframes@0.8.162 render --fps=30 --quality=high --output=out/s2-rankora.mp4
Look: hand-drawn doodle — notebook paper, navy marker lines drawn on, orange brand accent; Kalam (OFL, @fontsource/kalam)."""
import pathlib, sys
HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent)]
from script import LINES, BRAND  # noqa: E402
from frame import Reel, H       # noqa: E402

R = Reel(HERE, LINES, lead=.15, gap=.30, tail=1.3, maxc=44)
S, E, at = R.S, R.E, R.at
INK, OR, RED, BLU, GRN, PAPER, SKY = "#1D2B53", "#FF6B1A", "#E63946", "#1E6FD9", "#2A9D5C", "#FFFDF5", "#CFE0F5"
M = f'stroke="{INK}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round" fill="none"'
D = 'pathLength="1" class="dr"'   # drawn-on path (stroke-dashoffset 1 -> 0)


def arrow(aid, x1, y, x2, col, w=16, label="", ly=-34, size=42):
    """horizontal (or any-direction along x) marker arrow with a head at x2; id on an untransformed <g>."""
    s = 1 if x2 > x1 else -1
    h = 44 * s
    lab = f'<text x="{(x1 + x2) / 2}" y="{y + ly}" text-anchor="middle" class="kl" font-size="{size}" fill="{col}">{label}</text>' if label else ""
    return (f'<g id="{aid}"><path d="M{x1} {y} L{x2 - h * .4} {y}" stroke="{col}" stroke-width="{w}" stroke-linecap="round" fill="none"/>'
            f'<path d="M{x2 - h} {y - 34} L{x2} {y} L{x2 - h} {y + 34} Z" fill="{col}" stroke="{col}" stroke-width="6" stroke-linejoin="round"/>{lab}</g>')


def varrow(aid, x, y1, y2, col, w=18):
    s = 1 if y2 > y1 else -1
    h = 50 * s
    return (f'<g id="{aid}"><path d="M{x} {y1} L{x} {y2 - h * .4}" stroke="{col}" stroke-width="{w}" stroke-linecap="round" fill="none"/>'
            f'<path d="M{x - 38} {y2 - h} L{x} {y2} L{x + 38} {y2 - h} Z" fill="{col}" stroke="{col}" stroke-width="6" stroke-linejoin="round"/></g>')


def kid(kid_id, x, y, s=1.0, pose="stand"):
    """stick-figure kid, feet at (x, y)."""
    arms = ('<path d="M0 -120 L-46 -80 M0 -120 L46 -80"/>' if pose == "stand" else '<path d="M0 -120 L-50 -170 M0 -120 L56 -168"/>')
    legs = ('<path d="M0 -60 L-30 0 M0 -60 L30 0"/>' if pose == "stand" else '<path d="M0 -60 L-44 -20 M0 -60 L40 -6"/>')
    return (f'<g id="{kid_id}"><g transform="translate({x},{y}) scale({s})" {M}>'
            f'<circle cx="0" cy="-170" r="34" fill="#FFE2C6"/><path d="M0 -136 L0 -60"/>{arms}{legs}'
            f'<path d="M-12 -164 L-12 -168 M12 -164 L12 -168" stroke-width="10"/><path d="M-12 -152 Q0 -142 12 -152" stroke-width="6"/></g></g>')


def boat(bid, x, y):
    return (f'<g id="{bid}"><g transform="translate({x},{y})">'
            f'<path d="M-190 0 L190 0 L140 78 L-140 78 Z" fill="#C8873A" {M[:-11]}/>'
            f'<path d="M-150 30 L150 30" {M} stroke-width="5"/></g></g>')


WATER = (f'<path d="M0 1040 Q45 1015 90 1040 T180 1040 T270 1040 T360 1040 T450 1040 T540 1040 T630 1040 T720 1040" {M} stroke="{BLU}" stroke-width="8"/>'
         f'<rect x="0" y="1043" width="720" height="260" fill="#DCEBFB"/>'
         f'<path d="M60 1110 q30 -16 60 0 M300 1150 q30 -16 60 0 M520 1100 q30 -16 60 0" {M} stroke="{BLU}" stroke-width="6"/>')
SHORE = (f'<path d="M720 1300 L720 980 Q760 960 820 975 T940 970 T1080 975 L1080 1300 Z" fill="#E9D7A8" {M[:-11]}/>'
         f'<path d="M760 975 l10 -28 l8 26 M880 970 l8 -26 l10 24 M1000 972 l10 -30 l8 28" {M} stroke="{GRN}" stroke-width="7"/>')

# brand chrome (whole reel except CTA)
R.clip("chrome", 0, S[7], f'<div class="wm">Rankora<span>Classes</span></div><div class="tag">JEE • NEET</div>', track=1)

# L1 boat jump
R.scene("jump", 0, 0, f'<svg class="full" viewBox="0 0 1080 1920">{WATER}{SHORE}{boat("bt1", 470, 962)}{kid("k1", 560, 962, 1.15)}'
        f'<g id="sp"><path d="M630 990 L700 990 M640 1020 L720 1020" {M} stroke-width="7"/></g>'
        f'<path id="arc" d="M560 760 Q700 600 860 790" {M} stroke-dasharray="4 26" stroke-width="9" pathLength="1"/></svg>'
        '<div class="q">?</div><div class="ttl">Newton\'s <b>3rd law</b><br/>in 40 seconds</div>')
j0 = at(0, .3)
R.js(f"""
tl.fromTo("#jump .ttl", {{opacity:0, y:-20}}, {{opacity:1, y:0, duration:.4}}, .05)
  .fromTo("#k1", {{x:0, y:0}}, {{x:300, duration:.75, ease:"none"}}, {j0})
  .to("#k1", {{y:-180, duration:.37, ease:"power2.out"}}, {j0})
  .to("#k1", {{y:20, duration:.38, ease:"power2.in"}}, {j0 + .37})
  .fromTo("#bt1", {{x:0}}, {{x:-230, duration:1.1, ease:"power2.out"}}, {j0 + .05})
  .fromTo("#sp", {{opacity:0, x:0}}, {{opacity:1, x:-200, duration:.9}}, {j0 + .1})
  .fromTo("#arc", {{opacity:0}}, {{opacity:.5, duration:.3}}, {j0})
  .fromTo("#jump .q", {{scale:0, rotation:-30}}, {{scale:1, rotation:8, duration:.4, ease:"back.out(3)"}}, {at(0, .72)})
  .to("#jump .q", {{rotation:-8, duration:.25, yoyo:true, repeat:3}}, {at(0, .72) + .4});
""")

# L2 the law
R.scene("law", 1, 1, '<div class="h">Newton\'s <b>3rd Law</b></div>'
        f'<svg class="full" viewBox="0 0 1080 1920"><path d="M240 500 Q540 470 840 505" {M} stroke="{OR}" stroke-width="12" {D}/>'
        f'<g id="bA"><rect x="230" y="760" width="300" height="230" rx="18" fill="#FFE9D6" {M[:-11]}/><text x="380" y="900" text-anchor="middle" class="kl" font-size="96" fill="{INK}">A</text></g>'
        f'<g id="bB"><rect x="550" y="760" width="300" height="230" rx="18" fill="#DDEBFF" {M[:-11]}/><text x="700" y="900" text-anchor="middle" class="kl" font-size="96" fill="{INK}">B</text></g>'
        f'{arrow("aAB", 640, 1080, 900, BLU, label="A on B", ly=70)}{arrow("aBA", 440, 1080, 180, RED, label="B on A", ly=70)}</svg>'
        '<div class="eq">action = <span>−</span> reaction</div>')
R.js(f"""
tl.fromTo("#law .h", {{opacity:0, scale:.8}}, {{opacity:1, scale:1, duration:.4, ease:"back.out(2)"}}, {S[1]})
  .fromTo("#law .dr", {{strokeDashoffset:1}}, {{strokeDashoffset:0, duration:.5}}, {S[1] + .3})
  .fromTo(["#bA", "#bB"], {{opacity:0, y:40}}, {{opacity:1, y:0, duration:.35, stagger:.1, ease:"back.out(2)"}}, {at(1, .3)})
  .fromTo("#aAB", {{opacity:0, x:-60}}, {{opacity:1, x:0, duration:.35, ease:"back.out(2)"}}, {at(1, .55)})
  .fromTo("#aBA", {{opacity:0, x:60}}, {{opacity:1, x:0, duration:.35, ease:"back.out(2)"}}, {at(1, .7)})
  .fromTo("#law .eq", {{opacity:0, y:20}}, {{opacity:1, y:0, duration:.35}}, {at(1, .55)});
""")

# L3 freeze frame: feet push boat back, boat pushes you forward
R.scene("push", 2, 2, f'<svg class="full" viewBox="0 0 1080 1920">{WATER}{SHORE}{boat("bt2", 400, 962)}{kid("k2", 600, 962, 1.15, pose="jump")}'
        f'{arrow("aBoat", 470, 1130, 170, RED, w=20, label="pair → boat", ly=-30, size=46)}'
        f'{arrow("aKid", 640, 640, 940, BLU, w=20, label="boat → tum", ly=-40, size=46)}</svg>'
        '<div class="frz">❚❚ FREEZE</div><div class="same">same force!</div>')
R.js(f"""
tl.fromTo("#push .frz", {{opacity:0}}, {{opacity:1, duration:.2}}, {S[2]})
  .fromTo("#aBoat", {{opacity:0, x:80}}, {{opacity:1, x:0, duration:.4, ease:"back.out(2)"}}, {at(2, .15)})
  .fromTo("#aKid", {{opacity:0, x:-80}}, {{opacity:1, x:0, duration:.4, ease:"back.out(2)"}}, {at(2, .6)})
  .fromTo("#push .same", {{scale:0, rotation:-10}}, {{scale:1, rotation:-4, duration:.4, ease:"back.out(3)"}}, {at(2, .8)});
""")

# L4-L5 rocket, then space
stars = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff"/>' for x, y, r in
                ((90, 330, 4), (240, 460, 3), (930, 380, 5), (820, 560, 3), (150, 720, 5), (980, 820, 4), (330, 980, 3), (700, 300, 4),
                 (60, 1050, 3), (900, 1100, 5), (500, 420, 3), (620, 760, 3), (260, 1180, 4), (1000, 600, 3)))
puffs = "".join(f'<circle class="pf" cx="{540 + dx}" cy="1060" r="{r}" fill="#fff" stroke="{INK}" stroke-width="7"/>'
                for dx, r in ((-50, 40), (40, 46), (-10, 52), (60, 36), (-60, 34), (10, 44)))
R.scene("rocket", 3, 4, f'<div class="space"></div><svg class="full" viewBox="0 0 1080 1920"><g id="stars">{stars}</g>'
        f'<g id="gas">{puffs}</g>'
        f'<g id="rk"><g transform="translate(540,0)" {M}>'
        f'<path d="M-70 960 L-70 620 Q0 470 70 620 L70 960 Z" fill="#fff"/><circle cx="0" cy="700" r="36" fill="#BFE0FF"/>'
        f'<path d="M-70 860 L-140 990 L-70 960 M70 860 L140 990 L70 960" fill="{OR}"/>'
        f'<path d="M-40 960 L-30 1000 L30 1000 L40 960" fill="{RED}"/><text x="0" y="830" text-anchor="middle" class="kl" font-size="40" fill="{INK}" stroke="none">R</text></g></g>'
        f'{varrow("aUp", 880, 1000, 560, BLU, w=22)}{varrow("aDn", 200, 880, 1200, RED, w=22)}</svg>'
        '<div class="lab l1">gas ↓</div><div class="lab l2">rocket ↑</div><div class="nos">no air needed <b>✓</b></div>')
r0, r1 = S[3], S[4]
R.js(f"""
tl.fromTo("#rk", {{y:500}}, {{y:0, duration:.6, ease:"back.out(1.4)"}}, {r0})
  .fromTo("#rocket .pf", {{opacity:0, y:-40, scale:.4, transformOrigin:"50% 50%"}}, {{opacity:1, y:140, scale:1, duration:.7, stagger:{{each:.12, repeat:3}}, ease:"power1.out"}}, {at(3, .2)})
  .fromTo("#aDn", {{opacity:0, y:-60}}, {{opacity:1, y:0, duration:.35, ease:"back.out(2)"}}, {at(3, .35)})
  .fromTo("#rocket .l1", {{opacity:0}}, {{opacity:1, duration:.3}}, {at(3, .35)})
  .fromTo("#aUp", {{opacity:0, y:60}}, {{opacity:1, y:0, duration:.35, ease:"back.out(2)"}}, {at(3, .7)})
  .fromTo("#rocket .l2", {{opacity:0}}, {{opacity:1, duration:.3}}, {at(3, .7)})
  .to("#rk", {{y:-30, duration:.25, yoyo:true, repeat:3, ease:"sine.inOut"}}, {at(3, .7)})
  .fromTo("#rocket .space", {{opacity:0}}, {{opacity:1, duration:.6}}, {r1})
  .fromTo("#stars", {{opacity:0, y:-200}}, {{opacity:1, y:300, duration:{E[4] - r1:.2f}, ease:"none"}}, {r1})
  .to(["#aUp", "#aDn", "#rocket .lab"], {{opacity:0, duration:.3}}, {r1})
  .to("#rk", {{y:-120, duration:{E[4] - r1:.2f}, ease:"sine.inOut"}}, {r1})
  .fromTo("#rocket .nos", {{scale:0}}, {{scale:1, duration:.4, ease:"back.out(2.4)"}}, {at(4, .45)});
""")

# L6-L7 exam trap: same object? no — different objects
R.scene("trap", 5, 6, f'<svg class="full" viewBox="0 0 1080 1920">'
        f'<g id="one"><rect x="400" y="720" width="280" height="220" rx="20" fill="#FFF3C4" {M[:-11]}/><text x="540" y="860" text-anchor="middle" class="kl" font-size="84" fill="{INK}">?</text></g>'
        f'{arrow("tR", 690, 830, 960, BLU, w=20)}{arrow("tL", 390, 830, 120, RED, w=20)}'
        f'<g id="you"><rect x="90" y="700" width="380" height="260" rx="20" fill="#DDEBFF" {M[:-11]}/><text x="280" y="860" text-anchor="middle" class="kl" font-size="80" fill="{INK}">TUM</text></g>'
        f'<g id="bt"><rect x="610" y="700" width="380" height="260" rx="20" fill="#FFE9D6" {M[:-11]}/><text x="800" y="860" text-anchor="middle" class="kl" font-size="80" fill="{INK}">BOAT</text></g>'
        f'{arrow("yA", 120, 1060, 440, BLU, w=20, label="on you", ly=78)}{arrow("bA2", 960, 1060, 640, RED, w=20, label="on boat", ly=78)}</svg>'
        '<div class="stamp">EXAM TRAP</div><div class="zero">= 0 ?</div><div class="tick">✓ alag objects → no cancel</div>')
t0, t1 = S[5], S[6]
R.js(f"""
tl.fromTo("#trap .stamp", {{scale:2.6, opacity:0, rotation:-14}}, {{scale:1, opacity:1, rotation:-8, duration:.35, ease:"power3.in"}}, {t0 + .05})
  .fromTo("#one", {{opacity:0, scale:.6, transformOrigin:"50% 50%"}}, {{opacity:1, scale:1, duration:.35, ease:"back.out(2)"}}, {at(5, .25)})
  .fromTo("#tR", {{opacity:0, x:-50}}, {{opacity:1, x:0, duration:.3}}, {at(5, .4)})
  .fromTo("#tL", {{opacity:0, x:50}}, {{opacity:1, x:0, duration:.3}}, {at(5, .4)})
  .fromTo("#trap .zero", {{opacity:0, scale:.5}}, {{opacity:1, scale:1, duration:.3, ease:"back.out(2.4)"}}, {at(5, .65)})
  .to("#one", {{x:12, duration:.06, yoyo:true, repeat:9}}, {at(5, .65)})
  .to(["#one", "#tR", "#tL", "#trap .zero"], {{opacity:0, duration:.25}}, {t1})
  .to("#trap .stamp", {{opacity:.25, duration:.25}}, {t1})
  .fromTo("#you", {{opacity:0, x:120}}, {{opacity:1, x:0, duration:.4, ease:"back.out(1.6)"}}, {t1 + .1})
  .fromTo("#bt", {{opacity:0, x:-120}}, {{opacity:1, x:0, duration:.4, ease:"back.out(1.6)"}}, {t1 + .1})
  .fromTo("#yA", {{opacity:0, y:30}}, {{opacity:1, y:0, duration:.3, ease:"back.out(2)"}}, {at(6, .62)})
  .fromTo("#bA2", {{opacity:0, y:30}}, {{opacity:1, y:0, duration:.3, ease:"back.out(2)"}}, {at(6, .8)})
  .fromTo("#trap .tick", {{opacity:0, scale:.6}}, {{opacity:1, scale:1, duration:.35, ease:"back.out(2.4)"}}, {at(6, .4)});
""")

# L8 CTA
R.scene("cta", 7, 7, '<div class="flood"></div><div class="c1">Rankora<br/><span>Classes</span></div>'
        f'<svg class="full" viewBox="0 0 1080 1920"><path d="M250 760 Q540 730 830 765" {M} stroke="{OR}" stroke-width="14" {D}/></svg>'
        '<div class="chips"><span>JEE</span><span>NEET</span><span>40-sec concepts</span></div>'
        f'<div class="c3">FOLLOW</div><div class="c4">{BRAND["handle"]}</div>')
R.js(f"""
tl.fromTo("#cta .flood", {{clipPath:"circle(0% at 50% 45%)"}}, {{clipPath:"circle(120% at 50% 45%)", duration:.55, ease:"power2.in"}}, {S[7]})
  .fromTo("#cta .c1", {{scale:.5, opacity:0, rotation:-6}}, {{scale:1, opacity:1, rotation:-3, duration:.45, ease:"back.out(2.4)"}}, {S[7] + .3})
  .fromTo("#cta .dr", {{strokeDashoffset:1}}, {{strokeDashoffset:0, duration:.45}}, {S[7] + .6})
  .fromTo("#cta .chips span", {{scale:0}}, {{scale:1, duration:.3, ease:"back.out(2.6)", stagger:.12}}, {at(7, .2)})
  .fromTo("#cta .c3", {{scale:.4, opacity:0}}, {{scale:1, opacity:1, duration:.4, ease:"back.out(2.4)"}}, {at(7, .6)})
  .to("#cta .c3", {{scale:1.07, duration:.3, yoyo:true, repeat:5, ease:"sine.inOut"}}, {at(7, .6) + .45})
  .fromTo("#cta .c4", {{opacity:0, y:20}}, {{opacity:1, y:0, duration:.3}}, {at(7, .6) + .2});
""")

CSS = f"""
@font-face {{ font-family: KL; src: url(assets/fonts/kalam-latin-700-normal.woff2); font-weight: 700; }}
@font-face {{ font-family: KL; src: url(assets/fonts/kalam-latin-400-normal.woff2); font-weight: 400; }}
body {{ font-family: KL, 'Noto Color Emoji', sans-serif; color:{INK}; font-weight:700; }}
#root {{ background: linear-gradient(90deg, transparent 118px, #F4A7A7 118px, #F4A7A7 122px, transparent 122px),
        repeating-linear-gradient(180deg, {PAPER} 0, {PAPER} 66px, {SKY} 66px, {SKY} 69px), {PAPER}; }}
.kl, text {{ font-family: KL, 'Noto Color Emoji'; font-weight:700; }}
.dr {{ stroke-dasharray:1; stroke-dashoffset:0; }}
#chrome .wm {{ position:absolute; left:150px; top:160px; font-size:58px; color:{INK}; line-height:1; transform:rotate(-2deg); }}
#chrome .wm span {{ font-size:34px; color:{OR}; margin-left:12px; }}
#chrome .tag {{ position:absolute; right:60px; top:166px; font-size:36px; color:#fff; background:{OR}; padding:6px 22px 2px; border-radius:14px; border:4px solid {INK}; transform:rotate(2deg); }}
.cap p {{ position:absolute; bottom:{H - 1380}px; left:70px; right:70px; margin:0 auto; width:fit-content; max-width:940px; text-align:center;
         background:#fff; color:{INK}; font-size:56px; line-height:1.2; padding:16px 30px 10px; border-radius:22px; border:6px solid {INK}; box-shadow:8px 8px 0 {INK}; }}
.hl {{ color:{OR}; }} .ok {{ color:{OR}; }}
#jump .ttl {{ position:absolute; left:0; right:0; top:300px; text-align:center; font-size:80px; line-height:1.05; }}
#jump .ttl b {{ color:{OR}; }}
#jump .q {{ position:absolute; left:120px; top:560px; font-size:200px; color:{RED}; transform-origin:50% 80%; }}
#law .h {{ position:absolute; left:0; right:0; top:360px; text-align:center; font-size:96px; }}
#law .h b {{ color:{OR}; }}
#law .eq {{ position:absolute; left:0; right:0; top:580px; text-align:center; font-size:66px; }}
#law .eq span {{ color:{RED}; }}
#push .frz {{ position:absolute; left:0; right:0; top:330px; text-align:center; font-size:52px; letter-spacing:4px; color:#8A93AE; }}
#push .same {{ position:absolute; left:250px; right:250px; top:430px; text-align:center; font-size:68px; color:#fff; background:{OR}; border:6px solid {INK}; border-radius:24px; padding:6px 0 0; }}
#rocket .space {{ position:absolute; inset:0; background:radial-gradient(circle at 50% 30%, #2A3A75, #0D1530 70%); }}
#rocket .lab {{ position:absolute; font-size:58px; }}
#rocket .l1 {{ left:70px; top:770px; color:{RED}; }} #rocket .l2 {{ left:800px; top:440px; color:{BLU}; }}
#rocket .nos {{ position:absolute; left:220px; right:220px; top:360px; text-align:center; font-size:66px; color:{INK}; background:#FFF3C4; border:6px solid {INK}; border-radius:24px; padding:8px 0 0; }}
#rocket .nos b {{ color:{GRN}; }}
#trap .stamp {{ position:absolute; left:240px; right:240px; top:380px; text-align:center; font-size:96px; color:{RED}; border:10px solid {RED}; border-radius:20px; padding:10px 0 0; letter-spacing:4px; }}
#trap .zero {{ position:absolute; left:0; right:0; top:1000px; text-align:center; font-size:110px; color:{RED}; }}
#trap .tick {{ position:absolute; left:140px; right:140px; top:560px; text-align:center; font-size:58px; color:#fff; background:{GRN}; border:6px solid {INK}; border-radius:24px; padding:8px 0 0; }}
#cta .flood {{ position:absolute; inset:0; background:{PAPER}; }}
#cta > div:not(.flood) {{ position:absolute; left:0; right:0; text-align:center; }}
#cta .c1 {{ top:330px; font-size:180px; line-height:.95; color:{INK}; }}
#cta .c1 span {{ font-size:90px; color:{OR}; }}
#cta .chips {{ top:820px; }}
#cta .chips span {{ display:inline-block; font-size:50px; color:#fff; background:{BLU}; padding:8px 26px 2px; margin:0 8px; border-radius:18px; border:5px solid {INK}; }}
#cta .chips span:last-child {{ background:{OR}; }}
#cta .c3 {{ top:960px; left:330px !important; right:330px !important; font-size:72px; color:#fff; background:{INK}; padding:14px 0 4px; border-radius:24px; box-shadow:8px 8px 0 {OR}; }}
#cta .c4 {{ top:1110px; font-size:54px; color:{INK}; }}
"""
R.write(CSS, "Rankora Classes — Newton's 3rd law (ExplainFrame Studio concept sample)")
