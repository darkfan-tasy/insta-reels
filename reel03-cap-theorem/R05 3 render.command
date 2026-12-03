#!/bin/bash
# Reel 05: render index.html -> out/reel05.mp4 + pre-publish check
cd "$(dirname "$0")/../reel05-consistent-hashing" && mkdir -p out && \
npx --yes hyperframes@0.8.162 render --fps=30 --quality=high --output=out/reel05.mp4 && \
../voice-tests/.venv-parler/bin/python ../template/verify_render.py out/reel05.mp4
echo; echo "Done — you can close this window."
