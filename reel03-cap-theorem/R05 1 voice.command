#!/bin/bash
# Reel 05: whole script in ONE ElevenLabs v3 take (Bunty) + timestamps, then Whisper check of the split lines
cd "$(dirname "$0")/../reel05-consistent-hashing" && python3 ../template/elevenlabs_full.py FZkK3TvQ0pjyDmT8fzIW && \
python3 ../template/split_whole_take.py && ../voice-tests/.venv-parler/bin/python ../template/asr_words.py voice/bunty-full/check
echo; echo "Done — you can close this window."
