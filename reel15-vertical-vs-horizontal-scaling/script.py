"""BATCH 1 (27 Dec): Vertical vs Horizontal scaling | X vs Y, kitchen cooks.
mix / mix_c are NOT written yet: the cloud batch writes them from the caption (Hindi in Devanagari, English tech words in Roman), word for word.
Reel 15 script — single source of truth for captions (Roman Hinglish) and voice text.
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
    # 1 VISUAL: frame 0: traffic graph x10 spike; one big box vs many small boxes with a VS badge
    {'caption': 'Traffic 10 guna ho gaya. Bada server lo, ya {zyada servers}? Interview ka classic sawaal.'},
    # 2 VISUAL: one cook, stove grows bigger; CPU/RAM bars up
    {'title': 'Vertical', 'caption': '*Vertical scaling*: wahi machine, zyada CPU aur RAM. Jaise ek cook ko {bada chulha}.'},
    # 3 VISUAL: price tag rising, ceiling line, then the single machine goes red
    {'title': 'Limit', 'caption': 'Simple hai, code same. Par limit hai, mehenga hai, aur machine gayi toh {sab gaya}.'},
    # 4 VISUAL: 4 cooks, an order-dispatcher (LB) in front
    {'title': 'Horizontal', 'caption': '*Horizontal scaling*: zyada machines, aage *load balancer*. Jaise {zyada cooks}.'},
    # 5 VISUAL: one cook leaves, others continue; session box moved out to Redis
    {'title': 'Stateless', 'caption': 'Ek gira toh baaki chalte. Par app *stateless* honi chahiye: {session bahar rakho}, jaise Redis.'},
    # 6 VISUAL: DB with replicas + shard split (callback to reels 04 and 09)
    {'title': 'Database', 'caption': 'Database ko horizontal karna mushkil: wahan *replication* aur *sharding* {kaam aate hain}.'},
    # 7 VISUAL: recap card
    {'title': 'Interview mein bolo', 'caption': 'Interview mein bolo: pehle vertical, simple. Badi scale pe {horizontal + load balancer}.'},
    # 8 VISUAL: kit CTA
    {'caption': 'Save karo, aur *bhejo* interview wale dost ko. Follow karo, roz ek {system design} concept.'},
]

if __name__ == "__main__":   # python3 script.py mix|mix_c|caption  -> one line per voice file ("" if absent)
    import sys
    key = sys.argv[1] if len(sys.argv) > 1 else "mix"
    print("\n".join(s.get(key, "") .replace("\n", " ") for s in SCRIPT))
