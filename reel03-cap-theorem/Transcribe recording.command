#!/bin/bash
# Double-click in Finder: word-level transcript of voice/anupam/raw.wav (Whisper) -> voice/anupam/words.json
cd "$(dirname "$0")" && ../voice-tests/.venv-parler/bin/python ../template/asr_words.py voice/anupam/raw.wav
echo; echo "Done — you can close this window."
