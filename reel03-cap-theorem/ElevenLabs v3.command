#!/bin/bash
# Double-click in Finder: ElevenLabs eleven_v3, built-in male voice, Devanagari text, lines 1, 4, 10 -> voice/elevenlabs/
cd "$(dirname "$0")" && python3 ../template/elevenlabs_sample.py --premade 1 4 10
echo; echo "Done — you can close this window."
