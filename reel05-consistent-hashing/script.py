"""Reel 05 script — single source of truth for captions (Roman Hinglish) and voice text.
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
    {'caption': 'Ek server add kiya, aur cache ka *bada hissa* miss hone laga! Isse bachata hai {Consistent Hashing}.', 'mix': 'एक server add किया, और cache का बड़ा हिस्सा miss होने लगा! इससे बचाता है Consistent Hashing।', 'mix_c': 'एक सर्वर ऐड किया, और कैश का बड़ा हिस्सा मिस होने लगा! इससे बचाता है कंसिस्टेंट हैशिंग।'},
    {'title': 'Purana tareeka: hash % N', 'caption': 'Purana tareeka: letter ka office *hash % 3* se tay hota hai. Ab chautha office khula, formula bana % 4.', 'mix': 'पुराना तरीका: letter का office hash mod तीन से तय होता है। अब चौथा office खुला, formula बना mod चार।', 'mix_c': 'पुराना तरीका: लेटर का ऑफ़िस हैश मॉड तीन से तय होता है। अब चौथा ऑफ़िस खुला, फ़ॉर्मूला बना मॉड चार।'},
    {'title': 'Problem: Sab hil gaya', 'caption': 'Result? Lagbhag *teen-chauthai* letters ka office badal gaya. Itna data shift, cache bekaar.', 'mix': 'Result? लगभग तीन-चौथाई letters का office बदल गया। इतना data shift, cache बेकार।', 'mix_c': 'रिज़ल्ट? लगभग तीन चौथाई लेटर्स का ऑफ़िस बदल गया। इतना डेटा शिफ़्ट, कैश बेकार।'},
    {'title': 'Ring Road', 'caption': 'Isliye *Ring Road* banao. Hash tay karta hai ki har office aur har letter ring pe kahan baithega.', 'mix': 'इसलिए Ring Road बनाओ। Hash तय करता है कि हर office और हर letter ring पे कहाँ बैठेगा।', 'mix_c': 'इसलिए रिंग रोड बनाओ। हैश तय करता है कि हर ऑफ़िस और हर लेटर रिंग पे कहाँ बैठेगा।'},
    {'title': 'Ring [[arrow]] System', 'caption': 'System mein, ring hai *hash space*, office hai *server*, aur letter hai *key*.', 'mix': 'System में, ring है hash space, office है server, और letter है key।', 'mix_c': 'सिस्टम में, रिंग है हैश स्पेस, ऑफ़िस है सर्वर, और लेटर है की।'},
    {'title': 'Clockwise', 'caption': 'Letter apni jagah se *clockwise* chalta hai. Jo pehla office mile, wahi uska office.', 'mix': 'Letter अपनी जगह से clockwise चलता है। जो पहला office मिले, वही उसका office।', 'mix_c': 'लेटर अपनी जगह से क्लॉकवाइज़ चलता है। जो पहला ऑफ़िस मिले, वही उसका ऑफ़िस।'},
    {'title': 'Naya office', 'caption': 'Naya office khula? Sirf ek hisse ke letters *agle office* se naye pe aate hain. Baaki {wahin ke wahin}.', 'mix': 'नया office खुला? सिर्फ़ एक हिस्से के letters अगले office से नए पे आते हैं। बाकी वहीं के वहीं।', 'mix_c': 'नया ऑफ़िस खुला? सिर्फ़ एक हिस्से के लेटर्स अगले ऑफ़िस से नए पे आते हैं। बाकी वहीं के वहीं।'},
    {'title': 'Sirf ek hissa', 'caption': 'Office khule ya band ho, sirf *wahi hissa* move hota hai. Poora data nahi hilta.', 'mix': 'Office खुले या बंद हो, सिर्फ़ वही हिस्सा move होता है। पूरा data नहीं हिलता।', 'mix_c': 'ऑफ़िस खुले या बंद हो, सिर्फ़ वही हिस्सा मूव होता है। पूरा डेटा नहीं हिलता।'},
    {'title': 'Problem: Load ka jhol', 'caption': 'Par ring pe sirf 3 office? Kisi ek pe *bahut zyada* letters aa sakte hain, doosre pe bahut kam.', 'mix': 'पर ring पे सिर्फ़ तीन office? किसी एक पे बहुत ज़्यादा letters आ सकते हैं, दूसरे पे बहुत कम।', 'mix_c': 'पर रिंग पे सिर्फ़ तीन ऑफ़िस? किसी एक पे बहुत ज़्यादा लेटर्स आ सकते हैं, दूसरे पे बहुत कम।'},
    {'title': 'Solution: Virtual nodes', 'caption': 'Solution: *virtual nodes*. Ek hi office ring pe kai jagah baithta hai. Load {zyada barabar}, perfect nahi.', 'mix': 'Solution: virtual nodes। एक ही office ring पे कई जगह बैठता है। Load ज़्यादा बराबर, perfect नहीं।', 'mix_c': 'सॉल्यूशन: वर्चुअल नोड्स। एक ही ऑफ़िस रिंग पे कई जगह बैठता है। लोड ज़्यादा बराबर, परफ़ेक्ट नहीं।'},
    {'title': 'Interview mein bolo', 'caption': 'Interview mein bolo: key clockwise next server pe. Server badle, *kam keys* move. {Virtual nodes} se balance.', 'mix': 'Interview में बोलो: key clockwise next server पे। Server बदले, कम keys move। Virtual nodes से balance।', 'mix_c': 'इंटरव्यू में बोलो: की क्लॉकवाइज़ नेक्स्ट सर्वर पे। सर्वर बदले, कम कीज़ मूव। वर्चुअल नोड्स से बैलेंस।'},
    {'caption': '*Save* kar lo, interview se pehle kaam aayega. Aur {follow} karo, roz ek system design concept.', 'mix': 'Save कर लो, interview से पहले काम आएगा। और follow करो, रोज़ एक system design concept।', 'mix_c': 'सेव कर लो, इंटरव्यू से पहले काम आएगा। और फ़ॉलो करो, रोज़ एक सिस्टम डिज़ाइन कॉन्सेप्ट।'},
]

if __name__ == "__main__":   # python3 script.py mix|mix_c|caption  -> one line per voice file ("" if absent)
    import sys
    key = sys.argv[1] if len(sys.argv) > 1 else "mix"
    print("\n".join(s.get(key, "") .replace("\n", " ") for s in SCRIPT))
