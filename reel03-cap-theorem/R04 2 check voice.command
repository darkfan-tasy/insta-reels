#!/bin/bash
# Reel 04: Whisper transcript of each line of the whole take
cd "$(dirname "$0")/../reel04-db-sharding" && ../voice-tests/.venv-parler/bin/python ../template/asr_words.py voice/bunty-full/check
echo; echo "Done — you can close this window."
