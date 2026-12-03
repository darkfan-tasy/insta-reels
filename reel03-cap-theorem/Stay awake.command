#!/bin/bash
# Double-click in Finder: keeps the display on and marks the user active for 3 h (no screen saver, no lock).
echo "Keeping the Mac awake for 3 hours — close this window to stop."
caffeinate -d -i -u -t 10800
