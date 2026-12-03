#!/bin/bash
# Double-click in Finder: ElevenLabs eleven_v3 + "Bunty" (library voice, paid plan), Devanagari text, all 12 lines, then Whisper check.
cd "$(dirname "$0")" && python3 ../template/elevenlabs_sample.py --voice FZkK3TvQ0pjyDmT8fzIW 1 2 3 4 5 6 7 8 9 10 11 12 && \
mkdir -p voice/elevenlabs/check && for f in voice/elevenlabs/vo*.mp3; do b=$(basename "$f" .mp3); \
  ffmpeg -v error -y -i "$f" -ac 1 -ar 44100 "voice/elevenlabs/$b.wav"; cp "voice/elevenlabs/$b.wav" voice/elevenlabs/check/; done && \
../voice-tests/.venv-parler/bin/python ../template/asr_words.py voice/elevenlabs/check
echo; echo "Done — you can close this window."
