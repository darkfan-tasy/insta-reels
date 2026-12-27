"""BATCH 1 (27 Dec): Database Indexing | 'Interviewer ne pucha' format, book index analogy.
mix written by the cloud batch (27 Dec) from the caption, word for word; the spoken text sent to ElevenLabs is voice/voice_text.json.
Reel 11 script — single source of truth for captions (Roman Hinglish) and voice text.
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
    # 1 VISUAL: frame 0: loading spinner with 10.0s timer in red over a DB; INDEX word slams in
    {'caption': 'Interviewer ne pucha: query *10 second* le rahi hai, kya karoge? Jawab: {index}.',
     'mix': "Interviewer ने पूछा: query 10 second ले रही है, क्या करोगे? जवाब: index।"},
    # 2 VISUAL: pages flipping fast, counter 1..1000
    {'title': 'Full table scan', 'caption': 'Bina index, database har row padhta hai: *full table scan*. Jaise 1000 page ki kitaab mein naam {page by page} dhoondhna.',
     'mix': "बिना index, database हर row पढ़ता है: full table scan। जैसे 1000 page की किताब में नाम page by page ढूँढना।"},
    # 3 VISUAL: back-of-book index: 'Rahul ... p.742' -> jump straight to page 742
    {'title': 'Index', 'caption': 'Index matlab kitaab ke peeche wala *index page*: naam se seedha {page number}.',
     'mix': "Index मतलब किताब के पीछे वाला index page: नाम से सीधा page number।"},
    # 4 VISUAL: small tree, 3 hops highlighted root->leaf, '1,000,000 rows -> ~3-4 steps'
    {'title': 'B-tree', 'caption': 'Database mein ye aksar *B-tree* hota hai: sorted, isliye lakhon rows mein bhi {kuch hi steps}.',
     'mix': "Database में ये अक्सर B-tree होता है: sorted, इसलिए लाखों rows में भी कुछ ही steps।"},
    # 5 VISUAL: insert arrow updates table AND index; small slow clock + disk icon
    {'title': 'Cost', 'caption': 'Par free nahi: har insert, update pe index bhi update. *Writes slow*, aur {extra storage}.',
     'mix': "पर free नहीं: हर insert, update पे index भी update। Writes slow, और extra storage।"},
    # 6 VISUAL: SQL snippet with the column highlighted in WHERE/JOIN/ORDER BY
    {'title': 'Kahan lagao', 'caption': 'Toh index wahan lagao jo column *WHERE*, *JOIN* ya *ORDER BY* mein {baar baar} aata hai.',
     'mix': "तो index वहाँ लगाओ जो column WHERE, JOIN या ORDER BY में बार बार आता है।"},
    # 7 VISUAL: recap card; EXPLAIN chip
    {'title': 'Interview mein bolo', 'caption': 'Interview mein bolo: index = fast reads, cost = {slow writes + storage}. Query plan se check karo.',
     'mix': "Interview में बोलो: index मतलब fast reads, cost मतलब slow writes और storage। Query plan से check करो।"},
    # 8 VISUAL: kit CTA
    {'caption': 'Save kar lo, aur *bhejo* us dost ko jiska interview hai. Kal: *SQL vs NoSQL*.',
     'mix': "Save कर लो, और भेजो उस दोस्त को जिसका interview है। कल: SQL vs NoSQL।"},
]

if __name__ == "__main__":   # python3 script.py mix|mix_c|caption  -> one line per voice file ("" if absent)
    import sys
    key = sys.argv[1] if len(sys.argv) > 1 else "mix"
    print("\n".join(s.get(key, "") .replace("\n", " ") for s in SCRIPT))
