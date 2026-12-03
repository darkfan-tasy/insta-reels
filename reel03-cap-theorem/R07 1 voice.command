#!/bin/bash
# Reel 07: whole script in ONE ElevenLabs v3 take (Bunty) + timestamps, then Whisper check of the split lines
cd "$(dirname "$0")/../reel07-message-queues" && python3 ../template/elevenlabs_full.py FZkK3TvQ0pjyDmT8fzIW && \
python3 ../template/split_whole_take.py && ../voice-tests/.venv-parler/bin/python ../template/asr_words.py voice/bunty-full/check
echo; echo "Done — you can close this window."
