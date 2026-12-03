#!/bin/bash
# Double-click in Finder: renders index.html -> out/reel02.mp4, then runs the pre-publish check.
cd "$(dirname "$0")" && mkdir -p out && \
npx --yes hyperframes@0.8.162 render --fps=30 --quality=high --output=out/reel02.mp4 && \
python3 ../template/verify_render.py out/reel02.mp4
echo; echo "Done — you can close this window."
