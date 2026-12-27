# Reel to Hire (@reeltohire) — instructions for Claude

Source of truth (read these first, follow them, keep them updated):
- **PLAYBOOK.md** — how every reel is made: series rules, step-by-step pipeline, gates, lessons. Start at "Cloud workflow".
- **HANDOFF.md** — project state: what's done per reel, decisions, open items. Append a dated entry after each reel.
- METRICS.md — per-reel numbers; template/README.md — the reel kit (reelkit.py) and scene JS cheat-sheet.

Where the work runs (since 27 Dec 2026 everything starts in the Jarvis app on the phone):
- On the phone: topics, scripts, scenes, captions, planning. In the cloud, environment **"Studio"** (it replaces "reels"; older notes that say
  "reels" mean Studio): voice, Whisper check, render, cover. Jarvis starts it with the right environment by itself.
- A cloud session's answer and the finished files (mp4, cover, caption) come back on a branch of their own that Jarvis names in the task; Jarvis shows them in the app
  (folder results/) and can put them into Drive with the phone's login (the Drive login in the cloud runs out every 7 days).
- **METRICOOL TRAP (found 27 Dec): brand 7447061 is connected to @explainframestudio now, not to @reeltohire** (its label still says reeltohire).
  Never schedule a Reel to Hire reel there, and do not read its numbers as Reel to Hire's. Check `instagramData` in getBrandSettings before every use.
- Work goes to `main`. Do not leave finished work on a claude/... branch: S2-S6 lay unseen on one for two weeks.

Cloud details:
- The environment has ffmpeg, Noto fonts (Devanagari + emoji), hyperframes@0.8.162 + its Chrome, torch (CPU), transformers, playwright.
  Use plain `python3` everywhere; the `../voice-tests/.venv-*` paths and the `.command` launchers are legacy Mac-only.
- ElevenLabs: `ELEVENLABS_API_KEY` is a placeholder; the network proxy adds the real `xi-api-key` header for api.elevenlabs.io.
  Never write a real key into a file, env var, commit or chat.
- Whisper large-v3-turbo is downloaded in the background by the SessionStart hook (.claude/hooks/prefetch-whisper.sh);
  `/tmp/whisper-prefetch.done` exists when it's ready (log: /tmp/whisper-prefetch.log).
- Voice audio (`*.wav`, `*.mp3`) and renders (`*.mp4`) are gitignored. Send the final mp4 (+ cover + caption) to Anupam as files;
  force-add the picked `voice/<voice>/voNN.wav` lines so later sessions can rebuild/re-render (see PLAYBOOK "Cloud workflow").
- Permanent storage = Google Drive, My Drive/Reel to Hire/<reel folder>/ via `python3 template/drive_put.py put … --dest reelNN-slug`
  (env GDRIVE_OAUTH_JSON; any file size). Upload the final mp4, cover, caption and picked voice lines for every reel.
  The claude.ai Google Drive connector can't see that folder (different app) and caps uploads at ~7.5 MB: don't use it for reels.
- Metrics: Metricool connector (claude.ai connector, brand 7447061); if its tools are missing, ask Anupam to reconnect it.
- This repo works directly on `main` (no feature branches); cloud containers are wiped, so commit + push anything worth keeping.
