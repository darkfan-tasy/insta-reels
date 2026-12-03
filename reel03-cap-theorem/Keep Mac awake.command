#!/bin/bash
# Double-click in Finder: keeps the display awake and marks the user active (no screen saver, no lock) for 3 hours while Claude works.
echo "Keeping the Mac awake for 3 hours — close this window to stop."
caffeinate -d -i -u -t 10800
