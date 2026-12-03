#!/bin/bash
# Double-click in Finder: renders index.html -> out/reel03.mp4, then runs the pre-publish check (incl. clipping gate).
cd "$(dirname "$0")" && mkdir -p out && \
npx --yes hyperframes@0.8.162 render --fps=30 --quality=high --output=out/reel03.mp4 && \
../voice-tests/.venv-parler/bin/python ../template/verify_render.py out/reel03.mp4
echo; echo "Done — you can close this window."
