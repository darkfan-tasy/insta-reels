#!/bin/bash
# Reel 07: re-roll lines 1, 7, 9 (Bunty, eleven_v3) with two text variants, then Whisper check
cd "$(dirname "$0")/../reel07-message-queues"
cp voice/elevenlabs/override_r2.json voice/elevenlabs/override.json
ELEVEN_SUFFIX=_r2 python3 ../template/elevenlabs_sample.py --voice FZkK3TvQ0pjyDmT8fzIW 1 7 9
cp voice/elevenlabs/override_r3.json voice/elevenlabs/override.json
ELEVEN_SUFFIX=_r3 python3 ../template/elevenlabs_sample.py --voice FZkK3TvQ0pjyDmT8fzIW 1 7 9
rm -f voice/elevenlabs/override.json
mkdir -p voice/elevenlabs/check && for f in voice/elevenlabs/vo*_r?.mp3; do b=$(basename "$f" .mp3); ffmpeg -v error -y -i "$f" -ac 1 -ar 44100 "voice/elevenlabs/check/$b.wav"; done
../voice-tests/.venv-parler/bin/python ../template/asr_words.py voice/elevenlabs/check
echo; echo "Done — you can close this window."
