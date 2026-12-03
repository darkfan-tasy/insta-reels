import json, pathlib, subprocess, random
R = pathlib.Path(__file__).resolve().parents[2]; O = R / "out/bakeoff"
src = {"Parler (Aman)": "voice/aman-energetic/_tight/vo{n:02d}.wav", "Your voice": "voice/anupam/_tight/vo{n:02d}.wav",
       "ElevenLabs": "voice/elevenlabs/vo{n:02d}.mp3", "OmniVoice": "voice/omnivoice/vo{n:02d}.wav"}
have = [k for k in src if all((R / src[k].format(n=n)).exists() for n in (1, 4, 10))]
random.seed(3); order = have[:]; random.shuffle(order)
key = {f"V{i+1}": k for i, k in enumerate(order)}
parts, idx = [], []
def norm(f, out):   # same loudness for a fair blind test
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(f), "-af", "loudnorm=I=-18:TP=-2,aresample=44100", "-ac", "1", str(out)], check=True)
k = 0
for n in (1, 4, 10):
    for v, name in key.items():
        p = O / f"_{n:02d}_{v}.wav"; norm(R / src[name].format(n=n), p); parts.append(p); k += 1
sil = O / "_sil.wav"; subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", "anullsrc=r=44100:cl=mono", "-t", "0.8", str(sil)], check=True)
lst = O / "_list.txt"; lst.write_text("".join(f"file '{p}'\nfile '{sil}'\n" for p in parts))
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(lst), "-b:a", "160k", str(O / "bakeoff.mp3")], check=True)
(O / "KEY.json").write_text(json.dumps(key, indent=1))
t, lines = 0.0, []
for n in (1, 4, 10):
    for v in key:
        d = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(O / f"_{n:02d}_{v}.wav")]))
        lines.append(f"line {n:>2}  {v}  {int(t//60)}:{t%60:04.1f}"); t += d + 0.8
(O / "timestamps.txt").write_text("\n".join(lines)); print("\n".join(lines)); print("voices:", len(key))
