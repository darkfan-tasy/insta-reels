"""BATCH 1 (27 Dec): WebSockets vs Polling | X vs Y format, kid in the car.
mix written by the cloud batch (27 Dec) from the caption, word for word; the spoken text sent to ElevenLabs is voice/voice_text.json.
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
    {'caption': 'Chat app mein message *turant* kaise aata hai? Har second poochna? {Nahi}! Dekho.',
     'mix': "Chat app में message तुरंत कैसे आता है? हर second पूछना? नहीं! देखो।"},
    # 2 VISUAL: kid in car asking 'pahunch gaye?' repeatedly = request arrows every second
    {'title': 'Polling', 'caption': '*Polling* matlab client baar baar poochta hai: kuch naya? Jaise car mein bachcha: {pahunch gaye?}',
     'mix': "Polling मतलब client बार बार पूछता है: कुछ नया? जैसे car में बच्चा: पहुँच गए?"},
    # 3 VISUAL: 9 of 10 answers 'nahi' greyed, server meter rising
    {'title': 'Waste', 'caption': 'Zyadatar jawab: nahi. Toh *requests waste*, aur {server pe load}.',
     'mix': "ज़्यादातर जवाब: नहीं। तो requests waste, और server पे load।"},
    # 4 VISUAL: one request held open with a waiting clock, answered when message arrives
    {'title': 'Long polling', 'caption': '*Long polling*: server jawab rok ke rakhta hai, jab tak naya data na aaye. {Kam waste}.',
     'mix': "Long polling: server जवाब रोक के रखता है, जब तक नया data ना आए। कम waste।"},
    # 5 VISUAL: single thick pipe, messages flowing both ways
    {'title': 'WebSocket', 'caption': '*WebSocket*: ek connection khula rehta hai, server khud bhejta hai. {Two-way, real-time}.',
     'mix': "WebSocket: एक connection खुला रहता है, server ख़ुद भेजता है। Two-way, real-time।"},
    # 6 VISUAL: two columns of use-case icons
    {'title': 'Kab kya', 'caption': 'Chat, live score, multiplayer game = *WebSocket*. Kabhi kabhi update = {simple polling} kaafi.',
     'mix': "Chat, live score, multiplayer game मतलब WebSocket। कभी कभी update मतलब simple polling काफ़ी।"},
    # 7 VISUAL: recap card; many pipes into a server
    {'title': 'Interview mein bolo', 'caption': 'Interview mein bolo: WebSocket = persistent, two-way. Par lakhon open connections {sambhalne padte hain}.',
     'mix': "Interview में बोलो: WebSocket मतलब persistent, two-way। पर लाखों open connections सँभालने पड़ते हैं।"},
    # 8 VISUAL: kit CTA
    {'caption': '*Bhejo* us dost ko jo chat app bana raha hai. Follow karo, kal: *Retry ki galti*.',
     'mix': "भेजो उस दोस्त को जो chat app बना रहा है। Follow करो, कल: retry की ग़लती।"},
]

if __name__ == "__main__":   # python3 script.py mix|mix_c|caption  -> one line per voice file ("" if absent)
    import sys
    key = sys.argv[1] if len(sys.argv) > 1 else "mix"
    print("\n".join(s.get(key, "") .replace("\n", " ") for s in SCRIPT))
