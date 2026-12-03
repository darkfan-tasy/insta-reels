"""P1 — IELTS Ninja "Word of the Day: melancholy" (personalised, sent privately). python3 build.py -> index.html
Render: npx --yes hyperframes@0.8.162 render --fps=30 --quality=high --output=out/p1-ieltsninja.mp4
Look: their feed's orange header band + navy + white; "IELTS Ninja" wordmark as plain text (no copied logo art)."""
import pathlib, sys
HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent)]
from script import LINES, BRAND  # noqa: E402
from frame import Reel, H       # noqa: E402

R = Reel(HERE, LINES, lead=.15, gap=.32, tail=1.3, maxc=62)
S, E, at, d = R.S, R.E, R.at, R.durs
O, N, RED, GRN, BG = "#F7931E", "#14213D", "#E63946", "#22A861", "#FFF8F0"

# chrome: orange header band (their Word-of-the-Day card look), whole reel except the CTA flood
R.clip("band", 0, S[5], f'<div class="band"><div class="wm">IELTS <b>Ninja</b></div><div class="wotd">WORD OF THE DAY</div>'
       f'<div class="day">Speaking · Band 7+</div></div>', track=1)

# L1 hook: crossed-out SAD
R.scene("hook", 0, 0, '<div class="chip">🎯 Want <b>Band 7</b> in Speaking?</div><div class="stop">Stop saying</div>'
        '<div class="sad"><span>“sad”</span><div class="strike"></div></div><div class="stamp">✗</div>')
R.js(f"""
tl.fromTo("#hook .chip", {{y:-30, opacity:0}}, {{y:0, opacity:1, duration:.35, ease:"back.out(2)"}}, .05)
  .fromTo("#hook .stop", {{opacity:0, y:20}}, {{opacity:1, y:0, duration:.3}}, {at(0, .5)})
  .fromTo("#hook .sad", {{scale:.6, opacity:0}}, {{scale:1, opacity:1, duration:.4, ease:"back.out(2.5)"}}, {at(0, .55)})
  .fromTo("#hook .strike", {{scaleX:0}}, {{scaleX:1, duration:.3, ease:"power2.out"}}, {at(0, .86)})
  .to("#hook .sad span", {{color:"#9AA3B5", duration:.2}}, {at(0, .86)})
  .fromTo("#hook .stamp", {{scale:2.4, opacity:0, rotation:-20}}, {{scale:1, opacity:1, rotation:-8, duration:.3, ease:"back.out(2)"}}, {at(0, .9)})
  .to("#hook .sad", {{x:8, duration:.05, yoyo:true, repeat:5}}, {at(0, .9)});
""")

# L2-L3: the word, then its meaning
letters = "".join(f'<span class="l">{c}</span>' for c in "melancholy")
syl = "".join(f'<span class="s">{s}</span>' + ('<i>·</i>' if k < 3 else '') for k, s in enumerate(["MEL", "uhn", "kol", "ee"]))
cloud = ('<svg class="cloud" viewBox="0 0 260 200" width="260" height="200">'
         f'<path d="M60 120 Q20 120 22 88 Q26 58 60 60 Q70 22 112 24 Q150 18 166 54 Q206 44 222 80 Q246 120 200 124 Z" '
         f'fill="#DDE3EE" stroke="{N}" stroke-width="7" stroke-linejoin="round"/>'
         + "".join(f'<path class="drop d{k}" d="M{70+k*40} 140 q-6 14 0 20 q6 -6 0 -20 z" fill="{O}" stroke="{N}" stroke-width="3"/>'
                   for k in range(4)) + '</svg>')
R.scene("word", 1, 2, f'<div class="was">sad <b>→</b></div><div class="big">{letters}</div><div class="ph">/ {syl} /</div>'
        f'<div class="pos">adjective · noun</div>'
        f'<div class="card">{cloud}<div class="mean">a <b>deep, quiet</b> sadness<br/>that <b>stays</b> for a while</div></div>')
R.js(f"""
tl.fromTo("#word .was", {{opacity:0, x:-30}}, {{opacity:1, x:0, duration:.3}}, {S[1]})
  .fromTo("#word .l", {{y:80, opacity:0, rotation:8}}, {{y:0, opacity:1, rotation:0, duration:.35, ease:"back.out(2.4)", stagger:.035}}, {at(1, .15)})
  .fromTo("#word .ph", {{opacity:0}}, {{opacity:1, duration:.3}}, {at(1, .55)})
  .fromTo("#word .s", {{color:"#9AA3B5"}}, {{color:"{O}", duration:.12, stagger:.14}}, {at(1, .6)})
  .fromTo("#word .pos", {{opacity:0}}, {{opacity:1, duration:.3}}, {at(1, .8)})
  // L3: word moves up, meaning card with rain cloud
  .to("#word .big", {{y:-150, scale:.78, duration:.5, ease:"power3.inOut"}}, {S[2]})
  .to("#word .ph", {{y:-185, duration:.5, ease:"power3.inOut"}}, {S[2]})
  .to("#word .was, #word .pos", {{opacity:0, duration:.25}}, {S[2]})
  .fromTo("#word .card", {{y:120, opacity:0}}, {{y:0, opacity:1, duration:.5, ease:"back.out(1.6)"}}, {S[2]+.15})
  .fromTo("#word .mean b", {{backgroundSize:"0% 40%"}}, {{backgroundSize:"100% 40%", duration:.3, stagger:.55}}, {at(2, .25)})
  .fromTo("#word .cloud", {{y:0}}, {{y:-10, duration:.8, yoyo:true, repeat:5, ease:"sine.inOut"}}, {S[2]+.4});
""")
for k in range(4):
    R.js(f'tl.fromTo("#word .d{k}", {{y:-10, opacity:0}}, {{y:40, opacity:1, duration:.6, ease:"power1.in", repeat:{int((E[2]-S[2])/.9)}, repeatDelay:.3}}, {S[2]+.5+k*.22:.2f});\n')

# L4: speaking-test chat
cand = "Rainy evenings make me a little".split()
cand_html = "".join(f'<span class="w">{w}</span> ' for w in cand) + '<span class="w key">melancholy.</span>'
R.scene("exam", 3, 3, '<div class="tag">🎙️ IELTS Speaking · Part 1</div>'
        '<div class="row ex"><div class="av">E</div><div class="bub">How do you feel about rainy days?</div></div>'
        '<div class="row me"><div class="bub typing"><i></i><i></i><i></i></div></div>'
        f'<div class="row me ans"><div class="bub">{cand_html}</div><div class="av">You</div></div>'
        '<div class="tick">✓ Band 7 vocabulary</div>')
R.js(f"""
tl.fromTo("#exam .tag", {{opacity:0, y:-20}}, {{opacity:1, y:0, duration:.3}}, {S[3]})
  .fromTo("#exam .ex", {{opacity:0, x:-60}}, {{opacity:1, x:0, duration:.35, ease:"back.out(1.8)"}}, {S[3]+.1})
  .fromTo("#exam .typing", {{opacity:0}}, {{opacity:1, duration:.15}}, {S[3]+.45})
  .fromTo("#exam .typing i", {{y:0}}, {{y:-10, duration:.18, yoyo:true, repeat:3, stagger:.08}}, {S[3]+.45})
  .to("#exam .typing", {{opacity:0, duration:.1}}, {at(3, .22)})
  .fromTo("#exam .ans", {{opacity:0, x:60}}, {{opacity:1, x:0, duration:.3, ease:"back.out(1.8)"}}, {at(3, .22)})
  .fromTo("#exam .ans .w", {{opacity:0}}, {{opacity:1, duration:.12, stagger:{d[3]*.6/6:.3f}}}, {at(3, .25)})
  .fromTo("#exam .key", {{scale:1}}, {{scale:1.12, duration:.2, yoyo:true, repeat:1}}, {at(3, .9)})
  .fromTo("#exam .tick", {{scale:0, rotation:-10}}, {{scale:1, rotation:-4, duration:.35, ease:"back.out(3)"}}, {at(3, .92)});
""")

# L5: band score — Lexical Resource bar climbs to 7+
crit = [("Fluency & Coherence", 62), ("Lexical Resource", 0), ("Grammar", 60), ("Pronunciation", 64)]
rows = "".join(f'<div class="cr{" lr" if n == "Lexical Resource" else ""}"><div class="cn">{n}</div>'
               f'<div class="track"><div class="fill" style="width:{w}%"></div></div></div>' for n, w in crit)
R.scene("score", 4, 4, f'<div class="sh">Speaking band criteria</div><div class="crit">{rows}'
        '<div class="scale"><span>5</span><span>6</span><span>7</span><span>8</span><span>9</span></div></div>'
        '<div class="b7">Band <b>7+</b></div>')
R.js(f"""
tl.fromTo("#score .sh", {{opacity:0, y:-20}}, {{opacity:1, y:0, duration:.3}}, {S[4]})
  .fromTo("#score .cr", {{opacity:0, x:-50}}, {{opacity:1, x:0, duration:.3, stagger:.1}}, {S[4]+.05})
  .fromTo("#score .lr .fill", {{width:"38%"}}, {{width:"88%", duration:1.1, ease:"power2.inOut"}}, {at(4, .45)})
  .fromTo("#score .lr", {{scale:1}}, {{scale:1.04, duration:.25, yoyo:true, repeat:1}}, {at(4, .7)})
  .fromTo("#score .b7", {{scale:0, rotation:-12}}, {{scale:1, rotation:-6, duration:.4, ease:"back.out(3)"}}, {at(4, .82)});
""")

# L6 CTA: orange flood, wordmark, follow
R.scene("cta", 5, 5, '<div class="flood"></div><div class="c1">IELTS <b>Ninja</b></div><div class="c2">a new word, every day</div>'
        '<div class="chips"><span>melancholy</span><span>meticulous</span><span>ubiquitous</span></div>'
        f'<div class="c3">FOLLOW</div><div class="c4">{BRAND["handle"]}</div>')
R.js(f"""
tl.fromTo("#cta .flood", {{clipPath:"circle(0% at 50% 8%)"}}, {{clipPath:"circle(150% at 50% 8%)", duration:.6, ease:"power2.in"}}, {S[5]})
  .fromTo("#cta .c1", {{scale:.5, opacity:0}}, {{scale:1, opacity:1, duration:.45, ease:"back.out(2.4)"}}, {S[5]+.35})
  .fromTo("#cta .c2", {{opacity:0, y:20}}, {{opacity:1, y:0, duration:.3}}, {S[5]+.6})
  .fromTo("#cta .chips span", {{opacity:0, y:30}}, {{opacity:1, y:0, duration:.3, ease:"back.out(2)", stagger:.15}}, {S[5]+.75})
  .fromTo("#cta .c3", {{scale:.4, opacity:0}}, {{scale:1, opacity:1, duration:.4, ease:"back.out(2.4)"}}, {at(5, .55)})
  .to("#cta .c3", {{scale:1.07, duration:.3, yoyo:true, repeat:5, ease:"sine.inOut"}}, {at(5, .55)+.45})
  .fromTo("#cta .c4", {{opacity:0, y:20}}, {{opacity:1, y:0, duration:.3}}, {at(5, .55)+.2});
""")

CSS = f"""
@font-face {{ font-family: IN; src: local('Inter Black'), local('Inter'); font-weight: 900; }}
@font-face {{ font-family: IN; src: local('Inter ExtraBold'); font-weight: 800; }}
@font-face {{ font-family: IN; src: local('Inter SemiBold'); font-weight: 600; }}
@font-face {{ font-family: IND; src: local('Inter Display Black'); font-weight: 900; }}
body {{ background:{BG}; font-family: IN, 'Noto Color Emoji', sans-serif; color:{N}; }}
#root {{ background: radial-gradient(circle at 80% 70%, #FFEBD3 0, transparent 50%), {BG}; }}
.band {{ position:absolute; left:0; top:0; width:100%; height:330px; background:{O}; border-bottom:10px solid {N}; }}
.band .wm {{ position:absolute; left:64px; top:150px; font-weight:800; font-size:44px; color:{N}; }}
.band .wm b {{ font-weight:900; color:#fff; }}
.band .wotd {{ position:absolute; left:64px; top:216px; font-family:IND; font-weight:900; font-size:70px; color:#fff; letter-spacing:1px; }}
.band .day {{ position:absolute; right:64px; top:158px; font-weight:800; font-size:28px; color:{O}; background:{N}; padding:8px 20px; border-radius:30px; }}
.cap p {{ position:absolute; bottom:{H-1360}px; left:64px; right:64px; margin:0 auto; width:fit-content; max-width:900px; text-align:center;
         background:{N}; color:#fff; font-weight:800; font-size:52px; line-height:1.2; padding:18px 30px; border-radius:22px; }}
.hl {{ color:{O}; }} .ok {{ color:{O}; }}
#hook .chip {{ position:absolute; left:64px; top:400px; font-weight:800; font-size:46px; background:#fff; border:5px solid {N}; padding:14px 30px; border-radius:50px; }}
#hook .chip b {{ color:{O}; }}
#hook .stop {{ position:absolute; left:0; right:0; top:600px; text-align:center; font-weight:900; font-size:76px; }}
#hook .sad {{ position:absolute; left:140px; right:140px; top:710px; text-align:center; }}
#hook .sad span {{ font-family:IND; font-weight:900; font-size:290px; line-height:1; }}
#hook .strike {{ position:absolute; left:20px; right:20px; top:150px; height:30px; background:{RED}; border-radius:15px; transform-origin:0 50%; transform:rotate(-6deg); }}
#hook .stamp {{ position:absolute; right:120px; top:650px; width:150px; height:150px; border-radius:50%; background:{RED}; color:#fff;
               font-size:100px; font-weight:900; text-align:center; line-height:150px; border:6px solid {N}; }}
#word .was {{ position:absolute; left:64px; top:420px; font-weight:800; font-size:52px; color:#9AA3B5; text-decoration:line-through; text-decoration-color:{RED}; text-decoration-thickness:6px; }}
#word .was b {{ text-decoration:none; color:{O}; display:inline-block; }}
#word .big {{ position:absolute; left:0; right:0; top:560px; text-align:center; font-family:IND; font-weight:900; font-size:168px; color:{O};
             -webkit-text-stroke:6px {N}; paint-order:stroke fill; letter-spacing:-2px; }}
#word .big .l {{ display:inline-block; }}
#word .ph {{ position:absolute; left:0; right:0; top:790px; text-align:center; font-weight:800; font-size:54px; }}
#word .ph i {{ font-style:normal; color:#9AA3B5; margin:0 8px; }}
#word .pos {{ position:absolute; left:0; right:0; top:885px; text-align:center; font-weight:600; font-size:38px; color:#6B7790; font-style:italic; }}
#word .card {{ position:absolute; left:90px; right:90px; top:700px; height:470px; background:#fff; border:6px solid {N}; border-radius:36px;
              box-shadow: 0 14px 0 {N}; text-align:center; }}
#word .cloud {{ margin-top:26px; }}
#word .mean {{ font-weight:800; font-size:56px; line-height:1.3; margin-top:6px; }}
#word .mean b {{ font-weight:900; background: linear-gradient({O}66, {O}66) no-repeat 0 85% / 0% 40%; }}
#exam .tag {{ position:absolute; left:64px; top:400px; font-weight:800; font-size:40px; background:{N}; color:#fff; padding:12px 28px; border-radius:40px; }}
#exam .row {{ position:absolute; left:64px; right:64px; display:flex; align-items:flex-end; gap:20px; }}
#exam .ex {{ top:520px; }}
#exam .me {{ top:720px; justify-content:flex-end; }}
#exam .av {{ flex:none; width:100px; height:100px; border-radius:50%; background:{N}; color:#fff; font-weight:900; font-size:36px; text-align:center; line-height:100px; }}
#exam .me .av {{ background:{O}; color:{N}; font-size:30px; }}
#exam .bub {{ font-weight:800; font-size:48px; line-height:1.25; padding:26px 34px; border-radius:36px; }}
#exam .ex .bub {{ background:#E6EAF2; border-bottom-left-radius:8px; max-width:760px; }}
#exam .me .bub {{ background:{O}; color:#fff; border-bottom-right-radius:8px; max-width:760px; border:5px solid {N}; }}
#exam .typing {{ padding:30px 40px; margin-right:120px; }}
#exam .typing i {{ display:inline-block; width:18px; height:18px; border-radius:50%; background:#fff; margin:0 6px; }}
#exam .key {{ display:inline-block; color:{N}; background:#fff; padding:0 12px; border-radius:12px; }}
#exam .tick {{ position:absolute; left:64px; top:1030px; font-weight:900; font-size:46px; color:#fff; background:{GRN}; padding:14px 30px; border-radius:40px; border:5px solid {N}; }}
#score .sh {{ position:absolute; left:64px; top:400px; font-weight:900; font-size:58px; }}
#score .crit {{ position:absolute; left:64px; right:64px; top:510px; background:#fff; border:6px solid {N}; border-radius:36px; padding:30px 40px 20px; box-shadow:0 14px 0 {N}; }}
#score .cr {{ margin-bottom:26px; padding:8px 14px; border-radius:20px; }}
#score .cn {{ font-weight:800; font-size:40px; margin-bottom:10px; }}
#score .track {{ height:34px; border-radius:17px; background:#E6EAF2; overflow:hidden; }}
#score .fill {{ height:100%; background:#9AA3B5; border-radius:17px; }}
#score .lr {{ background:#FFF1E0; outline:5px solid {O}; }}
#score .lr .cn {{ color:{O}; font-weight:900; }}
#score .lr .fill {{ background:{O}; }}
#score .scale {{ display:flex; justify-content:space-between; padding:0 14px; font-weight:800; font-size:30px; color:#9AA3B5; }}
#score .b7 {{ position:absolute; right:80px; top:1100px; font-weight:900; font-size:56px; background:{GRN}; color:#fff; padding:14px 34px; border-radius:50px; border:6px solid {N}; }}
#cta .flood {{ position:absolute; inset:0; background:{O}; }}
#cta > div:not(.flood) {{ position:absolute; left:0; right:0; text-align:center; }}
#cta .c1 {{ top:440px; font-family:IND; font-weight:900; font-size:150px; color:{N}; }}
#cta .c1 b {{ color:#fff; -webkit-text-stroke:6px {N}; paint-order:stroke fill; }}
#cta .c2 {{ top:640px; font-weight:800; font-size:54px; color:#fff; }}
#cta .chips {{ top:760px; }}
#cta .chips span {{ display:inline-block; font-weight:800; font-size:38px; background:#fff; color:{N}; padding:10px 24px; border-radius:30px; margin:0 8px; border:4px solid {N}; }}
#cta .c3 {{ top:900px; left:330px !important; right:330px !important; font-family:IND; font-weight:900; font-size:64px; color:#fff; background:{N}; padding:20px 0; border-radius:60px; }}
#cta .c4 {{ top:1060px; font-weight:900; font-size:52px; color:{N}; }}
"""
R.write(CSS, "IELTS Ninja — Word of the Day: melancholy (ExplainFrame Studio, private sample)")
