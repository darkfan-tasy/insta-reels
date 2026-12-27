"""Reel 09 script — single source of truth for captions (Roman Hinglish) and voice text.
Short format (R08 rules: 8 lines, ~40 s, payoff in the first 1.5 s, share CTA). Pattern proven on Reel 01 (Load Balancer): 12 lines, one everyday analogy carried the whole way, ~60-70 s.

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
    # 1 HOOK — visual at frame 0: one DB box with a crowd of request arrows, it turns red + "APP DOWN". Then the title pops.
    {'caption': 'Ek hi *database*, lakhon users. Woh crash hua, toh {poori app band}! Fix: *DB Replication*.',
     'mix': 'एक ही database, लाखों users। वो crash हुआ, तो पूरी app बंद! Fix: DB Replication।',
     'mix_c': 'एक ही डेटाबेस, लाखों यूज़र्स। वो क्रैश हुआ, तो पूरी ऐप बंद! फ़िक्स: डीबी रेप्लिकेशन।'},
    # 2 — classroom: teacher at the board, three monitors each holding a photocopy of the notes.
    {'title': 'Replication', 'caption': 'Replication matlab data ki *copies*, alag servers pe. Jaise teacher ke notes ki photocopy {teen monitors ke paas}.',
     'mix': 'Replication मतलब data की copies, अलग servers पे। जैसे teacher के notes की photocopy तीन monitors के पास।',
     'mix_c': 'रेप्लिकेशन मतलब डेटा की कॉपीज़, अलग सर्वर्स पे। जैसे टीचर के नोट्स की फ़ोटोकॉपी तीन मॉनिटर्स के पास।'},
    # 3 — label swap: teacher -> PRIMARY (pen icon = writes), monitors -> REPLICAS (eye icon = reads); students' questions fan out to monitors.
    {'title': 'Primary + Replicas', 'caption': 'Notes sirf teacher likhta hai: *primary*, saare *writes*. Sawaal monitors se: *replicas*, {reads baant do}.',
     'mix': 'Notes सिर्फ़ teacher लिखता है: primary, सारे writes। सवाल monitors से: replicas, reads बाँट दो।',
     'mix_c': 'नोट्स सिर्फ़ टीचर लिखता है: प्राइमरी, सारे राइट्स। सवाल मॉनिटर्स से: रेप्लिकाज़, रीड्स बाँट दो।'},
    # 4 — teacher edits the notes; the photocopy to monitor 3 travels slowly; a student gets the old page (red "OLD").
    {'title': 'Problem: Lag', 'caption': 'Teacher ne notes badle, par photocopy der se pahunchi? Ye hai *replication lag*: replica se {purana data}.',
     'mix': 'Teacher ने notes बदले, पर photocopy देर से पहुँची? ये है replication lag: replica से पुराना data।',
     'mix_c': 'टीचर ने नोट्स बदले, पर फ़ोटोकॉपी देर से पहुँची? ये है रेप्लिकेशन लैग: रेप्लिका से पुराना डेटा।'},
    # 5 — two fixes side by side: "abhi likha? primary se padho" | "sync: wait for copy" with a slow-write clock.
    {'title': 'Fix', 'caption': 'Fix: jo abhi likha, woh *primary* se padho. Ya *sync replication*: copy hone tak wait, {par writes slow}.',
     'mix': 'Fix: जो अभी लिखा, वो primary से पढ़ो। या sync replication: copy होने तक wait, पर writes slow।',
     'mix_c': 'फ़िक्स: जो अभी लिखा, वो प्राइमरी से पढ़ो। या सिंक रेप्लिकेशन: कॉपी होने तक वेट, पर राइट्स स्लो।'},
    # 6 — teacher absent (primary goes grey/red), one monitor gets the pen + crown: promoted.
    {'title': 'Failover', 'caption': 'Teacher absent? Ek monitor teacher ban jaata hai. Replica ko primary banana = *failover*.',
     'mix': 'Teacher absent? एक monitor teacher बन जाता है। Replica को primary बनाना मतलब failover।',
     'mix_c': 'टीचर एब्सेंट? एक मॉनिटर टीचर बन जाता है। रेप्लिका को प्राइमरी बनाना मतलब फ़ेलओवर।'},
    # 7 — recap card (interview one-liner).
    {'title': 'Interview mein bolo', 'caption': 'Interview mein bolo: writes *primary* pe, reads *replicas* pe. Lag ka dhyaan, aur crash pe {failover}.',
     'mix': 'Interview में बोलो: writes primary पे, reads replicas पे। Lag का ध्यान, और crash पे failover।',
     'mix_c': 'इंटरव्यू में बोलो: राइट्स प्राइमरी पे, रीड्स रेप्लिकाज़ पे। लैग का ध्यान, और क्रैश पे फ़ेलओवर।'},
    # 8 CTA — share first (test from the R07/R08 change list), then follow + next topic.
    {'caption': 'Ye reel us dost ko *bhejo* jiska interview aa raha hai. Aur {follow} karo, agla: *API Gateway*.',
     'mix': 'ये reel उस दोस्त को भेजो जिसका interview आ रहा है। और follow करो, अगला: API Gateway।',
     'mix_c': 'ये रील उस दोस्त को भेजो जिसका इंटरव्यू आ रहा है। और फ़ॉलो करो, अगला: एपीआई गेटवे।'},
]

if __name__ == "__main__":   # python3 script.py mix|mix_c|caption  -> one line per voice file ("" if absent)
    import sys
    key = sys.argv[1] if len(sys.argv) > 1 else "mix"
    print("\n".join(s.get(key, "") .replace("\n", " ") for s in SCRIPT))
