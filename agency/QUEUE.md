# ExplainFrame Studio — build queue

The Jarvis app reads this file: every sample line below ends with DONE when its video and cover are finished, and with POSTED <day> once it is on
@explainframestudio. Voice and render run in the cloud environment "Studio"; Jarvis brings the finished files back into results/.

Rules for every agency reel: client-style, the PROSPECT's own brand look (colours/logo style taken from their Instagram), never
Ping / @reeltohire / Reel to Hire branding. Copy the standalone structure of `sample01-codenest-api/` (script.py + build.py,
own CSS/SVG, estimated timing until voice exists). Voice = ElevenLabs eleven_v3 (pick the voice that fits the brand), Whisper-check,
render, LOOK at frames from every scene, send the mp4 to Anupam, `git add -f` the voice wavs, commit + push, note in HANDOFF.md.
Personalised reels (P1, P2) are sent privately to that brand only — never posted on the agency page.

## Posting queue (@explainframestudio, 19:00 IST) — read by the daily posting job; see CHANNEL.md
Status: `approved` (post on its date) · `held` · `posted` (add link) · `draft` (ready, not approved) · `rework` (being fixed).
Files: mp4 + cover in agency/results/ (pulled from Drive), caption = <folder>/caption-ascii.txt.

| Date (IST 19:00) | Reel | Status | mp4 | cover | caption | Link |
|---|---|---|---|---|---|---|
| Mon 28 Dec | S2 Rankora, Newton's 3rd law | posted ~19:57 IST | results/s2-rankora.mp4 | results/s2-rankora-cover.jpg | s2-rankora-newton3/caption-ascii.txt | https://www.instagram.com/explainframestudio/reel/DhftlAxx_lQ/ |
| Wed 30 Dec | S6 Botbuddy Labs, robot sensors | posted ~19:53 IST | results/s6-botbuddy.mp4 | results/s6-botbuddy-cover.jpg | s6-botbuddy-robot-sensors/caption-ascii.txt | https://www.instagram.com/explainframestudio/reel/Dhk1N_-PNrO/ |
| Thu 31 Dec | S4 Skillzaro (was SkillSetu), AI vs ML vs DL | posted ~19:32 IST | results/s4-skillzaro.mp4 | results/s4-skillzaro-cover.jpg | s4-skillsetu-ai-ml-dl/caption-ascii.txt | https://www.instagram.com/explainframestudio/reel/DhnZCRnBjHF/ |
| Fri 1 Jan | S5 Bolverse (was BolEnglish), English mistakes | approved | results/s5-bolverse.mp4 | results/s5-bolverse-cover.jpg | s5-bolenglish-mistakes/caption-ascii.txt | |
| Sat 2 Jan | S3 Bandora IELTS, 3 Speaking mistakes | approved | results/s3-bandora.mp4 | results/s3-bandora-cover.jpg | s3-bandup-ielts-mistakes/caption-ascii.txt | |

S3 was due Tue 29 Dec but the phone session was not running that day; moved to Sat 2 Jan (same approval).

S4/S5 rework (27 Dec): @skillsetu and @bolenglish are real Instagram accounts. Renamed in script.py/build.py; the cloud re-voices the
last (CTA) line, rebuilds, re-renders and makes new covers.
DONE 27 Dec (cloud): CTA re-voiced, re-rendered, new covers -> rows back to `draft`; files on results-explainframe + Drive.

## Order
1. sample01 (Byteshala, first called CodeNest, "What is an API?") — DONE, POSTED 18 Dec 2026.
2. P1 IELTS Ninja — personalised — DONE (sent).
3. P2 PurpleTutor — personalised — DONE (sent).
4. Portfolio samples S2-S6 — scripts APPROVED by Anupam (14 Dec 2026, "OK all"); build.py written + frames checked for all five
   (estimated timing, silent). DONE 14 Dec 2026: voiced, Whisper-checked, rendered, sent to Anupam (see HANDOFF).
   Drive upload DONE 16 Dec (Reel to Hire/agency/<folder>/).

### S2-S6 next steps (finished 14-16 Dec; kept as the recipe, in the cloud environment "Studio"), per folder s2-… s6-…
    cd agency/sN-…; python3 ../make_voice.py            # whole take -> voice/vo01..NN.wav (voice id + tags in script.py)
    python3 ../make_voice.py --check                    # Whisper each line; --reroll N for bad lines
    python3 build.py                                     # re-time to the real voice
    npx --yes hyperframes@0.8.162 render --fps=30 --quality=high --output=out/sN-<brand>.mp4
    look at a frame from every line, make a cover, git add -f voice/vo*.wav, send mp4 + cover to Anupam, Drive upload.

## P1 — IELTS Ninja (@ielts.ninja, 25k, Mumbai) — "Word of the Day", animated (~20 s, English, Indian-English voice)
Their feed has static "Word of the Day" cards (orange/white/navy, word + definition). Turn one into a reel. Look: their orange
header band + navy, big word, IELTS Ninja wordmark as plain text (no copied logo art).
Lines (6):
1. "Want a Band 7 in IELTS Speaking? Stop saying 'sad'."  (big crossed-out SAD)
2. "Say 'melancholy' instead."  (word pops, phonetic MEL-uhn-kol-ee)
3. "It means a deep, quiet sadness that stays for a while."  (meaning card, rain-cloud doodle)
4. "In the exam: 'Rainy evenings make me a little melancholy.'"  (speaking-test chat bubbles)
5. "Examiners reward words like this under Lexical Resource."  (score bar fills toward 7+)
6. "Follow IELTS Ninja for a new word every day."  (CTA, handle @ielts.ninja)

## P2 — PurpleTutor (@purpletutor, 12.1k, Mumbai, kids coding + maths 6-15) — "What is a variable?" (~30 s)
Look: their purple/white palette, rounded friendly shapes, a kid character. Simple English with light Hinglish OK; parents are the buyers.
Lines (7):
1. "Your kid's first coding word: variable. What is it?"
2. "Think of a lunch box with a name sticker: 'snack'."
3. "Today it holds a sandwich. Tomorrow, an apple. Same box, new value."  (food swaps inside the box)
4. "In code: snack = 'apple'. The name stays, the value can change."  (Python-style line types out)
5. "That's why it's called a VARIABLE — it can vary!"
6. "Games use variables for score, lives and level."  (mini game HUD: SCORE 120, LIVES ♥♥♥)
7. "Live coding classes for ages 6-15 — follow PurpleTutor."  (CTA, @purpletutor)

## Portfolio samples S2-S6 (made-up brands; ~30-45 s each; one per sub-segment, vary the visual style)
- S2 Exam coaching (JEE/NEET) — "Newton's 3rd law in 40 seconds" (rocket / boat push analogy), brand "Rankora Classes", doodle style. DONE, not on the page yet.
- S3 Test prep — "3 IELTS Speaking mistakes that cost you a band", brand "BandUp IELTS", bold kinetic-typography style. Now called Bandora IELTS (@bandora.ielts). DONE, not on the page yet.
- S4 Upskilling — "AI vs ML vs Deep Learning" (nested circles + chai analogy), brand "SkillSetu", clean flat style. DONE, not on the page yet.
- S5 Language — "'I am having a car' — 3 common English mistakes", brand "BolEnglish", Hinglish, chat-bubble style. DONE, not on the page yet.
- S6 Kids learning — "How does a robot 'see'? (sensors)", brand "Botbuddy Labs", colourful character style. DONE, not on the page yet.
Write each script in that sample's script.py first and send all five scripts to Anupam for one OK before generating voice.
