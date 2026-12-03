#!/bin/bash
# Placeholder voiceover for this reel, from script.py (one voNN.wav per script line).
#   bash make_voice.sh            -> Piper (voice-tests venv) pratham + priyamvada, and Mac `say` Lekha + Rishi
#   bash make_voice.sh piper      -> only Piper        bash make_voice.sh say -> only Mac voices
# The final TTS only has to produce voice/<name>/vo01.wav … voNN.wav; then: python3 build.py voice/<name>
cd "$(dirname "$0")" || exit 1
WHICH="${1:-all}"
PIPER_PY=../voice-tests/.venv-misc/bin/python; MODELS=../voice-tests/models
n=$(python3 script.py hi | wc -l | tr -d ' ')
if [ "$WHICH" != "say" ] && [ -x "$PIPER_PY" ]; then
  for v in pratham priyamvada; do
    mkdir -p "voice/piper-$v"
    for i in $(seq 1 "$n"); do
      nn=$(printf "%02d" "$i")
      python3 script.py hi | sed -n "${i}p" | "$PIPER_PY" -m piper -m "$MODELS/hi_IN-$v-medium.onnx" -f "voice/piper-$v/vo$nn.wav" --sentence-silence 0.15 2>/dev/null \
        || echo "piper $v failed on line $nn"
    done; echo "piper-$v: $n lines"
  done
fi
if [ "$WHICH" != "piper" ] && command -v say >/dev/null; then
  mkdir -p voice/lekha voice/rishi
  for i in $(seq 1 "$n"); do
    nn=$(printf "%02d" "$i")
    say -v Lekha -r 185 --file-format=WAVE --data-format=LEI16@44100 -o "voice/lekha/vo$nn.wav" "$(python3 script.py hi | sed -n "${i}p")"
    say -v Rishi -r 185 --file-format=WAVE --data-format=LEI16@44100 -o "voice/rishi/vo$nn.wav" "$(python3 script.py en | sed -n "${i}p")"
  done; echo "lekha + rishi: $n lines"
fi
