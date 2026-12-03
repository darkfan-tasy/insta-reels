#!/bin/bash
# Re-rolls for flagged lines: r2 = same text again (1, 5, 12); r3 = line 1 with "Cap" in Roman. Then Whisper check.
cd "$(dirname "$0")"
ELEVEN_SUFFIX=_r2 python3 ../template/elevenlabs_sample.py --voice FZkK3TvQ0pjyDmT8fzIW 1 5 12
cp voice/elevenlabs/override_r3.json voice/elevenlabs/override.json
ELEVEN_SUFFIX=_r3 python3 ../template/elevenlabs_sample.py --voice FZkK3TvQ0pjyDmT8fzIW 1
mv voice/elevenlabs/override.json voice/elevenlabs/override_r3.used.json
mkdir -p voice/elevenlabs/check2 && for f in voice/elevenlabs/vo*_r?.mp3; do b=$(basename "$f" .mp3); ffmpeg -v error -y -i "$f" -ac 1 -ar 44100 "voice/elevenlabs/check2/$b.wav"; done
../voice-tests/.venv-parler/bin/python ../template/asr_words.py voice/elevenlabs/check2
echo; echo "Done — you can close this window."
