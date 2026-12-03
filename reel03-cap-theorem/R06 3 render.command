#!/bin/bash
# Reel 06: render index.html -> out/reel06.mp4 + pre-publish check
cd "$(dirname "$0")/../reel06-rate-limiting" && mkdir -p out && \
npx --yes hyperframes@0.8.162 render --fps=30 --quality=high --output=out/reel06.mp4 && \
../voice-tests/.venv-parler/bin/python ../template/verify_render.py out/reel06.mp4
echo; echo "Done — you can close this window."
