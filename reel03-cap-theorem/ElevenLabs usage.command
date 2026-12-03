#!/bin/bash
# Double-click in Finder: shows ElevenLabs credits used / left this month.
cd "$(dirname "$0")" && python3 ../template/elevenlabs_usage.py
echo; echo "Done — you can close this window."
