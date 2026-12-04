"""ExplainFrame Studio sample 01 — CodeNest Academy, "What is an API?".
Standalone HyperFrames composition with the client's own brand (no Reel to Hire kit / Ping).

  python3 build.py            -> index.html (uses voice/voNN.wav if present, else estimated timing, silent)
  npx --yes hyperframes@0.8.162 render --fps=30 --quality=high --output=out/sample01.mp4
"""
import html, json, pathlib, re, shutil, subprocess, sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from script import LINES, BRAND  # noqa: E402

W, H = 1080, 1920
C = {"bg": "#FFF6E9", "bg2": "#FDEBD3", "ink": "#1F1B3A", "orange": "#FF7A1A", "teal": "#12B5A5",
     "yellow": "#FFC93C", "red": "#EF4444", "green": "#16A34A", "skin": "#F1B98A", "white": "#FFFFFF", "mute": "#8A7F73"}
LEAD, GAP, TAIL, WPS = 0.15, 0.30, 1.2, 2.9

# ───────────────────────── timing ─────────────────────────
def _dur(p):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)],
                         capture_output=True, text=True).stdout.strip()
    return float(out)

def _plain(s):
    return re.sub(r"[*{}]", "", s)

voice = [HERE / "voice" / f"vo{i+1:02d}.wav" for i in range(len(LINES))]
have_voice = all(p.exists() for p in voice)
durs = [_dur(p) if have_voice else round(len(_plain(l["caption"]).split()) / WPS + .35, 2) for p, l in zip(voice, LINES)]
V, t = [], LEAD
for d in durs:
    V.append(round(t, 3)); t += d + GAP
TOTAL = round(t - GAP + TAIL, 2)
S = [0.0] + V[1:]
E = S[1:] + [TOTAL]
def at(i, f): return round(V[i] + durs[i] * f, 3)

# ───────────────────────── caption chunks ─────────────────────────
def chunks(text, maxc=40):
    parts = re.split(r"(?<=[,?.…—])\s+", text)
    out = []
    for p in parts:
        words, cur = p.split(), ""
        for w_ in words:
            if cur and len(_plain(cur + " " + w_)) > maxc:
                out.append(cur); cur = w_
            else:
                cur = (cur + " " + w_).strip()
        if cur:
            if out and len(_plain(out[-1] + " " + cur)) <= maxc and not re.search(r"[?.…]$", out[-1]):
                out[-1] += " " + cur
            else:
                out.append(cur)
    # carry unclosed markup across chunk boundaries
    fixed, open_ = [], None
    for c in out:
        if open_: c = open_ + c
        open_ = None
        for a, b in (("*", "*"), ("{", "}")):
            if a == b and c.count(a) % 2: c += a; open_ = a
            if a != b and c.count(a) > c.count(b): c += b; open_ = a
        fixed.append(c)
    return fixed

def rich(s):
    s = html.escape(s, quote=False)
    s = re.sub(r"\*(.+?)\*", r'<span class="hl">\1</span>', s)
    s = re.sub(r"\{(.+?)\}", r'<span class="ok">\1</span>', s)
    return s

caps = []
for i, ln in enumerate(LINES):
    cs = chunks(ln["caption"]); tot = sum(len(_plain(c)) for c in cs); a = V[i]
    for k, c in enumerate(cs):
        b = a + durs[i] * len(_plain(c)) / tot
        st = S[i] if k == 0 else a
        en = (E[i] if k == len(cs) - 1 else b)
        caps.append(f'<div class="clip cap" data-start="{st:.3f}" data-duration="{en-st:.3f}" data-track-index="5"><p>{rich(c)}</p></div>')
        a = b

# ───────────────────────── drawings (flat, ink outline) ─────────────────────────
INK = f'stroke="{C["ink"]}" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"'

def phone(x, y, w, h, inner="", pid=""):
    return (f'<g id="{pid}"><g transform="translate({x},{y})">'
            f'<rect width="{w}" height="{h}" rx="46" fill="{C["ink"]}"/>'
            f'<rect x="16" y="16" width="{w-32}" height="{h-32}" rx="34" fill="{C["white"]}"/>'
            f'<rect x="{w/2-40}" y="28" width="80" height="12" rx="6" fill="{C["ink"]}"/>{inner}</g></g>')

def kitchen(pid, x, y, label="KITCHEN"):
    return (f'<g id="{pid}"><g transform="translate({x},{y})">'
            f'<rect x="120" y="-40" width="34" height="70" fill="{C["mute"]}" {INK}/>'
            f'<path d="M-10 60 L100 -10 L210 60 Z" fill="{C["orange"]}" {INK}/>'
            f'<rect x="0" y="60" width="200" height="200" fill="{C["bg2"]}" {INK}/>'
            f'<rect x="20" y="80" width="160" height="44" rx="10" fill="{C["ink"]}"/>'
            f'<text x="100" y="112" text-anchor="middle" class="svgt" font-size="26" fill="{C["white"]}">{label}</text>'
            f'<rect x="70" y="150" width="60" height="110" rx="6" fill="{C["teal"]}" {INK} class="door"/>'
            f'<circle cx="118" cy="208" r="5" fill="{C["ink"]}"/></g></g>')

def waiter(pid, x, y):  # feet at (0,0)
    return (f'<g id="{pid}"><g transform="translate({x},{y})"><g class="wbody">'
            f'<rect x="-34" y="-110" width="26" height="110" rx="10" fill="{C["ink"]}"/>'
            f'<rect x="8" y="-110" width="26" height="110" rx="10" fill="{C["ink"]}"/>'
            f'<rect x="-52" y="-250" width="104" height="150" rx="30" fill="{C["white"]}" {INK}/>'
            f'<path d="M-52 -220 L-20 -250 L0 -150 L20 -250 L52 -220 L52 -120 Q0 -100 -52 -120 Z" fill="{C["ink"]}"/>'
            f'<path d="M-16 -246 L0 -234 L16 -246 L16 -222 L0 -234 L-16 -222 Z" fill="{C["red"]}"/>'
            f'<circle cx="0" cy="-300" r="48" fill="{C["skin"]}" {INK}/>'
            f'<path d="M-48 -312 Q-40 -356 0 -352 Q40 -356 48 -312 Q20 -330 -48 -312 Z" fill="{C["ink"]}"/>'
            f'<circle cx="-16" cy="-300" r="6" fill="{C["ink"]}"/><circle cx="16" cy="-300" r="6" fill="{C["ink"]}"/>'
            f'<path d="M-14 -278 Q0 -266 14 -278" fill="none" {INK}/>'
            f'<path d="M48 -220 L96 -250" {INK} fill="none" stroke-width="22"/>'
            f'<path d="M48 -220 L96 -250" stroke="{C["white"]}" stroke-width="12" stroke-linecap="round" fill="none"/>'
            f'<rect x="60" y="-270" width="110" height="12" rx="6" fill="{C["mute"]}" {INK}/>'
            f'<g class="ticket" opacity="0"><rect x="84" y="-330" width="64" height="62" rx="6" fill="{C["yellow"]}" {INK}/>'
            f'<path d="M96 -312 h40 M96 -296 h30" {INK}/></g>'
            f'<g class="plate" opacity="0"><path d="M70 -276 Q115 -350 160 -276 Z" fill="{C["mute"]}" {INK}/>'
            f'<circle cx="115" cy="-322" r="8" fill="{C["ink"]}"/></g>'
            f'<g class="badge" opacity="0"><rect x="-58" y="-200" width="116" height="54" rx="14" fill="{C["orange"]}" {INK}/>'
            f'<text x="0" y="-162" text-anchor="middle" class="svgt" font-size="34" fill="{C["white"]}">API</text></g>'
            f'</g></g></g>')

def customer(pid, x, y):  # table centre-bottom at (0,0)
    return (f'<g id="{pid}"><g transform="translate({x},{y})">'
            f'<circle cx="-40" cy="-250" r="40" fill="{C["skin"]}" {INK}/>'
            f'<path d="M-80 -160 Q-80 -205 -40 -205 Q0 -205 0 -160 L0 -100 L-80 -100 Z" fill="{C["teal"]}" {INK}/>'
            f'<circle cx="-52" cy="-254" r="5" fill="{C["ink"]}"/><circle cx="-28" cy="-254" r="5" fill="{C["ink"]}"/>'
            f'<path class="mouth" d="M-52 -234 Q-40 -226 -28 -234" fill="none" {INK}/>'
            f'<rect x="-120" y="-110" width="240" height="22" rx="8" fill="{C["orange"]}" {INK}/>'
            f'<rect x="-100" y="-88" width="16" height="88" fill="{C["ink"]}"/><rect x="84" y="-88" width="16" height="88" fill="{C["ink"]}"/>'
            f'<g class="food" opacity="0"><ellipse cx="50" cy="-118" rx="56" ry="12" fill="{C["white"]}" {INK}/>'
            f'<path d="M10 -124 Q50 -150 92 -124 Z" fill="{C["yellow"]}" {INK}/></g></g></g>')

def server(pid, x, y):
    rows = "".join(f'<rect x="14" y="{20+k*72}" width="172" height="56" rx="10" fill="{C["ink"]}"/>'
                   f'<circle cx="40" cy="{48+k*72}" r="9" class="led" fill="{C["green"]}"/>'
                   f'<rect x="64" y="{42+k*72}" width="100" height="10" rx="5" fill="{C["mute"]}"/>' for k in range(3))
    return (f'<g id="{pid}"><g transform="translate({x},{y})"><rect width="200" height="250" rx="20" fill="{C["bg2"]}" {INK}/>{rows}'
            f'<text x="100" y="300" text-anchor="middle" class="svgt" font-size="34" fill="{C["ink"]}">SERVER</text></g></g>')

def logo(size=90):
    return (f'<svg width="{size}" height="{size}" viewBox="0 0 100 100"><rect x="4" y="4" width="92" height="92" rx="26" fill="{C["orange"]}"/>'
            f'<path d="M22 64 Q50 92 78 64" fill="none" stroke="{C["ink"]}" stroke-width="8" stroke-linecap="round"/>'
            f'<text x="50" y="58" text-anchor="middle" font-family="SG" font-weight="700" font-size="34" fill="{C["white"]}">&lt;/&gt;</text></svg>')

def svg(inner, cls=""):
    return f'<svg class="full {cls}" viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg">{inner}</svg>'

def title(i, txt):
    return f'<div class="clip ttl" data-start="{S[i]}" data-duration="{E[i]-S[i]:.3f}" data-track-index="4"><h2>{txt}</h2></div>'

# ───────────────────────── scenes ─────────────────────────
scenes, js = [], []
def scene(sid, a, b, inner):
    scenes.append(f'<div id="{sid}" class="clip scene" data-start="{S[a]}" data-duration="{E[b]-S[a]:.3f}" data-track-index="2">{inner}</div>')

# L1 hook — frame 0 = thumbnail: title + phone mid-action
app_screen = (f'<rect x="36" y="70" width="288" height="70" rx="16" fill="{C["orange"]}"/>'
              f'<text x="180" y="116" text-anchor="middle" class="svgt" font-size="30" fill="#fff">FoodGo</text>'
              f'<g id="h-card"><rect x="36" y="170" width="288" height="210" rx="20" fill="{C["bg"]}" {INK}/>'
              f'<text x="180" y="250" text-anchor="middle" font-size="64">🥘</text>'
              f'<text x="180" y="300" text-anchor="middle" class="svgt" font-size="26" fill="{C["ink"]}">Masala Dosa</text>'
              f'<rect x="66" y="320" width="228" height="44" rx="22" fill="{C["green"]}"/>'
              f'<text x="180" y="350" text-anchor="middle" class="svgt" font-size="22" fill="#fff">ORDER PLACED ✓</text></g>'
              f'<rect x="36" y="400" width="288" height="26" rx="13" fill="{C["bg2"]}"/><rect x="36" y="440" width="200" height="26" rx="13" fill="{C["bg2"]}"/>')
scene("hook", 0, 0,
      f'<div class="k1 disp"><span class="hl">API</span> kya hai?</div><div class="k2">60 sec mein samjho 🍽️</div>' +
      svg(phone(120, 620, 360, 560, app_screen, "h-phone") +
          f'<path id="h-line" d="M500 900 L760 900" stroke="{C["ink"]}" stroke-width="8" stroke-dasharray="18 16" fill="none"/>'
          f'<g id="h-q"><circle cx="630" cy="900" r="52" fill="{C["yellow"]}" {INK}/><text x="630" y="924" text-anchor="middle" class="svgt" font-size="64" fill="{C["ink"]}">?</text></g>'
          + kitchen("h-kit", 750, 770, "MENU")))
js.append(f"""
tl.fromTo("#hook .k1", {{scale:1.12}}, {{scale:1, duration:.45, ease:"back.out(2.5)"}}, 0)
  .fromTo("#hook .k2", {{scale:1.2}}, {{scale:1, duration:.4, ease:"back.out(3)"}}, .15)
  .fromTo("#h-card", {{scale:.9, transformOrigin:"50% 50%"}}, {{scale:1, duration:.4, ease:"back.out(3)"}}, .1)
  .fromTo("#h-line", {{strokeDashoffset:0}}, {{strokeDashoffset:-136, duration:{E[0]:.2f}, ease:"none"}}, 0)
  .fromTo("#h-q", {{scale:0, transformOrigin:"50% 50%"}}, {{scale:1, duration:.4, ease:"back.out(3)"}}, {at(0,.45)})
  .to("#h-q", {{rotation:12, transformOrigin:"50% 50%", duration:.18, yoyo:true, repeat:5}}, {at(0,.6)})
  .to("#h-phone", {{y:-14, duration:.5, yoyo:true, repeat:3, ease:"sine.inOut"}}, .5);
""")

# L2 problem — two worlds, a wall between
scene("wall", 1, 1,
      svg(phone(80, 600, 260, 420, f'<text x="130" y="230" text-anchor="middle" font-size="90">📱</text>'
                f'<text x="130" y="330" text-anchor="middle" class="svgt" font-size="30" fill="{C["ink"]}">App</text>', "w-phone") +
          kitchen("w-kit", 740, 700, "KITCHEN") +
          f'<text x="210" y="1090" text-anchor="middle" class="svgt" font-size="34" fill="{C["ink"]}">Tumhara app</text>'
          f'<text x="840" y="1030" text-anchor="middle" class="svgt" font-size="34" fill="{C["ink"]}">Restaurant</text>'
          f'<g id="w-wall">' + "".join(
              f'<rect x="{480 + (r % 2) * 30 - 30 + c * 60}" y="{560 + r * 44}" width="60" height="44" fill="#C8553D" stroke="{C["ink"]}" stroke-width="5"/>'
              for r in range(12) for c in range(2)) + '</g>'
          f'<circle id="w-dot" cx="360" cy="800" r="22" fill="{C["orange"]}" {INK}/>'
          f'<g id="w-x" opacity="0"><circle cx="540" cy="470" r="50" fill="{C["red"]}" {INK}/>'
          f'<path d="M518 448 L562 492 M562 448 L518 492" stroke="#fff" stroke-width="12" stroke-linecap="round"/></g>'))
js.append(f"""
tl.fromTo("#w-phone", {{x:-300}}, {{x:0, duration:.5, ease:"back.out(1.6)"}}, {S[1]})
  .fromTo("#w-kit", {{x:300}}, {{x:0, duration:.5, ease:"back.out(1.6)"}}, {S[1]+.1})
  .fromTo("#w-wall", {{scaleY:0, transformOrigin:"50% 100%"}}, {{scaleY:1, duration:.6, ease:"power3.out"}}, {at(1,.35)})
  .fromTo("#w-dot", {{x:0, opacity:1}}, {{x:80, duration:.4, ease:"power2.in"}}, {at(1,.62)})
  .to("#w-dot", {{x:-60, duration:.35, ease:"power2.out"}}, {at(1,.62)+.4})
  .to("#w-wall", {{x:10, duration:.05, yoyo:true, repeat:5}}, {at(1,.62)+.4})
  .to("#w-x", {{opacity:1, duration:.01}}, {at(1,.66)})
  .fromTo("#w-x", {{scale:0, transformOrigin:"50% 50%"}}, {{scale:1, duration:.35, ease:"back.out(3)"}}, {at(1,.66)});
""")

# L3-L5 one evolving scene: waiter = API
scene("flow", 2, 4,
      '<div id="f-acr" class="acr"><b>A</b>pplication <b>P</b>rogramming <b>I</b>nterface</div>' +
      svg(customer("f-cust", 200, 1060) +
          f'<g id="f-app" opacity="0">' + phone(110, 640, 220, 360, f'<text x="110" y="200" text-anchor="middle" font-size="80">📱</text>') +
          f'<text x="220" y="1060" text-anchor="middle" class="svgt" font-size="34" fill="{C["ink"]}">APP</text></g>'
          + kitchen("f-kit", 745, 800) +
          f'<g id="f-srv" opacity="0">' + server("f-server", 745, 760) + '</g>'
          f'<g id="f-req" opacity="0"><path d="M350 660 L720 660" stroke="{C["orange"]}" stroke-width="10" fill="none"/>'
          f'<path d="M720 640 L748 660 L720 680 Z" fill="{C["orange"]}"/>'
          f'<rect x="420" y="582" width="230" height="52" rx="12" fill="{C["ink"]}"/>'
          f'<text x="535" y="618" text-anchor="middle" class="mono" font-size="28" fill="#fff">GET /menu</text>'
          f'<text x="535" y="566" text-anchor="middle" class="svgt" font-size="28" fill="{C["orange"]}">REQUEST</text></g>'
          f'<g id="f-res" opacity="0"><path d="M730 1150 L360 1150" stroke="{C["teal"]}" stroke-width="10" fill="none"/>'
          f'<path d="M360 1130 L332 1150 L360 1170 Z" fill="{C["teal"]}"/>'
          f'<rect x="350" y="1072" width="280" height="52" rx="12" fill="{C["ink"]}"/>'
          f'<text x="490" y="1108" text-anchor="middle" class="mono" font-size="26" fill="#fff">{{ "dosa": "✓" }}</text>'
          f'<text x="645" y="1108" class="svgt" font-size="28" fill="{C["teal"]}">RESPONSE</text></g>'
          + waiter("f-wait", 540, 1060) +
          f'<g id="f-pkt" opacity="0"><circle cx="0" cy="0" r="20" fill="{C["orange"]}" {INK}/></g>'))
# waiter path timings (line index 3 = "Tum order dete ho, waiter kitchen tak..., aur khana wapas laata hai...")
w_in, w_take, w_go, w_back, w_serve, w_door = S[2], at(3, .02), at(3, .2), at(3, .48), at(3, .62), at(3, .74)
js.append(f"""
tl.fromTo("#f-cust", {{opacity:0}}, {{opacity:0, duration:.01}}, {S[2]})
  .fromTo("#f-kit", {{opacity:0}}, {{opacity:0, duration:.01}}, {S[2]})
  .fromTo("#f-wait", {{x:0, y:400}}, {{y:0, duration:.55, ease:"back.out(1.5)"}}, {w_in})
  .fromTo("#f-acr", {{opacity:0, y:30}}, {{opacity:1, y:0, duration:.4, ease:"power3.out"}}, {at(2,.12)})
  .fromTo("#f-acr b", {{color:"{C['ink']}"}}, {{color:"{C['orange']}", duration:.2, stagger:.25}}, {at(2,.2)})
  .fromTo("#f-wait .badge", {{opacity:0, scale:.4, transformOrigin:"50% 50%"}}, {{opacity:1, scale:1, duration:.4, ease:"back.out(3)"}}, {at(2,.12)})
  .to("#f-wait .wbody", {{y:-14, duration:.18, yoyo:true, repeat:1}}, {at(2,.78)})
  .to("#f-acr", {{opacity:0, y:-20, duration:.3}}, {S[3]})
  .to("#f-wait .badge", {{opacity:0, duration:.25}}, {S[3]})
  // L4: customer + kitchen appear, waiter takes the order
  .to("#f-cust", {{opacity:1, duration:.35}}, {S[3]})
  .to("#f-kit", {{opacity:1, duration:.35}}, {S[3]+.1})
  .to("#f-wait", {{x:-170, duration:.5, ease:"power2.inOut"}}, {w_take})
  .to("#f-wait .ticket", {{opacity:1, duration:.15}}, {w_take+.5})
  .to("#f-wait", {{x:110, duration:.9, ease:"power2.inOut"}}, {w_go})
  .to("#f-wait .wbody", {{y:-10, duration:.15, yoyo:true, repeat:5}}, {w_go})
  .to("#f-kit .door", {{fill:"{C['yellow']}", duration:.15, yoyo:true, repeat:3}}, {w_go+.9})
  .to("#f-wait .ticket", {{opacity:0, duration:.1}}, {w_go+1.0})
  .to("#f-wait .plate", {{opacity:1, duration:.15}}, {w_go+1.1})
  .to("#f-wait", {{x:-150, duration:.9, ease:"power2.inOut"}}, {w_back})
  .to("#f-wait .wbody", {{y:-10, duration:.15, yoyo:true, repeat:5}}, {w_back})
  .to("#f-wait .plate", {{opacity:0, duration:.15}}, {w_serve})
  .to("#f-cust .food", {{opacity:1, duration:.2}}, {w_serve})
  .fromTo("#f-cust .food", {{scale:.5, transformOrigin:"50% 50%"}}, {{scale:1, duration:.35, ease:"back.out(3)"}}, {w_serve})
  .to("#f-cust .mouth", {{attr:{{d:"M-56 -236 Q-40 -216 -24 -236"}}, duration:.2}}, {w_serve})
  .to("#f-kit", {{scale:1.05, transformOrigin:"50% 50%", duration:.2, yoyo:true, repeat:1}}, {w_door})
  // L5: morph to tech — customer -> APP, kitchen -> SERVER, waiter wears API badge
  .to("#f-cust", {{opacity:0, duration:.3}}, {S[4]})
  .to("#f-kit", {{opacity:0, duration:.3}}, {S[4]})
  .to("#f-wait", {{x:0, duration:.4, ease:"power2.inOut"}}, {S[4]})
  .to("#f-app", {{opacity:1, duration:.35}}, {S[4]+.15})
  .to("#f-srv", {{opacity:1, duration:.35}}, {S[4]+.25})
  .to("#f-wait .badge", {{opacity:1, duration:.25}}, {S[4]+.2})
  .to("#f-req", {{opacity:1, duration:.3}}, {at(4,.12)})
  .to("#f-pkt", {{opacity:1, duration:.01}}, {at(4,.15)})
  .fromTo("#f-pkt", {{x:360, y:770}}, {{x:650, y:770, duration:.5, ease:"power1.inOut"}}, {at(4,.15)})
  .to("#f-pkt", {{x:740, y:860, duration:.6, ease:"power1.inOut"}}, {at(4,.38)})
  .to("#f-srv .led", {{fill:"{C['yellow']}", duration:.12, yoyo:true, repeat:5, stagger:.06}}, {at(4,.55)})
  .to("#f-pkt", {{fill:"{C['teal']}", duration:.01}}, {at(4,.62)})
  .to("#f-pkt circle", {{fill:"{C['teal']}", duration:.01}}, {at(4,.62)})
  .to("#f-res", {{opacity:1, duration:.3}}, {at(4,.62)})
  .to("#f-pkt", {{x:360, y:960, duration:.9, ease:"power1.inOut"}}, {at(4,.65)})
  .to("#f-pkt", {{opacity:0, duration:.15}}, {at(4,.65)+.9})
  .to("#f-app", {{scale:1.05, transformOrigin:"50% 50%", duration:.2, yoyo:true, repeat:1}}, {at(4,.65)+.9});
""")

# L6 examples
cards = [("🌦️", "Weather app", "Mausam ka data"), ("💸", "UPI payment", "Bank se baat"), ("🔐", "Google login", "Account check")]
ex = ""
for k, (em, name, sub) in enumerate(cards):
    y = 470 + k * 215
    ex += (f'<g class="ex" id="ex{k}"><rect x="110" y="{y}" width="840" height="180" rx="30" fill="{C["white"]}" {INK}/>'
           f'<text x="200" y="{y+118}" text-anchor="middle" font-size="84">{em}</text>'
           f'<text x="280" y="{y+82}" class="svgt" font-size="40" fill="{C["ink"]}">{name}</text>'
           f'<text x="280" y="{y+130}" class="svgb" font-size="30" fill="{C["mute"]}">{sub}</text>'
           f'<g class="exb"><rect x="760" y="{y+58}" width="150" height="64" rx="32" fill="{C["orange"]}"/>'
           f'<text x="835" y="{y+102}" text-anchor="middle" class="svgt" font-size="32" fill="#fff">API</text></g></g>')
scene("examples", 5, 5, svg(ex))
js.append(f"""
tl.fromTo("#examples .ex", {{x:-900}}, {{x:0, duration:.45, ease:"back.out(1.4)", stagger:{max(.3, durs[5]*.16):.2f}}}, {S[5]})
  .fromTo("#examples .exb", {{scale:1}}, {{scale:1.12, transformOrigin:"center", duration:.2, yoyo:true, repeat:1, stagger:.25}}, {at(5,.72)});
""")

# L7 magic — screen lifts, an API works behind it
magic_inner = (f'<rect x="16" y="16" width="328" height="528" rx="34" fill="{C["ink"]}"/>'
               f'<text x="180" y="230" text-anchor="middle" class="gear" font-size="110">⚙️</text>'
               f'<text x="180" y="340" text-anchor="middle" class="svgt" font-size="64" fill="{C["orange"]}">API</text>'
               f'<text x="180" y="400" text-anchor="middle" class="svgb" font-size="28" fill="#fff">kaam chalu hai…</text>'
               f'<g id="m-screen"><rect x="16" y="16" width="328" height="528" rx="34" fill="{C["white"]}"/>'
               f'<text x="180" y="260" text-anchor="middle" font-size="120">✨</text>'
               f'<text x="180" y="360" text-anchor="middle" class="svgt" font-size="36" fill="{C["ink"]}">Magic?</text></g>')
scene("magic", 6, 6, svg(f'<defs><clipPath id="m-clip"><rect x="376" y="596" width="328" height="528" rx="34"/></clipPath></defs>'
                         f'<g transform="translate(360,580)"><rect width="360" height="560" rx="46" fill="{C["ink"]}"/></g>'
                         f'<g clip-path="url(#m-clip)"><g transform="translate(360,580)">{magic_inner}</g></g>'
                         f'<text id="m-s1" x="250" y="560" font-size="70">✨</text><text id="m-s2" x="760" y="700" font-size="60">✨</text>'))
js.append(f"""
tl.fromTo("#magic svg", {{scale:.85, transformOrigin:"540px 860px"}}, {{scale:1, duration:.45, ease:"back.out(2)"}}, {S[6]})
  .fromTo("#m-s1, #m-s2", {{scale:0, transformOrigin:"center"}}, {{scale:1, duration:.3, ease:"back.out(3)", stagger:.15}}, {S[6]+.2})
  .to("#m-s1, #m-s2", {{rotation:20, transformOrigin:"center", duration:.3, yoyo:true, repeat:5}}, {S[6]+.5})
  .to("#m-screen", {{y:-560, duration:.6, ease:"power3.inOut"}}, {at(6,.5)})
  .to("#magic .gear", {{rotation:360, transformOrigin:"center", duration:2.5, ease:"none"}}, {at(6,.5)});
""")

# L8 CTA
scene("cta", 7, 7,
      f'<div class="c0">{logo(220)}</div><div class="c1 disp">{BRAND["name"].replace(" ", "<br/>")}</div>'
      f'<div class="c2">Tech concepts, simple tarike se</div><div class="c3">FOLLOW</div><div class="c4">{BRAND["handle"]}</div>')
js.append(f"""
tl.fromTo("#cta .c0", {{scale:0, rotation:-20}}, {{scale:1, rotation:0, duration:.5, ease:"back.out(2.5)"}}, {S[7]})
  .fromTo("#cta .c1", {{y:40, opacity:0}}, {{y:0, opacity:1, duration:.4}}, {S[7]+.2})
  .fromTo("#cta .c2", {{y:30, opacity:0}}, {{y:0, opacity:1, duration:.35}}, {S[7]+.4})
  .fromTo("#cta .c3", {{scale:.5, opacity:0}}, {{scale:1, opacity:1, duration:.45, ease:"back.out(2.2)"}}, {at(7,.6)})
  .to("#cta .c3", {{scale:1.07, duration:.3, yoyo:true, repeat:5, ease:"sine.inOut"}}, {at(7,.6)+.5})
  .fromTo("#cta .c4", {{y:30, opacity:0}}, {{y:0, opacity:1, duration:.35}}, {at(7,.6)+.2});
""")

titles = [title(1, "Problem 🤔"), title(2, "Enter: <span class='hl'>API</span>"), title(3, "Waiter = API 🍽️"),
          title(4, "Ab tech mein 💻"), title(5, "Har jagah APIs"), title(6, "Asli magic")]

# ───────────────────────── page ─────────────────────────
CSS = f"""
@font-face {{ font-family: UB; src: url(assets/fonts/unbounded-latin-900-normal.woff2); font-weight: 900; }}
@font-face {{ font-family: UB; src: url(assets/fonts/unbounded-latin-800-normal.woff2); font-weight: 800; }}
@font-face {{ font-family: SG; src: url(assets/fonts/space-grotesk-latin-700-normal.woff2); font-weight: 700; }}
@font-face {{ font-family: SG; src: url(assets/fonts/space-grotesk-latin-500-normal.woff2); font-weight: 500; }}
@font-face {{ font-family: 'Noto Color Emoji'; src: local('Noto Color Emoji'); }}
* {{ margin:0; padding:0; box-sizing:border-box; }}
html, body {{ width:{W}px; height:{H}px; overflow:hidden; background:{C['bg']}; }}
body {{ font-family: SG, 'Noto Color Emoji', sans-serif; color:{C['ink']}; }}
#root {{ position:relative; width:{W}px; height:{H}px; overflow:hidden; }}
.clip {{ position:absolute; inset:0; }}
#bg {{ background: radial-gradient(circle at 20% 15%, #FFE9CC 0, transparent 45%), radial-gradient(circle at 85% 80%, #FFE2C2 0, transparent 40%), {C['bg']}; }}
#bg .dots {{ position:absolute; inset:0; background-image: radial-gradient({C['bg2']} 3px, transparent 3px); background-size: 48px 48px; opacity:.9; }}
#progress {{ position:absolute; left:0; top:0; height:10px; width:100%; background:{C['orange']}; transform-origin:0 0; }}
.full {{ position:absolute; left:0; top:0; width:{W}px; height:{H}px; overflow:visible; }}
.svgt {{ font-family: SG; font-weight:700; }}
.svgb {{ font-family: SG; font-weight:500; }}
.mono {{ font-family: 'DejaVu Sans Mono', monospace; font-weight:700; }}
text {{ font-family: SG, 'Noto Color Emoji'; }}
.disp {{ font-family: UB; font-weight:900; letter-spacing:-1px; }}
.hl {{ color:{C['orange']}; }}
.ok {{ color:#4ADE80; }}
#brandbar {{ position:absolute; left:64px; top:190px; display:flex; align-items:center; gap:18px; }}
#brandbar span {{ font-family: UB; font-weight:800; font-size:34px; }}
#tag {{ position:absolute; right:130px; top:214px; font-size:24px; color:{C['mute']}; font-weight:500; }}
.ttl h2 {{ position:absolute; left:64px; top:330px; font-family: UB; font-weight:800; font-size:54px; }}
.cap {{ display:flex; justify-content:center; }}
.cap p {{ position:absolute; bottom:{H-1340}px; left:64px; right:130px; margin:0 auto; text-align:center; width:fit-content; max-width:886px;
         background:{C['ink']}; color:#fff; font-weight:700; font-size:54px; line-height:1.22; padding:18px 30px; border-radius:26px; text-wrap:balance; }}
#hook .k1 {{ position:absolute; left:64px; right:130px; top:300px; font-size:100px; white-space:nowrap; line-height:1.05; text-align:left; }}
#hook .k2 {{ position:absolute; left:64px; top:470px; font-size:44px; font-weight:700; background:{C['yellow']}; padding:10px 26px; border-radius:40px; border:5px solid {C['ink']}; }}
.acr {{ position:absolute; left:64px; right:130px; top:440px; text-align:center; font-size:46px; font-weight:700; }}
.acr b {{ font-family: UB; font-weight:900; font-size:60px; }}
#cta > div {{ position:absolute; left:0; right:0; text-align:center; }}
#cta .c0 {{ top:360px; }}
#cta .c1 {{ top:610px; font-size:84px; line-height:1.1; }}
#cta .c2 {{ top:830px; font-size:44px; font-weight:500; color:{C['mute']}; }}
#cta .c3 {{ top:910px; left:300px; right:300px; font-family: UB; font-weight:900; font-size:60px; color:#fff; background:{C['orange']}; padding:22px 0; border-radius:60px; border:6px solid {C['ink']}; }}
#cta .c4 {{ top:1060px; font-size:44px; font-weight:700; }}
"""

audio = []
if have_voice:
    audio = [f'<audio id="vo{i+1}" class="clip" src="voice/vo{i+1:02d}.wav" data-start="{V[i]}" data-duration="{durs[i]:.3f}" data-track-index="6" data-volume="1"></audio>'
             for i in range(len(LINES))]

page = f"""<!doctype html>
<html lang="en" data-resolution="portrait">
<head><meta charset="UTF-8"/><meta name="viewport" content="width={W}, height={H}"/>
<title>CodeNest Academy — What is an API? (ExplainFrame Studio sample)</title>
<script src="assets/gsap.min.js"></script><style>{CSS}</style></head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="{W}" data-height="{H}">
<div id="bg" class="clip" data-start="0" data-duration="{TOTAL}" data-track-index="0"><div class="dots"></div><div id="progress"></div></div>
<div id="chrome" class="clip" data-start="{E[0]}" data-duration="{S[7]-E[0]:.3f}" data-track-index="3">
  <div id="brandbar">{logo(70)}<span>CodeNest</span></div><div id="tag">sample · ExplainFrame Studio</div></div>
{chr(10).join(scenes)}
{chr(10).join(titles)}
{chr(10).join(caps)}
{chr(10).join(audio)}
</div>
<script>
window.__timelines = window.__timelines || {{}};
const tl = gsap.timeline({{ paused: true }});
tl.fromTo("#progress", {{scaleX:0}}, {{scaleX:1, duration:{TOTAL}, ease:"none"}}, 0);
document.querySelectorAll(".cap p").forEach(p => {{
  const st = +p.parentElement.dataset.start;
  if (st > .05) tl.fromTo(p, {{y:24, opacity:0, scale:.96}}, {{y:0, opacity:1, scale:1, duration:.22, ease:"back.out(2)"}}, st + .01);
}});
document.querySelectorAll(".ttl h2").forEach(h => tl.fromTo(h, {{y:-24, opacity:0}}, {{y:0, opacity:1, duration:.35, ease:"power3.out"}}, +h.parentElement.dataset.start + .02));
tl.fromTo("#brandbar", {{x:-40, opacity:0}}, {{x:0, opacity:1, duration:.4}}, {E[0]});
{"".join(js)}
window.__timelines["main"] = tl;
tl.seek(0);
</script>
</body></html>
"""

(HERE / "assets" / "fonts").mkdir(parents=True, exist_ok=True)
kit = HERE.parent.parent / "template" / "assets"
for p in kit.rglob("*"):
    if p.is_file():
        d = HERE / "assets" / p.relative_to(kit); d.parent.mkdir(parents=True, exist_ok=True)
        if not d.exists(): shutil.copy(p, d)
for f in ("hyperframes.json", "package.json"):
    src = HERE.parent.parent / "reel08-cdn" / f
    if not (HERE / f).exists(): shutil.copy(src, HERE / f)
(HERE / "index.html").write_text(page)
print(f"built index.html  total={TOTAL}s  voice={'yes' if have_voice else 'NO (estimated timing, silent)'}  captions={len(caps)}")
print("line starts:", V)
