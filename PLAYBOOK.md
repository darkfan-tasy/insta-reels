# Reel to Hire — System Design series playbook
Proven on Reel 01 (Load Balancer, posted 16 Oct 2026); review loop added after Reel 02 (Caching). Follow it top to bottom for every reel in the series.
`[YOU]` = needs Anupam (approval, listening, phone); `[MAC]` = LEGACY: the old Mac Terminal / `.command` route (cloud sessions do these steps themselves); everything else Claude can do in chat.

## ☁ Cloud workflow (from Dec 2026 — the default; Anupam drives it from the phone)
A new Claude Code session on the **"reels"** cloud environment with this repo selected needs zero setup: ffmpeg, Noto fonts
(Devanagari + emoji), hyperframes@0.8.162 + its headless Chrome, torch (CPU) + transformers, playwright are preinstalled; the
Whisper model is prefetched in the background by the SessionStart hook (ready when `/tmp/whisper-prefetch.done` exists).
ElevenLabs: `ELEVENLABS_API_KEY=injected-by-proxy` is a placeholder — the environment's network secret puts the real
`xi-api-key` header on every request to api.elevenlabs.io. No `.env`, no venv, no launchers. Use plain `python3`.

| # | Step | Command (run from the repo root unless it says reel folder) |
|---|------|------|
| 0 | Clone | Automatic (the session starts inside `insta-reels`). Read CLAUDE.md → this file → HANDOFF.md. |
| 1 | Concept + script [YOU approve] | `python3 template/new_reel.py 08 cdn "CDN" --next "DB Replication"` then fill `reel08-cdn/script.py` (steps 1-3 below; ChatGPT critique 2b stays) |
| 2 | Voice (whole take, Bunty, eleven_v3) | reel folder: `python3 ../template/elevenlabs_full.py FZkK3TvQ0pjyDmT8fzIW && python3 ../template/split_whole_take.py` |
| 3 | Pronunciation check | reel folder: `python3 ../template/asr_words.py voice/bunty-full/check` → `check/transcripts.json`; compare with `mix_c`, every tech word must come back |
| 3b | Re-roll a bad line | reel folder: write `voice/elevenlabs/override.json` (`{"7": "text"}`), `ELEVEN_SUFFIX=_r2 python3 ../template/elevenlabs_sample.py --voice FZkK3TvQ0pjyDmT8fzIW 7`, convert to wav, Whisper it, replace `voice/bunty-full/vo07.wav`, move `voice/bunty-full/_tight` aside; note picks in `PICKS.txt` |
| 4 | Build (visuals synced to align.json beats) | reel folder: `python3 build.py` → index.html |
| 5 | Render | reel folder: `npx --yes hyperframes@0.8.162 render --fps=30 --quality=high --output=out/reel08.mp4` |
| 6 | Verify (gate) | reel folder: `python3 ../template/verify_render.py out/reel08.mp4 && python3 ../template/review_voice.py render out/reel08.mp4`; look at `out/reel08-check.jpg` + a few mid-reel frames |
| 7 | Cover + caption | `python3 template/cover/make_cover.py template/cover reel08-cdn/out/reel08-cover.png CDN "" 08`; caption → `out/reel08-caption.txt` |
| 8 | **Send to Anupam** | Send `out/reel08.mp4` (+ cover png + caption txt) to him as files in the chat — he saves them on the phone and posts. To judge the voice alone: `ffmpeg -i out/reel08.mp4 -vn -b:a 128k out/reel08-voice.mp3` and send that |
| 9 | **Save to Drive** (permanent storage) | `python3 template/drive_put.py put reel08-cdn/out/reel08.mp4 reel08-cdn/out/reel08-cover.png reel08-cdn/out/reel08-caption.txt --dest reel08-cdn` and `python3 template/drive_put.py put reel08-cdn/voice/bunty-full --dest reel08-cdn/voice` → My Drive/Reel to Hire/reel08-cdn/ (any size, resumable, md5-skips repeats). Restore later: `drive_put.py pull` / `ls` |
| 10 | Commit + close out | `git add -f reel08-cdn/voice/bunty-full/vo??.wav` (picked lines, so a later session can rebuild without Drive), commit script/build/index/json, update HANDOFF.md, push |
| 11 | Measure | ON THE PHONE (since 27 Dec): Instagram web in the phone's Chrome (jarvis-browser, logged in as @reeltohire): profile /reeltohire/reels/ → reel → "View Insights" (/insights/media/<id>/) gives views, viewers, avg watch, likes, comments, saves, shares, follows, follower/non-follower split → METRICS.md at +24 h / +7 d. Metricool brand 7447061 is NOT @reeltohire any more |

Drive login: env var `GDRIVE_OAUTH_JSON` on the "reels" environment (same value as intraday-system; scope drive.file, so the
script only sees the "Reel to Hire" folder it created). `python3 template/drive_put.py check` → "Drive OK". If it says the
refresh token expired: run intraday-system's `python3 drive_auth.py --device` and paste the new JSON into the env var.
Credits check: `python3 template/elevenlabs_usage.py` from a reel folder. Quick key check: `curl -s -o /dev/null -w '%{http_code}\n' https://api.elevenlabs.io/v1/user/subscription` → 200.
Old reels (01-07) have no voice audio in git; re-rendering one in the cloud means regenerating its voice first.
Legacy Mac route (Parler/OmniVoice venvs, `.command` launchers, `Keep Mac awake.command`, computer-use double-clicks) is kept below for reference only.

## ★ Pipeline v2 (from Reel 03, 22 Oct 2026) — the steps and gates still apply; in the cloud run them with the commands above. Sections 4/4b/4c below are the Parler fallback
Who: [YOU] = Anupam (approve / listen / post from phone). Everything else Claude runs. *(LEGACY Mac route: the `.command`
launchers in the reel folder, double-clicked in Finder after `Stay awake.command` / `Keep Mac awake.command` — not used in the cloud.)*

| # | Step | Who | Tool | Self-critique / gate | Time |
|---|------|-----|------|----------------------|------|
| 1 | Concept + analogy + 4-line brief | Claude → [YOU] approve | METRICS.md, last reel's comments | Is the analogy carried through every line? Technically correct (no over-simplified definitions)? | 3-5 min |
| 2 | Script (12 lines, caption = voice, `mix` + `mix_c`) | Claude → [YOU] approve | script.py | Step-3 script review checklist (flows not labels, failure path, acronyms expanded, problem→solution, hook = tension) | 5-8 min |
| 2b | *(optional, first reels of a new series)* External critique | [YOU] paste into ChatGPT | template/chatgpt_review_prompt.md | Take only what's necessary: accuracy + clarity fixes, not a rewrite | +5 min |
| 3 | Voice: whole script in ONE take | Claude | `ElevenLabs whole.command` (eleven_v3, Bunty, delivery tags, `/with-timestamps`) | — | 1 min |
| 4 | Pronunciation check + re-roll | Claude | `Check whole take.command` (Whisper per line) | Every tech word heard; no added/dropped words; "CAP" read as one word (re-roll or keep a verified line-1 take) | 2-3 min |
| 5 | Visuals (build.py stage + recap), synced to the voice | Claude | HyperFrames + reelkit | Every beat lands on the word that names it; each animation teaches something; no kit class names reused (`.cap`, `.hl`) | 10-15 min |
| 6 | Render | Claude | `Render video.command` | — | 2-3 min |
| 7 | Checks (gate: must pass) | Claude | verify_render.py (peak/clipping, loudness, frames, grid crop), review_voice.py render, edge-click scan | 0 clipped samples, 0 clicks, -14..-17 LUFS; contact sheet looked at | 2 min |
| 8 | Final watch | [YOU] | phone, with sound | Anything unclear → fix only that line | 2 min |
| 9 | Cover + caption + post | Claude → [YOU] post | make_cover.py, caption template, IG music 10-15 % | Best slot from Metricool (~10 AM) | 3 min |
| 10 | Measure | Claude (scheduled) | Metricool +24 h / +7 d → METRICS.md | Change list for the next reel | — |

Audio rules learned in R03 (built into reelkit — don't undo):
- Pauses are shortened in their middle with a 20 ms crossfade (`_compress_pauses`); never hard-cut audio (that was the "psh psh").
- Every line edge fades to zero; linear gain to -16 LUFS with a -3 dBTP cap (TTS) — no limiter squash; human voice: light compressor + limiter, -18 LUFS.
- SFX only on story beats (pop/tick/buzz/ding), half level; no automatic whoosh per line.
- Debug any sound problem by ear in this order: raw take → processed voice only (out/voice-processed-*.mp3) → final render.
- Measure audio on real channels (never `-ac 1`, it adds ~3 dB and fakes clipping).

Capacity: ElevenLabs Starter ≈ 30k credits/month; one reel ≈ 400-550 incl. re-rolls → ~60-70 reels/month.
Realistic pace: 1 reel/day (custom visuals per topic are the long step; quality gates stay).

## 0. Series rules (don't re-decide these)
- Format: Hinglish explainer, 1080x1920, ~60-70 s, 12 voice lines, self-contained, one everyday Indian analogy carried the whole way.
- Voice: ElevenLabs eleven_v3 "Bunty" (from R03; Parler "Aman" = fallback). Captions = Roman Hinglish, word-for-word with the voice.
- Brand: navy #0A1222/#1A2B4C, cyan #38BDF8 accent, green #22C55E only for success/answer/CTA, red #F43F5E only for failure. Ping mascot has its own identity: no text next to it; @reeltohire only on the CTA.
- Hook (line 1): a tension line in the first second (R03: "CAP theorem: teen cheezein, milengi sirf do. Kaunsi do?…"); R01/R02 "Interviewer ne pucha…" lost >50 % in 2 s. Frame 0 = big title over a mid-chaos visual (grid thumbnail).
- CTA (last line): "Save kar lo, interview se pehle kaam aayega. Aur follow karo, roz ek system design concept." (Save first.)
- Content limits: general tech only (no Groww/employer internals); no stock/finance tips (SEBI); never "Claude" in branding.

## 1. Pick the topic  [YOU approve]
- Next in queue: see "Series queue" below. Check comments on the last reel ("Next kaunsa concept?") first.
- Write a 4-line brief: concept, analogy, the 4-5 interview points (techniques, failure case, trade-off), the one-line interview answer.

## 2. Scaffold
```bash
cd ~/Repo/insta-reels
python3 template/new_reel.py 02 caching "Caching" --next "CAP Theorem"
```
Creates reel02-caching/ with script.py (12-line pattern), build.py, make_voice_aman.sh.

## 3. Script  [YOU approve before any voice is generated]
- Fill `script.py`: `caption` (Roman, markup `*cyan*` `{green}` `[[arrow]]` `[[check]]`), `title` chip per line, `mix` (Devanagari + Roman tech words) and `mix_c` (same line, tech words in careful Devanagari) for every line with an English tech term.
- Line rules: 1-2 sentences, <= ~110 caption chars, one idea per line; line 11 = "Interview mein bolo …" recap; keep the analogy on every depth line.
- Self-check: technically correct? captions == voice text? any word Parler might mangle has a `mix_c`?
- **Script review (do this BEFORE voice — added after the Reel 02 review):**
  - Every mechanism is said as a *flow*, not a label ("pehle cache, miss pe database, phir cache mein save" — not just "this is cache-aside").
  - Failure paths say what happens next (a miss = read from the DB **and** fill the cache).
  - No over-generalising ("har item pe expiry" was wrong → "jo data jaldi badalta hai").
  - Every acronym is expanded once, in words (TTL = time to live, LRU = least recently used).
  - A problem and its fix get two connected lines ("Problem: …" → "Solution: …"), not one crammed line.
  - Conversational, not textbook: questions, "socho", "thak gaye na?". Read every line aloud once.
  - Numbers in the voice are spoken words; captions may show digits (60 rupaye / साठ रुपये).
  - List the tech words to check by ear in HANDOFF.md (Reel 02: caching, cache hit, cache miss, Redis, cache-aside, TTL, LRU eviction, stale data, invalidate).

## 4. Voice  [MAC, legacy Parler] [YOU listen and pick]
```bash
cd reel02-caching
bash make_voice_aman.sh                       # takes A (mix) + C (mix_c) -> voice/aman-energetic/takes/
python3 ../template/pick_takes.py "1A 4C 5C"  # unlisted lines = A; writes voice/aman-energetic/voNN.wav + PICKS.txt
```
Re-running only re-renders lines whose text changed. To fix one bad word: edit that line's `mix`/`mix_c`, re-run, re-pick.
Shortcut: double-click `Make voice.command` in the reel folder (same as `bash make_voice_aman.sh`).

### 4b. Voice review (measured, then listened)  [YOU listen]
```bash
python3 ../template/review_voice.py takes      # pitch, pitch range, words/min, pauses per take + suggested picks
```
Flags: PITCH (>12 % off the reel's median — voice character jumps between scenes), FAST (>245 wpm — rushed),
FLAT (pitch range <60 Hz — robotic), LONG-PAUSE (>0.55 s inside a line). Writes `out/review/takes.mp3` +
`takes.txt` (timestamps) — send that one file to the phone. The tool can't hear pronunciation: Anupam
listens to every tech word in the HANDOFF list and has the final say (he may overrule a flag — note why).
If a word is wrong in both takes: respell it (letters spaced: "टी, टी, एल"; or rephrase around it), re-run, re-pick.

### 4c. Pronunciation check (automatic — added R03)
Cloud: `python3 ../template/asr_check.py transcribe && python3 ../template/asr_check.py analyze` in the reel folder.
*(Legacy Mac: double-click `Check voice.command` = the same in the Parler venv.)*
Whisper (large-v3-turbo, Hindi) transcribes every take blind; every English word of `mix` must come back (Roman or
Devanagari, sound-skeleton match; spaced capitals = letter names). Writes out/review/asr.txt with PASS/FAIL per take,
FLAGGED lines and a PICKS line -> `python3 ../template/pick_takes.py "<PICKS>"`. Anupam then hears ONE file:
out/reelNN-voiceover.mp3 (picked takes joined) and points out anything unclear. Only FLAGGED lines need A/C listening.

## 5. Visuals (build.py)
- Hook: `REEL["hook"]` title words + a "problem" visual that starts mid-chaos; Ping "?" face.
- MAIN scene(s): one diagram that evolves line by line inside the stage box (y 450-1100, x 64-950), elements big (labels >= 44 px), centred.
- Motion every 2-3 s: `cam()` pushes (scale <= 1.06), flash the active element, shake the failing one, new mini-diagram for each technique.
- Ping reacts: `P.face(t,"q"|"x"|"ok")`, `P.flick`, `P.hop`, `P.glow(t, TOK.green)`. SFX cues: pop (request), ding (green/check), buzz (DOWN), tick.
- Use `PZ[i]` pauses / `at(i,f)` to land visuals on the spoken phrase. Deterministic animation only.
- Sync pass after picks: print each line's pause fractions (see HANDOFF "sync recipe") and move every key
  beat (tag, flash, dot arrival, chip) onto the phrase that names it. Multi-hop dots get per-hop durations
  computed from the phrase times, not fixed .6 s hops.
- Pacing (kit overrides in build.py): `rk.PAUSE_KEEP = 0.21` keeps real sentence breaks; `rk.GAP = 0.30` gives
  each scene a beat after its last word. Kit defaults (0.14 / 0.14) sounded rushed and cut scenes on the last word.
```bash
python3 build.py                              # -> index.html, prints total length
python3 build.py --preview voice/aman-energetic   # -> preview/reel-aman-energetic.html for preview/player.html
```

## 6. Render  (cloud or Mac)
```bash
npx --yes hyperframes@0.8.162 render --fps=30 --quality=high --output=out/reel02.mp4
```

## 7. Verify (gate — must print OK)
```bash
python3 ../template/verify_render.py out/reel02.mp4
python3 ../template/review_voice.py render out/reel02.mp4   # per-line loudness, pitch, pace, gap before the next scene
```
Checks size/fps/codecs, that the render is newer than the picked takes, that hook + CTA voice are in the audio, loudness (aim -14..-12 LUFS), and writes out/reel02-check.jpg (frame 0 in the 3:4 grid crop + key frames). Look at the sheet: title readable in the crop, captions above IG's overlay (~65 %), nothing under the right icon column (x > 950).
`review_voice.py render` must print `REVIEW: OK`, or every flag is fixed / consciously accepted and noted in HANDOFF.md.
Then watch the full MP4 once on the phone with sound before the cover step — the render, not the source, is what ships.

## 8. Cover + caption  [YOU approve]
```bash
python3 template/cover/make_cover.py template/cover reel02-caching/out/reel02-cover.png CACHING "" 02
#   two-line titles: LOAD BALANCER 01 / CAP THEOREM 03  (line 1 white, line 2 cyan)
```
Caption template -> out/reelNN-caption.txt:
```
<Concept> explained in Hinglish | System Design Interview 🎯

<analogy in one line> — isi analogy se poora concept:
✅ <point 1>
✅ <point 2>
✅ <point 3>
✅ <point 4>
+ interview mein bolne wala 1-line answer

📌 Save karo, interview se pehle revise karna. Follow @reeltohire, roz ek system design concept.

Next kaunsa concept? 👇 <option 1>, <option 2> ya <option 3>?

#systemdesign #<concept> #codinginterview #softwareengineer #techhindi
```

## 9. Post  [YOU, from the phone]
- Time: best slot from Metricool (`getBestTimeToPostByNetwork`, brand 7447061, Asia/Calcutta). Reel 01: Fri 6 PM IST. Benchmark peaks: Mon-Thu 10-11 AM, ~6 PM.
- Cloud: Claude sends out/reelNN.mp4 + out/reelNN-cover.png + caption as files in the chat; save them to the phone. (Legacy Mac: AirDrop.) Reel -> Edit cover -> Add from camera roll -> paste caption -> Trial reel ON (first few posts) -> share to feed ON.
- Add a low trending track in the IG editor at ~10-15 %.
- Reply to every comment in the first hour.

## 10. Measure  (Claude schedules both check-ins right after posting)
- Metricool IG reels fields: IGRE11 reach, IGRE23 views, IGRE24 avg watch time, IGRE27 retention, IGRE28 3-s view rate (hook strength), IGRE12 saves, IGRE21 shares, IGRE07 comments, IGRE10 likes; follower change from the account evolution connector.
- +24 h: early read. +7 days: final read + change list for the next reel.
- Log the numbers in METRICS.md (one row per reel) so trends are visible.

## 11. Close out
- Update HANDOFF.md (open items) and the series queue; note any new lesson in "Lessons" below.

## Series queue (proposal — reorder from comments/metrics)
02 Caching · 03 CAP Theorem · 04 Database Sharding · 05 Consistent Hashing · 06 Rate Limiting · 07 Message Queues · 08 CDN · 09 DB Replication · 10 API Gateway

## Lessons (append, newest last)
- R01: static title hook loses people -> start mid-chaos with "Interviewer ne pucha…". Save CTA before Follow.
- R01: captions at ~76 % sit under IG's caption overlay -> ~65 %. Keep right edge <= 950.
- R01: same diagram for 40 s is monotonous -> motion every 2-3 s, camera pushes, a new mini-diagram per technique.
- R01: Parler mangles some English tech words -> always render a careful-Devanagari take C and pick per line.
- R01: Chrome upload from chat is capped at 10 MB -> post from the phone (AirDrop); Metricool needs a public video URL.
- R02: review AFTER render cost a second voice round (13 takes, ~15 min) -> script review (step 3) and voice review (4b) now happen before build.
- R02: kit pause trimming to 0.14 s made 220-250 wpm delivery and scene cuts on the last word -> PAUSE_KEEP 0.21, GAP 0.30 (skeleton default now).
- R02: pick_takes used copy2 (kept the take's old mtime) so build.py reused stale trimmed audio -> fixed (plain copy). If audio ever sounds like an old take: move voice/<name>/_tight aside and rebuild.
- R02: "TTL" in Roman was misread by Parler -> spaced letters "टी, टी, एल" + say the expansion ("time to live").
- R02: content additions cost length (64.9 s -> ~74 s). Budget: ~6 s per new line; trim elsewhere if the reel passes ~70 s.
- R02: ears beat numbers — Anupam picked 7A/10C over the tool's suggestion. The tool narrows the choice; it doesn't decide.
- R03 (LEGACY, Mac): Anupam runs nothing on the Mac: Claude double-clicks the `.command` launchers in Finder (computer use). Keep Terminal windowed (not full screen) and start `Keep Mac awake.command` first, or the screen locks and clicks are blocked.
- R03: CSS class names in build.py must not reuse kit classes (`.cap` = captions, `.hl` = highlights) — a clash moved captions/title off-screen.
- R03: hook changed to a tension line ("teen cheezein, milengi sirf do") after R01/R02 lost >50 % in 2 s — compare 3-s rate at +24h.
- R03: Whisper check caught 1A (CAP theorem garbled) and 3C (servers -> "sabarj") on its first run.
- R03: "psh psh" in every version = hard cuts from pause trimming inside lines -> crossfaded pause compression (reelkit _compress_pauses). Debug audio by bisecting: raw take -> processed voice only -> final render (out/voice-processed-*.mp3).
- R03: voice = ElevenLabs eleven_v3 "Bunty" (Starter plan), whole script in ONE take with delivery tags + /with-timestamps (template/elevenlabs_full.py) -> exact line split. Check every line with Whisper; v3 mangles "CAP" -> keep a verified line-1 take or re-roll.
- R03: SFX: only story beats (pop/tick/buzz/ding); no automatic whoosh per line.
- R06: scene JS must not declare kit globals (S, E, V, D, PZ, P, TOK, tl) — a `const D` killed every animation while verify_render still said OK. Always look at mid-reel frames, not just the gate.
- R06: spaced letters "ओ टी पी" made v3 say "O-OTP"; Whisper wrote "ओ, TP" and it slipped through. Treat any split/garbled acronym in the transcript as a FAIL and re-roll (try Roman "OTP").
- R07: v3 often swallows "ऑर्डर" at a line start (Whisper: "और") — Roman "Order" in the re-roll text fixed it. Per-line re-rolls: template/elevenlabs_sample.py + voice/elevenlabs/override_rN.json; replace voNN.wav and move voice/bunty-full/_tight aside (can't rm) before building.
- R07: ChatGPT critique caught real accuracy gaps (Kafka ≠ RabbitMQ ack semantics, redelivery only after consumer failure, idempotency needs order-ID dedupe). Keep the 2b review step for every reel.
- Dec 2026: moved to cloud sessions (environment "reels"): plain python3, ElevenLabs key via a network secret (never in files), Whisper prefetched by a SessionStart hook, final mp4 sent to the phone from chat.
- R08: short format (8 lines, ~45 s) — budget ~2.9 words/s of Bunty incl. gaps (124 words -> 44 s speech, 47 s reel).
- R08: v3 whole-take timestamps drift late (~0.9 s by line 7) -> split_whole_take.py snaps cuts to real silences. If Whisper drops a line's last words, check the cut before re-rolling.
- R08: Roman spelling beats Devanagari for short English tech words in v3 ("edge", "purge"); a lone short word in a re-roll can still go wrong ("edge" -> "H"): give it context ("edge server") and keep it off the line's last word.
- R08: Google Drive connector uploads max ~7.5 MB per file -> keep short reels under that (47 s = 6.3 MB); longer renders need another route.
- R08: AUTO-POSTING works (first test 3 Dec): Drive file (made by the claude.ai Drive connector) -> share_file anyoneWithLink ->
  Metricool createScheduledPost (blogId 7447061, providers instagram, instagramData {type: REEL, showReelOnFeed: true}, autoPublish true,
  media = ["https://drive.google.com/uc?export=download&id=<mp4 id>"], videoThumbnailUrl = same form for the cover png, text = caption file).
  Metricool copies both into static.metricool.com at scheduling time. Only after Anupam's explicit "yes, schedule" in chat.
  Daily slot: 10:00 IST (Metricool best time, weekday peak; benchmark-shaped). After scheduling: send_later a 10:15 publish check + +24h / +7d metrics.
  Note: drive_put.py files are drive.file-scoped (not visible to the connector) — for auto-posting, upload the mp4 + cover with the connector (<7.5 MB) or make drive_put share them.

- R08: VERIFY every scheduled post: getScheduledPosts text == caption file; curl the static.metricool.com media + thumbnail URLs
  (host allowed on "reels") and sha256 them against out/reelNN.mp4 + cover. Reel 08: all three identical (3 Dec).
- R08: Metricool videoThumbnailUrl DOES become the IG reel cover (confirmed on the profile grid, 4 Dec). It can lag a few hours after
  publishing, so check the grid once ~4 h later; only if it's still missing, set it in the IG app (Edit -> Edit cover -> camera roll).
- R09: the Whisper prefetch hung for good on HF's xet transfer (model.safetensors stuck at 0 bytes, no error). Cause: xet download path; fix:
  `HF_HUB_DISABLE_XET=1` (hook now sets it; a manual retry took 18 s). If `/tmp/whisper-prefetch.done` never appears, check the .incomplete blob size.
- R09: Roman tech words for the voice without touching the approved script.py: `voice/voice_text.json` ({"1": "spoken text"}) overrides
  mix_c in elevenlabs_full.py. Roman "failover" came out "fel-ogar" twice; Devanagari "फ़ेल-ओवर" (hyphen) was clean.
- 27 Dec (phone posting test, adb into the Instagram app on the Jarvis phone, logged in as @reeltohire, media access "Allow all"):
  copy the mp4 to /sdcard/Movies/ReelToHire/ + MEDIA_SCANNER_SCAN_FILE so it is the newest item → Instagram: Create (+) → REEL tab →
  tap the newest video → dismiss "Get Edits" (Not now) → Next → caption screen (Edit cover / Write a caption / Share "Next").
  The SEND share-intent to ReelShareHandlerActivity only opens the home feed. Read the screen with `uiautomator dump`.
  Caption (ASCII only, typed via `input text`) and cover (Edit cover → Add from camera roll → newest → Finished tick) both tested OK.
  All of it is in template/ig_post.py (stops before Share unless --share; the Next→Share last step is not tested yet). Captions for phone posting must be ASCII: no emoji/Devanagari.
- Batch 1 (28 Dec): a nukta changes the sound in v3: "ग़लती" came out "ghalti" -> write "गलती" in voice_text.json. Whisper (Hindi mode)
  misreads Roman tech words often ("B-tree" -> "भीटरी", "ACID" -> "asset"): run English mode on the doubtful line before re-rolling;
  "ACID" came back "asset" even in a control sentence, so that one is Whisper, not the voice.
- Batch 1: a calmer re-roll can pass PITCH/FLAT and then trip LOUD (low crest factor -> it reaches the full -16 LUFS while the
  peak-capped lines sit lower). Fix per line in build.py: LINE_TRIM + wrap rk._line_gain (reel14/15), then move _tight aside.
- Batch 1: hyperframes lint "gsap_css_transform_conflict" = a CSS transform (scaleX(0), rotate) on an element GSAP also animates;
  put the start transform in tl.fromTo instead. fromTo on a hidden element needs immediateRender:false or it shows from t=0.
- Batch 1: 6 reels in one session ≈ 2.8k credits; render ≈ 1.5 min each; one reel end to end ≈ 35-45 min incl. re-rolls and frame checks.
