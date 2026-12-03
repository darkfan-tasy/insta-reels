#!/bin/bash
# Reel 04: re-roll flagged lines 5, 7, 12 (Bunty, eleven_v3), twice each, then Whisper check
cd "$(dirname "$0")/../reel04-db-sharding"
ELEVEN_SUFFIX=_r2 python3 ../template/elevenlabs_sample.py --voice FZkK3TvQ0pjyDmT8fzIW 5 7 12
ELEVEN_SUFFIX=_r3 python3 ../template/elevenlabs_sample.py --voice FZkK3TvQ0pjyDmT8fzIW 5 7 12
mkdir -p voice/elevenlabs/check && for f in voice/elevenlabs/vo*_r?.mp3; do b=$(basename "$f" .mp3); ffmpeg -v error -y -i "$f" -ac 1 -ar 44100 "voice/elevenlabs/check/$b.wav"; done
../voice-tests/.venv-parler/bin/python ../template/asr_words.py voice/elevenlabs/check
echo; echo "Done — you can close this window."
