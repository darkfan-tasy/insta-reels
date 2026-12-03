"""Reel 01 script — single source of truth for captions (Roman Hinglish) and voice (Devanagari / Roman).

Each line = one voice file voNN.wav. Captions must say exactly what the voice says.
"hi" = Devanagari (Piper / Lekha), "en" = Roman (Rishi), "mix" = code-mixed Devanagari + English (Parler "Aman", the chosen voice).
Caption markup: *cyan*  {green = success}  [[arrow]] [[check]]
"""

SCRIPT = [
    {   # 1 hook
        "caption": "Interviewer ne pucha, *load balancer* kya hai? Aur tum atak gaye. Ek minute do, poora samjha deta hoon.",
        "hi": "इंटरव्यूअर ने पूछा, लोड बैलेंसर क्या है? और तुम अटक गए। एक मिनट दो, पूरा समझा देता हूँ।",
        "en": "Interviewer ne pucha, load balancer kya hai? Aur tum atak gaye. Ek minute do, poora samjha deta hoon.",
        "mix": "Interviewer ने पूछा, load balancer क्या है? और तुम अटक गए। एक minute दो, पूरा समझा देता हूँ।",
    },
    {   # 2 one cashier
        "title": "Ek bank, ek cashier",
        "caption": "Socho ek *bank* hai, aur sirf *ek cashier*. Customer badhte gaye, line lambi hoti gayi.",
        "hi": "सोचो एक बैंक है, और सिर्फ़ एक कैशियर। कस्टमर बढ़ते गए, लाइन लंबी होती गई।",
        "en": "Socho ek bank hai, aur sirf ek cashier. Customer badhte gaye, line lambi hoti gayi.",
        "mix": "सोचो एक bank है, और सिर्फ़ एक cashier। Customer बढ़ते गए, line लंबी होती गई।",
    },
    {   # 3 more cashiers
        "title": "Counters badha diye…",
        "caption": "Bank ne *teen aur cashier* rakh liye. Par ab customer, *kis counter* pe jaaye?",
        "hi": "बैंक ने तीन और कैशियर रख लिए। पर अब कस्टमर, किस काउंटर पे जाए?",
        "en": "Bank ne teen aur cashier rakh liye. Par ab customer, kis counter pe jaaye?",
        "mix": "Bank ने तीन और cashier रख लिए। पर अब customer, किस counter पे जाए?",
    },
    {   # 4 guard
        "title": "Guard = Load Balancer",
        "caption": "Gate pe ek *guard* khada hai, jo har customer ko *sahi counter* pe bhejta hai. Yahi hai {Load Balancer}.",
        "hi": "गेट पे एक गार्ड खड़ा है, जो हर कस्टमर को सही काउंटर पे भेजता है। यही है लोड बैलेंसर।",
        "en": "Gate pe ek guard khada hai, jo har customer ko sahi counter pe bhejta hai. Yahi hai load balancer.",
        "mix": "Gate पे एक guard खड़ा है, जो हर customer को सही counter पे भेजता है। यही है load balancer।",
    },
    {   # 5 mapping
        "title": "Bank [[arrow]] Website",
        "caption": "Website mein, cashier hain *servers*, customer hain *requests*, aur guard hai *load balancer*.",
        "hi": "वेबसाइट में, कैशियर हैं सर्वर, कस्टमर हैं रिक्वेस्ट, और गार्ड है लोड बैलेंसर।",
        "en": "Website mein, cashier hain servers, customer hain requests, aur guard hai load balancer.",
        "mix": "वेबसाइट में, कैशियर हैं सर्वर्स, कस्टमर हैं रिक्वेस्ट्स, और गार्ड है लोड बैलन्सर।",
    },
    {   # 6 round robin
        "title": "1 · Round Robin",
        "caption": "Pehla tareeka, *Round Robin*. Ek, do, teen, chaar, phir se ek. Sabko *baari baari* se.",
        "hi": "पहला तरीका, राउंड रॉबिन। एक, दो, तीन, चार, फिर से एक। सबको बारी बारी से।",
        "en": "Pehla tareeka, round robin. Ek, do, teen, chaar, phir se ek. Sabko baari baari se.",
        "mix": "पहला तरीका, राउंड रॉबिन। एक, दो, तीन, चार, फिर से एक। सबको बारी बारी से।",
    },
    {   # 7 least connections
        "title": "2 · Least Connections",
        "caption": "Par kisi counter pe lamba kaam chal raha ho to? *Least Connections*. Jiske paas *sabse kam* log, usse bhejo.",
        "hi": "पर किसी काउंटर पे लंबा काम चल रहा हो तो? लीस्ट कनेक्शन्स। जिसके पास सबसे कम लोग, उसे भेजो।",
        "en": "Par kisi counter pe lamba kaam chal raha ho to? Least connections. Jiske paas sabse kam log, usse bhejo.",
        "mix": "पर किसी counter पे लंबा काम चल रहा हो तो? Least connections। जिसके पास सबसे कम लोग, उसे भेजो।",
    },
    {   # 8 health check
        "title": "Health Check",
        "caption": "Ek server *down* ho gaya? Guard har kuch second mein check karta hai. Isse kehte hain {health check}. Down server *skip*.",
        "hi": "एक सर्वर डाउन हो गया? गार्ड हर कुछ सेकंड में चेक करता है। इसे कहते हैं हेल्थ चेक। डाउन सर्वर स्किप।",
        "en": "Ek server down ho gaya? Guard har kuch second mein check karta hai. Isse kehte hain health check. Down server skip.",
        "mix": "एक सर्वर डाउन हो गया? गार्ड हर कुछ सेकंड में चेक करता है। इसे कहते हैं हेल्थ चेक। डाउन सर्वर स्किप।",
    },
    {   # 9 sticky session
        "title": "Sticky Session",
        "caption": "Kabhi user ka session *ek hi server* pe chahiye. Tab guard usse wahin bhejta hai. Isse kehte hain *sticky session*.",
        "hi": "कभी यूज़र का सेशन एक ही सर्वर पे चाहिए। तब गार्ड उसे वहीं भेजता है। इसे कहते हैं स्टिकी सेशन।",
        "en": "Kabhi user ka session ek hi server pe chahiye. Tab guard usse wahin bhejta hai. Isse kehte hain sticky session.",
        "mix": "कभी यूज़र का सेशन एक ही सर्वर पे चाहिए। तब गार्ड उसे वहीं भेजता है। इसे कहते हैं स्टिकी सेशन।",
    },
    {   # 10 single point of failure
        "title": "Guard hi gir gaya?",
        "caption": "Aur agar *guard hi gir gaya*? Isliye do load balancers rakhte hain, ek *active*, ek *standby*.",
        "hi": "और अगर गार्ड ही गिर गया? इसलिए दो लोड बैलेंसर रखते हैं, एक एक्टिव, एक स्टैंडबाय।",
        "en": "Aur agar guard hi gir gaya? Isliye do load balancers rakhte hain, ek active, ek standby.",
        "mix": "और अगर गार्ड ही गिर गया? इसलिए दो लोड बैलन्सर्स रखते हैं, एक ऐक्टिव, एक स्टैंडबाय।",
    },
    {   # 11 interview recap
        "title": "Interview mein bolo",
        "caption": "Interview mein bolo, load balancer *traffic baant-ta* hai, *down servers hataata* hai, aur system ko {scale} karta hai.",
        "hi": "इंटरव्यू में बोलो, लोड बैलेंसर ट्रैफ़िक बाँटता है, डाउन सर्वर हटाता है, और सिस्टम को स्केल करता है।",
        "en": "Interview mein bolo, load balancer traffic baant-ta hai, down servers hataata hai, aur system ko scale karta hai.",
        "mix": "Interview में बोलो, load balancer traffic बाँटता है, down servers हटाता है, और system को scale करता है।",
    },
    {   # 12 CTA
        "caption": "*Save* kar lo, interview se pehle kaam aayega. Aur {follow} karo, roz ek system design concept.",
        "hi": "सेव कर लो, इंटरव्यू से पहले काम आएगा। और फ़ॉलो करो, रोज़ एक सिस्टम डिज़ाइन कॉन्सेप्ट।",
        "en": "Save kar lo, interview se pehle kaam aayega. Aur follow karo, roz ek system design concept.",
        "mix": "सेव कर लो, इंटरव्यू से पहले काम आएगा। और फ़ॉलो करो, रोज़ एक सिस्टम डिज़ाइन कॉन्सेप्ट।",
    },
]

if __name__ == "__main__":   # dump plain scripts for TTS tools: python3 script.py hi|en
    import sys
    key = sys.argv[1] if len(sys.argv) > 1 else "hi"
    print("\n".join(s[key] for s in SCRIPT))
