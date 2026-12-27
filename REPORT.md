Batch 1 is done: all six reels (10-15) are voiced, rendered, gate-checked and have covers and captions. They are on main and on results-reels, nothing is posted or scheduled, and QUEUE.md is unchanged. The Drive upload failed because the Drive login was refused (invalid_grant), so nothing went to Drive.

## Per reel
| Reel | Length | LUFS | Re-rolls (picked) | Gate |
|---|---|---|---|---|
| 10 API Gateway | 46.7 s | -16.2 | line 3 ("pe ID" garbled) | OK / OK |
| 11 DB Indexing | 45.2 s | -15.7 | line 1 ("kya karoge" slurred), line 4 (B-tree; first good take was too high-pitched) | OK / OK |
| 12 SQL vs NoSQL | 45.6 s | -16.1 | none kept (line 3 tried twice) | OK / OK |
| 13 WebSockets vs Polling | 42.4 s | -16.9 | line 8 ("galti" came out "ghalti", "chat app" blurred) | OK / 1 flag accepted (see below) |
| 14 Retry storm | 44.7 s | -16.5 | line 2 (too flat), line 4 (pitch too high) | OK / OK |
| 15 Vertical vs Horizontal | 42.7 s | -16.6 | line 6 ("replication" heard as "application") | OK / OK |

- Peaks are -2.3 to -3.0 dBFS with 0 clipped samples. All six are 1080x1920 at 30 fps, rendered in high quality.
- Each cover has the title, the EP number and the real length.
- ElevenLabs used 2,785 credits for the batch (about 464 per reel); 85,367 are left.

## Caption fixes
None. No approved caption text was changed. Only the spoken text differs, in voice/voice_text.json: "429" is said as "four twenty nine", "=" as "matlab", "+" as "aur", and "galti" is written without the nukta so the voice doesn't say "ghalti".

## Not sure / please listen
1. **Reel 12, line 3, "ACID transactions":** Whisper writes "asset" in every take. It also wrote "asset" for a test sentence with the everyday word ("नींबू में एसिड होता है"), so it's most likely Whisper mishearing the Indian "acid", not a bad take. I kept take 1. Please listen to it.
2. **Reel 13, line 1 (the hook):** the voice tool flags the pitch (144 Hz against a median of 125). Four re-rolls all came out at 145 Hz or higher, which is just Bunty's hook voice, so I kept take 1. I made the same call on reel09.
3. **Reel 12, line 1 says "40 second mein clear":** the explanation ends at about 39.5 s and the reel is 45.6 s with the CTA. I left the line as written.
4. **Reels 14 and 15:** I turned a few re-rolled lines down by 1.2 to 1.8 dB in build.py so their loudness matches the other lines.
5. **File paths:** on results-reels the files are in results/<reel folder>/ (the same layout as reel09). QUEUE.md expects results/reelNN.mp4, so the posting job may need to look in the folder. On this branch the files are flat in results/.
6. **CTA wording:** reels 11 and 15 start their CTA with "Save" as their scripts say; the others start with "Dost ko bhejo".

## Drive (blocked)
`drive_put.py check` gives invalid_grant with the GDRIVE_OAUTH_JSON set on Studio. Renew it with drive_auth.py --device, then upload each reel's mp4, cover and caption with `drive_put.py put … --dest reelNN-slug`. The commands are in HANDOFF.md.

## Files
On this branch in results/: reel10.mp4 to reel15.mp4, each with its -cover.png, -caption.txt (with emoji) and -caption-ascii.txt (for the phone). The ASCII captions are also in each reel folder on main as caption-ascii.txt.
