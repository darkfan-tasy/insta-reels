# Reel to Hire (@reeltohire) — instructions for Claude

Source of truth (read these first, follow them, keep them updated):
- **PLAYBOOK.md** — how every reel is made: series rules, step-by-step pipeline, gates, lessons. Start at "Cloud workflow".
- **HANDOFF.md** — project state: what's done per reel, decisions, open items. Append a dated entry after each reel.
- METRICS.md — per-reel numbers; template/README.md — the reel kit (reelkit.py) and scene JS cheat-sheet.

Cloud sessions (the default now — Anupam works from the phone):
- Environment "reels" has ffmpeg, Noto fonts (Devanagari + emoji), hyperframes@0.8.162 + its Chrome, torch (CPU), transformers, playwright.
  Use plain `python3` everywhere; the `../voice-tests/.venv-*` paths and the `.command` launchers are legacy Mac-only.
- ElevenLabs: `ELEVENLABS_API_KEY` is a placeholder; the network proxy adds the real `xi-api-key` header for api.elevenlabs.io.
  Never write a real key into a file, env var, commit or chat.
- Whisper large-v3-turbo is downloaded in the background by the SessionStart hook (.claude/hooks/prefetch-whisper.sh);
  `/tmp/whisper-prefetch.done` exists when it's ready (log: /tmp/whisper-prefetch.log).
- Voice audio (`*.wav`, `*.mp3`) and renders (`*.mp4`) are gitignored. Send the final mp4 (+ cover + caption) to Anupam as files;
  force-add the picked `voice/<voice>/voNN.wav` lines so later sessions can rebuild/re-render (see PLAYBOOK "Cloud workflow").
- Permanent storage = Anupam's Google Drive (Google Drive connector), folder "Reel to Hire" (id 18EEiLksDJ1D7roY6rTutcJPEacgxDwMo),
  one subfolder per reel (reelNN-slug). Upload every final mp4, cover png, caption txt and the voice take (full.mp3) there
  with mcp__Google_Drive__create_file (base64Content = file reference `sha256:<hash>:<abs path>`, disableConversionToGoogleType=true).
  Folder ids are in HANDOFF.md "Drive storage". Drive is the archive; git keeps sources + picked voNN.wav lines.
- Metricool (connector, brand 7447061) for metrics + best time; if its tools are missing, ask Anupam to reconnect it in claude.ai connector settings.
- This repo works directly on `main` (no feature branches); cloud containers are wiped, so commit + push anything worth keeping.
