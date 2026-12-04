"""Round 2 logo concepts. python3 make2.py -> ../round2-*.png"""
import pathlib, subprocess
HERE = pathlib.Path(__file__).resolve().parent; OUT = HERE.parent
FONTS = open(HERE / "make.py").read().split('FONTS = """')[1].split('"""')[0]

def shoot(name, html, w, h):
    f = HERE / f"_{name}.html"
    f.write_text(f"<!doctype html><html><head><meta charset=utf-8><style>{FONTS}html,body{{width:{w}px;height:{h}px;overflow:hidden}}</style></head><body>{html}</body></html>")
    subprocess.run(["google-chrome", "--headless=new", "--no-sandbox", "--hide-scrollbars", "--disable-gpu",
                    "--default-background-color=00000000", f"--window-size={w},{h}", f"--screenshot={OUT / (name + '.png')}", f.as_uri()],
                   check=True, capture_output=True)
    f.unlink()

def svg(bg, inner, defs=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 1000" width="100%" height="100%"><defs>{defs}</defs>'
            f'<circle cx="500" cy="500" r="500" fill="{bg}"/>{inner}</svg>')

G = lambda i, a, b: f'<linearGradient id="{i}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient>'

# P — pencil whose sharpened tip is the play button (teach + video)
pencil = svg("url(#gP)",
  '<g transform="rotate(-0 500 500)">'
  '<rect x="215" y="420" width="70" height="160" rx="34" fill="#FF8FB1"/>'
  '<rect x="270" y="420" width="50" height="160" fill="#C9CFE0"/>'
  '<rect x="318" y="420" width="300" height="160" fill="#FFC93C"/>'
  '<rect x="318" y="473" width="300" height="54" fill="#FFB020"/>'
  '<path d="M616 420 L790 500 L616 580 Z" fill="#FFE1B3" stroke="#FFE1B3" stroke-width="18" stroke-linejoin="round"/>'
  '<path d="M735 475 L795 500 L735 525 Z" fill="#1B1640" stroke="#1B1640" stroke-width="14" stroke-linejoin="round"/>'
  '</g>', G("gP", "#5B3DF5", "#2A1B8F"))

# Q — bold rounded play with a "chalk" underline swoosh (minimal, app-icon feel)
play = svg("url(#gQ)",
  '<path d="M395 300 Q395 262 430 280 L715 460 Q745 480 715 500 L430 680 Q395 698 395 660 Z" fill="#FFFFFF"/>'
  '<path d="M300 790 Q500 730 720 785" fill="none" stroke="#FFE066" stroke-width="40" stroke-linecap="round"/>',
  G("gQ", "#FF7A45", "#FF3D6E"))

# R — lowercase "ef" monogram, the e's bar continues into a play arrow
mono = svg("url(#gR)",
  '<text x="470" y="640" text-anchor="middle" font-family="UB" font-weight="900" font-size="420" fill="#FFFFFF" letter-spacing="-20">ef</text>'
  '<path d="M705 330 L790 380 L705 430 Z" fill="#3DDBB0" stroke="#3DDBB0" stroke-width="16" stroke-linejoin="round"/>',
  G("gR", "#14B8A6", "#0F4C81"))

# S — light bulb whose glass holds a play button (idea explained in video)
bulb = svg("#FFF4E8",
  '<path d="M500 210 C350 210 265 320 265 440 C265 530 315 590 365 640 C395 670 405 700 405 735 L595 735 C595 700 605 670 635 640 C685 590 735 530 735 440 C735 320 650 210 500 210 Z" fill="#FFC93C"/>'
  '<path d="M455 385 L600 470 L455 555 Z" fill="#16122E" stroke="#16122E" stroke-width="30" stroke-linejoin="round"/>'
  '<rect x="410" y="760" width="180" height="34" rx="17" fill="#16122E"/><rect x="430" y="812" width="140" height="34" rx="17" fill="#16122E"/>')

concepts = [("P", "Pencil-play", pencil), ("Q", "Bold play", play), ("R", "ef monogram", mono), ("S", "Idea bulb", bulb)]
for k, _, s in concepts:
    shoot(f"round2-profile-{k}", f'<div style="width:1080px;height:1080px">{s}</div>', 1080, 1080)
cells = "".join(f'<div style="text-align:center"><div style="width:230px;height:230px;margin:0 auto">{s}</div>'
                f'<div style="font:700 26px SG;color:#16122E;margin-top:14px">{k} · {t}</div>'
                f'<div style="width:54px;height:54px;margin:12px auto 0">{s}</div></div>' for k, t, s in concepts)
shoot("round2-options", f'<div style="width:1300px;height:470px;background:#F4F1EC;display:flex;justify-content:space-around;align-items:center">{cells}</div>', 1300, 470)
