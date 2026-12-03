#!/bin/bash
# Reel 04: render index.html -> out/reel04.mp4 + pre-publish check
cd "$(dirname "$0")/../reel04-db-sharding" && mkdir -p out && \
npx --yes hyperframes@0.8.162 render --fps=30 --quality=high --output=out/reel04.mp4 && \
../voice-tests/.venv-parler/bin/python ../template/verify_render.py out/reel04.mp4
echo; echo "Done — you can close this window."
