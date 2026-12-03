#!/bin/bash
# Double-click in Finder: ElevenLabs voice for lines 1, 4, 10 (bake-off) -> voice/elevenlabs/
cd "$(dirname "$0")" && python3 ../template/elevenlabs_sample.py --premade 1 4 10
echo; echo "Done — you can close this window."
