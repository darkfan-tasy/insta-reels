#!/usr/bin/env python3
"""Print ElevenLabs plan usage (key from insta-reels/.env or $ELEVENLABS_API_KEY, never printed) -> reel folder voice/elevenlabs/usage.txt"""
import json, pathlib, urllib.request
def _el_key(root):
    """ELEVENLABS_API_KEY from <repo>/.env (Mac), else the environment (cloud: a placeholder; the network proxy adds the real xi-api-key)."""
    import os
    f = root / ".env"
    if f.exists():
        env = dict(l.split("=", 1) for l in f.read_text().split() if "=" in l)
        if env.get("ELEVENLABS_API_KEY", "").strip():
            return env["ELEVENLABS_API_KEY"].strip()
    k = os.environ.get("ELEVENLABS_API_KEY", "").strip()
    if not k:
        raise SystemExit("No ElevenLabs key: add ELEVENLABS_API_KEY to insta-reels/.env, or set the env var (cloud: any placeholder + a network secret for api.elevenlabs.io)")
    return k
KEY = _el_key(pathlib.Path.cwd().parent)
req = urllib.request.Request("https://api.elevenlabs.io/v1/user/subscription", headers={"xi-api-key": KEY})
s = json.loads(urllib.request.urlopen(req, timeout=30).read())
txt = (f"tier={s.get('tier')} used={s.get('character_count')} limit={s.get('character_limit')} "
       f"left={s.get('character_limit', 0) - s.get('character_count', 0)} reset_unix={s.get('next_character_count_reset_unix')}")
print(txt); (pathlib.Path.cwd() / "voice/elevenlabs").mkdir(parents=True, exist_ok=True); (pathlib.Path.cwd() / "voice/elevenlabs/usage.txt").write_text(txt + "\n")
