#!/bin/bash
# SessionStart (cloud only): download Whisper large-v3-turbo (~1.6 GB) into the HF cache in the BACKGROUND,
# so asr_check.py / asr_words.py find it ready a few minutes later. Never blocks or fails the session start.
# Log: /tmp/whisper-prefetch.log   Done marker: /tmp/whisper-prefetch.done
[ "${CLAUDE_CODE_REMOTE:-}" = "true" ] || exit 0
[ -f /tmp/whisper-prefetch.done ] && exit 0
mkdir /tmp/whisper-prefetch.lock 2>/dev/null || exit 0        # already running in this container
python3 -c "import huggingface_hub" 2>/dev/null || { rmdir /tmp/whisper-prefetch.lock; exit 0; }
HF_HUB_DISABLE_XET=1 nohup python3 - >/tmp/whisper-prefetch.log 2>&1 <<'PY' &
import time, pathlib
from huggingface_hub import snapshot_download
t = time.time()
for attempt in range(3):
    try:
        p = snapshot_download("openai/whisper-large-v3-turbo", allow_patterns=["*.json", "*.txt", "model.safetensors"])
        print(f"whisper ready in {time.time() - t:.0f}s: {p}", flush=True)
        pathlib.Path("/tmp/whisper-prefetch.done").write_text(p + "\n")
        break
    except Exception as e:
        print("attempt", attempt + 1, "failed:", e, flush=True); time.sleep(10)
pathlib.Path("/tmp/whisper-prefetch.lock").rmdir()
PY
echo "Whisper model prefetch started in the background (log: /tmp/whisper-prefetch.log)"
exit 0
