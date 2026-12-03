"""Reel __NN__ script — single source of truth for captions (Roman Hinglish) and voice text.
One entry per voice file voNN.wav. Line 1 = hook, last line = CTA (standard scenes from the kit).
caption must say exactly what the voice says. Markup: *cyan*  {green = success}  [[arrow]] [[check]]
"hi" = Devanagari for Hindi TTS (Piper / Lekha); "en" = Roman for English-ish voices (Rishi).
~12 lines of 1–2 sentences ≈ 60 s.
"""
SCRIPT = [
    {"caption": "*__TITLE__*, system design interview ka pakka sawaal. Ek minute mein poora samjho.",
     "hi": "TODO देवनागरी", "en": "TODO roman"},
    {"title": "TODO analogy", "caption": "TODO everyday analogy setup.", "hi": "TODO", "en": "TODO"},
    {"title": "TODO problem", "caption": "TODO the problem it creates.", "hi": "TODO", "en": "TODO"},
    {"title": "TODO idea", "caption": "TODO the idea. Yahi hai {__TITLE__}.", "hi": "TODO", "en": "TODO"},
    {"title": "TODO mapping", "caption": "TODO analogy [[arrow]] real system mapping.", "hi": "TODO", "en": "TODO"},
    {"title": "TODO detail 1", "caption": "TODO first technique / variant.", "hi": "TODO", "en": "TODO"},
    {"title": "TODO detail 2", "caption": "TODO second technique / variant.", "hi": "TODO", "en": "TODO"},
    {"title": "TODO gotcha", "caption": "TODO failure case or trade-off.", "hi": "TODO", "en": "TODO"},
    {"title": "Interview mein bolo", "caption": "Interview mein bolo, TODO one-line answer.", "hi": "TODO", "en": "TODO"},
    {"caption": "{Follow} karo, roz ek system design concept, *bina bore kiye*.",
     "hi": "फ़ॉलो करो, रोज़ एक सिस्टम डिज़ाइन कॉन्सेप्ट, बिना बोर किए।",
     "en": "Follow karo, roz ek system design concept, bina bore kiye."},
]

if __name__ == "__main__":   # python3 script.py hi|en  -> one line per voice file
    import sys
    print("\n".join(s[sys.argv[1] if len(sys.argv) > 1 else "hi"] for s in SCRIPT))
