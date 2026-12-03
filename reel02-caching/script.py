"""Reel 02 script — single source of truth for captions (Roman Hinglish) and voice text.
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
    # 1 HOOK
    {"caption": "Interviewer ne pucha, *Caching* kya hai? Aur tum atak gaye. Ek minute do, poora samjha deta hoon.",
     "mix": "Interviewer ने पूछा, Caching क्या है? और तुम अटक गए। एक minute दो, पूरा समझा देता हूँ।",
     "mix_c": "इंटरव्यूअर ने पूछा, कैशिंग क्या है? और तुम अटक गए। एक मिनट दो, पूरा समझा देता हूँ।"},
    # 2 ANALOGY + PROBLEM (v2: one conversational line instead of two)
    {"title": "Har baar mandi jaoge?",
     "caption": "Socho, chai ke liye *doodh* chahiye, aur har baar tum *mandi* bhaagte ho. Bees minute jaana, bees aana. Thak gaye na?",
     "mix": "सोचो, चाय के लिए दूध चाहिए, और हर बार तुम मंडी भागते हो। बीस मिनट जाना, बीस आना। थक गए ना?"},
    # 3 IDEA
    {"title": "Fridge = Cache",
     "caption": "Isliye ghar mein *fridge* hai. Jo cheez baar baar chahiye, paas rakh lo. Yahi hai {Caching}.",
     "mix": "इसलिए घर में fridge है। जो चीज़ बार बार चाहिए, पास रख लो। यही है caching।",
     "mix_c": "इसलिए घर में फ़्रिज है। जो चीज़ बार बार चाहिए, पास रख लो। यही है कैशिंग।"},
    # 4 MAPPING
    {"title": "Ghar [[arrow]] Website",
     "caption": "Website mein, mandi hai *database*, fridge hai *cache*, jaise *Redis*. Memory mein hai, isliye super fast.",
     "mix": "Website में, मंडी है database, fridge है cache, जैसे Redis। Memory में है, इसलिए super fast।",
     "mix_c": "वेबसाइट में, मंडी है डेटाबेस, फ़्रिज है कैश, जैसे रेडिस। मेमोरी में है, इसलिए सुपर फ़ास्ट।"},
    # 5 HIT / MISS (v2: a miss = read from the database, then put it in the cache)
    {"title": "Hit ya Miss",
     "caption": "Pehle cache dekho. Mila, to {cache hit}. Nahi mila, to *cache miss*: database se laao, aur cache mein bhi rakh do.",
     "mix": "पहले cache देखो। मिला, तो cache hit। नहीं मिला, तो cache miss: database से लाओ, और cache में भी रख दो।",
     "mix_c": "पहले कैश देखो। मिला, तो कैश हिट। नहीं मिला, तो कैश मिस: डेटाबेस से लाओ, और कैश में भी रख दो।"},
    # 6 CACHE-ASIDE (v2: the actual read flow)
    {"title": "1 · Cache-aside",
     "caption": "Ye read flow hai *cache-aside*. Request aayi: pehle cache, miss pe database, phir result cache mein save.",
     "mix": "ये read flow है cache-aside। Request आई: पहले cache, miss पे database, फिर result cache में save।",
     "mix_c": "ये रीड फ़्लो है कैश असाइड। रिक्वेस्ट आई: पहले कैश, मिस पे डेटाबेस, फिर रिज़ल्ट कैश में सेव।"},
    # 7 TTL (v2: expiry for data that changes, not "every item")
    {"title": "2 · TTL",
     "caption": "Par doodh *kharab* hota hai. Jo data jaldi badalta hai, us pe *expiry* lagao. Isse kehte hain {TTL}, time to live.",
     "mix": "पर दूध खराब होता है। जो data जल्दी बदलता है, उस पे expiry लगाओ। इसे कहते हैं T T L, time to live।",
     "mix_c": "पर दूध खराब होता है। जो डेटा जल्दी बदलता है, उस पे एक्सपायरी लगाओ। इसे कहते हैं टी, टी, एल, टाइम टू लिव।"},
    # 8 LRU (v2: say what least-recently-used means)
    {"title": "3 · LRU Eviction",
     "caption": "Fridge bhar gaya? Jo cheez *sabse lambe time se use nahi hui*, woh bahar. Ye hai *LRU*, least recently used.",
     "mix": "Fridge भर गया? जो चीज़ सबसे लंबे टाइम से use नहीं हुई, वो बाहर। ये है LRU, least recently used।",
     "mix_c": "फ़्रिज भर गया? जो चीज़ सबसे लंबे टाइम से यूज़ नहीं हुई, वो बाहर। ये है एल आर यू, लीस्ट रीसेंटली यूज़्ड।"},
    # 9 PROBLEM: STALE DATA (v2: problem and solution are two connected lines)
    {"title": "Problem: Stale data",
     "caption": "Ab mandi mein doodh *60 rupaye* ho gaya, par cache mein abhi bhi *55* pada hai. Ye hai *stale data*.",
     "mix": "अब मंडी में दूध साठ रुपये हो गया, पर cache में अभी भी पचपन पड़ा है। ये है stale data।",
     "mix_c": "अब मंडी में दूध साठ रुपये हो गया, पर कैश में अभी भी पचपन पड़ा है। ये है स्टेल डेटा।"},
    # 10 SOLUTION: INVALIDATE
    {"title": "Solution: Invalidate",
     "caption": "Solution? Database update hote hi, cache wali entry {invalidate} karo. Agli request fresh data laayegi.",
     "mix": "Solution? Database update होते ही, cache वाली entry invalidate करो। अगली request fresh data लाएगी।",
     "mix_c": "सॉल्यूशन? डेटाबेस अपडेट होते ही, कैश वाली एंट्री इनवैलिडेट करो। अगली रिक्वेस्ट फ़्रेश डेटा लाएगी।"},
    # 11 RECAP
    {"title": "Interview mein bolo",
     "caption": "Interview mein bolo, cache *reads fast* karta hai, *database ka load* ghataata hai, par trade-off hai {speed vs freshness}.",
     "mix": "Interview में बोलो, cache reads fast करता है, database का load घटाता है, पर trade-off है speed vs freshness।",
     "mix_c": "इंटरव्यू में बोलो, कैश रीड्स फ़ास्ट करता है, डेटाबेस का लोड घटाता है, पर ट्रेड ऑफ़ है स्पीड वर्सेस फ़्रेशनेस।"},
    # 12 CTA
    {"caption": "*Save* kar lo, interview se pehle kaam aayega. Aur {follow} karo, roz ek system design concept.",
     "mix": "Save कर लो, interview से पहले काम आएगा। और follow करो, रोज़ एक system design concept।",
     "mix_c": "सेव कर लो, इंटरव्यू से पहले काम आएगा। और फ़ॉलो करो, रोज़ एक सिस्टम डिज़ाइन कॉन्सेप्ट।"},
]

if __name__ == "__main__":   # python3 script.py mix|mix_c|caption  -> one line per voice file ("" if absent)
    import sys
    key = sys.argv[1] if len(sys.argv) > 1 else "mix"
    print("\n".join(s.get(key, "") .replace("\n", " ") for s in SCRIPT))
