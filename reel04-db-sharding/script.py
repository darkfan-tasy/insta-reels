"""Reel 04 script — single source of truth for captions (Roman Hinglish) and voice text.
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
    {'caption': 'Crore users aaye, database ne haath khade kar diye! Solution? Data ke *tukde* kar do. Yahi hai {Sharding}.', 'mix': 'करोड़ users आए, database ने हाथ खड़े कर दिए! Solution? Data के टुकड़े कर दो। यही है Sharding।', 'mix_c': 'करोड़ यूज़र्स आए, डेटाबेस ने हाथ खड़े कर दिए! सॉल्यूशन? डेटा के टुकड़े कर दो। यही है शार्डिंग।'},
    {'title': 'Ek post office, poora desh', 'caption': 'Socho, poore India ki chitthiyan sirf *ek post office* mein aayein. Line kitni lambi hogi?', 'mix': 'सोचो, पूरे India की चिट्ठियाँ सिर्फ़ एक post office में आएँ। Line कितनी लंबी होगी?', 'mix_c': 'सोचो, पूरे इंडिया की चिट्ठियाँ सिर्फ़ एक पोस्ट ऑफ़िस में आएँ। लाइन कितनी लंबी होगी?'},
    {'title': 'PIN code se baanto', 'caption': 'Isliye India Post chitthiyan *PIN code* se baantta hai. Har area ka apna post office. Kaam {fast}.', 'mix': 'इसलिए India Post चिट्ठियाँ PIN code से बाँटता है। हर area का अपना post office। काम fast।', 'mix_c': 'इसलिए इंडिया पोस्ट चिट्ठियाँ पिन कोड से बाँटता है। हर एरिया का अपना पोस्ट ऑफ़िस। काम फ़ास्ट।'},
    {'title': 'Post [[arrow]] Database', 'caption': 'System mein, chitthi hai *data*, post office hai *shard*, aur PIN code hai *shard key*.', 'mix': 'System में, चिट्ठी है data, post office है shard, और PIN code है shard key।', 'mix_c': 'सिस्टम में, चिट्ठी है डेटा, पोस्ट ऑफ़िस है शार्ड, और पिन कोड है शार्ड की।'},
    {'title': 'Shard key', 'caption': 'Naya data aaya? Uski shard key dekho, aur seedha *sahi shard* pe bhejo. Baaki shards ko poochhna hi nahi padta.', 'mix': 'नया data आया? उसकी shard key देखो, और सीधा सही shard पे भेजो। बाकी shards को पूछना ही नहीं पड़ता।', 'mix_c': 'नया डेटा आया? उसकी शार्ड की देखो, और सीधा सही शार्ड पे भेजो। बाकी शार्ड्स को पूछना ही नहीं पड़ता।'},
    {'title': '1 · Range sharding', 'caption': 'Pehla tareeka, *range sharding*: PIN ka pehla digit 1 se 3, office A. 4 se 6, office B. Seedha aur simple.', 'mix': 'पहला तरीका, range sharding: PIN का पहला digit एक से तीन, office A। चार से छह, office B। सीधा और simple।', 'mix_c': 'पहला तरीका, रेंज शार्डिंग: पिन का पहला डिजिट एक से तीन, ऑफ़िस ए। चार से छह, ऑफ़िस बी। सीधा और सिंपल।'},
    {'title': '2 · Hash sharding', 'caption': 'Doosra, *hash sharding*: PIN ko ek formula se number banao, wahi office chunega. Data {zyada barabar} failta hai.', 'mix': 'दूसरा, hash sharding: PIN को एक formula से number बनाओ, वही office चुनेगा। Data ज़्यादा बराबर फैलता है।', 'mix_c': 'दूसरा, हैश शार्डिंग: पिन को एक फ़ॉर्मूला से नंबर बनाओ, वही ऑफ़िस चुनेगा। डेटा ज़्यादा बराबर फैलता है।'},
    {'title': 'Problem: Hot shard', 'caption': 'Par Diwali pe ek hi PIN area mein *parcel ka dher*. Uska office doob raha, baaki khaali. Ye hai *hot shard*.', 'mix': 'पर Diwali पे एक ही PIN area में parcel का ढेर। उसका office डूब रहा, बाकी खाली। ये है hot shard।', 'mix_c': 'पर दिवाली पे एक ही पिन एरिया में पार्सल का ढेर। उसका ऑफ़िस डूब रहा, बाकी खाली। ये है हॉट शार्ड।'},
    {'title': 'Solution: Sahi shard key', 'caption': 'Solution? Aisi shard key chuno jo load *phaila* de, jaise user ID ka hash. Risk kam hota hai, khatam nahi.', 'mix': 'Solution? ऐसी shard key चुनो जो load फैला दे, जैसे user ID का hash। Risk कम होता है, खत्म नहीं।', 'mix_c': 'सॉल्यूशन? ऐसी शार्ड की चुनो जो लोड फैला दे, जैसे यूज़र आई डी का हैश। रिस्क कम होता है, खत्म नहीं।'},
    {'title': 'Trade-off: Scatter-gather', 'caption': 'Par ek sender ki *saari chitthiyan*? Shard key nahi pata, toh har office se poochho, phir jodo. Ye *mehenga* hai.', 'mix': 'पर एक sender की सारी चिट्ठियाँ? Shard key नहीं पता, तो हर office से पूछो, फिर जोड़ो। ये महँगा है।', 'mix_c': 'पर एक सेंडर की सारी चिट्ठियाँ? शार्ड की नहीं पता, तो हर ऑफ़िस से पूछो, फिर जोड़ो। ये महँगा है।'},
    {'title': 'Interview mein bolo', 'caption': 'Interview mein bolo: data ko *shard key* se baanto. Achhi key, behtar load. Galat key, {hot shard} ka risk.', 'mix': 'Interview में बोलो: data को shard key से बाँटो। अच्छी key, बेहतर load। गलत key, hot shard का risk।', 'mix_c': 'इंटरव्यू में बोलो: डेटा को शार्ड की से बाँटो। अच्छी की, बेहतर लोड। गलत की, हॉट शार्ड का रिस्क।'},
    {'caption': '*Save* kar lo, interview se pehle kaam aayega. Aur {follow} karo, roz ek system design concept.', 'mix': 'Save कर लो, interview से पहले काम आएगा। और follow करो, रोज़ एक system design concept।', 'mix_c': 'सेव कर लो, इंटरव्यू से पहले काम आएगा। और फ़ॉलो करो, रोज़ एक सिस्टम डिज़ाइन कॉन्सेप्ट।'},
]

if __name__ == "__main__":   # python3 script.py mix|mix_c|caption  -> one line per voice file ("" if absent)
    import sys
    key = sys.argv[1] if len(sys.argv) > 1 else "mix"
    print("\n".join(s.get(key, "") .replace("\n", " ") for s in SCRIPT))
