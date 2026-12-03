"""Round 3: quiet, studio-like marks (wordmark/monogram first). python3 make3.py -> ../round3-*.png"""
import pathlib, subprocess
HERE = pathlib.Path(__file__).resolve().parent; OUT = HERE.parent
FONTS = open(HERE / "make.py").read().split('FONTS = """')[1].split('"""')[0]
def shoot(name, html, w, h):
    f = HERE / f"_{name}.html"
    f.write_text(f"<!doctype html><html><head><meta charset=utf-8><style>{FONTS}html,body{{width:{w}px;height:{h}px;overflow:hidden}}</style></head><body>{html}</body></html>")
    subprocess.run(["google-chrome", "--headless=new", "--no-sandbox", "--hide-scrollbars", "--disable-gpu", "--default-background-color=00000000",
                    f"--window-size={w},{h}", f"--screenshot={OUT / (name + '.png')}", f.as_uri()], check=True, capture_output=True)
    f.unlink()
def disc(bg, inner):
    return f'<div style="width:100%;height:100%;border-radius:50%;background:{bg};display:flex;align-items:center;justify-content:center;flex-direction:column;container-type:size">{inner}</div>'
T = [
 ("T1", "ef. monogram", disc("#14161C", '<div style="font:700 44cqw SG;color:#F5F1EA;letter-spacing:-2cqw;line-height:1">ef<span style="color:#FF6B4A">.</span></div>')),
 ("T2", "stacked wordmark", disc("#F5F1EA", '<div style="font:700 13.5cqw SG;color:#14161C;letter-spacing:-.5cqw;line-height:1;text-align:left">explain<br>frame<span style="color:#FF6B4A">.</span></div>'
        '<div style="font:500 4.6cqw SG;color:#6B6660;letter-spacing:1.6cqw;margin-top:3cqw;align-self:center">STUDIO</div>')),
 ("T3", "serif EF", disc("#1F3A5F", '<div style="font:700 40cqw \'Noto Serif\',serif;color:#F5F1EA;letter-spacing:-1cqw;line-height:1">EF</div>')),
 ("T4", "ef. on coral", disc("#FF6B4A", '<div style="font:700 44cqw SG;color:#FFFFFF;letter-spacing:-2cqw;line-height:1">ef<span style="color:#14161C">.</span></div>')),
]
for k, _, h in T:
    shoot(f"round3-profile-{k}", f'<div style="width:1080px;height:1080px">{h}</div>', 1080, 1080)
cells = "".join(f'<div style="text-align:center"><div style="width:230px;height:230px;margin:0 auto">{h}</div>'
                f'<div style="font:700 24px SG;color:#14161C;margin-top:14px">{k} · {t}</div>'
                f'<div style="width:54px;height:54px;margin:12px auto 0">{h}</div></div>' for k, t, h in T)
shoot("round3-options", f'<div style="width:1300px;height:470px;background:#FFFFFF;display:flex;justify-content:space-around;align-items:center">{cells}</div>', 1300, 470)
