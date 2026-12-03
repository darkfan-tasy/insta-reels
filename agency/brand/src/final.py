"""FINAL brand (chosen 3 Dec 2026: T2 stacked wordmark). python3 final.py -> ../final/*.png
Palette: cream #F5F1EA, ink #14161C, coral #FF6B4A (accent only: the full stop + small details), grey #6B6660. Font: Space Grotesk 700/500."""
import pathlib, subprocess
HERE = pathlib.Path(__file__).resolve().parent; OUT = HERE.parent / "final"; OUT.mkdir(exist_ok=True)
FONTS = open(HERE / "make.py").read().split('FONTS = """')[1].split('"""')[0]
CREAM, INK, CORAL, GREY = "#F5F1EA", "#14161C", "#FF6B4A", "#6B6660"
def shoot(name, html, w, h):
    f = HERE / f"_{name}.html"
    f.write_text(f"<!doctype html><html><head><meta charset=utf-8><style>{FONTS}html,body{{width:{w}px;height:{h}px;overflow:hidden}}</style></head><body>{html}</body></html>")
    subprocess.run(["google-chrome", "--headless=new", "--no-sandbox", "--hide-scrollbars", "--disable-gpu", "--default-background-color=00000000",
                    f"--window-size={w},{h}", f"--screenshot={OUT / (name + '.png')}", f.as_uri()], check=True, capture_output=True)
    f.unlink(); print("wrote final/" + name + ".png")
WORD = lambda px, studio=True: (f'<div style="font:700 {px}px SG;color:{INK};letter-spacing:{-px*0.035}px;line-height:.98;text-align:left">explain<br>frame<span style="color:{CORAL}">.</span></div>'
    + (f'<div style="font:500 {px*0.3}px SG;color:{GREY};letter-spacing:{px*0.13}px;margin-top:{px*0.24}px;padding-left:{px*0.13}px">STUDIO</div>' if studio else ""))
# profile picture: text larger than the concept so it reads at ~110 px; IG crops to a circle, square bg is fine
shoot("profile-picture", f'<div style="width:1080px;height:1080px;background:{CREAM};display:flex;flex-direction:column;align-items:center;justify-content:center">{WORD(190)}</div>', 1080, 1080)
# horizontal lockup (portfolio page, email signature, reel end cards) — single line
shoot("wordmark-horizontal", f'<div style="width:1600px;height:400px;background:{CREAM};display:flex;align-items:center;justify-content:center;gap:34px">'
      f'<div style="font:700 150px SG;color:{INK};letter-spacing:-5px">explainframe<span style="color:{CORAL}">.</span></div>'
      f'<div style="font:500 44px SG;color:{GREY};letter-spacing:12px;margin-top:62px">STUDIO</div></div>', 1600, 400)
shoot("wordmark-horizontal-dark", f'<div style="width:1600px;height:400px;background:{INK};display:flex;align-items:center;justify-content:center;gap:34px">'
      f'<div style="font:700 150px SG;color:{CREAM};letter-spacing:-5px">explainframe<span style="color:{CORAL}">.</span></div>'
      f'<div style="font:500 44px SG;color:#A8A29A;letter-spacing:12px;margin-top:62px">STUDIO</div></div>', 1600, 400)
# highlight covers: same cream, one thin ink line icon + coral dot, matching the logo's restraint
ST = f'fill="none" stroke="{INK}" stroke-width="34" stroke-linecap="round" stroke-linejoin="round"'
ICON = {
 "samples": f'<rect x="330" y="290" width="340" height="420" rx="46" {ST}/><path d="M460 425 L575 500 L460 575 Z" {ST}/>',
 "how-it-works": f'<path d="M300 500 H700 M610 410 L700 500 L610 590" {ST}/><circle cx="300" cy="500" r="40" fill="{CORAL}"/>',
 "contact": f'<path d="M300 330 H700 A40 40 0 0 1 740 370 V600 A40 40 0 0 1 700 640 H460 L370 715 V640 H300 A40 40 0 0 1 260 600 V370 A40 40 0 0 1 300 330 Z" {ST}/>',
 "pricing": f'<path d="M370 330 H630 M370 430 H630 M430 330 Q600 330 600 430 Q600 530 430 530 L620 700" {ST}/>',
}
DOT = f'<circle cx="760" cy="760" r="34" fill="{CORAL}"/>'
for k, ic in ICON.items():
    shoot(f"highlight-{k}", f'<div style="width:1080px;height:1080px;background:{CREAM}"><svg viewBox="0 0 1000 1000" width="100%" height="100%">{ic}{DOT if k!="how-it-works" else ""}</svg></div>', 1080, 1080)
# preview sheet as people will see it on the profile
circ = lambda f, s: f'<img src="{(OUT / f).as_uri()}" style="width:{s}px;height:{s}px;border-radius:50%;border:2px solid #DDD">'
sheet = (f'<div style="width:1200px;height:700px;background:#FFFFFF;padding:60px;box-sizing:border-box;font-family:SG">'
         f'<div style="display:flex;gap:50px;align-items:center">{circ("profile-picture.png",200)}<div><div style="font:700 40px SG">explainframestudio</div>'
         f'<div style="font:500 28px SG;color:#333;margin-top:14px;line-height:1.4">ExplainFrame Studio 🎬<br>Explainer reels for edtech brands<br>Your concepts → reels that teach &amp; sell<br>DM "SAMPLE" for a free reel on your topic</div></div></div>'
         f'<div style="display:flex;gap:46px;margin-top:60px">' + "".join(
             f'<div style="text-align:center">{circ("highlight-"+k+".png",130)}<div style="font:500 24px SG;margin-top:10px">{t}</div></div>'
             for k, t in [("samples","Samples"),("how-it-works","How it works"),("pricing","Plans"),("contact","Contact")]) + '</div></div>')
shoot("profile-preview", sheet, 1200, 700)
