#!/bin/bash
# Reel 01 voiceover with Parler "Aman", 12 lines matching reel01-load-balancer/script.py ("en" captions),
# written code-mixed (Hindi in Devanagari, English words in Roman). Two takes:
#   voice/aman           – clear, confident, fast (sample 05)
#   voice/aman-energetic – higher energy
# Run:  bash ~/Repo/insta-reels/voice-tests/make_aman_vo.sh      (re-run safe: skips finished lines)
cd "$(dirname "$0")" || exit 1
OUT="$HOME/Repo/insta-reels/reel01-load-balancer/voice"
mkdir -p "$OUT/aman" "$OUT/aman-energetic"
OUT="$OUT" PYTORCH_ENABLE_MPS_FALLBACK=1 .venv-parler/bin/python - <<'PYEOF' 2>&1 | grep -vE "warn|Warning|deprecat"
import os, time, torch, soundfile as sf
from parler_tts import ParlerTTSForConditionalGeneration
from transformers import AutoTokenizer
OUT = os.environ["OUT"]
LINES = [
 "Load balancer, system design interview का सबसे common सवाल। एक minute में पूरा समझो।",
 "सोचो एक bank है, और सिर्फ़ एक cashier। Customer बढ़ते गए, line लंबी होती गई।",
 "Bank ने तीन और cashier रख लिए। पर अब customer, किस counter पे जाए?",
 "Gate पे एक guard खड़ा है, जो हर customer को सही counter पे भेजता है। यही है load balancer।",
 "Website में, cashier हैं servers, customer हैं requests, और guard है load balancer।",
 "पहला तरीका, round robin। एक, दो, तीन, चार, फिर से एक। सबको बारी बारी से।",
 "पर किसी counter पे लंबा काम चल रहा हो तो? Least connections। जिसके पास सबसे कम लोग, उसे भेजो।",
 "एक server down हो गया? Guard हर कुछ second में check करता है। इसे कहते हैं health check। Down server skip।",
 "कभी user का session एक ही server पे चाहिए। तब guard उसे वहीं भेजता है। इसे कहते हैं sticky session।",
 "और अगर guard ही गिर गया? इसलिए दो load balancers रखते हैं, एक active, एक standby।",
 "Interview में बोलो, load balancer traffic बाँटता है, down servers हटाता है, और system को scale करता है।",
 "Follow करो, रोज़ एक system design concept, बिना bore किए।",
]
Q = "with a very clear, close-up recording and no background noise."
TAKES = {
 "aman":           f"Aman speaks in a clear, confident tone at a fast pace, {Q}",
 "aman-energetic": f"Aman speaks with high energy and enthusiasm, like a popular tech YouTuber, at a fast pace, {Q}",
}
dev = "cpu"
m = ParlerTTSForConditionalGeneration.from_pretrained("ai4bharat/indic-parler-tts").to(dev)
tok = AutoTokenizer.from_pretrained("ai4bharat/indic-parler-tts")
dtok = AutoTokenizer.from_pretrained(m.config.text_encoder._name_or_path)
for take, desc in TAKES.items():
    d = dtok(desc, return_tensors="pt").to(dev)
    for i, line in enumerate(LINES, 1):
        out = f"{OUT}/{take}/vo{i:02d}.wav"
        if os.path.exists(out): print("skip", out); continue
        t = time.time(); torch.manual_seed(7)
        p = tok(line, return_tensors="pt").to(dev)
        g = m.generate(input_ids=d.input_ids, attention_mask=d.attention_mask,
                       prompt_input_ids=p.input_ids, prompt_attention_mask=p.attention_mask)
        sf.write(out, g.cpu().numpy().squeeze(), m.config.sampling_rate)
        print(f"ok {take}/vo{i:02d}.wav ({time.time()-t:.0f}s)", flush=True)
print("DONE")
PYEOF
