"""Reel 08 script — single source of truth for captions (Roman Hinglish) and voice text.
Pattern proven on Reel 01 (Load Balancer): 8 lines (short format from R08: 35-45 s), one everyday analogy carried the whole way, ~40 s.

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
    {'caption': 'Server *America* mein, user *Patna* mein. Har photo samundar paar karke aa rahi hai. Isliye site slow!', 'mix': 'Server America में, user पटना में। हर photo समुंदर पार करके आ रही है। इसलिए site slow!', 'mix_c': 'सर्वर अमेरिका में, यूज़र पटना में। हर फ़ोटो समुंदर पार करके आ रही है। इसलिए साइट स्लो!'},
    {'title': 'CDN', 'caption': 'Fix: *CDN*, Content Delivery Network. Socho, ek hi godown ho toh Patna tak delivery mein hafta!', 'mix': 'Fix: CDN, Content Delivery Network। सोचो, एक ही गोदाम हो तो पटना तक delivery में हफ़्ता!', 'mix_c': 'फ़िक्स: CDN, कॉन्टेंट डिलीवरी नेटवर्क। सोचो, एक ही गोदाम हो तो पटना तक डिलीवरी में हफ़्ता!'},
    {'title': 'Edge servers', 'caption': 'Isliye har shehar mein chhota godown. CDN mein yahi hain *edge servers*, {user ke paas}.', 'mix': 'इसलिए हर शहर में छोटा गोदाम। CDN में यही हैं edge servers, user के पास।', 'mix_c': 'इसलिए हर शहर में छोटा गोदाम। CDN में यही हैं edge servers, यूज़र के पास।'},
    {'title': 'Pehli baar: Miss', 'caption': 'Pehli baar photo maangi? Edge *origin server* se laata hai, aur {copy rakh leta hai}.', 'mix': 'पहली बार photo माँगी? Edge origin server से लाता है, और copy रख लेता है।', 'mix_c': 'पहली बार फ़ोटो माँगी? Edge ओरिजिन सर्वर से लाता है, और कॉपी रख लेता है।'},
    {'title': 'Agli baar: Hit', 'caption': 'Agle hazaar users ko seedha edge se. {Page turant}, origin pe load kam.', 'mix': 'अगले हज़ार users को सीधा edge से। Page तुरंत, origin पे load कम।', 'mix_c': 'अगले हज़ार यूज़र्स को सीधा edge से। पेज तुरंत, ओरिजिन पे लोड कम।'},
    {'title': 'Problem: Purani copy', 'caption': 'Photo badli, par edge server pe *purani copy*? *TTL*, yaani time to live, se expire. Ya turant {purge} karo.', 'mix': 'Photo बदली, पर edge server पे पुरानी copy? TTL, यानी time to live, से expire। या तुरंत purge करो।', 'mix_c': 'फ़ोटो बदली, पर edge server पे पुरानी कॉपी? TTL, यानी टाइम टू लिव, से एक्सपायर। या तुरंत purge करो।'},
    {'title': 'Interview mein bolo', 'caption': 'Interview mein bolo: CDN = content *user ke paas* cache. {Latency kam, origin load kam}.', 'mix': 'Interview में बोलो: CDN मतलब content user के पास cache। Latency कम, origin load कम।', 'mix_c': 'इंटरव्यू में बोलो: CDN मतलब कॉन्टेंट यूज़र के पास कैश। लेटेंसी कम, ओरिजिन लोड कम।'},
    {'caption': '*Save* kar lo, interview se pehle kaam aayega. Aur {follow} karo, roz ek system design concept.', 'mix': 'Save कर लो, interview से पहले काम आएगा। और follow करो, रोज़ एक system design concept।', 'mix_c': 'सेव कर लो, इंटरव्यू से पहले काम आएगा। और फ़ॉलो करो, रोज़ एक सिस्टम डिज़ाइन कॉन्सेप्ट।'},
]

if __name__ == "__main__":   # python3 script.py mix|mix_c|caption  -> one line per voice file ("" if absent)
    import sys
    key = sys.argv[1] if len(sys.argv) > 1 else "mix"
    print("\n".join(s.get(key, "") .replace("\n", " ") for s in SCRIPT))
