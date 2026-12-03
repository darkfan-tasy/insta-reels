"""Reel 03 script — single source of truth for captions (Roman Hinglish) and voice text.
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
    # 1 HOOK (v1 for R03: new tension hook — R01/R02 lost >50 % in the first 2 s with "Interviewer ne pucha…")
    {"caption": "*CAP theorem*: teen cheezein, milengi sirf do. Kaunsi do? Interview mein yahi phasaate hain.",
     "mix": "CAP theorem: तीन चीज़ें, मिलेंगी सिर्फ़ दो। कौन सी दो? Interview में यही फँसाते हैं।",
     "mix_c": "कैप थ्योरम: तीन चीज़ें, मिलेंगी सिर्फ़ दो। कौन सी दो? इंटरव्यू में यही फँसाते हैं।"},
    # 2 ANALOGY
    {"title": "Do counter, ek train",
     "caption": "Socho, station ke dono taraf *do ticket counter*. Ek hi train, aur har booking *phone* pe share hoti hai.",
     "mix": "सोचो, स्टेशन के दोनों तरफ़ दो ticket counter। एक ही train, और हर booking phone पे share होती है।",
     "mix_c": "सोचो, स्टेशन के दोनों तरफ़ दो टिकट काउंटर। एक ही ट्रेन, और हर बुकिंग फ़ोन पे शेयर होती है।"},
    # 3 MAPPING
    {"title": "Station [[arrow]] System",
     "caption": "System mein, counter hain *servers*, seat count hai *data*, aur phone line hai *network*.",
     "mix": "System में, counter हैं servers, seat count है data, और phone line है network।",
     "mix_c": "सिस्टम में, काउंटर हैं सर्वर्स, सीट काउंट है डेटा, और फ़ोन लाइन है नेटवर्क।"},
    # 4 C (v2, 21 Oct: "latest" — CAP consistency = everyone sees the latest write, not just equal numbers)
    {"title": "C · Consistency",
     "caption": "*C*, consistency: dono counter pe hamesha *latest* seat count. Kahin se bhi poocho, ek hi {sahi jawab}.",
     "mix": "C, consistency: दोनों counter पे हमेशा latest seat count। कहीं से भी पूछो, एक ही सही जवाब।",
     "mix_c": "सी, कंसिस्टेंसी: दोनों काउंटर पे हमेशा लेटेस्ट सीट काउंट। कहीं से भी पूछो, एक ही सही जवाब।"},
    # 5 A
    {"title": "A · Availability",
     "caption": "*A*, availability: counter kabhi mana nahi karta. Har customer ko jawab milta hai, turant.",
     "mix": "A, availability: counter कभी मना नहीं करता। हर customer को जवाब मिलता है, तुरंत।",
     "mix_c": "ए, अवेलेबिलिटी: काउंटर कभी मना नहीं करता। हर कस्टमर को जवाब मिलता है, तुरंत।"},
    # 6 P
    {"title": "P · Partition tolerance",
     "caption": "*P*, partition tolerance: phone line *kat* jaaye, tab bhi system chalta rahe.",
     "mix": "P, partition tolerance: phone line कट जाए, तब भी system चलता रहे।",
     "mix_c": "पी, पार्टीशन टॉलरेंस: फ़ोन लाइन कट जाए, तब भी सिस्टम चलता रहे।"},
    # 7 P IS NOT OPTIONAL
    {"title": "P chhod nahi sakte",
     "caption": "Aur line *kategi hi*. Alag machines, alag jagah, network kabhi na kabhi tootega. Isliye *P* chhod nahi sakte.",
     "mix": "और line कटेगी ही। अलग machines, अलग जगह, network कभी ना कभी टूटेगा। इसलिए P छोड़ नहीं सकते।",
     "mix_c": "और लाइन कटेगी ही। अलग मशीन्स, अलग जगह, नेटवर्क कभी ना कभी टूटेगा। इसलिए पी छोड़ नहीं सकते।"},
    # 8 THE CHOICE (problem)
    {"title": "Line kati: ab kya?",
     "caption": "Ab line kati, aur *aakhri seat* bachi hai. Counter ke paas *do hi raste* hain. Socho, tum kya karoge?",
     "mix": "अब line कटी, और आख़री seat बची है। Counter के पास दो ही रास्ते हैं। सोचो, तुम क्या करोगे?",
     "mix_c": "अब लाइन कटी, और आख़री सीट बची है। काउंटर के पास दो ही रास्ते हैं। सोचो, तुम क्या करोगे?"},
    # 9 CP
    {"title": "Raasta 1 · CP",
     "caption": "Pehla: booking *rok do* jab tak line na jude. Galat ticket nahi katega. Ye hai {CP}, jaise *bank balance*.",
     "mix": "पहला: booking रोक दो जब तक line ना जुड़े। गलत ticket नहीं कटेगा। ये है C P, जैसे bank balance।",
     "mix_c": "पहला: बुकिंग रोक दो जब तक लाइन ना जुड़े। गलत टिकट नहीं कटेगा। ये है सी पी, जैसे बैंक बैलेंस।"},
    # 10 AP
    {"title": "Raasta 2 · AP",
     "caption": "Doosra: booking *chalu rakho*, baad mein sync. Risk? *Double booking*. Ye hai {AP}, jaise *likes count*.",
     "mix": "दूसरा: booking चालू रखो, बाद में sync। Risk? Double booking। ये है A P, जैसे likes count।",
     "mix_c": "दूसरा: बुकिंग चालू रखो, बाद में सिंक। रिस्क? डबल बुकिंग। ये है ए पी, जैसे लाइक्स काउंट।"},
    # 11 RECAP (+ the "pick any two" myth)
    {"title": "Interview mein bolo",
     "caption": "Interview mein bolo: *koi bhi do chuno* galat hai. Partition pe choice hai {consistency ya availability}.",
     "mix": "Interview में बोलो: कोई भी दो चुनो, गलत है। Partition पे choice है consistency या availability।",
     "mix_c": "इंटरव्यू में बोलो: कोई भी दो चुनो, गलत है। पार्टीशन पे चॉइस है कंसिस्टेंसी या अवेलेबिलिटी।"},
    # 12 CTA
    {"caption": "*Save* kar lo, interview se pehle kaam aayega. Aur {follow} karo, roz ek system design concept.",
     "mix": "Save कर लो, interview से पहले काम आएगा। और follow करो, रोज़ एक system design concept।",
     "mix_c": "सेव कर लो, इंटरव्यू से पहले काम आएगा। और फ़ॉलो करो, रोज़ एक सिस्टम डिज़ाइन कॉन्सेप्ट।"},
]

if __name__ == "__main__":   # python3 script.py mix|mix_c|caption  -> one line per voice file ("" if absent)
    import sys
    key = sys.argv[1] if len(sys.argv) > 1 else "mix"
    print("\n".join(s.get(key, "") .replace("\n", " ") for s in SCRIPT))
