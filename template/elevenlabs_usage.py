#!/usr/bin/env python3
"""Print ElevenLabs plan usage (key from insta-reels/.env, never printed) -> reel folder voice/elevenlabs/usage.txt"""
import json, pathlib, urllib.request
env = dict(l.split("=", 1) for l in (pathlib.Path.cwd().parent / ".env").read_text().split() if "=" in l)
req = urllib.request.Request("https://api.elevenlabs.io/v1/user/subscription", headers={"xi-api-key": env["ELEVENLABS_API_KEY"].strip()})
s = json.loads(urllib.request.urlopen(req, timeout=30).read())
txt = (f"tier={s.get('tier')} used={s.get('character_count')} limit={s.get('character_limit')} "
       f"left={s.get('character_limit', 0) - s.get('character_count', 0)} reset_unix={s.get('next_character_count_reset_unix')}")
print(txt); (pathlib.Path.cwd() / "voice/elevenlabs/usage.txt").write_text(txt + "\n")
