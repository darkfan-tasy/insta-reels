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
> The block below is the older placeholder-voice quick start; the final voice is ElevenLabs (`elevenlabs_full.py`).

## Cloud workflow (default from Dec 2026)
In a cloud session on the "reels" environment everything below runs with plain `python3` — no venv, no `.env`, no launchers:
```bash
python3 template/new_reel.py 08 cdn "CDN" --next "DB Replication" && cd reel08-cdn    # then script.py + build.py
python3 ../template/elevenlabs_full.py FZkK3TvQ0pjyDmT8fzIW && python3 ../template/split_whole_take.py   # voice (Bunty)
python3 ../template/asr_words.py voice/bunty-full/check                                 # Whisper pronunciation check
python3 build.py                                                                        # -> index.html
npx --yes hyperframes@0.8.162 render --fps=30 --quality=high --output=out/reel08.mp4     # render
python3 ../template/verify_render.py out/reel08.mp4                                     # gate: must print OK
```
Then send out/reel08.mp4 to Anupam in the chat. Key handling: `elevenlabs_*.py` read `ELEVENLABS_API_KEY` from `../.env`
(Mac) and otherwise from the environment; in the cloud that value is a placeholder and the network proxy adds the real
`xi-api-key` header. Full steps: ../PLAYBOOK.md "☁ Cloud workflow".
LEGACY (Mac only): `make_voice.sh` (Piper + macOS `say`), `make_voice_aman.sh` (Parler venv), `omnivoice_sample.py`,
the `.command` launchers and `../voice-tests/.venv-*` paths.

## New reel in 5 steps (LEGACY placeholder voices, Mac)
```bash
cd ~/Repo/insta-reels   # cloud: you are already in the repo root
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
GSAP timeline, `TOK` = colours. Only deterministic animation (no Math.random / Date.now). Rendering
needs a Chrome (preinstalled in the cloud env via `npx --yes hyperframes@0.8.162 browser ensure`); otherwise point it at any Chrome: `export HYPERFRAMES_BROWSER_PATH=…`.

## Preview player
`preview/player.html` (published as the "Reel to Hire Preview" artifact) loads `preview/reel-<voice>.html` (voice buttons = `VOICES` list at the top of the script),
`assets/…` and `voice/<voice>/_tight/…` from the reel folder.
