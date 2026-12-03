#!/bin/bash
# Pronunciation fix test for Reel 01 (Parler "Aman" ENERGETIC, same voice/seed as voice/aman-energetic).
# Lines 1 and 12 also get version A (new text, as written in script.py "mix").
# For each line with risky English words renders two alternatives:
#   B = phonetic respelling in Roman,  C = careful Devanagari spelling
# Output: reel01-load-balancer/voice/aman-energetic-fix/voNN_B.wav, voNN_C.wav   (re-run safe)
# Run:  bash ~/Repo/insta-reels/voice-tests/make_aman_fix.sh
cd "$(dirname "$0")" || exit 1
OUT="$HOME/Repo/insta-reels/reel01-load-balancer/voice/aman-energetic-fix"; mkdir -p "$OUT"
OUT="$OUT" PYTORCH_ENABLE_MPS_FALLBACK=1 .venv-parler/bin/python - <<'PYEOF' 2>&1 | grep -vE "warn|Warning|deprecat"
import os, time, torch, soundfile as sf
OUT = os.environ["OUT"]
V = {
 1: ("Inter-view-er ने पूछा, lode bae-len-sar क्या है? और तुम अटक गए। एक minute दो, पूरा समझा देता हूँ।",
     "इंटरव्यूअर ने पूछा, लोड बैलन्सर क्या है? और तुम अटक गए। एक मिनट दो, पूरा समझा देता हूँ।"),
 4: ("Gate पे एक guard खड़ा है, जो हर customer को सही counter पे भेजता है। यही है lode bae-len-sar।",
     "गेट पे एक गार्ड खड़ा है, जो हर कस्टमर को सही काउंटर पे भेजता है। यही है लोड बैलन्सर।"),
 5: ("Website में, cashier हैं sur-vurs, customer हैं ree-kwests, और guard है lode bae-len-sar।",
     "वेबसाइट में, कैशियर हैं सर्वर्स, कस्टमर हैं रिक्वेस्ट्स, और गार्ड है लोड बैलन्सर।"),
 6: ("पहला तरीका, raund raw-bin। एक, दो, तीन, चार, फिर से एक। सबको बारी बारी से।",
     "पहला तरीका, राउंड रॉबिन। एक, दो, तीन, चार, फिर से एक। सबको बारी बारी से।"),
 7: ("पर किसी counter पे लंबा काम चल रहा हो तो? Leest ka-nek-shuns। जिसके पास सबसे कम लोग, उसे भेजो।",
     "पर किसी काउंटर पे लंबा काम चल रहा हो तो? लीस्ट कनेक्शन्स। जिसके पास सबसे कम लोग, उसे भेजो।"),
 8: ("एक sur-vur down हो गया? Guard हर कुछ second में chek करता है। इसे कहते हैं helth chek। Down sur-vur skip।",
     "एक सर्वर डाउन हो गया? गार्ड हर कुछ सेकंड में चेक करता है। इसे कहते हैं हेल्थ चेक। डाउन सर्वर स्किप।"),
 9: ("कभी user का se-shun एक ही sur-vur पे चाहिए। तब guard उसे वहीं भेजता है। इसे कहते हैं sti-kee se-shun।",
     "कभी यूज़र का सेशन एक ही सर्वर पे चाहिए। तब गार्ड उसे वहीं भेजता है। इसे कहते हैं स्टिकी सेशन।"),
 10:("और अगर guard ही गिर गया? इसलिए दो lode bae-len-sars रखते हैं, एक ek-tiv, एक stand-bye।",
     "और अगर गार्ड ही गिर गया? इसलिए दो लोड बैलन्सर्स रखते हैं, एक ऐक्टिव, एक स्टैंडबाय।"),
 11:("Inter-view में बोलो, lode bae-len-sar tra-fik बाँटता है, down sur-vurs हटाता है, और sis-tum को skayl करता है।",
     "इंटरव्यू में बोलो, लोड बैलन्सर ट्रैफ़िक बाँटता है, डाउन सर्वर्स हटाता है, और सिस्टम को स्केल करता है।"),
 12:("Save कर लो, inter-view से पहले काम आएगा। और follow करो, रोज़ एक sis-tum di-zine kon-sept।",
     "सेव कर लो, इंटरव्यू से पहले काम आएगा। और फ़ॉलो करो, रोज़ एक सिस्टम डिज़ाइन कॉन्सेप्ट।"),
}
from parler_tts import ParlerTTSForConditionalGeneration
from transformers import AutoTokenizer
desc = "Aman speaks with high energy and enthusiasm, like a popular tech YouTuber, at a fast pace, with a very clear, close-up recording and no background noise."
m = ParlerTTSForConditionalGeneration.from_pretrained("ai4bharat/indic-parler-tts").to("cpu")
tok = AutoTokenizer.from_pretrained("ai4bharat/indic-parler-tts")
dtok = AutoTokenizer.from_pretrained(m.config.text_encoder._name_or_path)
d = dtok(desc, return_tensors="pt")
A_NEW = {
 1: "Interviewer ने पूछा, load balancer क्या है? और तुम अटक गए। एक minute दो, पूरा समझा देता हूँ।",
 12: "Save कर लो, interview से पहले काम आएगा। और follow करो, रोज़ एक system design concept।",
}
for i, (b, c) in V.items():
    variants = ([("A", A_NEW[i])] if i in A_NEW else []) + [("B", b), ("C", c)]
    for tag, line in variants:
        out = f"{OUT}/vo{i:02d}_{tag}.wav"
        if os.path.exists(out): print("skip", out); continue
        t = time.time(); torch.manual_seed(7)
        p = tok(line, return_tensors="pt")
        g = m.generate(input_ids=d.input_ids, attention_mask=d.attention_mask,
                       prompt_input_ids=p.input_ids, prompt_attention_mask=p.attention_mask)
        sf.write(out, g.cpu().numpy().squeeze(), m.config.sampling_rate, subtype="PCM_16")
        open(out.replace(".wav", ".txt"), "w", encoding="utf-8").write(line)
        print(f"ok vo{i:02d}_{tag}.wav ({time.time()-t:.0f}s)", flush=True)
print("DONE")
PYEOF
