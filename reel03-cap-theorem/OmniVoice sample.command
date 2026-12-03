#!/bin/bash
# Double-click in Finder: one-time OmniVoice setup (own venv), then lines 1, 4, 10 for the voice bake-off.
cd "$(dirname "$0")"
V=../voice-tests/.venv-omni
if [ ! -x "$V/bin/python" ]; then
  /opt/homebrew/opt/python@3.12/bin/python3.12 -m venv "$V" && "$V/bin/pip" install -q --upgrade pip && \
  "$V/bin/pip" install -q torch==2.8.0 torchaudio==2.8.0 && "$V/bin/pip" install -q omnivoice soundfile
fi
PYTORCH_ENABLE_MPS_FALLBACK=1 "$V/bin/python" ../template/omnivoice_sample.py 1 4 10
echo; echo "Done — you can close this window."
