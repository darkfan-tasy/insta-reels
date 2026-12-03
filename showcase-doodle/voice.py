#!/usr/bin/env python3
"""Doodle showcase: one eleven_v3 take with Bunty + timestamps -> full.mp3, align.json, lines.json"""
import base64, json, pathlib, urllib.request
HERE = pathlib.Path(__file__).resolve().parent
env = dict(l.split("=", 1) for l in (HERE.parent / ".env").read_text().split() if "=" in l)
KEY = env["ELEVENLABS_API_KEY"].strip()
VID = "FZkK3TvQ0pjyDmT8fzIW"
LINES = [
 ("[excited]", "Tumne google.com likha, aur Enter dabaya... ek second se bhi kam mein, kya kya hota hai?"),
 ("[curious]", "Pehle DNS. Internet ki phonebook. Naam ko IP address mein badalti hai."),
 ("", "Phir tumhari request nikalti hai, router se router, hop by hop."),
 ("[confident]", "Load balancer free server dhoondhta hai, aur server page wapas bhej deta hai."),
 ("[excited]", "Aur bas, page ready! Ye sab, ek second se bhi kam mein."),
 ("", "Aise hi aur concepts ke liye, follow karo, Reel to Hire."),
]
text, spans = "", []
for tag, s in LINES:
    pre = (tag + " ") if tag else ""
    if text: text += "\n"
    text += pre; a = len(text); text += s; spans.append([a, len(text)])
body = {"text": text, "model_id": "eleven_v3", "language_code": "hi", "voice_settings": {"stability": 0.5, "similarity_boost": 0.8}}
req = urllib.request.Request(f"https://api.elevenlabs.io/v1/text-to-speech/{VID}/with-timestamps?output_format=mp3_44100_128",
      data=json.dumps(body).encode(), headers={"xi-api-key": KEY, "Content-Type": "application/json"})
r = json.loads(urllib.request.urlopen(req, timeout=300).read())
(HERE / "full.mp3").write_bytes(base64.b64decode(r["audio_base64"]))
al = r.get("normalized_alignment") or r["alignment"]
(HERE / "align.json").write_text(json.dumps(r["alignment"], ensure_ascii=False))
st, en = r["alignment"]["character_start_times_seconds"], r["alignment"]["character_end_times_seconds"]
out = [{"line": i + 1, "start": st[a], "end": en[b - 1], "text": text[a:b]} for i, (a, b) in enumerate(spans)]
(HERE / "lines.json").write_text(json.dumps(out, indent=1, ensure_ascii=False))
for o in out: print(f"{o['start']:6.2f}-{o['end']:6.2f}  {o['text']}")
print("DONE")
