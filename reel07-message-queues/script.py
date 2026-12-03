"""Reel 07 script — single source of truth for captions (Roman Hinglish) and voice text.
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
    {'caption': 'Order button dabaya, aur app 5 second atka raha. Kyunki server *email, SMS, invoice* bhejke hi jawab de raha tha!', 'mix': 'Order button दबाया, और app पाँच second अटका रहा। क्योंकि server email, SMS, invoice भेजके ही जवाब दे रहा था!', 'mix_c': 'ऑर्डर बटन दबाया, और ऐप पाँच सेकंड अटका रहा। क्योंकि सर्वर ईमेल, एस एम एस, इनवॉइस भेजके ही जवाब दे रहा था!'},
    {'title': 'Message Queue', 'caption': 'Fix: *Message Queue*. Restaurant socho: waiter parchi kitchen counter pe line mein lagata hai, aur aage badh jaata hai.', 'mix': 'Fix: Message Queue। Restaurant सोचो: waiter पर्ची kitchen counter पे line में लगाता है, और आगे बढ़ जाता है।', 'mix_c': 'फ़िक्स: मैसेज क्यू। रेस्टोरेंट सोचो: वेटर पर्ची किचन काउंटर पे लाइन में लगाता है, और आगे बढ़ जाता है।'},
    {'title': 'Wait nahi', 'caption': 'Chef free hote hi agli parchi uthata hai. Waiter ko wait nahi, aur app ko bhi nahi: {order turant confirm}!', 'mix': 'Chef free होते ही अगली पर्ची उठाता है। Waiter को wait नहीं, और app को भी नहीं: order तुरंत confirm!', 'mix_c': 'शेफ़ फ़्री होते ही अगली पर्ची उठाता है। वेटर को वेट नहीं, और ऐप को भी नहीं: ऑर्डर तुरंत कन्फ़र्म!'},
    {'title': 'Restaurant [[arrow]] System', 'caption': 'System mein: waiter hai *producer*, parchi hai *message*, parchiyon ki line hai *queue*, aur chef hai *consumer*.', 'mix': 'System में: waiter है producer, पर्ची है message, पर्चियों की line है queue, और chef है consumer।', 'mix_c': 'सिस्टम में: वेटर है प्रोड्यूसर, पर्ची है मैसेज, पर्चियों की लाइन है क्यू, और शेफ़ है कंज़्यूमर।'},
    {'title': 'Faayda: Rush buffer', 'caption': 'Lunch rush mein 100 parchiyaan aayein? Line lambi hoti hai, par kitchen pe {ek saath load nahi} padta.', 'mix': 'Lunch rush में सौ पर्चियाँ आएँ? Line लंबी होती है, पर kitchen पे एक साथ load नहीं पड़ता।', 'mix_c': 'लंच रश में सौ पर्चियाँ आएँ? लाइन लंबी होती है, पर किचन पे एक साथ लोड नहीं पड़ता।'},
    {'title': 'Faayda: Scale out', 'caption': 'Parchiyaan zyada? Aur chef lagao. Har order alag ban sakta hai, toh *consumers* badhao, {kaam baant lo}.', 'mix': 'पर्चियाँ ज़्यादा? और chef लगाओ। हर order अलग बन सकता है, तो consumers बढ़ाओ, काम बाँट लो।', 'mix_c': 'पर्चियाँ ज़्यादा? और शेफ़ लगाओ। हर ऑर्डर अलग बन सकता है, तो कंज़्यूमर्स बढ़ाओ, काम बाँट लो।'},
    {'title': 'Problem: Chef chala gaya', 'caption': 'Par chef order *beech mein chhodke* chala gaya toh? Order gayab?', 'mix': 'पर chef order बीच में छोड़के चला गया तो? Order गायब?', 'mix_c': 'पर शेफ़ ऑर्डर बीच में छोड़के चला गया तो? ऑर्डर ग़ायब?'},
    {'title': 'Solution: Acknowledgement', 'caption': 'Solution: *Acknowledgement*. Chef "ho gaya" bole tabhi order done. Chef gaya, toh order {wapas line mein}.', 'mix': 'Solution: Acknowledgement। Chef "हो गया" बोले तभी order done। Chef गया, तो order वापस line में।', 'mix_c': 'सॉल्यूशन: एक्नॉलेजमेंट। शेफ़ "हो गया" बोले तभी ऑर्डर डन। शेफ़ गया, तो ऑर्डर वापस लाइन में।'},
    {'title': 'Side-effect: Duplicate', 'caption': 'Side-effect: ek order *do baar* ban sakta hai. Isliye order ID check karo: pehle bana hai toh skip. Yahi {idempotent}.', 'mix': 'Side-effect: एक order दो बार बन सकता है। इसलिए order ID check करो: पहले बना है तो skip। यही idempotent।', 'mix_c': 'साइड इफ़ेक्ट: एक ऑर्डर दो बार बन सकता है। इसलिए ऑर्डर आई डी चेक करो: पहले बना है तो स्किप। यही आइडेमपोटेंट।'},
    {'title': 'Tools', 'caption': 'Tools: *RabbitMQ* har message pe ack leta hai. *Kafka* messages log mein rakhta hai, consumer apni jagah yaad rakhta hai.', 'mix': 'Tools: RabbitMQ हर message पे ack लेता है। Kafka messages log में रखता है, consumer अपनी जगह याद रखता है।', 'mix_c': 'टूल्स: रैबिट एम क्यू हर मैसेज पे ऐक लेता है। काफ़्का मैसेजेस लॉग में रखता है, कंज़्यूमर अपनी जगह याद रखता है।'},
    {'title': 'Interview mein bolo', 'caption': 'Interview mein bolo: queue = *decouple* + *rush buffer*. Ack se order safe, unique ID se {duplicate skip}.', 'mix': 'Interview में बोलो: queue मतलब decouple और rush buffer। Ack से order safe, unique ID से duplicate skip।', 'mix_c': 'इंटरव्यू में बोलो: क्यू मतलब डीकपल और रश बफ़र। ऐक से ऑर्डर सेफ़, यूनीक आई डी से डुप्लिकेट स्किप।'},
    {'caption': '*Save* kar lo, interview se pehle kaam aayega. Aur {follow} karo, roz ek system design concept.', 'mix': 'Save कर लो, interview से पहले काम आएगा। और follow करो, रोज़ एक system design concept।', 'mix_c': 'सेव कर लो, इंटरव्यू से पहले काम आएगा। और फ़ॉलो करो, रोज़ एक सिस्टम डिज़ाइन कॉन्सेप्ट।'},
]

if __name__ == "__main__":   # python3 script.py mix|mix_c|caption  -> one line per voice file ("" if absent)
    import sys
    key = sys.argv[1] if len(sys.argv) > 1 else "mix"
    print("\n".join(s.get(key, "") .replace("\n", " ") for s in SCRIPT))
