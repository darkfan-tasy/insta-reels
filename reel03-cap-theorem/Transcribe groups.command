#!/bin/bash
# Double-click in Finder: Whisper transcript of each recorded block in voice/anupam/groups/
cd "$(dirname "$0")" && ../voice-tests/.venv-parler/bin/python ../template/asr_words.py voice/anupam/groups
echo; echo "Done — you can close this window."
