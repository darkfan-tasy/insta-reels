"""BATCH 1 (27 Dec): WebSockets vs Polling | X vs Y format, kid in the car.
mix / mix_c are NOT written yet: the cloud batch writes them from the caption (Hindi in Devanagari, English tech words in Roman), word for word.
Reel 13 script — single source of truth for captions (Roman Hinglish) and voice text.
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
    # 1 VISUAL: frame 0: phone with chat bubble arriving instantly + a crossed-out 'every 1s?' clock
    {'caption': 'Chat app mein message *turant* kaise aata hai? Har second poochna? {Nahi}! Dekho.'},
    # 2 VISUAL: kid in car asking 'pahunch gaye?' repeatedly = request arrows every second
    {'title': 'Polling', 'caption': '*Polling* matlab client baar baar poochta hai: kuch naya? Jaise car mein bachcha: {pahunch gaye?}'},
    # 3 VISUAL: 9 of 10 answers 'nahi' greyed, server meter rising
    {'title': 'Waste', 'caption': 'Zyadatar jawab: nahi. Toh *requests waste*, aur {server pe load}.'},
    # 4 VISUAL: one request held open with a waiting clock, answered when message arrives
    {'title': 'Long polling', 'caption': '*Long polling*: server jawab rok ke rakhta hai, jab tak naya data na aaye. {Kam waste}.'},
    # 5 VISUAL: single thick pipe, messages flowing both ways
    {'title': 'WebSocket', 'caption': '*WebSocket*: ek connection khula rehta hai, server khud bhejta hai. {Two-way, real-time}.'},
    # 6 VISUAL: two columns of use-case icons
    {'title': 'Kab kya', 'caption': 'Chat, live score, multiplayer game = *WebSocket*. Kabhi kabhi update = {simple polling} kaafi.'},
    # 7 VISUAL: recap card; many pipes into a server
    {'title': 'Interview mein bolo', 'caption': 'Interview mein bolo: WebSocket = persistent, two-way. Par lakhon open connections {sambhalne padte hain}.'},
    # 8 VISUAL: kit CTA
    {'caption': '*Bhejo* us dost ko jo chat app bana raha hai. Follow karo, kal: *Retry ki galti*.'},
]

if __name__ == "__main__":   # python3 script.py mix|mix_c|caption  -> one line per voice file ("" if absent)
    import sys
    key = sys.argv[1] if len(sys.argv) > 1 else "mix"
    print("\n".join(s.get(key, "") .replace("\n", " ") for s in SCRIPT))
