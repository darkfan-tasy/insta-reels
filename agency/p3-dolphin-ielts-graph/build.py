"""P3 — Dolphin Head Hunters "Stop writing 'increased'" (personalised, sent privately). python3 build.py -> index.html
Render: npx --yes hyperframes@0.8.162 render --fps=30 --quality=high --output=out/p3-dolphin.mp4
Look: a moving version of their poster reels: white page, navy #000080 header band, red #DB2131 diagonal stripes, amber #FCB900
detail, heavy Inter Display type. "Dolphin Head Hunters" as plain text (no copied logo art). One Task 1 line graph carries L1-L5."""
import pathlib, sys
HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent)]
from script import LINES, BRAND  # noqa: E402
from frame import Reel, H       # noqa: E402

R = Reel(HERE, LINES, lead=.15, gap=.32, tail=1.3, maxc=32)
S, E, at, d = R.S, R.E, R.at, R.durs
NV, RD, AM, GRN, BG, GR = "#000080", "#DB2131", "#FCB900", "#1E9E55", "#FFFFFF", "#B9BED6"

# chrome: navy header band with red stripe (poster look), all but the CTA
R.clip("band", 0, S[6], '<div class="band"><div class="stripe"></div><div class="wm">Dolphin <b>Head Hunters</b></div>'
       '<div class="sub">IELTS · PTE · Chandigarh</div><div class="task">WRITING TASK 1</div></div>', track=1)

# L1-L5: one line graph. Grey "increased x4" line first, then soared / climbed steadily / peaked at.
X0, Y0, X1, Y1 = 90, 470, 860, 50          # plot box (viewBox 0 0 900 540)
def py(p): return Y0 - (Y0 - Y1) * p / 100
grid = "".join(f'<line x1="{X0}" x2="{X1}" y1="{py(p)}" y2="{py(p)}" class="gl"/><text x="{X0-14}" y="{py(p)+9}" class="yl">{p}%</text>'
               for p in (0, 20, 40, 60, 80, 100))
years = "".join(f'<text x="{X0 + k*154}" y="{Y0+44}" class="xl">{2019+k}</text>' for k in range(6))
old = [(X0, py(12)), (X0+154, py(22)), (X0+308, py(31)), (X0+462, py(42)), (X0+616, py(50)), (X0+770, py(58))]
oldp = "M" + " L".join(f"{x} {y}" for x, y in old)
inc = "".join(f'<g class="inc i{k}"><rect x="{(old[k][0]+old[k+1][0])/2-88}" y="{(old[k][1]+old[k+1][1])/2-74}" width="176" height="46" rx="10"/>'
              f'<text x="{(old[k][0]+old[k+1][0])/2}" y="{(old[k][1]+old[k+1][1])/2-41}">increased</text></g>' for k in range(1, 5))
seg1 = f"M{X0} {py(10)} L{X0+150} {py(14)} L{X0+250} {py(52)}"                     # soared
st = [(X0+250, py(52))]
for k in range(4):
    x, y = st[-1]; st += [(x+60, y), (x+60, y - 14)]
seg2 = "M" + " L".join(f"{x} {y}" for x, y in st)                                   # climbed steadily
px_, pk = X0 + 650, py(80)
seg3 = f"M{st[-1][0]} {st[-1][1]} L{px_} {pk} L{X1} {py(66)}"                       # peaked at
svg = (f'<svg class="g" viewBox="0 0 900 540" width="900" height="540">{grid}{years}'
       f'<line x1="{X0}" x2="{X0}" y1="{Y1-10}" y2="{Y0}" class="ax"/><line x1="{X0}" x2="{X1+10}" y1="{Y0}" y2="{Y0}" class="ax"/>'
       f'<g id="oldg"><path class="old" d="{oldp}" pathLength="1"/>{inc}</g>'
       f'<path class="s s1" d="{seg1}" pathLength="1"/><path class="s s2" d="{seg2}" pathLength="1"/><path class="s s3" d="{seg3}" pathLength="1"/>'
       f'<g id="pk"><circle cx="{px_}" cy="{pk}" r="16" class="dot"/><rect x="{px_-150}" y="{pk-82}" width="300" height="52" rx="12" class="pkb"/>'
       f'<text x="{px_}" y="{pk-45}" class="pkt">peaked at 80%</text></g>'
       f'<g id="ar1"><text x="{X0+250}" y="{py(64)}" class="arr">↑</text></g></svg>')
cards = "".join(f'<div class="cd c{k}"><div class="num">{k}</div><div class="face"><div class="wd">{w}</div><div class="ds">{s}</div></div></div>'
                for k, (w, s) in enumerate([("SOARED", "sharp, big rise"), ("CLIMBED<br/>STEADILY", "slow, regular"), ("PEAKED AT", "the highest point")], 1))
R.scene("graph", 0, 4, f'<div class="title"><span>Still writing</span> <b>“increased”</b>?</div>'
        f'<div class="card">{svg}</div><div class="stamp">✗ SAME WORD ×4</div><div class="cards">{cards}</div>')
R.js(f"""
tl.fromTo("#graph .title", {{x:-60, opacity:0}}, {{x:0, opacity:1, duration:.35, ease:"power3.out"}}, .02)
  .fromTo("#graph .card", {{y:60, opacity:0}}, {{y:0, opacity:1, duration:.4, ease:"back.out(1.6)"}}, .1)
  .fromTo("#graph .old", {{strokeDashoffset:1}}, {{strokeDashoffset:0, duration:{d[0]*.55:.2f}, ease:"none"}}, .35)
  .fromTo("#graph .inc", {{scale:0, opacity:0, transformOrigin:"50% 50%"}}, {{scale:1, opacity:1, duration:.25, ease:"back.out(2.5)", stagger:{d[0]*.13:.2f}}}, .6)
  .fromTo("#graph .stamp", {{scale:2.5, opacity:0, rotation:-16}}, {{scale:1, opacity:1, rotation:-6, duration:.3, ease:"back.out(2)"}}, {at(0, .72)})
  .to("#graph .card", {{x:10, duration:.05, yoyo:true, repeat:5}}, {at(0, .72)})
  // L2: old line out, three numbered cards flip in
  .to("#graph .stamp, #oldg", {{opacity:0, duration:.25}}, {S[1]})
  .to("#graph .title", {{opacity:0, y:-20, duration:.25}}, {S[1]})
  .fromTo("#graph .cd", {{rotationY:90, opacity:0}}, {{rotationY:0, opacity:1, duration:.35, ease:"back.out(1.8)", stagger:.12}}, {S[1]+.05})
""")
for k, (seg, li) in enumerate([("s1", 2), ("s2", 3), ("s3", 4)], 1):
    R.js(f"""
tl.fromTo("#graph .{seg}", {{strokeDashoffset:1}}, {{strokeDashoffset:0, duration:{d[li]*.55:.2f}, ease:"power2.inOut"}}, {S[li]+.05})
  .to("#graph .c{k}", {{scaleX:0, duration:.14, ease:"power2.in"}}, {S[li]})
  .set("#graph .c{k} .num", {{opacity:0}}, {S[li]+.14})
  .set("#graph .c{k} .face", {{opacity:1}}, {S[li]+.14})
  .set("#graph .c{k}", {{borderStyle:"solid", borderColor:"{NV}", backgroundColor:"#fff", boxShadow:"8px 8px 0 {NV}"}}, {S[li]+.14})
  .to("#graph .c{k}", {{scaleX:1, duration:.2, ease:"back.out(2)"}}, {S[li]+.14})
  .fromTo("#graph .c{k}", {{y:0}}, {{y:-16, duration:.18, yoyo:true, repeat:1}}, {at(li, .5)});
""")
R.js(f"""
tl.fromTo("#ar1", {{opacity:0, y:30}}, {{opacity:1, y:0, duration:.3, ease:"back.out(2)"}}, {at(2, .45)})
  .to("#ar1", {{opacity:0, duration:.2}}, {S[3]})
  .fromTo("#pk", {{scale:0, transformOrigin:"{px_}px {pk}px"}}, {{scale:1, duration:.35, ease:"back.out(2.5)"}}, {at(4, .5)});
""")

# L6: band meter fills to 7+
ticks = "".join(f'<span>{n}</span>' for n in range(4, 10))
R.scene("band7", 5, 5, '<div class="words"><span>soared</span><span>climbed steadily</span><span>peaked at</span></div>'
        '<div class="mix">MIX THEM</div><div class="meter"><div class="trk"><div class="fill"></div></div>'
        f'<div class="ticks">{ticks}</div></div><div class="badge">Band 7+</div>')
R.js(f"""
tl.fromTo("#band7 .words span", {{y:-40, opacity:0}}, {{y:0, opacity:1, duration:.3, ease:"back.out(2)", stagger:.1}}, {S[5]})
  .fromTo("#band7 .mix", {{scale:.5, opacity:0}}, {{scale:1, opacity:1, duration:.3, ease:"back.out(2.4)"}}, {S[5]+.2})
  .fromTo("#band7 .meter", {{opacity:0}}, {{opacity:1, duration:.25}}, {S[5]+.3})
  .fromTo("#band7 .fill", {{width:"12%"}}, {{width:"74%", duration:1.3, ease:"power2.inOut"}}, {at(5, .3)})
  .fromTo("#band7 .badge", {{scale:0, rotation:-14}}, {{scale:1, rotation:-5, duration:.4, ease:"back.out(3)"}}, {at(5, .78)});
""")

# L7 CTA: navy flood with red stripe
R.scene("cta", 6, 6, '<div class="flood"></div><div class="rs"></div><div class="c0">Learn more with</div>'
        '<div class="c1">Dolphin<br/><b>Head Hunters</b></div><div class="c2">IELTS · PTE · Chandigarh</div>'
        f'<div class="c3">FOLLOW</div><div class="c4">{BRAND["handle"]}</div>')
R.js(f"""
tl.fromTo("#cta .flood", {{clipPath:"inset(0 0 100% 0)"}}, {{clipPath:"inset(0 0 0% 0)", duration:.45, ease:"power3.inOut"}}, {S[6]})
  .fromTo("#cta .rs", {{scaleX:0}}, {{scaleX:1, duration:.4, ease:"power3.out"}}, {S[6]+.3})
  .fromTo("#cta .c0", {{opacity:0}}, {{opacity:1, duration:.25}}, {S[6]+.3})
  .fromTo("#cta .c1", {{y:40, opacity:0}}, {{y:0, opacity:1, duration:.4, ease:"back.out(1.8)"}}, {S[6]+.4})
  .fromTo("#cta .c2", {{opacity:0}}, {{opacity:1, duration:.3}}, {S[6]+.7})
  .fromTo("#cta .c3", {{scale:.4, opacity:0}}, {{scale:1, opacity:1, duration:.4, ease:"back.out(2.4)"}}, {at(6, .5)})
  .to("#cta .c3", {{scale:1.07, duration:.3, yoyo:true, repeat:5, ease:"sine.inOut"}}, {at(6, .5)+.45})
  .fromTo("#cta .c4", {{opacity:0, y:20}}, {{opacity:1, y:0, duration:.3}}, {at(6, .5)+.2});
""")

CSS = f"""
@font-face {{ font-family: IN; src: local('Inter Black'); font-weight: 900; }}
@font-face {{ font-family: IN; src: local('Inter ExtraBold'); font-weight: 800; }}
@font-face {{ font-family: IN; src: local('Inter SemiBold'); font-weight: 600; }}
@font-face {{ font-family: ID; src: local('Inter Display Black'); font-weight: 900; }}
body {{ background:{BG}; font-family: IN, 'Noto Color Emoji', sans-serif; color:{NV}; }}
#root {{ background: linear-gradient(160deg, #fff 0 70%, #F2F3FA 70%); }}
.band {{ position:absolute; left:0; top:0; width:100%; height:300px; background:{NV}; overflow:hidden; }}
.band .stripe {{ position:absolute; left:-40px; right:-40px; top:268px; height:32px; background:{RD}; transform:rotate(-1.2deg); }}
.band .wm {{ position:absolute; left:64px; top:150px; font-family:ID; font-weight:900; font-size:52px; color:#fff; letter-spacing:-.5px; }}
.band .wm b {{ color:{AM}; }}
.band .sub {{ position:absolute; left:66px; top:216px; font-weight:600; font-size:30px; color:#C9CCF2; letter-spacing:2px; }}
.band .task {{ position:absolute; right:64px; top:160px; font-weight:900; font-size:26px; color:{NV}; background:{AM}; padding:8px 18px; border-radius:8px; letter-spacing:1px; }}
.cap p {{ position:absolute; bottom:{H-1400}px; left:70px; right:70px; margin:0 auto; width:fit-content; max-width:900px; text-align:center;
         background:{NV}; color:#fff; font-weight:800; font-size:48px; line-height:1.2; padding:16px 28px; border-left:14px solid {RD}; border-radius:6px; }}
.hl {{ color:{AM}; }} .ok {{ color:#7CF0A8; }}
#graph .title {{ position:absolute; left:64px; top:338px; font-family:ID; font-weight:900; font-size:62px; }}
#graph .title span {{ color:{NV}; }} #graph .title b {{ color:{RD}; }}
#graph .card {{ position:absolute; left:60px; top:430px; width:960px; height:580px; background:#fff; border:5px solid {NV}; border-radius:18px;
               box-shadow: 14px 14px 0 {RD}; padding:20px 30px; }}
#graph .g .gl {{ stroke:#E3E5F2; stroke-width:2; }} #graph .g .ax {{ stroke:{NV}; stroke-width:5; }}
#graph .g text {{ font-family: IN; }}
#graph .g .yl {{ font-weight:800; font-size:24px; fill:#7A7FA8; text-anchor:end; }}
#graph .g .xl {{ font-weight:800; font-size:24px; fill:#7A7FA8; text-anchor:middle; }}
#graph .g .old {{ fill:none; stroke:{GR}; stroke-width:9; stroke-linejoin:round; stroke-dasharray:1; }}
#graph .g .inc rect {{ fill:{RD}; }} #graph .g .inc text {{ fill:#fff; font-weight:900; font-size:30px; text-anchor:middle; }}
#graph .g .s {{ fill:none; stroke-width:12; stroke-linejoin:round; stroke-linecap:round; stroke-dasharray:1; stroke-dashoffset:1; }}
#graph .g .s1 {{ stroke:{RD}; }} #graph .g .s2 {{ stroke:{NV}; }} #graph .g .s3 {{ stroke:{AM}; }}
#graph .g .dot {{ fill:{AM}; stroke:{NV}; stroke-width:6; }} #graph .g .pkb {{ fill:{NV}; }}
#graph .g .pkt {{ fill:#fff; font-weight:900; font-size:32px; text-anchor:middle; }}
#graph .g .arr {{ fill:{RD}; font-weight:900; font-size:90px; text-anchor:middle; }}
#graph .stamp {{ position:absolute; left:290px; top:1060px; font-family:ID; font-weight:900; font-size:56px; color:{RD}; border:7px solid {RD};
                padding:8px 26px; border-radius:12px; background:#fff; }}
#graph .cards {{ position:absolute; left:60px; right:130px; top:1040px; display:flex; gap:22px; perspective:900px; }}
#graph .cd {{ flex:1; height:190px; background:#EEF0FA; border:5px dashed {GR}; border-radius:16px; text-align:center; position:relative; }}
#graph .cd .num {{ font-family:ID; font-weight:900; font-size:110px; line-height:180px; color:{GR}; }}
#graph .cd .num {{ position:absolute; inset:0; }}
#graph .cd .face {{ position:absolute; inset:0; opacity:0; }}
#graph .cd .wd {{ display:flex; align-items:center; justify-content:center; height:118px; font-family:ID; font-weight:900; font-size:40px; line-height:1.05; }}
#graph .cd .ds {{ display:block; font-weight:800; font-size:26px; color:#fff; background:{NV}; margin:0 16px; border-radius:8px; padding:6px 0; }}
#graph .c1 .wd {{ color:{RD}; }} #graph .c2 .wd {{ color:{NV}; }} #graph .c3 .wd {{ color:#C98F00; }}
#band7 .words {{ position:absolute; left:0; right:0; top:370px; text-align:center; }}
#band7 .words span {{ display:inline-block; font-weight:900; font-size:40px; margin:10px 8px; padding:10px 22px; border-radius:10px; color:#fff; }}
#band7 .words span:nth-child(1) {{ background:{RD}; }} #band7 .words span:nth-child(2) {{ background:{NV}; }}
#band7 .words span:nth-child(3) {{ background:{AM}; color:{NV}; }}
#band7 .mix {{ position:absolute; left:0; right:0; top:560px; text-align:center; font-family:ID; font-weight:900; font-size:120px; letter-spacing:-2px; }}
#band7 .meter {{ position:absolute; left:90px; right:90px; top:780px; }}
#band7 .trk {{ height:90px; border:6px solid {NV}; border-radius:45px; background:#EEF0FA; overflow:hidden; }}
#band7 .fill {{ height:100%; background: repeating-linear-gradient(-45deg, {GRN} 0 26px, #27B866 26px 52px); }}
#band7 .ticks {{ display:flex; justify-content:space-between; padding:14px 26px 0; font-weight:900; font-size:40px; color:#7A7FA8; }}
#band7 .badge {{ position:absolute; left:330px; top:1010px; font-family:ID; font-weight:900; font-size:100px; color:#fff; background:{GRN};
                padding:6px 40px; border-radius:20px; border:7px solid {NV}; box-shadow: 10px 10px 0 {NV}; }}
#cap7-1, #cap7-2, #cap7-3 {{ display:none; }}
#cta .flood {{ position:absolute; inset:0; background:{NV}; }}
#cta .rs {{ position:absolute; left:0; right:0; top:820px; height:30px; background:{RD}; transform-origin:0 50%; }}
#cta > div:not(.flood):not(.rs) {{ position:absolute; left:0; right:0; text-align:center; color:#fff; }}
#cta .c0 {{ top:380px; font-weight:800; font-size:46px; color:#C9CCF2 !important; }}
#cta .c1 {{ top:460px; font-family:ID; font-weight:900; font-size:120px; line-height:1.02; }}
#cta .c1 b {{ color:{AM}; }}
#cta .c2 {{ top:890px; font-weight:800; font-size:44px; letter-spacing:2px; }}
#cta .c3 {{ top:990px; left:320px !important; right:320px !important; font-family:ID; font-weight:900; font-size:64px; background:{RD}; padding:18px 0; border-radius:14px; }}
#cta .c4 {{ top:1150px; font-weight:900; font-size:50px; color:{AM} !important; }}
"""
R.write(CSS, "Dolphin Head Hunters — IELTS Task 1: beyond 'increased' (ExplainFrame Studio, private sample)")
