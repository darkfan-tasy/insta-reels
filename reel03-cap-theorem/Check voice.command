#!/bin/bash
# Double-click in Finder: Whisper transcribes every voice take, then picks takes and flags unclear lines.
cd "$(dirname "$0")" && ../voice-tests/.venv-parler/bin/python ../template/asr_check.py transcribe && \
python3 ../template/asr_check.py analyze
echo; echo "Done — you can close this window."
