#!/usr/bin/env python3
"""Voice bake-off sample via ElevenLabs (Mac or cloud; key from insta-reels/.env or $ELEVENLABS_API_KEY, never printed).
  python3 ../template/elevenlabs_sample.py 1 4 10  -> voice/elevenlabs/voNN.mp3 + choice.txt
v2 (R03): best TTS model on the account (eleven_v3 first), an Indian male Hindi voice from the shared
library (added to the account), and the careful-Devanagari text (mix_c) so "CAP" is read as one word."""
import json, pathlib, sys, urllib.parse, urllib.request, urllib.error
REEL = pathlib.Path.cwd(); sys.path.insert(0, str(REEL))
from script import SCRIPT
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
KEY = _el_key(REEL.parent)
def call(path, data=None, method=None):
    req = urllib.request.Request("https://api.elevenlabs.io" + path, data=json.dumps(data).encode() if data is not None else None,
                                 headers={"xi-api-key": KEY, "Content-Type": "application/json"}, method=method)
    try:
        return urllib.request.urlopen(req, timeout=90).read()
    except urllib.error.HTTPError as e:
        raise SystemExit(f"ElevenLabs {path.split('?')[0]} -> HTTP {e.code}: {e.read()[:400].decode(errors='ignore')}")
out = REEL / "voice/elevenlabs"; out.mkdir(parents=True, exist_ok=True)
# 1) best model
models = [m["model_id"] for m in json.loads(call("/v1/models")) if m.get("can_do_text_to_speech")]
model = next((m for m in ("eleven_v3", "eleven_multilingual_v3", "eleven_multilingual_v2") if m in models), models[0])
print("models on account:", models, "\nusing:", model)
# 2) Indian male Hindi voice from the shared library
q = urllib.parse.urlencode({"page_size": 30, "language": "hi", "gender": "male", "sort": "usage_character_count_1y"})
lib = json.loads(call(f"/v1/shared-voices?{q}")).get("voices", [])
lib = [v for v in lib if "indian" in str(v.get("accent", "")).lower() or v.get("language") == "hi"] or lib
for v in lib[:8]:
    print(f"  {v['name']:30s} accent={v.get('accent')} use={v.get('use_case')} desc={v.get('descriptive')} uses={v.get('cloned_by_count')}")
pick = next((v for v in lib if str(v.get("use_case", "")).lower() in ("narrative_story", "informative_educational", "social_media", "conversational")), lib[0])
mine = json.loads(call("/v1/voices"))["voices"]
if len(sys.argv) > 2 and sys.argv[1] == "--voice":     # pin an exact voice id already in the account
    vid = sys.argv[2]; del sys.argv[1:3]
    pick = next((v for v in mine if v["voice_id"] == vid), {"name": vid})
elif len(sys.argv) > 1 and sys.argv[1] == "--premade":   # free tier: library voices are API-blocked (HTTP 402)
    sys.argv.pop(1)
    pv = [v for v in mine if v.get("category") == "premade" and (v.get("labels") or {}).get("gender") == "male"]
    pick = next((v for v in pv if "energetic" in v["name"].lower() or "confident" in v["name"].lower()), pv[0])
    vid = pick["voice_id"]
else:
    have = {v["name"]: v["voice_id"] for v in mine}
    vid = have.get(pick["name"]) or json.loads(call(f"/v1/voices/add/{pick['public_owner_id']}/{pick['voice_id']}",
                                                   {"new_name": pick["name"]}))["voice_id"]
print("voice:", pick["name"], pick.get("accent"), pick.get("use_case"))
(out / "choice.txt").write_text(f"model={model}\nvoice={pick['name']} ({vid}) accent={pick.get('accent')} use={pick.get('use_case')}\n")
# 3) generate with careful-Devanagari text
import os
SUF = os.environ.get("ELEVEN_SUFFIX", "")                      # e.g. _r2 for a re-roll next to the original
ovf = out / "override.json"                                    # {"1": "text", ...} per-line text for ElevenLabs only
over = json.loads(ovf.read_text()) if ovf.exists() else {}
for n in [int(a) for a in sys.argv[1:]] or [1, 4, 10]:
    text = over.get(str(n)) or SCRIPT[n - 1].get("mix_c") or SCRIPT[n - 1]["mix"]
    audio = call(f"/v1/text-to-speech/{vid}?output_format=mp3_44100_128",
                 {"text": text, "model_id": model, "language_code": "hi",
                  "voice_settings": {"stability": 0.5, "similarity_boost": 0.8}})
    (out / f"vo{n:02d}{SUF}.mp3").write_bytes(audio); print(f"line {n}{SUF}: {len(audio)} bytes")
