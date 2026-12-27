#!/usr/bin/env python3
"""Whole-script ElevenLabs take (eleven_v3) with delivery tags + character timestamps. Runs on the Mac or in the cloud (key: .env or $ELEVENLABS_API_KEY).
  python3 ../template/elevenlabs_full.py VOICE_ID [suffix]
-> voice/bunty-full/full<suffix>.mp3, align<suffix>.json (characters + start/end s), lines<suffix>.json (char span per line)
Delivery tags come from TAGS below (not spoken); spoken text = script.py mix_c, so captions stay word-for-word."""
import base64, json, pathlib, sys, urllib.request, urllib.error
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
VID = sys.argv[1]; SUF = sys.argv[2] if len(sys.argv) > 2 else ""
TAGS = {1: "[excited]", 2: "[calm]", 3: "", 4: "[confident]", 5: "", 6: "[dramatic]", 7: "[serious]",
        8: "[curious]", 9: "[calm]", 10: "[playful]", 11: "[confident]", 12: "[warmly]"}
tf = REEL / "voice/tags.json"                    # per-reel delivery tags override {"1": "[excited]", ...}
if tf.exists():
    TAGS = {int(k): v for k, v in json.loads(tf.read_text()).items()}
vt = REEL / "voice/voice_text.json"              # per-reel spoken-text override {"1": "...", ...} (script.py stays as approved)
VT = json.loads(vt.read_text()) if vt.exists() else {}
text, spans = "", []
for i, s in enumerate(SCRIPT, 1):
    pre = (TAGS.get(i) + " ") if TAGS.get(i) else ""
    if text: text += "\n\n"
    text += pre; a = len(text); text += (VT.get(str(i)) or s.get("mix_c") or s["mix"]); spans.append([a, len(text)])
out = REEL / "voice/bunty-full"; out.mkdir(parents=True, exist_ok=True)
(out / f"input{SUF}.txt").write_text(text)
body = {"text": text, "model_id": "eleven_v3", "language_code": "hi", "voice_settings": {"stability": 0.5, "similarity_boost": 0.8}}
def post(path):
    req = urllib.request.Request("https://api.elevenlabs.io" + path, data=json.dumps(body).encode(),
                                 headers={"xi-api-key": KEY, "Content-Type": "application/json"})
    return urllib.request.urlopen(req, timeout=300).read()
try:
    r = json.loads(post(f"/v1/text-to-speech/{VID}/with-timestamps?output_format=mp3_44100_128"))
    (out / f"full{SUF}.mp3").write_bytes(base64.b64decode(r["audio_base64"]))
    al = r.get("alignment") or r.get("normalized_alignment")
    (out / f"align{SUF}.json").write_text(json.dumps(al, ensure_ascii=False))
    print("with-timestamps OK, chars:", len(al["characters"]), "text len:", len(text))
except urllib.error.HTTPError as e:
    print("with-timestamps failed:", e.code, e.read()[:300].decode(errors="ignore"), "-> plain TTS")
    (out / f"full{SUF}.mp3").write_bytes(post(f"/v1/text-to-speech/{VID}?output_format=mp3_44100_128"))
(out / f"lines{SUF}.json").write_text(json.dumps(spans))
print("saved", out / f"full{SUF}.mp3")
