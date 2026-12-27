#!/usr/bin/env python3
"""Reel 15 — Vertical vs Horizontal Scaling. Built on template/reelkit.py (see template/README.md).

  bash make_voice_aman.sh                             -> Parler "Aman" energetic takes A/C per line
  python3 ../template/pick_takes.py all-A             -> copy picks into voice/aman-energetic/
  python3 build.py voice/<name>                       -> index.html (render source)
  python3 build.py --preview voice/a voice/b          -> preview/reel-<name>.html
  npx --yes hyperframes@0.8.162 render --fps=30 --quality=high --output=out/reel15.mp4
"""
import pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parent / "template"))
sys.path.insert(0, str(ROOT))
import reelkit as rk  # noqa: E402
from script import SCRIPT  # noqa: E402

TARGET = None   # Reel 01 lesson: energetic Aman at natural speed. Set e.g. 60.0 to force a length.
# Reel 02 review: the kit defaults (0.14 s) squashed sentence breaks and switched scenes right on the last word.
rk.PAUSE_KEEP = 0.21   # internal pauses longer than this are shortened to it
rk.GAP = 0.30          # silence between lines (before the next scene starts)
VOICE = "voice/aman-energetic"   # picked takes land here (make_voice_aman.sh + pick_takes.py)

REEL = {
    "title": "Vertical vs Horizontal Scaling in 1 minute",
    # hook title lines: 1–2 short words per line, *x* = cyan. size ~100 for 8-9 letter words.
    # hook = frame 0 = grid thumbnail: big title + chip, plus your own "problem" visual (html/css/js/sfx) —
    # start mid-chaos, not on a static card. May be a function(tm) like the scenes. See reel01 for a full example.
    "hook": {"title": ["VERTICAL VS HORIZONTAL", "*SCALING*"], "chip": "INTERVIEW KA #1 SAWAAL", "size": 104,
             "ping": {"x": 70, "y": 700, "scale": .58},
             "html": "", "css": "", "js": 'P.face(0, "q", E[0] - .7);', "sfx": []},
    "cta": {"save": "SAVE KAR LO", "sub": "Roz 1 System Design concept", "next": "Next: *Next*", "follow_at": .5},
}

LINES = [{k: v for k, v in s.items() if k in ("caption", "title")} for s in SCRIPT]

# Middle scenes: cover line ranges (1-based, inclusive). Put visuals inside the stage box
# (top rk.LAYOUT['stage_y'], height rk.LAYOUT['stage_h'], x 64..950). JS gets: tl, S/E (scene
# start/end per line), V (voice start per line), TOK (colours), P (Ping: flick/hop/glow).
MAIN = {
    "id": "main-scene", "lines": (2, len(LINES) - 1),
    "html": """<div id="box"><div class="card" id="k1">Client</div><div class="card" id="k2">Server</div></div>""",
    "css": f"""
#box {{ position:absolute; left:0; top:{rk.LAYOUT['stage_y']}px; width:1080px; height:{rk.LAYOUT['stage_h']}px; }}
#box .card {{ position:absolute; top:240px; width:300px; height:130px; display:flex; align-items:center; justify-content:center;
  font-size:46px; font-weight:700; border-radius:26px; background:{rk.T['panel']}; border:4px solid {rk.T['cyan']}; }}
#k1 {{ left:110px; }} #k2 {{ left:620px; }}
""",
    "js": """
tl.from("#k1", { x: -300, opacity: 0, duration: .45, ease: "power3.out" }, S[1] + .1)
  .from("#k2", { x: 300, opacity: 0, duration: .45, ease: "power3.out" }, S[1] + .3);
P.flick(S[2] + .2);
P.glow(E[3] - 1.2);   // green antenna on the "aha" line
""",
    # SFX on the same beats: (time, "pop" | "ding" | "buzz" | "whoosh" | "tick"); whooshes on scene changes are automatic.
    # For exact sync, make the scene a function(tm) and compute times with tm.at(i, f) / tm.S / tm.E (see reel01).
    "sfx": [],
}


def build(voice=None, target=TARGET, out="index.html", prefix=""):
    return rk.build(ROOT, reel=REEL, lines=LINES, scenes=[MAIN], voice_dir=voice or VOICE,
                    target=target, out_name=out, prefix=prefix, defaults=[5.0] * len(LINES))


if __name__ == "__main__":
    rk.cli(build)
