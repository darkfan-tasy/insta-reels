"""BATCH 1 (27 Dec): API Gateway | entry gate analogy (office reception).
mix written by the cloud batch (27 Dec) from the caption, word for word; the spoken text sent to ElevenLabs is voice/voice_text.json.
Reel 10 script — single source of truth for captions (Roman Hinglish) and voice text.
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
    # 1 VISUAL: frame 0: phone app firing arrows at 50 tiny service boxes, red tangle; title API GATEWAY pops
    {'caption': 'App mein 50 microservices. Har ek alag se login check kare? *Chaos*! Fix: *API Gateway*.',
     'mix': "App में 50 microservices। हर एक अलग से login check करे? Chaos! Fix: API Gateway।"},
    # 2 VISUAL: office building, single reception desk; all arrows now funnel into one gate
    {'title': 'Entry gate', 'caption': 'API Gateway matlab saari requests ka ek hi *entry gate*. Jaise office ka {reception}.',
     'mix': "API Gateway मतलब सारी requests का एक ही entry gate। जैसे office का reception।"},
    # 3 VISUAL: ID card scanned at desk -> green tick; request without token bounced red
    {'title': 'Auth', 'caption': 'Reception pe ID check: *authentication*. Gateway har request ka {token check} karta hai.',
     'mix': "Reception पे ID check: authentication। Gateway हर request का token check करता है।"},
    # 4 VISUAL: labelled corridors: /orders -> Orders room, /pay -> Payments room
    {'title': 'Routing', 'caption': 'Phir sahi department bhejna: *routing*. /orders gaya {order service}, /pay gaya payment.',
     'mix': "फिर सही department भेजना: routing। /orders गया order service, /pay गया payment।"},
    # 5 VISUAL: same visitor 6 times, counter 5/5 -> 429 stamp
    {'title': 'Rate limit', 'caption': 'Koi baar baar aa raha? *Rate limiting* bhi yahin: limit cross, toh {429}.',
     'mix': "कोई बार बार आ रहा? Rate limiting भी यहीं: limit cross, तो 429।"},
    # 6 VISUAL: gate turns red, everything stops; then 3 gates behind an LB, one fails, others carry on
    {'title': 'Problem', 'caption': 'Par sab ek gate se, toh gate down = sab down. Isliye gateway ki {multiple copies}, load balancer ke peeche.',
     'mix': "पर सब एक gate से, तो gate down मतलब सब down। इसलिए gateway की multiple copies, load balancer के पीछे।"},
    # 7 VISUAL: recap card with 4 ticks
    {'title': 'Interview mein bolo', 'caption': 'Interview mein bolo: API Gateway = single entry, *auth*, *routing*, *rate limit*, {ek jagah}.',
     'mix': "Interview में बोलो: API Gateway मतलब single entry, auth, routing, rate limit, एक जगह।"},
    # 8 VISUAL: kit CTA, chip DOST KO BHEJO
    {'caption': 'Ye reel us dost ko *bhejo* jo microservices padh raha hai. {Follow} karo, kal: *Database Indexing*.',
     'mix': "ये reel उस दोस्त को भेजो जो microservices पढ़ रहा है। Follow करो, कल: Database Indexing।"},
]

if __name__ == "__main__":   # python3 script.py mix|mix_c|caption  -> one line per voice file ("" if absent)
    import sys
    key = sys.argv[1] if len(sys.argv) > 1 else "mix"
    print("\n".join(s.get(key, "") .replace("\n", " ") for s in SCRIPT))
