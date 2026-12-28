"""P4 — Touchstone Educationals "PTE Read Aloud: the 3-second rule" (personalised, sent privately). python3 build.py -> index.html
Render: npx --yes hyperframes@0.8.162 render --fps=30 --quality=high --output=out/p4-touchstone.mp4
Look: their site's deep indigo #393567 + blue #2572B6 on light grey #F6F6F6 cards; a clean test-screen UI (own design, not
Pearson's), rounded Nunito type, white caption cards. "Touchstone Educationals" plain-text wordmark (no copied logo art)."""
import pathlib, sys
HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent)]
from script import LINES, BRAND  # noqa: E402
from frame import Reel, H       # noqa: E402
import math, re, frame          # noqa: E402

def balanced(text, maxc=40):
    """like frame.chunks, but a long phrase is cut into EVEN pieces (no lone last word)"""
    out = []
    for part in re.split(r"(?<=[,?.…—:])\s+", text):
        ws = part.split(); n = max(1, math.ceil(len(frame.plain(part)) / maxc)); goal = len(frame.plain(part)) / n
        cur = ""
        for w in ws:
            if cur and len(frame.plain(cur + " " + w)) > goal + 4:
                out.append(cur); cur = w
            else:
                cur = (cur + " " + w).strip()
        out.append(cur)
    return _fix(out, maxc)
def _fix(out, maxc):
    merged = []
    for c in out:
        if merged and len(frame.plain(merged[-1] + " " + c)) <= maxc and not re.search(r"[?.…]['\"]?$", merged[-1]):
            merged[-1] += " " + c
        else:
            merged.append(c)
    fixed, open_ = [], None
    for c in merged:
        if open_: c = open_ + c
        open_ = None
        for x, y in (("*", "*"), ("{", "}")):
            if x == y and c.count(x) % 2: c += x; open_ = x
            if x != y and c.count(x) > c.count(y): c += y; open_ = x
        fixed.append(c)
    return fixed
frame.chunks = balanced

R = Reel(HERE, LINES, lead=.15, gap=.34, tail=1.3, maxc=36)
S, E, at, d = R.S, R.E, R.at, R.durs
IN, BL, BG, RED, GRN, GY = "#393567", "#2572B6", "#F6F6F6", "#E0484B", "#21A366", "#A9ADBF"

R.clip("top", 0, S[5], '<div class="top"><div class="wm"><i></i>Touchstone <b>Educationals</b></div>'
       '<div class="ex">PTE Academic</div></div>', track=1)

TXT = ("Urban infrastructure has developed rapidly over the past decade, and the phenomenon of smart cities is now "
       "changing how people live and work simultaneously.")
HARD = {"infrastructure", "phenomenon", "simultaneously."}
words = TXT.split()
def para(cls=""):
    return "".join(f'<span class="w{" hard" if w in HARD else ""}">{w}</span> ' for w in words)
mic = ('<svg viewBox="0 0 60 60" width="60" height="60"><rect x="20" y="6" width="20" height="32" rx="10" fill="#fff"/>'
       '<path d="M12 28 q0 16 18 16 q18 0 18 -16" stroke="#fff" stroke-width="5" fill="none"/><rect x="27" y="44" width="6" height="10" fill="#fff"/></svg>')

# L1-L3: the Read Aloud screen
R.scene("scr", 0, 2, f'<div class="screen"><div class="hd"><span>Read Aloud</span><span class="tm">Item 3 of 6</span></div>'
        f'<div class="txt">{para()}</div><div class="st"><div class="mic">{mic}<div class="off"></div></div>'
        '<div class="lab"><span class="rec"><i></i>Recording…</span><span class="stop">Recording stopped</span></div>'
        '<div class="trk"><div class="fill"></div></div></div></div>'
        '<div class="timer"><svg viewBox="0 0 220 220" width="300" height="300"><circle cx="110" cy="110" r="92" class="rb"/>'
        '<circle cx="110" cy="110" r="92" class="rf" pathLength="1"/></svg><div class="n"><span>1</span><span>2</span><span>3</span></div>'
        '<div class="sil">silence…</div></div>'
        '<div class="um">um… <b>phe-no…</b></div><div class="go">Keep going →</div><div class="moff">🎙️ Mic off after 3 s</div>')
k1, kh = 9, words.index("phenomenon")
R.js(f"""
tl.fromTo("#scr .screen", {{y:80, opacity:0}}, {{y:0, opacity:1, duration:.4, ease:"back.out(1.5)"}}, .02)
  .fromTo("#scr .rec i", {{opacity:1}}, {{opacity:.2, duration:.3, yoyo:true, repeat:{int(d[0]/.3)}}}, .2)
  .fromTo("#scr .w:nth-child(-n+{k1})", {{color:"{GY}"}}, {{color:"{IN}", duration:.1, stagger:{d[0]*.75/k1:.3f}}}, .3)
  .fromTo("#scr .fill", {{width:"0%"}}, {{width:"34%", duration:{S[1]-.3:.2f}, ease:"none"}}, .3)
  // L2: silence -> 1, 2, 3 -> mic stops
  .fromTo("#scr .timer", {{scale:.5, opacity:0}}, {{scale:1, opacity:1, duration:.3, ease:"back.out(2)"}}, {S[1]+.05})
  .fromTo("#scr .rf", {{strokeDashoffset:1}}, {{strokeDashoffset:0, duration:{d[1]*.62:.2f}, ease:"none"}}, {S[1]+.1})
""")
for k in range(3):
    t = S[1] + .1 + d[1] * .62 * k / 3
    R.js(f'tl.fromTo("#scr .n span:nth-child({k+1})", {{scale:1.6, opacity:0}}, {{scale:1, opacity:1, duration:.18}}, {t:.2f})'
         + (f'.to("#scr .n span:nth-child({k+1})", {{opacity:0, duration:.1}}, {t + d[1]*.62/3 - .08:.2f})' if k < 2 else "") + ";\n")
t3 = S[1] + .1 + d[1] * .62
R.js(f"""
tl.to("#scr .rf", {{stroke:"{RED}", duration:.1}}, {t3:.2f})
  .to("#scr .rec", {{opacity:0, duration:.1}}, {t3:.2f})
  .fromTo("#scr .stop", {{opacity:0}}, {{opacity:1, duration:.15}}, {t3:.2f})
  .to("#scr .mic", {{backgroundColor:"{GY}", duration:.2}}, {t3:.2f})
  .fromTo("#scr .off", {{scaleX:0}}, {{scaleX:1, duration:.2}}, {t3:.2f})
  .to("#scr .fill", {{backgroundColor:"{GY}", duration:.2}}, {t3:.2f})
  .to("#scr .screen", {{x:12, duration:.05, yoyo:true, repeat:5}}, {t3:.2f})
  .fromTo("#scr .moff", {{scale:0, opacity:0}}, {{scale:1, opacity:1, duration:.3, ease:"back.out(2.5)"}}, {t3:.2f})
  .to("#scr .moff", {{opacity:0, duration:.15}}, {S[2]})
  // L3: new attempt: stumble on 'phenomenon', skip it, keep going
  .to("#scr .timer", {{opacity:0, scale:.6, duration:.2}}, {S[2]})
  .set("#scr .rec", {{opacity:1}}, {S[2]}).set("#scr .stop", {{opacity:0}}, {S[2]})
  .set("#scr .off", {{scaleX:0}}, {S[2]}).set("#scr .mic", {{backgroundColor:"{BL}"}}, {S[2]})
  .set("#scr .fill", {{backgroundColor:"{BL}"}}, {S[2]})
  .fromTo("#scr .w:nth-child(n+{k1+1}):nth-child(-n+{kh})", {{color:"{GY}"}}, {{color:"{IN}", duration:.08, stagger:.07}}, {S[2]+.05})
  .fromTo("#scr .um", {{scale:0, opacity:0}}, {{scale:1, opacity:1, duration:.25, ease:"back.out(2.5)"}}, {S[2]+.15})
  .to("#scr .w:nth-child({kh+1})", {{color:"{RED}", textDecoration:"line-through", duration:.1}}, {S[2]+.25})
  .to("#scr .um", {{opacity:0, duration:.15}}, {at(2, .45)})
  .fromTo("#scr .go", {{x:-60, opacity:0}}, {{x:0, opacity:1, duration:.3, ease:"back.out(2)"}}, {at(2, .45)})
  .fromTo("#scr .w:nth-child(n+{kh+2})", {{color:"{GY}"}}, {{color:"{IN}", duration:.08, stagger:{d[2]*.5/(len(words)-kh-1):.3f}}}, {at(2, .45)})
  .to("#scr .fill", {{width:"92%", duration:{E[2]-S[2]:.2f}, ease:"none"}}, {S[2]});
""")

# L4: smooth & steady vs perfect & broken
import random
random.seed(4)
def bars(gaps):
    out = []
    for k in range(34):
        h = 0 if (gaps and k in (8, 9, 10, 18, 19, 26, 27, 28)) else random.randint(30, 100)
        out.append(f'<i style="height:{max(h, 6)}%"></i>')
    return "".join(out)
R.scene("wave", 3, 3, f'<div class="wc good"><div class="wt">Smooth &amp; steady <b>✓</b></div><div class="bars">{bars(False)}</div></div>'
        f'<div class="wc bad"><div class="wt">Perfect &amp; broken <b>✗</b></div><div class="bars">{bars(True)}</div></div>'
        '<div class="beats">beats</div>')
R.js(f"""
tl.fromTo("#wave .wc", {{x:-80, opacity:0}}, {{x:0, opacity:1, duration:.35, ease:"back.out(1.6)", stagger:.25}}, {S[3]})
  .fromTo("#wave .good i", {{scaleY:0}}, {{scaleY:1, duration:.2, stagger:.025}}, {S[3]+.15})
  .fromTo("#wave .bad i", {{scaleY:0}}, {{scaleY:1, duration:.2, stagger:.025}}, {S[3]+.4})
  .fromTo("#wave .beats", {{scale:0}}, {{scale:1, duration:.3, ease:"back.out(2.5)"}}, {at(3, .3)})
  .fromTo("#wave .good .wt b", {{scale:0}}, {{scale:1, duration:.3, ease:"back.out(3)"}}, {at(3, .55)})
  .fromTo("#wave .bad .wt b", {{scale:0}}, {{scale:1, duration:.3, ease:"back.out(3)"}}, {at(3, .8)});
""")

# L5: preparation time: mark the hard words
CNT = "".join(f'<i class="n{n}">{n}</i>' for n in range(30, 25, -1))
R.scene("prep", 4, 4, f'<div class="screen"><div class="hd"><span>Preparation</span><span class="tm">⏱ 00:<b class="c">{CNT}</b></span></div>'
        f'<div class="txt">{para()}</div><div class="tip">✏️ Mark the hard words first</div></div>')
R.js(f"""
tl.fromTo("#prep .screen", {{opacity:0, y:40}}, {{opacity:1, y:0, duration:.3}}, {S[4]})
  .fromTo("#prep .hard", {{backgroundSize:"0% 100%"}}, {{backgroundSize:"100% 100%", duration:.3, stagger:{d[4]*.25:.2f}}}, {S[4]+.35})
  .fromTo("#prep .tip", {{y:30, opacity:0}}, {{y:0, opacity:1, duration:.3, ease:"back.out(2)"}}, {at(4, .3)});
""")
for k, n in enumerate(range(29, 25, -1)):
    R.js(f'tl.set("#prep .n{n+1}", {{display:"none"}}, {S[4] + .5 + k * .5:.2f}).set("#prep .n{n}", {{display:"inline"}}, {S[4] + .5 + k * .5:.2f});\n')

# L6 CTA: indigo flood
R.scene("cta", 5, 5, '<div class="flood"></div><div class="c0">Practise PTE the right way</div>'
        '<div class="c1">Touchstone<br/><b>Educationals</b></div><div class="chips"><span>IELTS</span><span>PTE</span><span>TOEFL</span></div>'
        f'<div class="c3">FOLLOW</div><div class="c4">{BRAND["handle"]}</div>')
R.js(f"""
tl.fromTo("#cta .flood", {{clipPath:"circle(0% at 50% 40%)"}}, {{clipPath:"circle(140% at 50% 40%)", duration:.6, ease:"power2.in"}}, {S[5]})
  .fromTo("#cta .c0", {{opacity:0, y:-20}}, {{opacity:1, y:0, duration:.3}}, {S[5]+.35})
  .fromTo("#cta .c1", {{scale:.6, opacity:0}}, {{scale:1, opacity:1, duration:.45, ease:"back.out(2)"}}, {S[5]+.4})
  .fromTo("#cta .chips span", {{y:30, opacity:0}}, {{y:0, opacity:1, duration:.3, ease:"back.out(2)", stagger:.12}}, {S[5]+.7})
  .fromTo("#cta .c3", {{scale:.4, opacity:0}}, {{scale:1, opacity:1, duration:.4, ease:"back.out(2.4)"}}, {at(5, .55)})
  .to("#cta .c3", {{scale:1.07, duration:.3, yoyo:true, repeat:5, ease:"sine.inOut"}}, {at(5, .55)+.45})
  .fromTo("#cta .c4", {{opacity:0, y:20}}, {{opacity:1, y:0, duration:.3}}, {at(5, .55)+.2});
""")

CSS = f"""
@font-face {{ font-family: NU; src: url(assets/fonts/nunito-latin-900-normal.woff2); font-weight: 900; }}
@font-face {{ font-family: NU; src: url(assets/fonts/nunito-latin-800-normal.woff2); font-weight: 800; }}
@font-face {{ font-family: NU; src: url(assets/fonts/nunito-latin-600-normal.woff2); font-weight: 600; }}
body {{ background:{BG}; font-family: NU, 'Noto Color Emoji', sans-serif; color:{IN}; }}
#root {{ background: radial-gradient(circle at 15% 85%, #E3E9F5 0, transparent 45%), {BG}; }}
.top .wm {{ position:absolute; left:64px; top:160px; font-weight:800; font-size:46px; color:{IN}; }}
.top .wm b {{ font-weight:900; color:{BL}; }}
.top .wm i {{ display:inline-block; width:26px; height:26px; background:{BL}; border-radius:6px; margin-right:16px; transform:rotate(45deg); }}
.top .ex {{ position:absolute; right:64px; top:162px; font-weight:900; font-size:28px; color:{IN}; border:4px solid {IN}; padding:6px 18px; border-radius:30px; }}
.cap p {{ position:absolute; bottom:{H-1360}px; left:60px; right:60px; margin:0 auto; width:fit-content; max-width:960px; text-align:center;
         background:#fff; color:{IN}; font-weight:900; font-size:46px; line-height:1.2; padding:18px 32px; border-radius:20px;
         box-shadow: 0 8px 0 {IN}; border:4px solid {IN}; }}
.hl {{ color:{BL}; }} .ok {{ color:{BL}; }}
.screen {{ position:absolute; left:64px; right:64px; top:290px; background:#fff; border-radius:28px; overflow:hidden;
          box-shadow: 0 20px 50px rgba(57,53,103,.18); border:3px solid #E1E3EC; }}
.screen .hd {{ display:flex; justify-content:space-between; background:{IN}; color:#fff; font-weight:900; font-size:40px; padding:22px 36px; }}
.screen .hd .tm {{ font-weight:800; color:#C8C6E6; }}
.screen .txt {{ padding:36px 42px 26px; font-weight:800; font-size:54px; line-height:1.42; }}
#scr .w {{ color:{GY}; }}
#scr .st {{ display:flex; align-items:center; gap:22px; padding:16px 36px 34px; }}
#scr .mic {{ position:relative; flex:none; width:96px; height:96px; border-radius:50%; background:{BL}; display:flex; align-items:center; justify-content:center; }}
#scr .mic .off {{ position:absolute; left:10px; right:10px; top:44px; height:8px; background:{RED}; transform:rotate(-45deg) scaleX(0); border-radius:4px; }}
#scr .lab {{ position:relative; width:290px; height:50px; font-weight:900; font-size:34px; }}
#scr .lab span {{ position:absolute; left:0; top:4px; white-space:nowrap; }}
#scr .rec i {{ display:inline-block; width:20px; height:20px; border-radius:50%; background:{RED}; margin-right:10px; }}
#scr .stop {{ color:{RED}; opacity:0; }}
#scr .trk {{ flex:1; height:22px; border-radius:11px; background:#E6E8F0; overflow:hidden; }}
#scr .fill {{ height:100%; background:{BL}; border-radius:11px; }}
#scr .timer {{ position:absolute; left:390px; top:560px; width:300px; height:300px; background:#fff; border-radius:50%;
              box-shadow: 0 20px 60px rgba(57,53,103,.35); }}
#scr .timer .rb {{ fill:none; stroke:#E6E8F0; stroke-width:18; }}
#scr .timer .rf {{ fill:none; stroke:{IN}; stroke-width:18; stroke-dasharray:1; stroke-linecap:round; transform:rotate(-90deg); transform-origin:50% 50%; }}
#scr .timer .n span {{ position:absolute; left:0; right:0; top:62px; text-align:center; font-weight:900; font-size:140px; opacity:0; }}
#scr .timer .sil {{ position:absolute; left:0; right:0; top:206px; text-align:center; font-weight:800; font-size:28px; color:{GY}; }}
#scr .moff {{ position:absolute; left:64px; top:1110px; font-weight:900; font-size:46px; color:#fff; background:{RED}; padding:12px 30px; border-radius:40px; }}
#scr .um {{ position:absolute; left:64px; top:1110px; font-weight:900; font-size:46px; color:{RED}; background:#fff; padding:12px 28px;
           border-radius:30px; border:4px solid {RED}; }}
#scr .um b {{ font-style:italic; }}
#scr .go {{ position:absolute; left:64px; top:1110px; font-weight:900; font-size:50px; color:#fff; background:{BL}; padding:12px 34px; border-radius:40px; }}
#wave .wc {{ position:absolute; left:64px; right:64px; height:330px; background:#fff; border-radius:28px; padding:26px 36px;
            box-shadow: 0 16px 40px rgba(57,53,103,.15); }}
#wave .good {{ top:310px; border:5px solid {BL}; }} #wave .bad {{ top:800px; border:5px solid #D8DAE5; }}
#wave .wt {{ font-weight:900; font-size:48px; }}
#wave .good .wt b {{ color:{GRN}; display:inline-block; }} #wave .bad .wt b {{ color:{RED}; display:inline-block; }}
#wave .bad .wt {{ color:#8A8EA3; }}
#wave .bars {{ display:flex; align-items:center; gap:7px; height:190px; margin-top:16px; }}
#wave .bars i {{ flex:1; border-radius:6px; transform-origin:50% 50%; }}
#wave .good i {{ background:{BL}; }} #wave .bad i {{ background:{GY}; }}
#wave .beats {{ position:absolute; left:420px; top:682px; width:240px; text-align:center; font-weight:900; font-size:46px; color:#fff;
               background:{IN}; padding:10px 0; border-radius:40px; z-index:2; }}
#prep .hard {{ background: linear-gradient({BL}33, {BL}33) no-repeat 0 0 / 0% 100%; border-radius:8px; color:{BL}; box-decoration-break:clone; }}
#prep .w {{ color:{IN}; }}
#prep .hd .c {{ color:#fff; }} #prep .hd .c i {{ font-style:normal; display:none; }} #prep .hd .c .n30 {{ display:inline; }}
#prep .tip {{ margin:0 40px 34px; font-weight:900; font-size:42px; color:{IN}; background:#EEF2FA; border-radius:18px; padding:16px 24px; }}
#cta .flood {{ position:absolute; inset:0; background: linear-gradient(170deg, {IN} 0 60%, #2B2852 60%); }}
#cta > div:not(.flood) {{ position:absolute; left:0; right:0; text-align:center; color:#fff; }}
#cta .c0 {{ top:380px; font-weight:800; font-size:46px; color:#C8C6E6 !important; }}
#cta .c1 {{ top:460px; font-weight:900; font-size:116px; line-height:1.05; }}
#cta .c1 b {{ color:#7FB6EA; }}
#cta .chips {{ top:745px; }}
#cta .chips span {{ display:inline-block; font-weight:900; font-size:40px; background:#fff; color:{IN}; padding:8px 28px; border-radius:30px; margin:0 8px; }}
#cta .c3 {{ top:880px; left:320px !important; right:320px !important; font-weight:900; font-size:64px; background:{BL}; padding:16px 0; border-radius:50px; }}
#cta .c4 {{ top:1040px; font-weight:900; font-size:52px; }}
#cap6-1, #cap6-2 {{ display:none; }}
"""
R.write(CSS, "Touchstone Educationals — PTE Read Aloud: the 3-second rule (ExplainFrame Studio, private sample)")
