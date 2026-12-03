"""Reel 06 script — single source of truth for captions (Roman Hinglish) and voice text.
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
    {'caption': 'OTP teen baar galat, aur app bolta hai: *Try again after 30 seconds*. Aisa kyun?', 'mix': 'OTP तीन बार गलत, और app बोलता है: Try again after thirty seconds। ऐसा क्यों?', 'mix_c': 'ओ टी पी तीन बार गलत, और ऐप बोलता है: ट्राई अगेन आफ़्टर थर्टी सेकंड्स। ऐसा क्यों?'},
    {'title': 'Rate Limiting', 'caption': 'Yeh hai *Rate Limiting*. Jaise office canteen: har banda limited coupon, warna ek hi saare samose le jaaye.', 'mix': 'ये है Rate Limiting। जैसे office canteen: हर बंदा limited coupon, वरना एक ही सारे समोसे ले जाए।', 'mix_c': 'ये है रेट लिमिटिंग। जैसे ऑफ़िस कैंटीन: हर बंदा लिमिटेड कूपन, वरना एक ही सारे समोसे ले जाए।'},
    {'title': 'Kyun zaroori?', 'caption': 'Server pe bhi bots ya attack *hazaaron requests* bhejein, toh baaki sabke liye server slow ya down.', 'mix': 'Server पे भी bots या attack हज़ारों requests भेजें, तो बाकी सबके लिए server slow या down।', 'mix_c': 'सर्वर पे भी बॉट्स या अटैक हज़ारों रिक्वेस्ट्स भेजें, तो बाकी सबके लिए सर्वर स्लो या डाउन।'},
    {'title': 'Fixed Window', 'caption': 'Pehla tareeka: *Fixed Window*. Har ghante 5 coupon. Ghanta badla, counter phir zero.', 'mix': 'पहला तरीका: Fixed Window। हर घंटे पाँच coupon। घंटा बदला, counter फिर zero।', 'mix_c': 'पहला तरीका: फ़िक्स्ड विंडो। हर घंटे पाँच कूपन। घंटा बदला, काउंटर फिर ज़ीरो।'},
    {'title': 'Problem: Boundary burst', 'caption': 'Problem: ghante ke last minute mein 5, agle ke first minute mein phir 5. *Do minute mein 10!*', 'mix': 'Problem: घंटे के last minute में पाँच, अगले के first minute में फिर पाँच। दो minute में दस!', 'mix_c': 'प्रॉब्लम: घंटे के लास्ट मिनट में पाँच, अगले के फ़र्स्ट मिनट में फिर पाँच। दो मिनट में दस!'},
    {'title': 'Solution: Sliding Window', 'caption': 'Solution: *Sliding Window*. Ghadi ka ghanta nahi, har baar {pichhle 60 minute} ginte hain.', 'mix': 'Solution: Sliding Window। घड़ी का घंटा नहीं, हर बार पिछले साठ minute गिनते हैं।', 'mix_c': 'सॉल्यूशन: स्लाइडिंग विंडो। घड़ी का घंटा नहीं, हर बार पिछले साठ मिनट गिनते हैं।'},
    {'title': 'Token Bucket', 'caption': 'Sabse popular: *Token Bucket*. Har bande ka coupon box, max 5, aur har 12 minute ek naya coupon.', 'mix': 'सबसे popular: Token Bucket। हर बंदे का coupon box, max पाँच, और हर बारह minute एक नया coupon।', 'mix_c': 'सबसे पॉपुलर: टोकन बकेट। हर बंदे का कूपन बॉक्स, मैक्स पाँच, और हर बारह मिनट एक नया कूपन।'},
    {'title': 'Burst allowed', 'caption': 'Bhookh lagi? 5 ek saath le lo, *burst allowed*. Par box dheere bharta hai, toh {average capped}.', 'mix': 'भूख लगी? पाँच एक साथ ले लो, burst allowed। पर box धीरे भरता है, तो average capped।', 'mix_c': 'भूख लगी? पाँच एक साथ ले लो, बर्स्ट अलाउड। पर बॉक्स धीरे भरता है, तो एवरेज कैप्ड।'},
    {'title': 'Box khaali [[arrow]] 429', 'caption': 'Box khaali? Server bolta hai *429 Too Many Requests*, aur *Retry-After*: kitni der baad aana.', 'mix': 'Box खाली? Server बोलता है four twenty-nine, Too Many Requests, और Retry-After: कितनी देर बाद आना।', 'mix_c': 'बॉक्स खाली? सर्वर बोलता है फ़ोर ट्वेंटी नाइन, टू मेनी रिक्वेस्ट्स, और रिट्राई आफ़्टर: कितनी देर बाद आना।'},
    {'title': 'Kahan rehta hai?', 'caption': 'Yeh box rehta hai *API Gateway* pe: har user ya IP address ka counter, *Redis* mein, sab servers ke liye ek.', 'mix': 'ये box रहता है API Gateway पे: हर user या IP address का counter, Redis में, सब servers के लिए एक।', 'mix_c': 'ये बॉक्स रहता है ए पी आई गेटवे पे: हर यूज़र या आई पी एड्रेस का काउंटर, रेडिस में, सब सर्वर्स के लिए एक।'},
    {'title': 'Interview mein bolo', 'caption': 'Interview mein bolo: har user ki requests time window mein cap. *Token bucket* burst deta hai, limit cross toh {429}.', 'mix': 'Interview में बोलो: हर user की requests time window में cap। Token bucket burst देता है, limit cross तो four twenty-nine।', 'mix_c': 'इंटरव्यू में बोलो: हर यूज़र की रिक्वेस्ट्स टाइम विंडो में कैप। टोकन बकेट बर्स्ट देता है, लिमिट क्रॉस तो फ़ोर ट्वेंटी नाइन।'},
    {'caption': '*Save* kar lo, interview se pehle kaam aayega. Aur {follow} karo, roz ek system design concept.', 'mix': 'Save कर लो, interview से पहले काम आएगा। और follow करो, रोज़ एक system design concept।', 'mix_c': 'सेव कर लो, इंटरव्यू से पहले काम आएगा। और फ़ॉलो करो, रोज़ एक सिस्टम डिज़ाइन कॉन्सेप्ट।'},
]

if __name__ == "__main__":   # python3 script.py mix|mix_c|caption  -> one line per voice file ("" if absent)
    import sys
    key = sys.argv[1] if len(sys.argv) > 1 else "mix"
    print("\n".join(s.get(key, "") .replace("\n", " ") for s in SCRIPT))
