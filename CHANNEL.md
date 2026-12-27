# @reeltohire — operating model (agreed 3 Dec 2026; WEEKLY BATCH model from 27 Dec 2026)

## Weekly batch pipeline (since 27 Dec 2026 — this overrides the gates and cadence below)
Claude is the sole channel manager (research, ideas, scripts, production, posting, metrics). Anupam approves ONCE a week.
| Day (IST) | Step | Who |
|---|---|---|
| Thu ~11:00 | Research (comments, insights, trending interview questions) → next week's 7 topics + scripts (reelNN folders), push | Claude (phone) |
| Thu | ONE cloud batch run (claude_cloud, Studio): voice, Whisper, build, render, gate, cover, caption + caption-ascii.txt, Drive, results-reels | Cloud |
| Sat ~11:00 | Weekly report (last week's numbers vs checkpoint) + the batch for review: each reel's mp4/cover/caption in the app + Drive | Claude → Anupam |
| Sat/Sun | Anupam approves the batch in ONE message (may drop or fix single reels) → rows in QUEUE.md set to `approved` | Anupam |
| Mon–Sun 10:00 | Daily job posts the QUEUE row dated today with status `approved` via template/ig_post.py (phone, Instagram app) | Claude (phone) |
| daily ~10:37 | Insight reads: reels posted yesterday (+24 h) and 7 days ago (+7 d) → METRICS.md | Claude (phone) |

Rules: only `approved` rows are ever posted; a reel not approved is skipped (the day stays empty, never a substitute).
Anupam can veto any queued reel any time by saying so (Claude sets it to `held`). Comments/DMs/outreach still need his yes.
Checkpoints (followers): 3 Jan 150 · 10 Jan 300 · 17 Jan 550 · 24 Jan 800 · 31 Jan 1,000. Behind after 10 Jan → propose 2 reels/day + collabs.
Numbers come from Instagram web insights (phone Chrome), not Metricool (brand 7447061 is @explainframestudio now).


Roles
- Claude = channel manager: strategy, topic calendar, scripts, voice, visuals, render + checks, captions/covers, scheduling in
  Metricool, metrics reads, weekly report, process improvements. Keeps HANDOFF/METRICS/PLAYBOOK current; commits everything.
- Anupam = reviewer + manager: approves, nothing goes public without his "yes, schedule". Owns accounts, billing, logins.

Approval gates (Anupam)
1. Weekly plan (topics + format experiments for the week) — one message, approve/edit.
2. Each finished reel (watch once) -> "yes, schedule". Script approval is skipped unless the topic is new territory.
Everything else Claude decides and logs.

Cadence
- Daily: 1 reel at 10:00 IST (Metricool best time). Reels made 1 day ahead, so a rejected reel never breaks the streak.
- Each reel: publish check (+15 min), +24 h read, +7 d read -> METRICS.md.
- Weekly (Sunday): report = what worked, what didn't, next week's plan.

Limits (be honest about them)
- Claude works only inside sessions (opened by Anupam or by scheduled check-ins); containers are wiped -> git + Drive are memory.
- Can't reply to comments/DMs or add IG music through the API; profile changes need Anupam.
- Spend: ElevenLabs Starter (~30k credits/month = ~60 reels). Any new paid tool = Anupam's call.
- Rules: general tech only (no employer internals), no stock/finance tips (SEBI), never "Claude" in branding.

Goal (set by Claude, approved 3 Dec): build an audience first, monetise later (brand deals / interview-prep product).
- North-star: followers. Target 1,000 by 31 Jan 2027 (from ~41). Leading signals optimised per reel: 3-s hold rate, avg watch %,
  saves + shares per reach (the signals IG uses to push to non-followers), follows per reel.
- Comments: Claude drafts replies in each publish check (10:15); Anupam posts them in the first hour.

Current phase: RESTART TEST (3-11 Dec)
- Reel 07 (73 s, posted 3 Dec 20:05) vs Reel 08 (47 s short format, auto-posted 4 Dec 10:00).
- Decision after Reel 08's +24 h read (Sat 5 Dec 10:05): format, hook style, length -> plan for the next 7 reels.

Competitor tracking (Metricool > Competitors > Instagram)
- The Metricool API can only READ competitors (IGCO02 handle, IGCO07 followers, IGCO12 reels, IGCO10 engagement/1k); adding is done in
  the Metricool app by Anupam. None added yet (3 Dec). Weekly report compares us with them once they're in.

Growth ideas backlog (from 2 vendor blogs read 3 Dec: octupie.com "Short-form IG strategy India 2026", sociomeeai.com
"IG growth blueprint India 2026" — both sell tools; treat as hypotheses, test one variable at a time)
- Already doing: hook in first 3 s, on-screen captions (works on mute), Save CTA, Hinglish, 3-5 hashtags, reply in first hour.
- To test: (1) 25-30 s single-idea reels vs our 45 s; (2) caption line 1 = searchable phrase ("CDN kya hai | system design
  interview Hindi"); (3) share CTA ("interview prep wale dost ko bhejo") for DM shares; (4) one carousel/week as a saveable
  recap (frames from the reel, schedulable via Metricool); (5) daily Story re-sharing the reel; (6) competitor outlier
  study: posts that beat the creator's OWN average -> copy the structure, not the content; (7) a 6 PM slot vs 10 AM.
- Anupam (manual): 10-15 real comments/day on niche accounts.
