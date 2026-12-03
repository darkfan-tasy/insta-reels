#!/bin/bash
# Reel to Hire – open-source Hindi voice test.
# Installs Indic Parler-TTS, Piper and Kokoro (each in its own venv) and renders
# the Reel #1 hook in ~10 voices into ./samples. Safe to re-run (skips what's done).
# Run:  bash ~/Repo/insta-reels/voice-tests/setup_and_sample.sh
set -u
cd "$(dirname "$0")" || exit 1
HERE="$(pwd)"; mkdir -p samples models
LOG="$HERE/setup.log"; exec > >(tee -a "$LOG") 2>&1
echo "===== $(date) ====="

# pick a Python between 3.10 and 3.12 (torch/parler are happiest there)
PY=""
for c in python3.11 python3.12 python3.10 /opt/homebrew/bin/python3.11 /opt/homebrew/bin/python3.12 python3; do
  if command -v "$c" >/dev/null 2>&1; then
    v=$("$c" -c 'import sys;print(f"{sys.version_info[0]}.{sys.version_info[1]}")')
    case "$v" in 3.10|3.11|3.12) PY="$c"; break;; esac
  fi
done
if [ -z "$PY" ]; then
  echo "Need Python 3.10–3.12. Installing python@3.11 with Homebrew…"
  brew install python@3.11 && PY=/opt/homebrew/bin/python3.11
fi
echo "Using $PY ($($PY --version))"
command -v espeak-ng >/dev/null || { echo "Installing espeak-ng…"; brew install espeak-ng; }

mkvenv() { [ -x "$1/bin/python" ] || "$PY" -m venv "$1"; "$1/bin/pip" install -q --upgrade pip; }

echo; echo "== [1/3] Indic Parler-TTS =="
command -v git-lfs >/dev/null || { echo "Installing git-lfs…"; brew install git-lfs; }
git lfs install --skip-repo >/dev/null 2>&1
export GIT_LFS_SKIP_SMUDGE=1
mkvenv .venv-parler
if ! .venv-parler/bin/python -c "import parler_tts" 2>/dev/null; then
  .venv-parler/bin/pip install -q torch soundfile sentencepiece || echo "!! torch install failed"
  .venv-parler/bin/pip install -q "git+https://github.com/huggingface/parler-tts.git" || echo "!! parler install failed"
fi

echo; echo "== [2/3] Piper + Kokoro =="
mkvenv .venv-misc
.venv-misc/bin/python -c "import piper, kokoro" 2>/dev/null || .venv-misc/bin/pip install -q piper-tts soundfile "kokoro>=0.9" || echo "!! piper/kokoro install failed"
for v in pratham/medium/hi_IN-pratham-medium priyamvada/medium/hi_IN-priyamvada-medium rohan/medium/hi_IN-rohan-medium; do
  f="models/$(basename $v)"
  for ext in onnx onnx.json; do
    [ -s "$f.$ext" ] || curl -sfL -o "$f.$ext" "https://huggingface.co/rhasspy/piper-voices/resolve/main/hi/hi_IN/$v.$ext" || { echo "!! could not download $f.$ext"; rm -f "$f.$ext"; }
  done
done

TEXT="सिस्टम डिज़ाइन इंटरव्यू से पहले, बस ये तीस सेकंड देख लो। गेट पे एक गार्ड खड़ा है, जो हर नए कस्टमर को खाली काउंटर पे भेजता है। यही है लोड बैलेंसर।"
export TEXT
# Code-mixed: Hindi words in Devanagari, English/tech words in Roman (how Hinglish creators actually speak)
TEXT_MIX="System design interview से पहले, बस ये thirty seconds देख लो। Gate पे एक guard खड़ा है, जो हर नए customer को खाली counter पे भेजता है। यही है load balancer।"
export TEXT_MIX

echo; echo "== [3/3] Rendering samples (Parler is slow on a Mac: ~1–2 min per voice) =="
PYTORCH_ENABLE_MPS_FALLBACK=1 .venv-parler/bin/python - <<'PYEOF'
import os, time, torch, soundfile as sf
text = os.environ["TEXT"]
try:
    from parler_tts import ParlerTTSForConditionalGeneration
    from transformers import AutoTokenizer
    dev = "cpu"
    m = ParlerTTSForConditionalGeneration.from_pretrained("ai4bharat/indic-parler-tts").to(dev)
    tok = AutoTokenizer.from_pretrained("ai4bharat/indic-parler-tts")
    dtok = AutoTokenizer.from_pretrained(m.config.text_encoder._name_or_path)
    q = "with a very clear, close-up recording and no background noise."
    voices = {
      "01_parler_rohit":        f"Rohit speaks in an energetic, confident tone at a fast pace, like a YouTube explainer, {q}",
      "02_parler_rohit_excited":f"Rohit sounds excited and expressive, with high energy and a moderately fast pace, {q}",
      "03_parler_divya":        f"Divya speaks in a bright, friendly and confident tone at a fast pace, {q}",
      "04_parler_divya_calm":   f"Divya speaks in a calm, warm teacher-like tone at a moderate pace, {q}",
      "05_parler_aman":         f"Aman speaks in a clear, confident tone at a fast pace, {q}",
      "06_parler_rani":         f"Rani speaks in a lively, expressive tone at a fast pace, {q}",
    }
    jobs = [(n + "_mix", d, os.environ["TEXT_MIX"]) for n, d in voices.items()]
    jobs.append(("01_parler_rohit_devanagari", voices["01_parler_rohit"], text))
    for name, desc, text in jobs:
        out = f"samples/{name}.wav"
        if os.path.exists(out): print("skip", out); continue
        t = time.time()
        d = dtok(desc, return_tensors="pt").to(dev); p = tok(text, return_tensors="pt").to(dev)
        torch.manual_seed(7)
        g = m.generate(input_ids=d.input_ids, attention_mask=d.attention_mask,
                       prompt_input_ids=p.input_ids, prompt_attention_mask=p.attention_mask)
        sf.write(out, g.cpu().numpy().squeeze(), m.config.sampling_rate)
        print(f"ok {out}  ({time.time()-t:.0f}s)")
except Exception as e:
    print("!! Parler failed:", repr(e))
    print("   If this says 401/gated: open https://huggingface.co/ai4bharat/indic-parler-tts, click 'Agree and access',")
    print("   then run:  .venv-parler/bin/huggingface-cli login   and re-run this script.")
PYEOF

.venv-misc/bin/python - <<'PYEOF'
import os, wave, glob
text = os.environ["TEXT"]
# Piper
try:
    from piper import PiperVoice
    for i, onnx in enumerate(sorted(glob.glob("models/*.onnx")), start=7):
        name = os.path.basename(onnx).replace("hi_IN-", "").replace("-medium.onnx", "")
        out = f"samples/{i:02d}_piper_{name}.wav"
        if os.path.exists(out): print("skip", out); continue
        v = PiperVoice.load(onnx)
        with wave.open(out, "wb") as w:
            if hasattr(v, "synthesize_wav"): v.synthesize_wav(text, w)
            else: v.synthesize(text, w)
        print("ok", out)
except Exception as e:
    print("!! Piper failed:", repr(e))
# Kokoro
try:
    import soundfile as sf, numpy as np
    from kokoro import KPipeline
    pipe = KPipeline(lang_code="h")
    for i, vname in enumerate(["hf_alpha", "hf_beta", "hm_omega", "hm_psi"], start=10):
        out = f"samples/{i:02d}_kokoro_{vname}.wav"
        if os.path.exists(out): print("skip", out); continue
        chunks = [a for _, _, a in pipe(text, voice=vname, speed=1.1)]
        sf.write(out, np.concatenate(chunks), 24000)
        print("ok", out)
except Exception as e:
    print("!! Kokoro failed:", repr(e))
PYEOF

echo; echo "DONE. Samples:"; ls -1 samples
open samples 2>/dev/null
