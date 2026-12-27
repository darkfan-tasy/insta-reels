"""BATCH 1 (27 Dec): SQL vs NoSQL | X vs Y format, passbook vs diary.
mix written by the cloud batch (27 Dec) from the caption, word for word; the spoken text sent to ElevenLabs is voice/voice_text.json.
Reel 12 script — single source of truth for captions (Roman Hinglish) and voice text.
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
    # 1 VISUAL: frame 0: split screen SQL | NoSQL with a VS badge, a cracked arrow between them
    {'caption': '*SQL* ya *NoSQL*? Galat choose kiya toh {migration ka dard}. 40 second mein clear.',
     'mix': "SQL या NoSQL? ग़लत choose किया, तो migration का दर्द। 40 second में clear।"},
    # 2 VISUAL: left side: passbook rows = table rows, two tables joined by a line
    {'title': 'SQL', 'caption': 'SQL matlab *tables*, fixed columns, aur *joins*. Jaise bank ki {passbook}: har entry same format.',
     'mix': "SQL मतलब tables, fixed columns, और joins। जैसे bank की passbook: हर entry same format।"},
    # 3 VISUAL: Rs 500 moves A->B atomically; failure = both roll back
    {'title': 'ACID', 'caption': 'Aur *ACID transactions*: paisa ek account se gaya, toh dusre mein aayega, {ya kuch nahi}.',
     'mix': "और ACID transactions: पैसा एक account से गया, तो दूसरे में आएगा, या कुछ नहीं।"},
    # 4 VISUAL: right side: diary pages with different shapes = JSON docs
    {'title': 'NoSQL', 'caption': 'NoSQL matlab flexible data: *documents*, key-value. Jaise {diary}: har page alag.',
     'mix': "NoSQL मतलब flexible data: documents, key-value। जैसे diary: हर page अलग।"},
    # 5 VISUAL: docs spread over 4 servers, traffic arrows
    {'title': 'Scale out', 'caption': 'Aur ye *scale out* ke liye bana hai: data bahut saare servers pe, {huge traffic}.',
     'mix': "और ये scale out के लिए बना है: data बहुत सारे servers पे, huge traffic।"},
    # 6 VISUAL: two buckets with example icons
    {'title': 'Kab kya', 'caption': 'Payments, orders jaisa strict data = *SQL*. Feed, logs, catalog jaisa flexible, huge data = {NoSQL}.',
     'mix': "Payments, orders जैसा strict data मतलब SQL। Feed, logs, catalog जैसा flexible, huge data मतलब NoSQL।"},
    # 7 VISUAL: recap card; both logos together
    {'title': 'Interview mein bolo', 'caption': 'Interview mein bolo: choice data aur access pattern se hoti hai, {trend se nahi}. Aksar dono saath.',
     'mix': "Interview में बोलो: choice data और access pattern से होती है, trend से नहीं। अक्सर दोनों साथ।"},
    # 8 VISUAL: kit CTA
    {'caption': '*Bhejo* us dost ko jo ye confuse karta hai. Follow karo, kal: *WebSockets vs Polling*.',
     'mix': "भेजो उस दोस्त को जो ये confuse करता है। Follow करो, कल: WebSockets vs Polling।"},
]

if __name__ == "__main__":   # python3 script.py mix|mix_c|caption  -> one line per voice file ("" if absent)
    import sys
    key = sys.argv[1] if len(sys.argv) > 1 else "mix"
    print("\n".join(s.get(key, "") .replace("\n", " ") for s in SCRIPT))
