"""ExplainFrame Studio — portfolio sample S5 (CONCEPT SAMPLE, made-up brand "BolEnglish", spoken English).
"'I am having a car' — 3 common English mistakes". Hinglish. Style: chat bubbles (a WhatsApp-like chat with a teacher, own design).
caption = exactly what the voice says. Markup: *accent*, {green}. "v" = visual note (not spoken)."""
BRAND = {"name": "BolEnglish", "handle": "@bolenglish"}
VOICE = {"id": "m8ysB8KEJV5BeYQnOtWN",  # Noor - Expressive, Sassy and Humoristic (library, Indian) — tried at voice step
         "lang": "hi", "tags": ["[playful]", "[clearly]", "[warmly]", "[playful]", "[clearly]", "[confident]", "[warmly]"]}
LINES = [
    {"caption": "'I am having a car' — galat hai! Aur hum ye roz bolte hain.",
     "v": "chat: student sends 'I am having a car 🚗'; teacher bubble: ❌"},
    {"caption": "Jab 'have' ka matlab 'paas hona' ho, toh -ing nahi lagta. Sahi hai: 'I have a car.'",
     "v": "strike 'am having' -> 'have', green ✓ bubble"},
    {"caption": "Haan, 'I am having lunch' bilkul sahi hai — wahan have ka matlab hai khaana.",
     "v": "side note bubble 🍛 'having lunch ✓ (= eating)'"},
    {"caption": "Mistake two: 'Myself Rahul.' Sahi hai: 'I am Rahul' ya 'My name is Rahul.'",
     "v": "student: 'Myself Rahul 👋' -> ❌; teacher's two ✓ options"},
    {"caption": "Mistake three: 'I am agree.' Agree khud verb hai — bas bolo, 'I agree.'",
     "v": "'I am agree' -> 'am' flicks away -> 'I agree ✓'"},
    {"caption": "Teeno yaad rakho: I have a car. I am Rahul. I agree.",
     "v": "recap card with the three correct lines, ticks pop"},
    {"caption": "Roz ek galti theek karo — {follow karo BolEnglish.}",
     "v": "CTA: BolEnglish wordmark, 'Roz 1 galti, roz better' , FOLLOW"},
]
