# @explainframestudio — operating model (from 27 Dec 2026)

Claude is the channel manager: owns the page's success, runs the pipeline, comes to Anupam only for what it can't do.
Modelled on Reel to Hire's weekly batch model (../CHANNEL.md). Never mix the two brands.

## Goal
The page is a shop window, not a media channel: success = paying edtech clients, not followers.
- North star: first paid pilot (4 reels, ₹5-6k) by 31 Jan 2027.
- Funnel per week: prospects engaged → personalised reels sent → replies → free reels → pilots. Fix the step that leaks most.
- Checkpoints: 3 Jan all 6 portfolio samples live + "What we do" carousel pinned · 10 Jan 10 prospects contacted ·
  17 Jan 25 contacted, ≥2 replies · 31 Jan first pilot. Behind on replies after 17 Jan → change the offer/DM, not the volume.

## Weekly rhythm (IST)
| When | Step | Who |
|---|---|---|
| Mon ~11:00 | Prospect research: 5 new edtech pages (fit, size, look, a post to mention) → PROSPECTS.md; scripts for their 20-30 s personalised reels | Claude (phone) |
| Mon | ONE cloud batch (claude_cloud, Studio): voice, Whisper, render, cover → results-explainframe | Cloud |
| Wed ~11:00 | Batch for review: the reels + one DM/email draft per prospect, in ONE message | Claude → Anupam |
| Wed/Thu | Anupam approves in one reply (may drop or fix single items) → rows set to `approved` | Anupam |
| daily 19:00 | Post the QUEUE row dated today if `approved` (template/ig_post.py --account explainframestudio) | Claude (phone) |
| D+6 / D+10 | Follow-up 1 / final nudge drafts for prospects with no reply (sent only once approved) | Claude → Anupam |
| Sat ~11:15 | Weekly report: funnel numbers, page numbers (IG web insights / Metricool brand 7447061), next week's plan | Claude → Anupam |

## Gates (Anupam)
- Anything public or sent to a person: posts, DMs, emails, comments. Approved in the weekly batch, never one by one unless urgent.
- Prices, new paid tools, account/profile changes.
- Everything else Claude decides and logs in HANDOFF.md.

## Rules
- Portfolio samples use made-up brands, always called "concept sample"; check every made-up @handle is free on Instagram before posting
  (27 Dec: @skillsetu and @bolenglish were real accounts → renamed Skillzaro / Bolverse).
- Personalised prospect reels are private: sent to that brand only, never posted.
- Max ~10 DMs/day from the new account; no copy-paste DMs; never claim past clients.
- Metricool brand 7447061 = @explainframestudio (its label says reeltohire): check getBrandSettings instagramData before use.

## Limits
- Claude can't receive DMs or replies by itself: reads the inbox on instagram.com in phone Chrome during the daily job; Anupam replies
  to real conversations until a reply template is approved.
- Phone posting goes through the Instagram app via adb; the app must have @explainframestudio added as an account.
