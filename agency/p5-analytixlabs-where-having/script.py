"""ExplainFrame Studio — P5, personalised reel for AnalytixLabs (@analytixlabs, 6.5K, data science/analytics courses since 2011).
Sent privately to them only, never posted. ~28 s, Hinglish (their learners are Indian job-seekers). caption = exactly what the voice says.
LOOK (from analytixlabs.co.in): dark navy #09263F, cyan #07B3E7, mint #1DE5B5 accents, pale blue-grey #C9D5E3. "AnalytixLabs" plain-text
wordmark. Visual idea: a small orders table; rows fade out for WHERE, then grouped bars for HAVING. SQL shown in a code card.
Markup: *accent*, {green}. "v" = visual note (not spoken)."""
BRAND = {"name": "AnalytixLabs", "handle": "@analytixlabs"}
VOICE = {"id": "2BsEFcU7jUhLaUwV4h7l",  # Manav (Hinglish, calm), as S4
         "lang": "hi", "tags": ["[curious]", "[clearly]", "[clearly]", "[confident]", "[confident]", "[warmly]"]}
LINES = [
    {"caption": "SQL interview ka favourite sawaal: *WHERE* aur *HAVING* mein farak kya hai?", "v": "interviewer chat bubble, two chips WHERE / HAVING"},
    {"caption": "WHERE rows ko filter karta hai — grouping se *pehle*.", "v": "orders table (city, amount); some rows fade out"},
    {"caption": "HAVING groups ko filter karta hai — GROUP BY ke *baad*.", "v": "rows collapse into city groups with counts"},
    {"caption": "Sirf Delhi ke orders chahiye? WHERE city = 'Delhi'.", "v": "code card types the query, only Delhi rows stay"},
    {"caption": "Sirf woh cities jinke sau se zyada orders hain? HAVING COUNT(∗) > 100.", "v": "grouped bars, a line at 100, bars below fade"},
    {"caption": "Data analytics seekhna hai? Follow {AnalytixLabs}.", "v": "CTA: navy flood, wordmark, @analytixlabs, FOLLOW"},
]
