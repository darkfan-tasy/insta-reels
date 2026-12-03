#!/usr/bin/env python3
"""Voice bake-off sample via OmniVoice (k2-fsa, model CC-BY-NC). Runs on the Mac in ../voice-tests/.venv-omni.
  python ../template/omnivoice_sample.py 1 4 10  -> voice/omnivoice/voNN.wav  (clones Aman from voice/aman-energetic/vo07.wav)"""
import pathlib, sys, time
import soundfile as sf, torch
from omnivoice import OmniVoice
REEL = pathlib.Path.cwd(); sys.path.insert(0, str(REEL))
from script import SCRIPT
ref = REEL / "voice/aman-energetic/vo07.wav"; ref_text = SCRIPT[6]["mix"]
model = None
for dev, dt in (("mps", torch.float32), ("cpu", torch.float32)):
    try:
        model = OmniVoice.from_pretrained("k2-fsa/OmniVoice", device_map=dev, dtype=dt); print("device:", dev); break
    except Exception as e:
        print(dev, "failed:", e)
out = REEL / "voice/omnivoice"; out.mkdir(parents=True, exist_ok=True)
for n in [int(a) for a in sys.argv[1:]] or [1, 4, 10]:
    t = time.time()
    audio = model.generate(text=SCRIPT[n - 1]["mix"], ref_audio=str(ref), ref_text=ref_text)
    sf.write(out / f"vo{n:02d}.wav", audio[0], 24000); print(f"line {n}: {time.time() - t:.1f}s")
