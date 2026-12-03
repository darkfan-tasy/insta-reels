#!/bin/bash
# Parler "Aman" voiceover (the chosen voice) for this reel, from script.py's "mix" lines.
# Only (re)renders lines whose text changed or whose file is missing; old takes go to voice/aman/_old/.
# Same model, description and seed as voice-tests/make_aman_vo.sh.
#   bash make_voice_aman.sh              -> voice/aman            (clear, confident)
#   bash make_voice_aman.sh energetic    -> voice/aman-energetic  (high energy — the current pick)
cd "$(dirname "$0")" || exit 1
TAKE="${1:-normal}"; DIR=voice/aman; [ "$TAKE" = energetic ] && DIR=voice/aman-energetic
export TAKE DIR
PY=../voice-tests/.venv-parler/bin/python
[ -x "$PY" ] || { echo "Parler venv not found at $PY — run voice-tests/setup_and_sample.sh first"; exit 1; }
mkdir -p "$DIR/_old"
python3 script.py mix > /tmp/reel_mix_lines.txt
PYTORCH_ENABLE_MPS_FALLBACK=1 "$PY" - <<'PYEOF' 2>&1 | grep -vE "warn|Warning|deprecat"
import os, shutil, time, torch, soundfile as sf
lines = [l.rstrip("\n") for l in open("/tmp/reel_mix_lines.txt", encoding="utf-8") if l.strip()]
DIR = os.environ["DIR"]
todo = []
for i, line in enumerate(lines, 1):
    wav, txt = f"{DIR}/vo{i:02d}.wav", f"{DIR}/vo{i:02d}.txt"
    old = open(txt, encoding="utf-8").read() if os.path.exists(txt) else None
    if os.path.exists(wav) and old == line:
        continue
    if os.path.exists(wav) and old is None and i not in (1, 12):
        # takes made by voice-tests/make_aman_vo.sh (same text) — just record their text
        open(txt, "w", encoding="utf-8").write(line); continue
    if os.path.exists(wav):
        shutil.move(wav, f"{DIR}/_old/vo{i:02d}-{int(time.time())}.wav")
    todo.append((i, line))
print("lines to render:", [i for i, _ in todo] or "none")
if todo:
    from parler_tts import ParlerTTSForConditionalGeneration
    from transformers import AutoTokenizer
    Q = "with a very clear, close-up recording and no background noise."
    desc = (f"Aman speaks with high energy and enthusiasm, like a popular tech YouTuber, at a fast pace, {Q}"
            if os.environ["TAKE"] == "energetic" else f"Aman speaks in a clear, confident tone at a fast pace, {Q}")
    m = ParlerTTSForConditionalGeneration.from_pretrained("ai4bharat/indic-parler-tts").to("cpu")
    tok = AutoTokenizer.from_pretrained("ai4bharat/indic-parler-tts")
    dtok = AutoTokenizer.from_pretrained(m.config.text_encoder._name_or_path)
    d = dtok(desc, return_tensors="pt")
    for i, line in todo:
        t = time.time(); torch.manual_seed(7)
        p = tok(line, return_tensors="pt")
        g = m.generate(input_ids=d.input_ids, attention_mask=d.attention_mask,
                       prompt_input_ids=p.input_ids, prompt_attention_mask=p.attention_mask)
        sf.write(f"{DIR}/vo{i:02d}.wav", g.cpu().numpy().squeeze(), m.config.sampling_rate, subtype="PCM_16")
        open(f"{DIR}/vo{i:02d}.txt", "w", encoding="utf-8").write(line)
        print(f"ok vo{i:02d}.wav ({time.time()-t:.0f}s)", flush=True)
print(f"DONE — now: python3 build.py {DIR}")
PYEOF
