"""ExplainFrame Studio brand assets. python3 make.py -> ../*.png (needs google-chrome)."""
import pathlib, subprocess
HERE = pathlib.Path(__file__).resolve().parent
OUT = HERE.parent
C = {"ink": "#16122E", "ink2": "#2A2352", "coral": "#FF6B4A", "cream": "#FFF4E8", "sun": "#FFC24B", "mint": "#3DDBB0"}
FONTS = """@font-face{font-family:UB;src:url(unbounded-latin-900-normal.woff2);font-weight:900}
@font-face{font-family:SG;src:url(space-grotesk-latin-700-normal.woff2);font-weight:700}
@font-face{font-family:SG;src:url(space-grotesk-latin-500-normal.woff2);font-weight:500}
*{margin:0;padding:0}body{background:transparent}"""

def brackets(s=560, w=46, L=150, col=C["cream"]):
    o = (1000 - s) / 2; e = o + s
    p = lambda d: f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
    return (p(f"M{o} {o+L} V{o} H{o+L}") + p(f"M{e-L} {o} H{e} V{o+L}") +
            p(f"M{o} {e-L} V{e} H{o+L}") + p(f"M{e-L} {e} H{e} V{e-L}"))

PLAY = f'<path d="M430 370 L650 500 L430 630 Z" fill="{C["coral"]}" stroke="{C["coral"]}" stroke-width="40" stroke-linejoin="round"/>'
SPARK = lambda x, y, r, col=C["sun"]: (f'<path d="M{x} {y-r} Q{x} {y} {x+r} {y} Q{x} {y} {x} {y+r} Q{x} {y} {x-r} {y} Q{x} {y} {x} {y-r} Z" fill="{col}"/>')

def mark(variant="A", bg=True):
    back = f'<circle cx="500" cy="500" r="500" fill="{C["ink"]}"/>' if bg else ""
    if variant == "A":   # viewfinder + play + spark
        inner = brackets() + PLAY + SPARK(735, 265, 62)
    elif variant == "B": # viewfinder + EF monogram
        inner = brackets() + f'<text x="500" y="575" text-anchor="middle" font-family="UB" font-weight="900" font-size="230" fill="{C["cream"]}">E<tspan fill="{C["coral"]}">F</tspan></text>' + SPARK(735, 265, 55)
    elif variant == "D":  # "frame buddy": the viewfinder becomes a friendly face (mascot energy, like owl/character marks)
        inner = (brackets() + f'<circle cx="420" cy="460" r="38" fill="{C["cream"]}"/><circle cx="580" cy="460" r="38" fill="{C["cream"]}"/>'
                 f'<path d="M405 560 Q500 650 595 560" fill="none" stroke="{C["coral"]}" stroke-width="46" stroke-linecap="round"/>' + SPARK(735, 265, 55))
    elif variant == "A2": # A, simplified: no spark, single accent
        inner = brackets() + PLAY
    else:                # viewfinder + speech bubble with play (explainer = talk + video)
        inner = (brackets() + f'<path d="M340 360 h320 a40 40 0 0 1 40 40 v170 a40 40 0 0 1 -40 40 h-200 l-70 60 v-60 h-50 a40 40 0 0 1 -40 -40 v-170 a40 40 0 0 1 40 -40 Z" fill="{C["cream"]}"/>'
                 f'<path d="M455 420 L580 485 L455 550 Z" fill="{C["coral"]}" stroke="{C["coral"]}" stroke-width="24" stroke-linejoin="round"/>' + SPARK(735, 265, 55))
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 1000" width="100%" height="100%">{back}{inner}</svg>'

def shoot(name, html, w, h):
    f = HERE / f"_{name}.html"
    f.write_text(f"<!doctype html><html><head><meta charset=utf-8><style>{FONTS}html,body{{width:{w}px;height:{h}px;overflow:hidden}}</style></head><body>{html}</body></html>")
    out = OUT / f"{name}.png"
    subprocess.run(["google-chrome", "--headless=new", "--no-sandbox", "--hide-scrollbars", "--disable-gpu",
                    "--default-background-color=00000000", f"--window-size={w},{h}", f"--screenshot={out}", f.as_uri()],
                   check=True, capture_output=True)
    print("wrote", out.name)

# profile pictures (one per variant) — IG crops to a circle, the mark sits inside it
for v in ["A", "A2", "B", "C", "D"]:
    shoot(f"profile-{v}", f'<div style="width:1080px;height:1080px">{mark(v)}</div>', 1080, 1080)

# options sheet
cells = "".join(f'<div style="text-align:center"><div style="width:300px;height:300px;margin:0 auto">{mark(v)}</div>'
                f'<div style="font:700 30px SG;color:{C["cream"]};margin-top:18px">Option {v}</div></div>' for v in "ABC")
shoot("logo-options", f'<div style="width:1200px;height:520px;background:{C["ink2"]};display:flex;justify-content:space-around;align-items:center;'
      f'flex-direction:column"><div style="font:900 44px UB;color:{C["cream"]}">Explain<span style="color:{C["coral"]}">Frame</span> Studio</div>'
      f'<div style="display:flex;gap:70px">{cells}</div></div>', 1200, 520)

# highlight covers (IG shows them as small circles) — icon only, cream on ink
ICONS = {
  "samples": f'<rect x="330" y="300" width="340" height="400" rx="40" fill="none" stroke="{C["cream"]}" stroke-width="40"/><path d="M455 420 L580 500 L455 580 Z" fill="{C["coral"]}" stroke="{C["coral"]}" stroke-width="24" stroke-linejoin="round"/>',
  "how-it-works": f'<circle cx="320" cy="500" r="60" fill="{C["coral"]}"/><circle cx="500" cy="500" r="60" fill="{C["sun"]}"/><circle cx="680" cy="500" r="60" fill="{C["mint"]}"/><path d="M385 500 H435 M565 500 H615" stroke="{C["cream"]}" stroke-width="28" stroke-linecap="round"/>',
  "contact": f'<path d="M300 330 h400 a40 40 0 0 1 40 40 v220 a40 40 0 0 1 -40 40 h-250 l-90 80 v-80 h-60 a40 40 0 0 1 -40 -40 v-220 a40 40 0 0 1 40 -40 Z" fill="{C["cream"]}"/>'
             f'<circle cx="400" cy="480" r="28" fill="{C["coral"]}"/><circle cx="500" cy="480" r="28" fill="{C["coral"]}"/><circle cx="600" cy="480" r="28" fill="{C["coral"]}"/>',
}
for k, ic in ICONS.items():
    shoot(f"highlight-{k}", f'<div style="width:1080px;height:1080px"><svg viewBox="0 0 1000 1000" width="100%" height="100%"><circle cx="500" cy="500" r="500" fill="{C["ink"]}"/>{ic}</svg></div>', 1080, 1080)

# lowercase lockups (pattern seen on explainer studios: simple single-colour mark + lowercase wordmark)
for v in ["A", "D"]:
    shoot(f"lockup-{v}", f'<div style="width:1400px;height:420px;background:{C["cream"]};display:flex;align-items:center;gap:40px;padding-left:70px;box-sizing:border-box">'
          f'<div style="width:260px;height:260px">{mark(v)}</div><div><div style="font:900 104px UB;color:{C["ink"]};letter-spacing:-3px">explain<span style="color:{C["coral"]}">frame</span></div>'
          f'<div style="font:700 40px SG;color:{C["ink2"]};letter-spacing:14px;margin-top:6px">STUDIO</div></div></div>', 1400, 420)
cells = "".join(f'<div style="text-align:center"><div style="width:240px;height:240px;margin:0 auto">{mark(v)}</div>'
                f'<div style="font:700 28px SG;color:{C["cream"]};margin-top:14px">{v}</div>'
                f'<div style="width:56px;height:56px;margin:12px auto 0">{mark(v)}</div></div>' for v in ["A", "A2", "D"])
shoot("logo-options-2", f'<div style="width:1200px;height:520px;background:{C["ink2"]};display:flex;justify-content:space-around;align-items:center">{cells}</div>', 1200, 520)
