# Reel to Hire (@reeltohire) – project handoff  (15 Oct 2026)

Instagram explainer-reels channel: system design / tech-interview concepts in Hinglish, 30–45 s vertical reels.
Account: @reeltohire, Creator account, category Education. Bio drafted (see chat). Profile photo: Ping mascot.

**Making a new reel? Follow PLAYBOOK.md** (series process, gates, commands). Metrics log: METRICS.md.

## Cloud workflow (Dec 2026 — current way of working)
Reels are now made in Claude Code cloud sessions from the phone: start a new session on the **"reels"** environment with
`darkfan-tasy/insta-reels` selected → it is cloned and ready (ffmpeg, Noto fonts, hyperframes@0.8.162 + Chrome, torch CPU,
transformers, playwright; Whisper prefetched by the SessionStart hook). Flow: clone → script → build → voice (ElevenLabs,
key via the environment's network secret, never in files) → render → verify → **send the final mp4 (+ cover, caption) to
Anupam in chat** → commit picked voice lines + sources, push. Exact commands: PLAYBOOK.md "☁ Cloud workflow".
LEGACY (Mac-only, kept for history): `.command` launchers, `Keep Mac awake.command` / `Stay awake.command`, the
`voice-tests/.venv-*` Python paths, Parler/OmniVoice voices, AirDrop, Claude double-clicking in Finder via computer use.

## Folder map (repo root; on the Mac: ~/Repo/insta-reels)
- brand/ping/            – FINAL mascot "Ping" from Claude Design (README has exact SVG geometry + tokens). Upload assets/ping-avatar-1080.png as profile pic. Transparent mascot for reel overlays.
- reel01-load-balancer/  – Reel #1 "Load Balancer in 1 minute" (bank-cashier analogy, self-contained, 12 lines). script.py = captions + voice text.
    build.py   → now built on template/reelkit.py. `python3 build.py voice/<voice>` → index.html; `--preview voice/a voice/b` → preview/; tightened VO in voice/<voice>/_tight/.
    out/reel01.mp4 = 69.1 s render, Aman ENERGETIC voice at natural speed (16 Oct), REVIEW-reel01.md must/should-fix items applied (new chaos hook, Save CTA,
      captions at ~65 %, SFX track audio/sfx-aman.wav, camera pushes, bigger centred diagram, sticky + failover diagrams, Ping ?/!/✓ faces).
      out/reel01-30s.mp4 = earlier 30 s cut.
    make_voice.sh → placeholder voices from script.py (Piper via voice-tests venv + Mac say Lekha/Rishi).
    make_voice.sh → Mac `say` voiceover (Lekha hi_IN Devanagari, Rishi en_IN Roman). Voice files in voice/lekha, voice/rishi.
    assets/gsap.min.js (vendored, works offline). contact-sheet.jpg = key frames.
    Render: `python3 build.py voice/<voice> && npx --yes hyperframes@0.8.162 render --fps=30 --quality=high --output=out/reel01.mp4`
- voice-tests/           – open-source Hindi TTS comparison (Indic Parler-TTS, Piper, Kokoro). setup_and_sample.sh → samples/NN_engine_voice.wav. VOICE NOT CHOSEN YET.
- preview/player.html    – browser player used for the live 9:16 preview (claude.ai artifact "Reel to Hire Preview"); loads <reel>/preview/reel-<voice>.html.
- template/              – REUSABLE REEL KIT (15 Oct): reelkit.py (Ping brand tokens, Ping intro→badge→CTA, blink/ear-flick/antenna-glow,
                           IG safe zones, pause-synced captions, voice tightening to ~33 s), new_reel.py scaffolder, skeleton/. See template/README.md.

## Reel #1 script (8 lines, Hinglish)
1 Hook: System design interview se pehle, bas ye 30 second dekh lo. Load Balancer, ekdum simple.
2 Ek bank, sirf ek cashier, line lambi. 3 Teen aur cashier – customer kis counter pe jaaye?
4 Gate pe guard → khaali counter = Load Balancer. 5 cashier=servers, customer=requests, guard=LB.
6 Server down → guard skip karta hai = health check. 7 Round robin, least connections – agli reel.
8 CTA: Follow karo, roz ek system design concept. Screen shows @reeltohire.

## Open items
- [x] Voice: Parler "Aman" ENERGETIC take (voice/aman-energetic), normal speed — no tempo-up (user, 15 Oct). build.py defaults to it.
- [x] Final energetic picks (16 Oct, all 12 lines) → out/reel01.mp4 = 69.1 s, natural speed. Previous 55 s normal-Aman cut kept as out/reel01-aman-normal-55s.mp4.
- [x] Restyle reel01 to the Ping brand (navy #0A1222/#1A2B4C, cyan #38BDF8 accent; user also wants GREEN for "hired" – e.g. #22C55E for success moments/CTA). Current reel uses yellow #FFD23F – replace.
- [x] Add Ping as intro/corner badge/reactions (cursor blink, ear flick per README). Ping badge stands alone — no @reeltohire text next to it (user: pet is its own identity); handle only on CTA.
- [x] Reel #1 now 1 minute & self-contained (user, 15 Oct): bank analogy → round robin → least connections → health check → sticky session → LB failover (active/standby) → interview recap → CTA.
- [x] Render MP4 (out/reel01.mp4, Lekha placeholder). [ ] Re-render with final voice, post.
- [ ] Ping expression sheet (?, !, ✓ faces) from designer before using face swaps. Then plan reels 2–10 (round robin, caching, CAP, DB sharding…).
- Avoid "Claude" in channel name/branding; finance content = no stock tips (SEBI). User works at Groww – check side-income/social policy.

## Voice – FINAL (16 Oct 2026)
- Voice: Indic Parler-TTS (AI4Bharat, Apache-2.0), speaker "Aman", ENERGETIC description, seed 7, normal speed (no tempo-up; build trims pauses > 0.14 s).
- Script text for TTS = script.py "mix" field (Hindi in Devanagari; English words in Roman, or in careful Devanagari where that pronounced better). Captions stay Roman Hinglish.
- Reel01 final takes: reel01-load-balancer/voice/aman-energetic/vo01–vo12.wav (+ voNN.txt = text used). Picks: 1A 4A 5C 6C 7A 8C 9C 10C 11A 12C. Old takes in _old/.
- Tools (LEGACY Mac): voice-tests/.venv-parler (HF login done, model access granted). Per-reel generator: reel01-load-balancer/make_voice_aman.sh energetic.
- Lesson: Parler mispronounces some English tech words; for each new reel render risky lines in A (Roman) / C (Devanagari) and pick.
- Final voiceover preview: reel01-load-balancer/out/voiceover-final-preview.mp3

## 16 Oct 2026 — Reel 01 posted + process
- Profile: Ping photo, name "Reel to Hire | System Design" set; bio to paste from the app (web save failed).
- Reel 01 cover out/reel01-cover.png, caption out/reel01-caption.txt; posting Fri 6 PM IST from phone. Metricool brand 7447061 connected.
- Template upgraded with Reel 01 lessons: skeleton script.py (12-line hook/CTA pattern, mix/mix_c), skeleton make_voice_aman.sh (A/C takes), template/pick_takes.py, template/verify_render.py, template/cover/make_cover.py.
- Metric check-ins scheduled: Sat 17 Oct and Fri 23 Oct, 6:30 PM IST.

## 16 Oct 2026 — Reel 02 (Caching) v2 after review
- Script v2: lines 2 and 5-10 rewritten (conversational mandi line; miss = DB read + fill cache; cache-aside as a read flow;
  TTL only on data that changes + "time to live"; LRU = "least recently used" said out loud; stale data (problem) and
  invalidate (solution) split into two lines). Old line 2+3 merged.
- Picks v2: 1C 2A 3C 4C 5C 6C 7A 8C 9C 10C 11C 12C (Anupam, by ear). Pacing: PAUSE_KEEP 0.21, GAP 0.30. Length 73.8 s.
- review_voice.py render flags accepted/open: L1 FAST (248 wpm, hook — kept), L7 PITCH+FAST (kept 7A by ear after A/C comparison, 16 Oct),
  L9 FAST (247 wpm, borderline — kept).
- Tech words to check by ear: caching, cache hit, cache miss, Redis, cache-aside, TTL, LRU eviction, least recently used, stale data, invalidate.
- Sync recipe (after picks): `python3 -c "import sys; sys.path.insert(0,'../template'); import reelkit as rk, pathlib; [print(i+1, [round(p/rk._dur(f),2) for p in rk._pauses(f)]) for i,f in enumerate(sorted(pathlib.Path('voice/aman-energetic/_tight').glob('vo??.wav')))]"`
  -> pause fractions per line; put each beat at at(i, f) just after the pause that ends its phrase.
- New tools: template/review_voice.py (takes + render review), "Make voice.command" / "Render reel.command" double-click launchers.
- Reel 02 posted Fri 16 Oct 19:52 IST (same day as Reel 01, Anupam's call: show a fast posting rate): https://www.instagram.com/reel/DejvFU6S1iV/

## 21 Oct 2026 — Reel 03 (CAP Theorem) rendered
- New tension hook ("teen cheezein, milengi sirf do"); railway two-counter analogy; CP = WAIT, AP = double booking.
- Picks (asr_check.py, first run): 1C 2C 3A 4C 5A 6A 7A 8C 9C 10C 11C 12A. out/reel03.mp4 = 64.8 s, verify OK, REVIEW OK, -13.6 LUFS.
- (LEGACY Mac) Anupam no longer runs Mac commands: Claude double-clicks launchers (Keep Mac awake / Make voice / Check voice / Render reel).
- Render launcher now runs verify_render with the Parler venv python (system python3 on the Mac has no numpy).

## 21-22 Oct 2026 — Reel 03 voice bake-off + audio fixes
- Real defects found after an external review: 19/24 line edges clicked (pause trimming cut mid-waveform) -> edge fades in reelkit;
  per-line loudnorm limiter squashed peaks -> linear gain with -3 dBTP cap; SFX halved and 53 -> 30 cues.
  (A "clipping" alarm was a measurement error: ffmpeg "-ac 1" downmix adds ~3 dB. verify_render now reads real channels.)
- Bugs fixed: PAUSE_KEEP change didn't re-trim (cache name now carries it); output name bug made every line play vo12 (B render discarded);
  launchers edited with sed -i lost exec permission on macOS -> always write a NEW .command file (Render video, Stay awake).
- Bake-off (lines 1/4/10, blind): Anupam picked ElevenLabs eleven_v3 "Bunty - Punchy, Crisp and Reel King" (library voice, Starter plan $6
  bought 22 Oct), OmniVoice second (pronunciation bugs; model CC-BY-NC). Key in insta-reels/.env on the Mac (not in memory); in the cloud it is a network secret on the "reels" environment.
- Renders: out/reel03-A.mp4 (Parler, 65.3 s), out/reel03-B-anupam.mp4 (own voice, 72.2 s), out/reel03-C-bunty.mp4 (67.7 s). All pass.
- Bunty notes: use mix_c (Devanagari) text; re-roll lines Whisper flags (v3 adds/drops words: L5 added "hai", L12 dropped "pehle").
- 22 Oct 00:25 — C2: whole script in ONE eleven_v3 take with delivery tags (template/elevenlabs_full.py, "ElevenLabs whole.command"),
  /with-timestamps returns exact per-character times (1126/1126 matched) -> split into lines automatically. Line 1 "कैप" garbled again in
  v3 (2 of 3 takes) -> spliced the verified r2 take. out/reel03-C2-wholetake.mp4 = 67.4 s, all checks OK. L9 "galat" slightly unclear.
  Next reel idea: write "CAP" so v3 can't mangle it (e.g. "Cap" + check), and use the timestamps to drive animation beats directly.
- 22 Oct 00:50 — FINAL out/reel03-C3-final.mp4 (68.7 s, OK). Root cause of the "psh psh" in EVERY version: reelkit pause compression
  (ffmpeg silenceremove) made 2-6 hard cuts inside each line. Replaced by _compress_pauses(): shorten each pause in its middle +
  20 ms equal-power crossfade (p3 cache). Confirmed by Anupam's ear on out/voice-processed-v2.mp3. SFX were innocent: pop/tick/buzz/ding
  back (SFX_KEEP); the automatic per-line whoosh stays off (AUTO_WHOOSH=False).
  Lesson: when a noise is in every version, bisect the chain by ear (raw -> processed -> render) before changing anything else.
- 22 Oct 00:56 IST — Reel 03 POSTED (reel03-C3-final.mp4). Check-ins scheduled into this chat: Fri 23 Oct 01:00 IST (+24h), Thu 29 Oct 01:00 IST (+7d).

## 22 Oct 2026 01:15 — Reel 04 (Database Sharding) rendered with pipeline v2
- Script fixed with an external ChatGPT critique (8 accuracy points, all taken). India Post / PIN-code analogy.
- Voice: Bunty whole take + timestamps; lines 5, 7 (Hash in Roman), 12 re-rolled after Whisper flags. Animation beats set from the
  real word timestamps (voice/bunty-full/beats.json). out/reel04.mp4 = 73.2 s, all checks OK, 0 clicks. Cover + caption in out/.
- Launchers for R04 live in reel03-cap-theorem/ ("R04 1-4 ….command") so Finder doesn't need to change folders.
- Plan: post ~6 PM IST 22 Oct (Reel 03 went out at 00:56).

## 22 Oct 2026 01:30 — Reel 05 (Consistent Hashing) rendered, pipeline v2
- ChatGPT critique (10 points, all taken: 3->4 servers = ~75% keys move; no blanket 1/N; vnodes improve but don't guarantee balance).
- Bunty whole take passed Whisper with no re-rolls; beats from timestamps. out/reel05.mp4 = 68.6 s, OK, cover + caption in out/.
- New helper: template/split_whole_take.py (stdlib) so "R05 1 voice.command" does generate -> split -> Whisper in one click.
- 22 Oct ~01:20 IST — Reel 04 POSTED (rush strategy, night slot). Check-ins: Fri 23 Oct 01:20 IST (+24h), Thu 29 Oct 01:20 IST (+7d).
- 22 Oct ~01:38 IST — Reel 05 POSTED. Check-ins: Fri 23 Oct 01:40 IST (+24h), Thu 29 Oct 01:40 IST (+7d).
- (LEGACY Mac) Mac hygiene: close each launcher's Terminal window when it finishes; one caffeinate window max. Asked Anupam to set Terminal "Close if the shell exited cleanly" + Dock "Prefer tabs: Always".
- Next in queue: Rate Limiting (Reel 05 CTA promises it).

## 23 Oct 2026 13:45 — Reel 06 (Rate Limiting) rendered, pipeline v2
- Script: OTP lock-out hook; office-canteen coupon analogy (fixed window -> boundary burst -> sliding window -> token bucket 5 max / +1 per 12 min -> 429 + Retry-After -> API gateway + Redis counter shared by every gateway).
- Bunty whole take passed Whisper first try (all tech words heard; L2 "ek hi" slightly swallowed, accepted). Beats placed from align.json word starts (F dict in build.py).
- out/reel06.mp4 = 73.0 s, verify OK (-15.9 LUFS, 0 clipped). Cover + caption in out/. Launchers: reel03-cap-theorem/"R06 1 voice" / "R06 3 render".
- Bug: scene JS consts named A/B/C/D clashed with the kit's global D (durations) -> whole timeline dead, scenes blank. Use prefixed names (qA…) in scene JS.
- Finder: background double-click doesn't open launchers; select the row (Kind column) then File > Open.
- Metricool best-time (benchmark): Fri peak 10-11 AM, then ~5-6 PM.
- 23 Oct ~13:55 IST — Reel 06 POSTED. Check-ins scheduled into this chat: Sat 24 Oct 14:00 IST (+24h), Fri 30 Oct 14:00 IST (+7d).
- Next in queue: Message Queues (Reel 06 CTA promises it).

## 23 Oct 2026 14:20 — Reel 07 (Message Queues) rendered
- Script v2 after ChatGPT review (10 points applied): sync email/SMS/invoice blocks the order response; queue buffers rush (no "crash nahi" promise);
  ack = done only on "ho gaya", chef leaves -> order back in line; order-ID dedupe = idempotent; RabbitMQ ack vs Kafka log + consumer offset.
- Voice: Bunty whole take + re-rolls 1=r2, 7=r3, 9=r2 (PICKS.txt; originals in voice/bunty-full/_orig, draft-1 voice in voice/_draft1).
- out/reel07.mp4 = 73.8 s (over the 70 s target: longer accuracy lines). Draft 1 kept as out/reel07-draft1.mp4. Cover + caption in out/. Not posted yet (Anupam posts later).
- Launchers: reel03-cap-theorem/"R07 1 voice" / "R07 3 render" / "R07 4 fix lines".
- Reel 06: "OTP" voiced as "O-OTP" in line 1 — Anupam chose to leave the posted reel as is.

## 3 Dec 2026 — moved to cloud sessions
- Cloud environment "reels" (setup script: ffmpeg, fonts-noto-core + color emoji, hyperframes@0.8.162 + Chrome, torch CPU,
  numpy/pillow/soundfile/playwright/transformers, playwright chromium). ELEVENLABS_API_KEY=injected-by-proxy (placeholder);
  real key = network secret for api.elevenlabs.io, header xi-api-key, no prefix (Anupam adds it himself).
- template/elevenlabs_*.py: key from ../.env, else $ELEVENLABS_API_KEY. asr_check.py / asr_words.py run with plain python3 (CPU).
- .claude/settings.json SessionStart hook -> .claude/hooks/prefetch-whisper.sh (background, cloud only).
- Voice audio + mp4 are gitignored: old reels 01-07 can't be re-rendered in the cloud without regenerating their voice.
  From Reel 08: `git add -f` the picked voNN.wav lines.
- Drive storage (3 Dec): template/drive_put.py (adapted from intraday-system/drive_sync.py) -> My Drive/Reel to Hire/ (app-owned,
  drive.file). Needs env GDRIVE_OAUTH_JSON on "reels" (Anupam adds it, same value as intraday). Env hosts: + oauth2/www.googleapis.com,
  - cdn-lfs(-us-1).huggingface.co (unused). Metricool connector needs a reconnect at claude.ai/customize/connectors.

## 3 Dec 2026 — channel restart: analysis, short format, Drive storage
- Analysis (METRICS.md): 62-70 % swipe before 3 s; avg watch 9-14 s on 69-74 s reels; Caching = best saves/shares; no post since 23 Oct
  (reach lasts ~48 h per post) -> account is cold. Decisions (Anupam): reels 35-45 s / 8 lines from R08; 1 reel a day at a fixed time.
- Reel 07: mp4 + voice lived only on the Mac -> rebuild in the cloud (regenerate Bunty whole take, re-rolls 1=r2 7=r3 9=r2 texts in
  voice/elevenlabs/override_r*.json). BLOCKED 3 Dec: ElevenLabs 401 payment_issue (open invoice; Anupam to pay). Cover + caption already in Drive.
- Reel 08 CDN: 8-line script drafted (warehouse/godown analogy, ~43 s), waiting for Anupam's OK. voice/tags.json written.
- Metricool connector shows needs_reconnect -> Anupam reconnects in claude.ai connector settings.

### Drive storage — SUPERSEDED by template/drive_put.py (main fb06ae9); connector uploads below were a stopgap
- The connector made these subfolders inside "Reel to Hire"; drive_put (drive.file scope) can't see them and makes its own. Root: "Reel to Hire" 18EEiLksDJ1D7roY6rTutcJPEacgxDwMo — https://drive.google.com/drive/folders/18EEiLksDJ1D7roY6rTutcJPEacgxDwMo
- reel07-message-queues 1bwkBQXe4e42qx09VjgNeiscuFIZ_rUIP (cover + caption uploaded) · reel08-cdn 1Vq8_hoHANoczo5f1NVn6T8y1Ng3EmaCy
- TODO next session (GDRIVE_OAUTH_JSON only reaches new sessions): re-upload reel07 + reel08 with drive_put (re-render reel07/08 first:
  mp4s are not in git — `python3 build.py && npx --yes hyperframes@0.8.162 render …` from the committed voice lines).

## 3 Dec 2026 ~20:00 IST — Reel 07 rebuilt + Reel 08 (CDN) rendered, both sent to Anupam
- ElevenLabs invoice paid by Anupam; Metricool reconnected (connector tools only load in a NEW session).
- Reel 07: new whole take (lines 1, 7 clean this time), re-roll 9=c2 (Roman "idempotent"). out/reel07.mp4 73.7 s, verify OK, -16.3 LUFS.
  Drive: mp4 NOT uploaded (9.7 MB > connector limit ~7.5 MB per file); cover, caption, voice full.mp3 are there. Ask Anupam: save the mp4 to Drive from the phone, or re-encode under 7.5 MB.
- Reel 08 CDN (first short-format reel): 8 lines, out/reel08.mp4 47.2 s, verify OK (-16.3 LUFS, 0 clipped); review_voice flags L4 FAST/PITCH (261 wpm) — accepted.
  Voice: whole take 2 (Roman "edge"/"purge" — Devanagari "एज" came back as "S", "पर्ज" as "purse"), re-rolls 3=r1 ("godaam" was clipped to an
  embarrassing word), 6=r7 ("edge server pe … purge karo": "edge" alone in a short take read as "H"). Caption 6 now says "edge server pe … karo".
  One map scene (origin USA | sea | India edge godowns) for lines 2-6 + recap. Cover sub-line via COVER_SUB env ("40 seconds • Hinglish mein").
  All four files in Drive reel08-cdn (the 6.3 MB mp4 fits).
- split_whole_take.py now snaps each cut to the nearest real silence: v3 timestamps drifted ~0.9 s late by line 7 and cut line endings.
- Posting plan: Reel 07 first (its CTA says "Next: CDN"), Reel 08 the next day; then one reel a day at a fixed time.

## 3 Dec 2026 ~20:10 IST — Reel 07 POSTED (by Anupam); Reel 08 SCHEDULED via Metricool (auto-publish)
- Reel 07 posted ~20:05 IST 3 Dec. Check-ins: Fri 4 Dec 20:05 IST (+24h), Thu 10 Dec 20:05 IST (+7d) — send_later into this session.
- Reel 08 scheduled: Fri 4 Dec 10:00 IST, Metricool post id 452648939 / uuid 8420682921065465513, REEL + cover, caption from out/reel08-caption.txt.
  Planner: https://app.metricool.com/planner/calendar?blogId=7447061&openWithPostUuid=8420682921065465513
  Drive reel08.mp4 + cover are now "anyone with link" (needed for Metricool to fetch). No IG music track (API can't add it).
  Check-ins: Fri 4 Dec 10:15 (did it publish?), Sat 5 Dec 10:05 (+24h), Fri 11 Dec 10:05 (+7d).
- Metricool best time (instagram, Asia/Calcutta, 4-10 Dec): 10 AM peak every weekday (Fri 6734, Wed 6506), 6 PM second; weekends ~half.
- Branch claude/practical-curie-niv1hi not yet pushed to main (waiting for Anupam's OK).

## 3 Dec 2026 — ExplainFrame Studio sample 01 done (agency/sample01-codenest-api, CodeNest Academy "What is an API?")
- Client-style sample (own brand, no Ping / @reeltohire). out/sample01.mp4 45.0 s, -14.9 LUFS, peak -1.4 dBFS, 0 clipped; sent to Anupam.
- Voice: new `make_voice.py` in the folder (whole take eleven_v3 Bunty -> silence-snapped split -> trim/fade/-16 LUFS -> voice/voNN.wav;
  `--reroll N` for one line). Picks in voice/PICKS.txt: L2 re-roll c ("restaurant" was heard as "एस्ट्रों"), L3 re-roll b ("Socho ek waiter"
  was heard as "Equator"). Whisper: API, Application Programming Interface, request, response, server, UPI, Google Login all come back.
  L1 "app ko" reads as "aapko" to Whisper (vowel-length ambiguity; caption shows "app ko") — accepted.
- build.py fixes: SVG groups now carry the id on an untransformed outer <g> (GSAP x/y tweens were wiping translate(): kitchen jumped into
  the phone, the waiter never appeared); SVG transformOrigins -> "50% 50%"; hook title 100px nowrap; CTA stack moved up clear of the caption;
  wall grows from the ground; REQUEST/RESPONSE labels moved clear of waiter + caption; packet rides the tray; captions text-wrap:balance;
  emoji @font-face local() (lint 0 errors).

## 3 Dec 2026 — Agency queue: P1 + P2 done, S2-S6 scripts waiting for Anupam's OK
- Shared kit: agency/frame.py (timing from wavs, caption chunks, page shell, assets) + agency/make_voice.py (whole take ->
  split -> trim/fade -> level; reads VOICE {id, lang, tags} from each script.py; `--reroll N`, `--check` = Whisper).
  Split now prefers a silence within ±0.6 s of the timestamp gap (P2's cut jumped to an earlier, longer pause).
  Lines are levelled to -18.5 LUFS mono = ~-15.5 LUFS in the stereo render (mono→stereo reads ~3 dB louder; P2 first came out -13.2).
- Voices from the ElevenLabs library work by ID without adding them to the account.
- P1 IELTS Ninja "melancholy" (agency/p1-ieltsninja-melancholy): Monika Sogam (Indian English), 21.9 s, -15.7 LUFS, all 6 lines
  Whisper-clean first take. Orange header band + navy, Inter (system). Sent to Anupam — private pitch, never posted.
- P2 PurpleTutor "variable" (agency/p2-purpletutor-variable): Anika, 30.4 s, -15.7 LUFS, Fredoka (OFL, from @fontsource/fredoka).
  Captions say "snack equals 'apple'" / "ages 6 to 15" (caption = voice); screen types snack = "apple". Sent — private pitch.
- S2-S6: script.py written in s2-…s6-… folders (+ visual note per line, proposed library voice); review sheet agency/S2-S6-scripts.md
  sent to Anupam. Waiting for ONE OK before any voice. Open question: made-up @handles on CTAs might belong to real accounts.
## 4 Dec 2026 10:15 IST — Reel 08 publish check: COULD NOT VERIFY
- Metricool connector refused its sign-in at the check (needs re-auth in claude.ai connector settings) -> no getScheduledPosts / analytics.
- Asked Anupam to confirm on Instagram / Metricool app, reconnect Metricool, and paste any comments for reply drafts.
  Fallback files (mp4 + cover + caption) are in reel08-cdn/out/ in this container and in Drive reel08-cdn.

## 4 Dec 2026 — Reel 08 auto-published OK, cover included
- Metricool status PUBLISHED at 10:00 IST: https://www.instagram.com/reel/Dgg2cIKypvT/ (first fully automated post).
- Cover: first report was "no cover", but Anupam's profile-grid screenshot (14:04 IST) shows the CDN cover ("40 seconds • Hinglish mein")
  with no manual edit -> Metricool videoThumbnailUrl WORKS as the IG cover (may show a frame briefly while IG processes).
- Profile grid views (4 Dec 14:04): R08 111 (4 h), R07 54, R06 1,190, R05 1,061, R04 1,213, R03 505; account 194 views in last 30 days.
- Reel 07 at ~19 h (Metricool): reach 31, views 37, avg watch 3.4 s, 3-s view rate 12.1 %, 0 saves/shares/comments/likes.

## 14 Dec 2026 — Agency S2-S6: scripts approved, builds done, voice NOT yet made
- Anupam approved all five S2-S6 scripts as written ("OK all").
- build.py + index.html for s2-rankora-newton3 (doodle, Kalam), s3-bandup-ielts-mistakes (kinetic type, Unbounded/Space Grotesk),
  s4-skillsetu-ai-ml-dl (flat circles + chai, Space Grotesk), s5-bolenglish-mistakes (chat bubbles, Nunito),
  s6-botbuddy-robot-sensors (robot Bolt, Fredoka). Frames checked per line with estimated timing. S6 voice tags fixed to 9.
- BLOCKED: this session ran on the Default environment (no ElevenLabs secret, no torch); it could not switch to "reels"
  (running sessions can't move there). Next session must start on "reels": steps in agency/QUEUE.md.
- Still open: made-up @handles on CTAs (@rankora.classes, @bandup.ielts, @skillsetu, @bolenglish, @botbuddy.labs) might be real accounts — check before posting.

## 14 Dec 2026 (later) — Agency S2-S6 voiced, rendered, sent to Anupam
- Session on "reels" env: ElevenLabs + Whisper OK. make_voice.py whole takes; running 5 in parallel hit HTTP 429 (concurrency) -> run sequentially.
- Whisper: all lines clean except S4 L9 ("SkillSetu" -> "skills hai tu") and S5 L3 ("have" -> "half"); re-rolled 3x each, picked b
  (voice/PICKS.txt). Whisper still writes SkillSetu as "skill-se-tu" (made-up name) — accepted.
- Renders (out/sN-<brand>.mp4, gitignored): S2 41.3 s, S3 44.4 s, S4 61.4 s, S5 44.7 s, S6 47.6 s; all -15.3..-15.6 LUFS, peak <= -1.5 dBFS.
  Frames checked per line. S4 runs long (target 30-45 s) — trim script if Anupam wants it shorter.
- Covers = hook frame at 1.8 s (out/sN-<brand>-cover.jpg). mp4s + covers sent to Anupam.
- Drive: env GDRIVE_OAUTH_JSON refresh token is EXPIRED (invalid_grant). 16 Dec: uploaded anyway via a one-off Google device sign-in
  (same client_id, token kept only in the session scratchpad) -> Reel to Hire/agency/<sN folder>/ has mp4 + cover + voice/ for all five.
  The env secret still needs updating (drive_auth.py --device in intraday-system) or every session must repeat the device sign-in.
- Still open: made-up CTA @handles may be real accounts; Metricool reconnect.

## 16 Dec 2026 — Brand renames (two made-up names matched real edtech brands)
- sample01: CodeNest Academy -> **Byteshala** (@byteshala). script.py BRAND + line 8 caption, build.py brand bar/title. Only vo08 re-voiced
  (re-roll c, Whisper "follow karo baait shaala"). out/s1-byteshala.mp4 44.7 s, -14.9 LUFS, peak -1.4. Posting 17 Dec ~19:00 IST.
  NOTE: sample01 has its own older make_voice.py — it has NO --check; any arg except --reroll/--split makes a NEW whole take and
  overwrites voice/vo*.wav (happened once, restored from git). Use ../make_voice.py-style Whisper check separately.
- S3: BandUp IELTS -> **Bandora IELTS** (@bandora.ielts). Wordmark Band<span>ora</span>. Only vo08 re-voiced (re-roll a, -1 dB to match).
  out/s3-bandora.mp4 44.9 s, -15.5 LUFS. The big CTA wordmark is tight (~45 px each side) but fits.
- Both uploaded to Drive next to the old files (sample01-codenest-api/, s3-bandup-ielts-mistakes/; folder names kept).
  The old s3-bandup.mp4/cover are still in Drive — delete by hand (drive_put has no delete).

## 16 Dec 2026 — P1 + P2 re-rendered and put in Drive (Reel to Hire/agency/prospects/)
- The 14 Dec renders were never uploaded (renders are gitignored), so both were re-rendered from the committed voice + build.py
  (rebuilt index.html identical to git). P1 21.9 s -15.7 LUFS; P2 30.4 s -15.7 LUFS. Covers: P1 at 3.6 s (crossed-out "sad"),
  P2 at 3.0 s ("variable" badge). Folder: https://drive.google.com/drive/folders/1cbL6wH59cvq5X6i-OK7BY8OlktV8fwtI

## 27 Dec 2026 — projects set up in Jarvis
- Branch claude/great-edison-dgzsna (voice + renders of S2-S6, brand renames) merged into main. S2-S6 are finished and in Drive (Reel to Hire/agency), but only
  sample01 (Byteshala) was posted (18 Dec 19:00, https://www.instagram.com/reel/DhF3dakJhWa/). Next for the agency: plan and post the other five.
- Metricool brand 7447061 now belongs to @explainframestudio (see CLAUDE.md). @reeltohire is not connected anywhere: its numbers stop at early December.
- Cloud environments: Studio (reels + agency), Trading (intraday), Builder (the rest). Setup scripts: jarvis repo, tools/cloud.

## 27 Dec 2026 — Reel 09 (DB Replication) script drafted on the phone, waiting for Anupam's OK
- Muse dropped; numbers now from Instagram web insights in the phone's Chrome (PLAYBOOK step 11). IG 27 Dec: 51 followers, 8 reels;
  views LB 1,092 · Caching 1,325 · CAP 505 · Sharding 1,213 · Hashing 1,062 · Rate Limiting 1,190 · MQ 58 · CDN 189 (avg watch ~3 s, 0 follows).
- reel09-db-replication/script.py: 8 lines, ~130 words (~48 s), classroom analogy (teacher = primary/writes, monitors with photocopies =
  replicas/reads, late photocopy = replication lag, read-your-writes from primary or sync replication, monitor promoted = failover).
  Share CTA ("dost ko bhejo") + next: API Gateway. voice/tags.json written. build.py scene not written yet (cloud, after voice).
- Muse (muse.ai) separately holds its own "DB Replication" reel awaiting approval — don't post both.

## 27 Dec 2026 — Reel 09 (DB Replication): visuals built, voice BLOCKED (ElevenLabs payment)
- Script approved by Anupam (script.py unchanged). ElevenLabs refuses every TTS call: HTTP 401 "payment_issue — Your subscription has a
  failed or incomplete payment. Complete the latest invoice" (the /v1/user/subscription read still says 200, 58.7k credits left).
  So no voice, no Whisper check, no render, no cover, nothing to Drive. Pay the invoice, then rerun from PLAYBOOK step 2.
- build.py written: hook (DB flooded by request arrows -> red APP DOWN by 1.0 s, title "DB CRASH?", chip "DB REPLICATION KYA HAI?",
  copies pop at "DB Replication"), one classroom scene for lines 2-6 (board + teacher -> PRIMARY with pen/WRITES; 3 monitors with v1
  photocopies -> REPLICA with eye/READS; v2 notes, late copy, student gets OLD v1; two fix panels primary-read | sync clock + WRITES SLOW;
  teacher ABSENT, middle monitor gets crown + PRIMARY = failover), recap card, share CTA ("DOST KO BHEJO" with a paper-plane icon).
- Beats are automatic: BEATS lists the spoken word per beat; build.py reads its time from voice/bunty-full/align.json + lines.json
  (whole take). A re-rolled line has no timestamps -> put its fractions in F_FIX (from asr_words.py). If the take uses Roman for a word,
  add it to that beat's list. Checked with `python3 build.py --preview` (placeholder timing ~50 s): out/reel09-preview-sheet.png.
  Note: in a plain-browser preview frame 0 shows Ping big at the top-left (seek(0) artifact); the hyperframes render is fine (R08).
- out/reel09-caption.txt drafted (says "45 seconds": adjust to the real length). Cover not made yet:
  `python3 template/cover/make_cover.py template/cover reel09-db-replication/out/reel09-cover.png "DB REPLICATION" "" 09` with COVER_SUB.
- Words to check by ear: database, crash, DB Replication, replication, copies, servers, primary, writes, replicas, reads, replication lag,
  sync replication, wait, slow, absent, failover, API Gateway.

## 27 Dec 2026 — Reel 09 (DB Replication) finished: voice, render, cover (not posted)
- ElevenLabs paid -> whole take (eleven_v3, Bunty) from voice/voice_text.json = script.py mix_c with Roman DB / replication / replica(s) /
  sync / failover / API Gateway (script.py unchanged; template/elevenlabs_full.py now reads that override). Snapped split.
- Whisper: lines 1-5, 7 OK. Re-rolled 6 (Roman "failover" -> "fel-ogar"; pick rb with "फ़ेल-ओवर") and 8 ("Reloads dos" -> pick rb "रील उस दोस्त").
  Picks + reasons in voice/bunty-full/PICKS.txt; line 6 beats via build.py F_FIX (Whisper word stamps). 545 credits used incl. re-rolls (88,152 left).
- out/reel09.mp4: 49.8 s, 1080x1920@30, -16.1 LUFS, peak -2.5 dBFS, 0 clipped, 0 clicks; verify_render OK. review_voice flags line 4
  PITCH (136 Hz vs 121 median: the [concerned] tag) — accepted, sounds like the tag. Frames checked: no overlap with captions/IG zones.
- Cover "DB REPLICATION" EP 09, "50 seconds • Hinglish mein"; caption says 50 seconds.
- Drive NOT done: GDRIVE_OAUTH_JSON is not set on this (Studio) environment. Open: add it to Studio, then
  `python3 template/drive_put.py put reel09-db-replication/out/reel09.mp4 reel09-db-replication/out/reel09-cover.png reel09-db-replication/out/reel09-caption.txt --dest reel09-db-replication`
  and `... put reel09-db-replication/voice/bunty-full --dest reel09-db-replication/voice`.
- Files sent to the phone via branch jarvis/c1798389015166338 (and results-reels). Nothing posted or scheduled.

## 27 Dec 2026 (evening) — Reel 09 approved; posting scheduled via the Instagram app on the phone
- Anupam approved reel09 (49.8 s) for Mon 28 Dec 10:00 IST. Phone session job (one-shot, durable) at 04:22 UTC runs
  template/ig_post.py with results/reel09.mp4 + cover + reel09-db-replication/caption-ascii.txt, checks the screen, then shares ~10:00 IST.
- Phone posting = adb into the Instagram app (no Metricool for @reeltohire). Captions must be ASCII. Final Next→Share step untested until this post.
- Drive: GDRIVE_OAUTH_JSON missing in the Studio env → reel09 not in Drive yet (files on results-reels + results/).
- Drive login renewed 27 Dec (device flow via intraday/drive_auth.py, drive.file): saved in reels/.env on the phone, Anupam added it
  to the Studio env (GDRIVE_OAUTH_JSON). reel09 mp4 + cover + caption uploaded to Reel to Hire/reel09-db-replication from the phone.
  intraday/.env still holds the old expired copy (not touched).

## 27 Dec 2026 — ExplainFrame: Claude is channel manager; S2-S6 posting queue; S4/S5 renamed
- Anupam made Claude the channel manager of @explainframestudio too. Operating model: agency/CHANNEL.md (goal = first paid pilot by 31 Jan;
  weekly batch approval of posts + DMs; daily 19:00 IST post of `approved` QUEUE rows).
- Handle check: @rankora.classes, @bandora.ielts, @botbuddy.labs free; @skillsetu (HR consultancy) and @bolenglish are REAL accounts →
  S4 renamed Skillzaro (@skillzaro), S5 renamed Bolverse (@bolverse.english) in script.py/build.py (folder names kept). Both say the brand
  in the CTA line → cloud re-voices that line + re-renders (rows in agency/QUEUE.md = `rework`).
- S2/S3/S6 mp4 + covers pulled from Drive to agency/results/ on the phone (not in git). caption-ascii.txt written for S2-S6.
- template/ig_post.py: new --account (default reeltohire). Not tested on @explainframestudio yet; the IG app must have that account added.

## 27 Dec 2026 (late) — ExplainFrame S4 Skillzaro + S5 Bolverse re-made (cloud, Studio)
- Only the CTA line re-voiced (same voice id + [warmly] tag): 3 re-rolls each (2 plain + 1 phonetic). Whisper on invented names is fuzzy;
  picks = re-roll c with phonetic text: S4 vo09 "Skill-zaaro" (Whisper hi: "स्किल्ज आरो"), S5 vo07 "Bol-verse" (Whisper hi: "bowl verse").
  Both levelled to -18.5 LUFS like the other lines (voice/PICKS.txt). Captions on screen keep the real spelling.
- S5 build.py CTA wordmark still read Bol<span>English</span> → fixed to Bol<span>verse</span>. No other leftovers (index.html regenerated).
- out/s4-skillzaro.mp4 62.3 s, -15.6 LUFS, peak -2.5 dBFS · out/s5-bolverse.mp4 43.8 s, -15.2 LUFS, peak -1.5 dBFS.
  Frames from every line checked: header wordmarks, CTA name + handle (@skillzaro / @bolverse.english) fit, no overlaps.
- Covers = hook frame at 1.8 s, as before (header shows the new name). Drive: Reel to Hire/agency/<folder>/ (mp4 + cover).
  Files also on branch results-explainframe. QUEUE rows S4/S5 → `draft`. ElevenLabs: ~390 characters (6 re-rolls).
- S4 still runs long (62 s); trim the script if Anupam wants it nearer 45 s. Nothing posted.
- 27 Dec (night): Anupam approved S2-S6 for posting 28 Dec - 1 Jan at ~19:20 IST (QUEUE rows -> approved).

## 28 Dec 2026 — BATCH 1 (reels 10-15) produced in one cloud run (not posted, QUEUE rows stay `draft`)
- Every reel: mix written from the approved caption (script.py) + voice/voice_text.json (spoken text), eleven_v3 Bunty whole take,
  snapped split, Whisper per line (Hindi + English mode for doubtful words), re-rolls, build.py main scene (beats from ElevenLabs
  timestamps, re-rolled lines via F_FIX), 30 fps high render, verify_render OK + review_voice OK, cover, out/reelNN-caption.txt,
  caption-ascii.txt. Committed per reel on main; mp4/cover/caption(+ascii) on results-reels in results/<reel folder>/.
| Reel | Length | LUFS | Re-rolls (picked) | Notes |
|---|---|---|---|---|
| 10 API Gateway | 46.7 s | -16.2 | 3 rb ("pe ID" garbled) | — |
| 11 DB Indexing | 45.2 s | -15.7 | 1 ra ("kya karoge" slurred), 4 re (B-tree; rb was clean but PITCH 160 Hz) | — |
| 12 SQL vs NoSQL | 45.6 s | -16.1 | none picked (3: 2 tries) | "ACID": Whisper hears "asset" in every take AND in a control ("नींबू में एसिड") -> Whisper bias, kept take 1. Listen. Line 1 says "40 second mein clear": the concept ends ~39.5 s, CTA after. |
| 13 WebSockets vs Polling | 42.4 s | -16.9 | 8 rb ("ग़लती" read "ghalti", "chat app" blurred) | line 1 PITCH (144 vs 125 Hz) ACCEPTED: 4 re-rolls all 145-186 Hz = Bunty's hook register (like reel09 line 4) |
| 14 Retry storm | 44.7 s | -16.5 | 2 rc (FLAT range 59 Hz), 4 rb (PITCH 154 Hz) | build.py LINE_TRIM vo02 -1.8 dB (LOUD otherwise) |
| 15 Vertical vs Horizontal | 42.7 s | -16.6 | 6 rc ("वहार application"; ra clean but PITCH) | LINE_TRIM vo06/vo07 -1.2 dB |
- ElevenLabs: 2,785 credits for the batch (~464/reel incl. ~25 re-roll takes); 85,367 left.
- Caption text: no meaning changes. Only voice-side spellings (voice_text.json), e.g. "429" spoken "फ़ोर ट्वेंटी नाइन", "=" spoken "मतलब",
  "+" spoken "और", ग़लती -> गलती in the voice. CTA chips: reels 11 + 15 open with "Save" (kit bookmark), the others "DOST KO BHEJO" (paper plane).
- Drive: NOT uploaded. drive_put.py check -> invalid_grant with the GDRIVE_OAUTH_JSON on Studio (the 27 Dec token). Renew + re-run
  `python3 template/drive_put.py put reelNN-*/out/reelNN.mp4 reelNN-*/out/reelNN-cover.png reelNN-*/out/reelNN-caption.txt --dest reelNN-<slug>`
  for 10-15 (renders are on results-reels; voice lines are in git).
- template/cover/make_cover.py: new env COVER_TITLE_MAX (default 200 = old behaviour); short two-line titles need ~150 to keep the pill in the 3:4 crop.
- QUEUE.md paths say results/reelNN.mp4; on results-reels the files sit in results/<reel folder>/reelNN.mp4 (same layout as reel09).
- Open: Anupam approves the batch (QUEUE rows -> approved). Drive login. Listen to: 12 line 3 "ACID", 13 line 1 (higher pitch hook).
- 27 Dec (night): ig_post.py switches accounts itself (tested both ways), waits for a free phone (lock, no touch 3 min, Jarvis/launcher in front, or another app LEFT open: no touch 10 min + frozen screen), stops if another app takes the screen, matches changed IG labels ('Profile, updates', 'Create a post, story, reel or live video'). The first test opened Instagram over a Jarvis browser Swiggy page (before the guard knew Chrome).

## 28 Dec 2026 — ExplainFrame Monday prospect batch (P3-P7)
- 5 prospects in agency/PROSPECTS.md: Dolphin Head Hunters, Touchstone Educationals (both IELTS/PTE Chandigarh: competitors),
  AnalytixLabs (data), CoderU (kids AI/coding, IG quiet since Aug), Xcellent Academy (Hindi spoken English). Researched WITHOUT the
  browser (phone locked all morning): followers/bio from public IG pages, colours + emails from their websites.
- Scripts written (script.py with look + "v" notes; build.py to be written in the cloud from the P1 pattern): p3-dolphin-ielts-graph,
  p4-touchstone-pte-pause, p5-analytixlabs-where-having, p6-coderu-loop, p7-xcellent-discuss. DM/email drafts in PROSPECTS.md.
- Open: [POST] (a specific post per brand) and P7's colours need the browser (phone unlocked) before the Wednesday approval batch.
- Reel to Hire reel09 was NOT posted at 10:00 (phone locked; row still `approved`). ig_post.py now waits for unlock and STOPs with a clear reason.

## 28 Dec 2026 (cloud, Studio) — ExplainFrame P3-P7 personalised prospect reels made (private, nothing sent)
- build.py written for all five (shared agency/frame.py; own CSS/SVG; brand colours from each script.py docstring; plain-text
  wordmarks; no ExplainFrame/Reel to Hire branding). Five different looks: P3 moving poster (Inter Display, navy/red/amber, line graph
  draws soared / climbed steadily / peaked at), P4 clean PTE test-screen UI (Nunito, 3-second silence ring, waveforms), P5 dark data/dev
  (Space Grotesk + JetBrains Mono, table -> groups -> bars, code cards), P6 kids' block-code (Fredoka, SVG robot claps 10x with a chest
  counter, repeat block, mini game), P7 whiteboard marker (Kalam, sticky-note captions). Captions/visuals kept in y 290-1410, CTA
  captions hidden (the CTA screen shows the same words). Frames checked per line from the snapshots AND from the final mp4s.
| Reel | Length | LUFS / peak | Re-rolls (picked) |
|---|---|---|---|
| P3 Dolphin Head Hunters | 24.2 s | -15.5 / -2.2 | none kept (L3 "Soared" = "Sword" to Whisper, same sound; 2 re-rolls identical) |
| P4 Touchstone Educationals | 22.6 s | -15.5 / -2.5 | none, Whisper clean |
| P5 AnalytixLabs | 29.4 s | -15.6 / -3.3 | L1 rb "SQL" (take said "Equal"), L5 ra "COUNT star, greater than hundred"; all lines atempo 1.07 to stay < 30 s |
| P6 CoderU | 26.1 s | -15.6 / -2.7 | L6 ra "Coder You" (take: "Coda U") |
| P7 Xcellent Academy | 20.6 s | -15.7 / -2.7 | L3 rb "Sahi hai" (take heard "Say it") |
- Picks + reasons in each voice/PICKS.txt; replaced take lines kept in voice/_orig/. Re-rolls gain-matched to the line they replace.
- P5 caption: COUNT(*) shown as COUNT(∗) (U+2217): a plain * is caption accent markup and got eaten.
- P4 build.py patches frame.chunks with an even split (no lone last word); frame.py itself unchanged.
- P7 = INTERIM look (saffron/green/red heart; their site was down): check their Instagram colours, change SA/GR/RD in build.py, re-render.
- Covers (from the mp4s): P3 4.7 s (SAME WORD x4 stamp), P4 7.95 s (3-s ring + Mic off), P5 4.85 s (WHERE vs HAVING), P6 1.8 s (title +
  robot), P7 8.55 s (strike + correction). Files: <folder>/out/ (gitignored), Drive Reel to Hire/agency/prospects/<folder>/, branch
  results-explainframe results/pN-<brand>.mp4 + -cover.jpg. PROSPECTS.md rows -> `reel`.
- ElevenLabs: ~2,300 characters (5 whole takes ~1,840 + 9 re-rolls); 84,411 left. Two of five parallel takes hit HTTP 429 (concurrency
  limit 3): run at most 3 takes at once.
- Whisper prefetch at session start failed ("Name or service not known" on the CDN); a plain retry of the same snapshot_download worked.
- Still open before the Wednesday batch: [POST] per brand (browser), P7 real colours. Nothing was sent, DMed, emailed or posted.

## 28 Dec 2026 — batch 1 approved; reel 09 not posted yet (phone locked)
- Anupam approved reels 10-15 as one batch; QUEUE rows -> `approved` (Tue 29 Dec - Sun 3 Jan), paths = results-reels branch layout.
  14 Retry storm (44.7 s) and 15 Vertical vs Horizontal (42.7 s) checked on their check sheets; all 6 captions ASCII.
- Reel 09 (due Mon 28 Dec 10:00) NOT posted: the phone was locked (ig_post never bypasses the lock). Once Anupam unlocked it,
  run 1 stopped on Instagram's own "Continue editing your draft?" dialog (nameless window read as "another app"); fixed in ig_post.py
  (focus() resolves a popup's owner package; taps "Start new video"). Run 2: the screen timed out + locked again during the 3-min idle wait.
- Open: unattended morning posting needs the phone unlocked at ~10:00 (no screen lock, or a longer screen timeout).
  Insight read 28 Dec skipped: browser couldn't open with the phone locked; nothing was posted on 27 Dec or 21 Dec anyway.
- 17:02 IST: reel 09 POSTED (https://www.instagram.com/reeltohire/reel/DhfZk1oyKyY/). Anupam turned the phone's screen lock off.
  ig_post fixes: the leftover-draft dialog shows right after Create (tap "Start new video" before REEL); first Share opens a one-time
  "Update on your original audio" sheet -> its own Share (defaults kept). Next->Share path now tested end to end.
- 28 Dec ~19:57 IST: ExplainFrame S2 Rankora POSTED (https://www.instagram.com/explainframestudio/reel/DhftlAxx_lQ/). First tries stopped safely
  (cover screen slow; then Next hit the open keyboard). ig_post: buttons retry twice, caption closed with its OK, extra Next before Share,
  on-screen labels saved to /tmp/ig-stop-screen.txt on any STOP.
- 30 Dec: ExplainFrame S6 Botbuddy POSTED ~19:53 IST (https://www.instagram.com/explainframestudio/reel/Dhk1N_-PNrO/). 29 Dec jobs never ran
  (phone session down) → S3 Bandora missed, moved to Sat 2 Jan. ig_post: Share can appear without Next; inbox read relaunches the app,
  closes one-time promos with Back; new --inbox-only. Inbox 30 Dec: only a Meta AI chat, no prospect replies.
- 30 Dec: PROSPECTS.md posts to mention filled from the browser (all 5 DM drafts complete). P7 Xcellent's real look = yellow + red Hindi lettering + black → script.py LOOK updated; cloud re-render started.
- 30 Dec: P7 Xcellent re-styled to their real look and re-rendered (same voice, no ElevenLabs calls): yellow #FFE01B + red #D7141F + black;
  wordmark = black "Xcellent" + red "Academy" on a yellow pill; board ink black, wrong phrase struck + crossed in red, corrected phrase on a yellow
  highlighter swipe + green tick; captions on yellow notes, {ok} = yellow on black; CTA yellow flood. 20.6 s, -15.7 LUFS / -2.7 dBTP.
  Cover = 8.55 s (strike + correction). Drive agency/prospects/p7-xcellent-discuss + results-explainframe replaced. PROSPECTS P7 -> `reel`.
- 31 Dec ~19:32 IST: ExplainFrame S4 Skillzaro POSTED (https://www.instagram.com/explainframestudio/reel/DhnZCRnBjHF/), first try. Inbox: nothing new.
