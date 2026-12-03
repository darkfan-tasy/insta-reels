"""Reel __NN__ script — single source of truth for captions (Roman Hinglish) and voice text.
Pattern proven on Reel 01 (Load Balancer): 12 lines, one everyday analogy carried the whole way, ~60-70 s.

One entry per voice file voNN.wav. Line 1 = hook, last line = CTA (standard scenes from the kit).
Fields:
  caption  Roman Hinglish shown on screen. MUST say exactly what the voice says.
           Markup: *cyan* (keywords)  {green} (success / the answer)  [[arrow]] [[check]]
  title    scene title chip (lines 2..N-1)
  mix      voice text for Parler "Aman": Hindi in Devanagari, English tech words in Roman  -> take A
  mix_c    OPTIONAL safer take: the same line with risky English words in careful Devanagari -> take C
           (Parler mispronounces some English tech words; add mix_c on every line with a tech term)
Line rules: 1-2 short sentences, <= ~110 caption chars, one idea per line.
"""
SCRIPT = [
    # 1 HOOK — interview pressure + promise. Visual starts mid-chaos (frame 0 = grid thumbnail).
    {"caption": "Interviewer ne pucha, *__TITLE__* kya hai? Aur tum atak gaye. Ek minute do, poora samjha deta hoon.",
     "mix": "Interviewer ने पूछा, __TITLE__ क्या है? और तुम अटक गए। एक minute दो, पूरा समझा देता हूँ।",
     "mix_c": "TODO इंटरव्यूअर ने पूछा, <title in Devanagari> क्या है? और तुम अटक गए। एक मिनट दो, पूरा समझा देता हूँ।"},
    # 2-3 ANALOGY + PROBLEM — everyday Indian scene (bank, chai stall, railway counter, kirana…)
    {"title": "TODO analogy", "caption": "Socho TODO everyday scene.", "mix": "TODO"},
    {"title": "TODO problem", "caption": "TODO the problem it creates?", "mix": "TODO"},
    # 4 THE IDEA — name the concept in green
    {"title": "TODO idea", "caption": "TODO the fix. Yahi hai {__TITLE__}.", "mix": "TODO", "mix_c": "TODO"},
    # 5 MAPPING — analogy -> real system
    {"title": "Real system", "caption": "Website mein, TODO hain *…*, TODO hain *…*.", "mix": "TODO", "mix_c": "TODO"},
    # 6-10 DEPTH — 4-5 interview-relevant techniques / variants / failure cases (one per line, keep the analogy)
    {"title": "TODO technique 1", "caption": "Pehla tareeka, *TODO*. …", "mix": "TODO", "mix_c": "TODO"},
    {"title": "TODO technique 2", "caption": "Par agar …? *TODO*. …", "mix": "TODO", "mix_c": "TODO"},
    {"title": "TODO failure", "caption": "Ek … *down* ho gaya? … {TODO}.", "mix": "TODO", "mix_c": "TODO"},
    {"title": "TODO edge case", "caption": "Kabhi … *TODO*.", "mix": "TODO", "mix_c": "TODO"},
    {"title": "TODO trade-off", "caption": "Aur agar … hi gir gaya? …", "mix": "TODO", "mix_c": "TODO"},
    # 11 RECAP — the one-line interview answer (very saveable)
    {"title": "Interview mein bolo", "caption": "Interview mein bolo, __TITLE__ *…* karta hai, *…* hai, aur {…}.",
     "mix": "TODO", "mix_c": "TODO"},
    # 12 CTA — Save first (strongest signal), then Follow
    {"caption": "*Save* kar lo, interview se pehle kaam aayega. Aur {follow} karo, roz ek system design concept.",
     "mix": "Save कर लो, interview से पहले काम आएगा। और follow करो, रोज़ एक system design concept।",
     "mix_c": "सेव कर लो, इंटरव्यू से पहले काम आएगा। और फ़ॉलो करो, रोज़ एक सिस्टम डिज़ाइन कॉन्सेप्ट।"},
]

if __name__ == "__main__":   # python3 script.py mix|mix_c|caption  -> one line per voice file ("" if absent)
    import sys
    key = sys.argv[1] if len(sys.argv) > 1 else "mix"
    print("\n".join(s.get(key, "") .replace("\n", " ") for s in SCRIPT))
