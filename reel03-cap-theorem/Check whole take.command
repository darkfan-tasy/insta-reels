#!/bin/bash
# Double-click in Finder: Whisper transcript of each line of the whole-script ElevenLabs take.
cd "$(dirname "$0")" && ../voice-tests/.venv-parler/bin/python ../template/asr_words.py voice/bunty-full/check
echo; echo "Done — you can close this window."
