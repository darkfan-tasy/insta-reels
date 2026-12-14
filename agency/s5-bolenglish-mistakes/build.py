"""S5 — BolEnglish "'I am having a car' — 3 common English mistakes" (CONCEPT SAMPLE, made-up brand). python3 build.py -> index.html
Render: npx --yes hyperframes@0.8.162 render --fps=30 --quality=high --output=out/s5-bolenglish.mp4
Look: chat bubbles — a student <-> teacher chat in BolEnglish's own design (coral + deep blue on warm paper, not WhatsApp's look);
Nunito (OFL, @fontsource/nunito)."""
import pathlib, sys
HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent)]
from script import LINES, BRAND  # noqa: E402
from frame import Reel, H       # noqa: E402

R = Reel(HERE, LINES, lead=.15, gap=.30, tail=1.3, maxc=40)
S, E, at = R.S, R.E, R.at
CO, NV, BG, WH, GR, RD, MU = "#F2545B", "#1B1F3B", "#F4EFE6", "#FFFFFF", "#1FA971", "#E23B3B", "#8C8576"


def me(cls, txt, t="10:2"):
    return f'<div class="b me {cls}"><span class="tx">{txt}</span><i>{t}4 ✓✓</i></div>'


def te(cls, txt):
    return f'<div class="b te {cls}"><span class="tx">{txt}</span></div>'


R.clip("chrome", 0, S[6], '<div class="hdr"><div class="av">B</div><div class="nm">BolEnglish Teacher<i>online · Roz 1 galti</i></div></div>', track=1)

def pop(sel, t, right=True):
    return (f'  .fromTo("{sel}", {{opacity:0, scale:.5, transformOrigin:"{"100%" if right else "0%"} 100%"}}, '
            f'{{opacity:1, scale:1, duration:.3, ease:"back.out(2.2)"}}, {t})\n')

# L1 I am having a car -> ❌
R.scene("l1", 0, 0, '<div class="mk">MISTAKE 1</div><div class="feed">' + me("m1", "I am having a car 🚗") + te("t1", "❌ Galat!") + '</div>')
R.js("tl" + pop("#l1 .mk", .1, False) + pop("#l1 .m1", at(0, .05)) + pop("#l1 .t1", at(0, .5), False) +
     f'  .to("#l1 .m1", {{x:10, duration:.05, yoyo:true, repeat:5}}, {at(0, .5)});\n')

# L2 have = paas hona -> I have a car
R.scene("l2", 1, 1, '<div class="mk">MISTAKE 1</div><div class="feed">'
        + me("m1 dim", "I am having a car 🚗")
        + te("t1", "have = <b>paas hona</b> → <u>no -ing</u>")
        + te("t2", '<s>I am having</s> → I <b class="g">have</b> a car ✓') + '</div>')
R.js("tl" + pop("#l2 .t1", at(1, .15), False) + pop("#l2 .t2", at(1, .65), False) +
     f'  .fromTo("#l2 .t2 s", {{color:"{NV}"}}, {{color:"{RD}", duration:.2}}, {at(1, .75)});\n')

# L3 having lunch is fine
R.scene("l3", 2, 2, '<div class="mk ok">BUT…</div><div class="feed">'
        + me("m1", "Toh 'I am having lunch'? 🍛") + te("t1", "✓ Bilkul sahi!") + te("t2", "having lunch = <b>khaana</b> 😋") + '</div>')
R.js("tl" + pop("#l3 .mk", S[2] + .05, False) + pop("#l3 .m1", at(2, .05)) + pop("#l3 .t1", at(2, .35), False) + pop("#l3 .t2", at(2, .7), False) + ";\n")

# L4 Myself Rahul
R.scene("l4", 3, 3, '<div class="mk">MISTAKE 2</div><div class="feed">'
        + me("m1", "Myself Rahul 👋") + te("t1", "❌ Myself Rahul") + te("t2", "✓ <b>I am Rahul.</b>") + te("t3", "✓ <b>My name is Rahul.</b>") + '</div>')
R.js("tl" + pop("#l4 .mk", S[3] + .05, False) + pop("#l4 .m1", at(3, .12)) + pop("#l4 .t1", at(3, .3), False)
     + pop("#l4 .t2", at(3, .5), False) + pop("#l4 .t3", at(3, .78), False) + ";\n")

# L5 I am agree -> I agree
R.scene("l5", 4, 4, '<div class="mk">MISTAKE 3</div><div class="feed">'
        + me("m1", 'I <span class="am">am</span> agree 👍') + te("t1", "agree = <b>verb</b> already") + te("t2", "✓ <b>I agree.</b>") + '</div>')
R.js("tl" + pop("#l5 .mk", S[4] + .05, False) + pop("#l5 .m1", at(4, .1)) + pop("#l5 .t1", at(4, .4), False) +
     f'  .to("#l5 .am", {{y:-120, x:60, rotation:40, opacity:0, duration:.45, ease:"power2.in"}}, {at(4, .62)})\n'
     f'  .set("#l5 .am", {{display:"none"}}, {at(4, .62) + .46})\n'
     + pop("#l5 .t2", at(4, .75), False) + ";\n")

# L6 recap
R.scene("l6", 5, 5, '<div class="rc"><h3>Teeno yaad rakho 📌</h3>'
        '<p class="p1"><b>✓</b> I have a car.</p><p class="p2"><b>✓</b> I am Rahul.</p><p class="p3"><b>✓</b> I agree.</p></div>')
R.js(f"""
tl.fromTo("#l6 .rc", {{opacity:0, y:80}}, {{opacity:1, y:0, duration:.4, ease:"back.out(1.6)"}}, {S[5]})
  .fromTo("#l6 .p1", {{opacity:0, x:-60}}, {{opacity:1, x:0, duration:.3}}, {at(5, .3)})
  .fromTo("#l6 .p2", {{opacity:0, x:-60}}, {{opacity:1, x:0, duration:.3}}, {at(5, .55)})
  .fromTo("#l6 .p3", {{opacity:0, x:-60}}, {{opacity:1, x:0, duration:.3}}, {at(5, .8)})
  .fromTo("#l6 .rc b", {{scale:0}}, {{scale:1, duration:.25, ease:"back.out(3)", stagger:{R.durs[5] * .25:.2f}}}, {at(5, .3) + .15});
""")

# L7 CTA
R.scene("cta", 6, 6, '<div class="flood"></div><div class="c0">💬</div><div class="c1">Bol<span>English</span></div>'
        '<div class="c2">Roz 1 galti, roz better</div>' f'<div class="c3">FOLLOW</div><div class="c4">{BRAND["handle"]}</div>')
R.js(f"""
tl.fromTo("#cta .flood", {{clipPath:"circle(0% at 50% 30%)"}}, {{clipPath:"circle(130% at 50% 30%)", duration:.55, ease:"power2.in"}}, {S[6]})
  .fromTo("#cta .c0", {{scale:0, rotation:-20}}, {{scale:1, rotation:0, duration:.4, ease:"back.out(2.6)"}}, {S[6] + .3})
  .fromTo("#cta .c1", {{opacity:0, y:30}}, {{opacity:1, y:0, duration:.4, ease:"back.out(2)"}}, {S[6] + .4})
  .fromTo("#cta .c2", {{opacity:0}}, {{opacity:1, duration:.3}}, {at(6, .3)})
  .fromTo("#cta .c3", {{scale:.4, opacity:0}}, {{scale:1, opacity:1, duration:.35, ease:"back.out(2.4)"}}, {at(6, .55)})
  .to("#cta .c3", {{scale:1.07, duration:.3, yoyo:true, repeat:5, ease:"sine.inOut"}}, {at(6, .55) + .4})
  .fromTo("#cta .c4", {{opacity:0, y:20}}, {{opacity:1, y:0, duration:.3}}, {at(6, .65)});
""")

CSS = f"""
@font-face {{ font-family: NU; src: url(assets/fonts/nunito-latin-900-normal.woff2); font-weight: 900; }}
@font-face {{ font-family: NU; src: url(assets/fonts/nunito-latin-800-normal.woff2); font-weight: 800; }}
@font-face {{ font-family: NU; src: url(assets/fonts/nunito-latin-600-normal.woff2); font-weight: 600; }}
body {{ font-family: NU, 'Noto Color Emoji', sans-serif; color:{NV}; font-weight:800; }}
#root {{ background: radial-gradient(circle at 20% 30%, #FBE3D9 0, transparent 35%), radial-gradient(circle at 85% 70%, #E3E6F7 0, transparent 35%), {BG}; }}
#chrome .hdr {{ position:absolute; left:40px; right:40px; top:150px; height:130px; background:{NV}; border-radius:36px; display:flex; align-items:center; padding:0 30px; }}
#chrome .av {{ width:84px; height:84px; border-radius:50%; background:{CO}; color:#fff; font-weight:900; font-size:52px; text-align:center; line-height:84px; margin-right:24px; }}
#chrome .nm {{ color:#fff; font-size:44px; font-weight:900; line-height:1.1; }}
#chrome .nm i {{ display:block; font-style:normal; font-weight:600; font-size:28px; color:#AEB4D8; }}
.cap p {{ position:absolute; bottom:{H - 1400}px; left:70px; right:70px; margin:0 auto; width:fit-content; max-width:940px; text-align:center;
         background:{NV}; color:#fff; font-size:54px; line-height:1.2; padding:14px 30px; border-radius:30px; }}
.hl {{ color:#FFB4B7; }} .ok {{ color:#FFB4B7; }}
.mk {{ position:absolute; left:60px; top:330px; font-size:40px; font-weight:900; color:#fff; background:{CO}; padding:8px 26px; border-radius:30px; letter-spacing:2px; }}
.mk.ok {{ background:{GR}; }}
.feed {{ position:absolute; left:50px; right:50px; top:430px; display:flex; flex-direction:column; gap:28px; }}
.b {{ max-width:780px; font-size:60px; line-height:1.2; padding:24px 34px 22px; border-radius:40px; box-shadow:0 8px 0 rgba(27,31,59,.12); }}
.b.me {{ align-self:flex-end; background:{CO}; color:#fff; border-bottom-right-radius:10px; }}
.b.te {{ align-self:flex-start; background:{WH}; color:{NV}; border-bottom-left-radius:10px; }}
.b i {{ display:block; text-align:right; font-style:normal; font-weight:600; font-size:24px; opacity:.8; margin-top:4px; }}
.b.dim {{ opacity:.45; }}
.b b {{ color:{CO}; font-weight:900; }} .b b.g {{ color:{GR}; }}
.b u, .b s {{ white-space:nowrap; }}
.b u {{ text-decoration-color:{CO}; text-decoration-thickness:5px; }}
.b s {{ text-decoration-thickness:6px; text-decoration-color:{RD}; }}
.am {{ display:inline-block; }}
#l6 .rc {{ position:absolute; left:70px; right:70px; top:360px; background:{WH}; border-radius:44px; padding:50px 60px; box-shadow:0 14px 0 rgba(27,31,59,.15); }}
#l6 h3 {{ font-size:62px; font-weight:900; margin-bottom:26px; color:{CO}; }}
#l6 p {{ font-size:76px; font-weight:900; line-height:1.55; }}
#l6 p b {{ display:inline-block; width:80px; height:80px; border-radius:50%; background:{GR}; color:#fff; font-size:52px; text-align:center; line-height:80px; margin-right:22px; vertical-align:8px; }}
#cta .flood {{ position:absolute; inset:0; background:{CO}; }}
#cta > div:not(.flood) {{ position:absolute; left:0; right:0; text-align:center; color:#fff; }}
#cta .c0 {{ top:300px; font-size:150px; }}
#cta .c1 {{ top:500px; font-size:150px; font-weight:900; letter-spacing:-3px; }}
#cta .c1 span {{ color:{NV}; }}
#cta .c2 {{ top:710px; font-size:58px; font-weight:800; }}
#cta .c3 {{ top:850px; left:320px !important; right:320px !important; font-size:66px; font-weight:900; background:{NV}; padding:18px 0; border-radius:50px; }}
#cta .c4 {{ top:1010px; font-size:54px; }}
"""
R.write(CSS, "BolEnglish — 3 common English mistakes (ExplainFrame Studio concept sample)")
