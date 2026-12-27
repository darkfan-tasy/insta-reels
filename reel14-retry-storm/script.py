"""BATCH 1 (27 Dec): Retry storm | '1 galti' format.
mix written by the cloud batch (27 Dec) from the caption, word for word; the spoken text sent to ElevenLabs is voice/voice_text.json.
Reel 14 script — single source of truth for captions (Roman Hinglish) and voice text.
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
    # 1 VISUAL: frame 0: server box shaking under a wave of arrows, turns red DOWN
    {'caption': 'Server slow hua, aur sab clients ne turant *retry* kiya. Server {gir gaya}! Sabse common galti.',
     'mix': "Server slow हुआ, और सब clients ने तुरंत retry किया। Server गिर गया! सबसे common गलती।"},
    # 2 VISUAL: fail -> 2 arrows -> 4 arrows, load bar doubling
    {'title': 'Retry storm', 'caption': 'Ise kehte hain *retry storm*: har fail pe aur requests, {load double}.',
     'mix': "इसे कहते हैं retry storm: हर fail पे और requests, load double।"},
    # 3 VISUAL: timeline dots at 1s, 2s, 4s
    {'title': 'Fix 1: Backoff', 'caption': 'Fix 1: *exponential backoff*. Pehli retry 1 second baad, phir 2, phir 4: {wait badhta jaye}.',
     'mix': "Fix 1: exponential backoff। पहली retry 1 second बाद, फिर 2, फिर 4: wait बढ़ता जाए।"},
    # 4 VISUAL: many clients' retry dots spread out instead of one spike
    {'title': 'Fix 2: Jitter', 'caption': 'Fix 2: *jitter*: thoda random wait, taaki sab clients {ek saath na aayein}.',
     'mix': "Fix 2: jitter: थोड़ा random wait, ताकि सब clients एक साथ ना आएँ।"},
    # 5 VISUAL: counter 1..4 then STOP + error toast
    {'title': 'Fix 3: Limit', 'caption': 'Fix 3: *retry limit*: 3-4 baar ke baad ruk jao, aur {error dikhao}.',
     'mix': "Fix 3: retry limit: 3-4 बार के बाद रुक जाओ, और error दिखाओ।"},
    # 6 VISUAL: same payment request sent twice with idempotency key -> charged once
    {'title': 'Idempotent', 'caption': 'Payment jaise kaam mein retry tabhi safe, jab request *idempotent* ho: {do baar chale, asar ek baar}.',
     'mix': "Payment जैसे काम में retry तभी safe, जब request idempotent हो: दो बार चले, असर एक बार।"},
    # 7 VISUAL: recap card with 4 ticks
    {'title': 'Interview mein bolo', 'caption': 'Interview mein bolo: retry with exponential backoff, jitter, limit, aur {idempotency key}.',
     'mix': "Interview में बोलो: retry with exponential backoff, jitter, limit, और idempotency key।"},
    # 8 VISUAL: kit CTA
    {'caption': '*Bhejo* us dost ko jo backend likhta hai. Follow karo, kal: *Vertical vs Horizontal scaling*.',
     'mix': "भेजो उस दोस्त को जो backend लिखता है। Follow करो, कल: Vertical vs Horizontal scaling।"},
]

if __name__ == "__main__":   # python3 script.py mix|mix_c|caption  -> one line per voice file ("" if absent)
    import sys
    key = sys.argv[1] if len(sys.argv) > 1 else "mix"
    print("\n".join(s.get(key, "") .replace("\n", " ") for s in SCRIPT))
