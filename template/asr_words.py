#!/usr/bin/env python3
"""Word-level transcript of a voice recording (or a folder of line clips). Run inside a reel folder.

  python3 ../template/asr_words.py voice/bunty-full/check     # cloud: plain python3 (torch CPU + transformers)
  python3 ../template/asr_words.py voice/anupam/raw.wav
  (Legacy Mac: ../voice-tests/.venv-parler/bin/python ../template/asr_words.py …)
  -> voice/anupam/words.json  [{"w": word, "s": start_s, "e": end_s}, ...]
Whisper large-v3-turbo (same cached model as asr_check.py), Hindi mode, word timestamps via cross-attention.
"""
import json, pathlib, sys
import torch
from transformers import pipeline

src = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "voice/anupam/raw.wav")
if src.is_dir():   # folder of short clips: plain per-clip transcript (more reliable than long-file word stamps)
    dev = "mps" if torch.backends.mps.is_available() else ("cuda" if torch.cuda.is_available() else "cpu")
    asr = pipeline("automatic-speech-recognition", model="openai/whisper-large-v3-turbo", device=dev, torch_dtype=torch.float32)
    res = {}
    for w in sorted(src.glob("*.wav")):
        res[w.name] = asr(str(w), generate_kwargs={"language": "hindi", "task": "transcribe"})["text"].strip()
        print(w.name, "→", res[w.name], flush=True)
    (src / "transcripts.json").write_text(json.dumps(res, ensure_ascii=False, indent=1))
    sys.exit(0)
dev = "mps" if torch.backends.mps.is_available() else ("cuda" if torch.cuda.is_available() else "cpu")
try:
    asr = pipeline("automatic-speech-recognition", model="openai/whisper-large-v3-turbo", device=dev,
                   torch_dtype=torch.float32, chunk_length_s=30)
    r = asr(str(src), return_timestamps="word", generate_kwargs={"language": "hindi", "task": "transcribe"})
except Exception as e:
    print("MPS failed, using CPU:", e)
    asr = pipeline("automatic-speech-recognition", model="openai/whisper-large-v3-turbo", device="cpu", chunk_length_s=30)
    r = asr(str(src), return_timestamps="word", generate_kwargs={"language": "hindi", "task": "transcribe"})
words = [{"w": c["text"].strip(), "s": c["timestamp"][0], "e": c["timestamp"][1]} for c in r["chunks"]]
out = src.with_name("words.json")
out.write_text(json.dumps(words, ensure_ascii=False, indent=0))
print(r["text"]); print(f"{len(words)} words -> {out}")
