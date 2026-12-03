# Reel template — Reel to Hire (@reeltohire)

Everything brand-level lives here, so a new reel is: script.py (lines) + one middle scene. Default length: ~60 s, self-contained.

```
template/
  reelkit.py      shared builder: tokens, Ping, layout/safe zones, captions, voice tightening, HyperFrames wiring
  new_reel.py     scaffolds reelNN-slug/ from skeleton/
  skeleton/       script.py + build.py (fill-in), make_voice.sh (Piper + Mac `say` placeholders), package.json, hyperframes.json
  assets/         gsap.min.js + Space Grotesk / Unbounded woff2 (copied into each reel on build)
```

> **Full end-to-end process (script → voice → render → verify → cover → post → metrics): ../PLAYBOOK.md.**
> The block below is the older placeholder-voice quick start; the final voice is `make_voice_aman.sh` + `pick_takes.py`.

## New reel in 5 steps
```bash
cd ~/Repo/insta-reels
python3 template/new_reel.py 02 round-robin "Round Robin" --next "Least Connections"
cd reel02-round-robin
# 1. script.py: one entry per voice line (caption + Devanagari "hi" + Roman "en"); line 1 = hook, last = CTA
# 2. build.py: the MAIN scene visuals (and REEL hook/CTA text)
bash make_voice.sh                               # placeholder voices -> voice/piper-pratham, piper-priyamvada, lekha, rishi
python3 build.py voice/piper-pratham             # -> index.html, prints total length
python3 build.py --preview voice/piper-pratham   # -> preview/reel-piper-pratham.html for the browser player
npx --yes hyperframes@0.8.162 render --fps=30 --quality=high --output=out/reel02.mp4
```

## What the kit gives every reel
- **Brand** (from brand/ping/README.md): navy `#0A1222`/`#1A2B4C` background, cyan `#38BDF8` accent,
  green `#22C55E` for success / "hired" / CTA, red `#F43F5E` only for failures. Unbounded 800/900 for display, Space Grotesk 500/700 for text.
- **Ping**: exact README geometry, its own identity — no text next to it. Pops in big on the hook (frame 0 is already
  a full title card), flies to the top-left corner badge, returns for the CTA with a green antenna (@reeltohire shows only on the CTA). Cursor blinks 530/530 ms the whole reel.
  Reactions to call from scene JS: `P.flick(t)` (ears ±6°, 180 ms), `P.hop(t)`, `P.glow(t, TOK.green, hold)` (antenna lights up).
  Face expressions (`?`, `!`, `✓`) are NOT used yet — the brand README asks for a designer expression sheet first.
- **Safe zones**: Ping badge at y 240, scene title y 392, stage y 450–1100, captions bottom-anchored at y 1250 (≈65 %, above
  IG's caption/username overlay), right edge ≤ 950 (like/comment/share column). Hook title sits inside the 3:4 grid crop.
- **Hook**: frame 0 is the grid thumbnail — big title + chip on screen from the first frame, over a reel-specific
  "problem" visual (start mid-chaos). Ping sits in the hook scene, then flies to its corner badge.
- **Ping faces** (provisional until the designer's expression sheet): `P.face(t, "q"|"x"|"ok", hold)` = ? / ! / ✓.
- **SFX**: synthesised in the kit (no downloads) and mixed to `audio/sfx-<voice>.wav`: whoosh on every scene change
  (automatic), plus scene cues `pop` (request lands), `ding` (green / ✓), `buzz` (DOWN / failure), `tick` (heartbeat).
  Music is added in the Instagram editor (~10–15 %).
- **Camera**: `cam("#yourStageBox", t, {scale, x, y}, dur)` — keep scale ≤ 1.06 so nothing leaves the safe area.
- **CTA**: "Save kar lo" chip first (saves = strongest signal), then FOLLOW + handle + "Next: …".
- **Captions**: 60 px, ≤ 2 lines, split at punctuation and timed to the pauses detected in each voice line.
  Markup: `*cyan*`, `{green}`, `[[arrow]]`, `[[check]]` (the fonts have no → / ✓ glyphs).
  Keep captions word-for-word with what the voice says.
- **Length**: each reel's `TARGET` (60 s default; reel01 uses 55) — pauses > 0.14 s are trimmed and the voice sped up ≤ 1.25×.
  Override with `--target N`.
  `--raw` keeps natural speed. Tightened copies go to `voice/<name>/_tight/` (needs ffmpeg; without it the raw files are used).

## Scene JS cheat-sheet
`S[i]`/`E[i]` = scene start/end for line i (0-based), `V[i]`/`D[i]` = voice start/length, `at(i, f)` = time at fraction f
of line i's voice, `PZ[i]` = detected pause times (use them to land a visual on a phrase), `tl` = the root
GSAP timeline, `TOK` = colours. Only deterministic animation (no Math.random / Date.now). Rendering on this machine
needs a Chrome; if HyperFrames can't download one, point it at any Chrome: `export HYPERFRAMES_BROWSER_PATH=…`.

## Preview player
`preview/player.html` (published as the "Reel to Hire Preview" artifact) loads `preview/reel-<voice>.html` (voice buttons = `VOICES` list at the top of the script),
`assets/…` and `voice/<voice>/_tight/…` from the reel folder.
