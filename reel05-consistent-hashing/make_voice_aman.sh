#!/bin/bash
# Final voiceover: Indic Parler-TTS (AI4Bharat) speaker "Aman", ENERGETIC description, seed 7, natural speed.
# Renders two takes per script line (only lines whose text changed since the last run):
#   voice/aman-energetic/takes/voNN_A.wav   <- script.py "mix"   (Devanagari + Roman tech words)
#   voice/aman-energetic/takes/voNN_C.wav   <- script.py "mix_c" (careful Devanagari; only if the line has one)
# Then listen and pick:  python3 ../template/pick_takes.py all-A      (or e.g. "1A 4C 5C 12C")
# Runs on the Mac (needs ../voice-tests/.venv-parler, HF login done). ~20-40 s per take on CPU.
cd "$(dirname "$0")" || exit 1
DIR=voice/aman-energetic/takes; mkdir -p "$DIR/_old"
PY=../voice-tests/.venv-parler/bin/python
[ -x "$PY" ] || { echo "Parler venv not found at $PY — run voice-tests/setup_and_sample.sh first"; exit 1; }
python3 script.py mix   > /tmp/reel_mix_A.txt
python3 script.py mix_c > /tmp/reel_mix_C.txt
DIR="$DIR" PYTORCH_ENABLE_MPS_FALLBACK=1 "$PY" - <<'PYEOF' 2>&1 | grep -vE "warn|Warning|deprecat"
import os, shutil, time, torch, soundfile as sf
DIR = os.environ["DIR"]
A = open("/tmp/reel_mix_A.txt", encoding="utf-8").read().split("\n")
C = open("/tmp/reel_mix_C.txt", encoding="utf-8").read().split("\n")
todo = []
for i, (a, c) in enumerate(zip(A, C), 1):
    for tag, line in (("A", a.strip()), ("C", c.strip())):
        if not line or line.startswith("TODO"):
            continue
        wav, txt = f"{DIR}/vo{i:02d}_{tag}.wav", f"{DIR}/vo{i:02d}_{tag}.txt"
        if os.path.exists(wav) and os.path.exists(txt) and open(txt, encoding="utf-8").read() == line:
            continue
        if os.path.exists(wav):
            shutil.move(wav, f"{DIR}/_old/vo{i:02d}_{tag}-{int(time.time())}.wav")
        todo.append((i, tag, line))
print("takes to render:", [f"{i}{t}" for i, t, _ in todo] or "none")
if todo:
    from parler_tts import ParlerTTSForConditionalGeneration
    from transformers import AutoTokenizer
    desc = ("Aman speaks with high energy and enthusiasm, like a popular tech YouTuber, at a fast pace, "
            "with a very clear, close-up recording and no background noise.")
    m = ParlerTTSForConditionalGeneration.from_pretrained("ai4bharat/indic-parler-tts").to("cpu")
    tok = AutoTokenizer.from_pretrained("ai4bharat/indic-parler-tts")
    dtok = AutoTokenizer.from_pretrained(m.config.text_encoder._name_or_path)
    d = dtok(desc, return_tensors="pt")
    for i, tag, line in todo:
        t = time.time(); torch.manual_seed(7)
        p = tok(line, return_tensors="pt")
        g = m.generate(input_ids=d.input_ids, attention_mask=d.attention_mask,
                       prompt_input_ids=p.input_ids, prompt_attention_mask=p.attention_mask)
        sf.write(f"{DIR}/vo{i:02d}_{tag}.wav", g.cpu().numpy().squeeze(), m.config.sampling_rate, subtype="PCM_16")
        open(f"{DIR}/vo{i:02d}_{tag}.txt", "w", encoding="utf-8").write(line)
        print(f"ok vo{i:02d}_{tag}.wav ({time.time()-t:.0f}s)", flush=True)
print("DONE — listen to voice/aman-energetic/takes/, then: python3 ../template/pick_takes.py all-A   (or '1A 4C …')")
PYEOF
