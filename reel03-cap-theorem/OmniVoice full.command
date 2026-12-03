#!/bin/bash
# Double-click in Finder: OmniVoice (clones Aman) for all 12 lines, then Whisper check.
cd "$(dirname "$0")" && PYTORCH_ENABLE_MPS_FALLBACK=1 ../voice-tests/.venv-omni/bin/python ../template/omnivoice_sample.py 1 2 3 4 5 6 7 8 9 10 11 12 && \
mkdir -p voice/omnivoice/check && cp voice/omnivoice/vo??.wav voice/omnivoice/check/ && \
../voice-tests/.venv-parler/bin/python ../template/asr_words.py voice/omnivoice/check
echo; echo "Done — you can close this window."
