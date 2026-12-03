#!/usr/bin/env python3
"""Automatic pronunciation check for voice takes (PLAYBOOK step 4c). Run inside a reel folder.

  python3 ../template/asr_check.py transcribe   # Whisper transcribes every take (cached; cloud: plain python3, CPU)
  python3 ../template/asr_check.py analyze      # anywhere: score takes, pick, flag
  (Legacy Mac: ../voice-tests/.venv-parler/bin/python ../template/asr_check.py transcribe)

How it works: Whisper (openai/whisper-large-v3-turbo, Hindi mode) hears each take WITHOUT seeing the script.
Every English word in the line's `mix` text (the words Parler may mangle) must come back in the transcript —
in Roman or Devanagari — matched on a coarse sound skeleton. Spaced capitals ("C P") are acronyms and must
come back as letter names (सी पी / CP). A take PASSES when all its tech words are heard and the whole line is
close to the script. Picks: passing takes first, then review_voice.py measurements (pitch/pace) as a tie-break.
Lines where no take passes are FLAGGED for a human ear.

Limits: Whisper is forgiving (it can "hear" a slightly off word as right), so it catches clearly wrong words,
not mild accents. Calibrate against your ear on the first reels.
Writes out/review/asr.json (transcripts) and out/review/asr.txt (report + PICKS line).
"""
import difflib, json, pathlib, re, sys, unicodedata

REEL = pathlib.Path.cwd()
TAKES = REEL / "voice/aman-energetic/takes"
OUT = REEL / "out/review"
MODEL = "openai/whisper-large-v3-turbo"

# ───────────── sound skeleton: Roman and Devanagari to the same coarse consonant string ─────────────
DEV = {"क": "k", "ख": "k", "ग": "g", "घ": "g", "ङ": "n", "च": "č", "छ": "č", "ज": "j", "झ": "j", "ञ": "n",
       "ट": "t", "ठ": "t", "ड": "d", "ढ": "d", "ण": "n", "त": "t", "थ": "t", "द": "d", "ध": "d", "न": "n",
       "प": "p", "फ": "f", "ब": "b", "भ": "b", "म": "m", "य": "y", "र": "r", "ल": "l", "व": "v", "श": "s",
       "ष": "s", "स": "s", "ह": "h", "ं": "n", "ँ": "n", "ः": "h", "ड़": "r", "ढ़": "r", "क़": "k", "ख़": "k",
       "ग़": "g", "ज़": "j", "फ़": "f", "ऋ": "r", "ृ": "r"}
LETTER = {"A": "ए", "B": "बी", "C": "सी", "D": "डी", "E": "ई", "F": "एफ", "G": "जी", "H": "एच", "I": "आई", "J": "जे",
          "K": "के", "L": "एल", "M": "एम", "N": "एन", "O": "ओ", "P": "पी", "Q": "क्यू", "R": "आर", "S": "एस",
          "T": "टी", "U": "यू", "V": "वी", "W": "डब्ल्यू", "X": "एक्स", "Y": "वाई", "Z": "ज़ेड"}


def skel(s):
    s = unicodedata.normalize("NFC", s)
    out = []
    for ch in s:
        if ch in DEV:
            out.append(DEV[ch]); continue
        c = ch.lower()
        if "a" <= c <= "z":
            out.append(c)
        elif c == "č":
            out.append(c)
    r = "".join(out)
    for a, b in (("ow", "o"), ("aw", "a"), ("ew", "u"), ("ign", "in"), ("esi", "ezi"), ("ch", "č"), ("sh", "s"), ("th", "t"), ("ph", "f"), ("ck", "k"), ("q", "k"), ("x", "ks"), ("w", "v"),
                 ("z", "j"), ("ce", "se"), ("ci", "si"), ("cy", "sy")):
        r = r.replace(a, b)
    r = r.replace("c", "k")                                   # remaining Roman c is hard (soft ones became s)
    r = re.sub(r"[aeiouy]", "", r)                            # vowels are too unstable across scripts
    r = re.sub(r"h", "", r)                                   # aspiration
    r = r.replace("č", "s")                                   # ch/sh blur across Hinglish spellings (cache = कैश)
    return re.sub(r"(.)\1+", r"\1", r)                        # collapse doubles


def norm(s):
    return re.sub(r"[\s.,।!?:;\"'“”‘’\-–—()]", "", unicodedata.normalize("NFC", s).lower())


def tech_terms(mix):
    """English tokens in the mix text; consecutive single capitals form one acronym."""
    toks = re.findall(r"[A-Za-z][A-Za-z'-]*", mix)
    terms, acr = [], []
    for t in toks + [""]:
        if len(t) == 1 and t.isupper():
            acr.append(t); continue
        if acr:
            terms.append(("acr", acr)); acr = []
        if t:
            terms.append(("word", t))
    return terms


def heard(term, transcript):
    kind, v = term
    if kind == "acr":
        if len(v) == 1:                                       # lone letter ("C, consistency") — too weak to test
            return True, "skip"
        forms = {"".join(v).lower(), "".join(LETTER[x] for x in v), " ".join(LETTER[x] for x in v)}
        n = norm(transcript)
        return any(norm(f) in n for f in forms), "/".join(sorted(forms))
    want, have = skel(v), skel(transcript)
    if len(want) <= 1:
        return True, "skip"
    best = 0.0
    for L in {len(want) - 1, len(want), len(want) + 1}:
        for i in range(0, max(1, len(have) - L + 1)):
            best = max(best, difflib.SequenceMatcher(None, want, have[i:i + L]).ratio())
    need = 1.0 if len(want) <= 3 else .75                   # short words ("sync") must match exactly
    return best >= need, f"{best:.2f}"


# ───────────── transcribe (needs torch + transformers: cloud python3, or the Mac Parler venv) ─────────────
def transcribe():
    import torch
    from transformers import pipeline
    OUT.mkdir(parents=True, exist_ok=True)
    cache = json.loads((OUT / "asr.json").read_text()) if (OUT / "asr.json").exists() else {}
    wavs = sorted(TAKES.glob("vo??_?.wav"))
    todo = [w for w in wavs if cache.get(w.name, {}).get("mtime") != w.stat().st_mtime]
    print(f"takes: {len(wavs)}  to transcribe: {len(todo)}")
    if todo:
        dev = "mps" if torch.backends.mps.is_available() else ("cuda" if torch.cuda.is_available() else "cpu")
        try:
            asr = pipeline("automatic-speech-recognition", model=MODEL, device=dev, torch_dtype=torch.float32)
        except Exception as e:                                # MPS hiccup -> CPU
            print("falling back to CPU:", e); asr = pipeline("automatic-speech-recognition", model=MODEL, device="cpu")
        for w in todo:
            r = asr(str(w), generate_kwargs={"language": "hindi", "task": "transcribe"})
            cache[w.name] = {"mtime": w.stat().st_mtime, "text": r["text"].strip()}
            print(w.name, "→", cache[w.name]["text"], flush=True)
            (OUT / "asr.json").write_text(json.dumps(cache, ensure_ascii=False, indent=1))
    print("transcripts:", OUT / "asr.json")


# ───────────── analyze (anywhere) ─────────────
def analyze():
    sys.path.insert(0, str(REEL))
    from script import SCRIPT
    cache = json.loads((OUT / "asr.json").read_text())
    rv = {}
    rvf = OUT / "takes-metrics.json"                         # optional, written by review_voice.py takes
    if rvf.exists():
        rv = json.loads(rvf.read_text())
    lines, picks, flagged = [], [], []
    for i, s in enumerate(SCRIPT, 1):
        res = {}
        for tag, key in (("A", "mix"), ("C", "mix_c")):
            if not s.get(key) or f"vo{i:02d}_{tag}.wav" not in cache:
                continue
            tr = cache[f"vo{i:02d}_{tag}.wav"]["text"]
            terms = tech_terms(s["mix"])                      # tech words come from the Roman take's text
            checks = [(" ".join(v) if k == "acr" else v, *heard((k, v), tr)) for k, v in terms]
            miss = [c[0] for c in checks if not c[1]]
            whole = difflib.SequenceMatcher(None, skel(s[key]), skel(tr)).ratio()
            flags = rv.get(f"{i}{tag}", {}).get("flags", [])
            ok = not miss and whole >= .6
            score = (1 if ok else 0, -len(miss), -len(flags), whole)
            res[tag] = dict(tr=tr, miss=miss, whole=round(whole, 2), flags=flags, ok=ok, score=score)
        best = max(res, key=lambda t: res[t]["score"])
        picks.append(f"{i}{best}")
        if not res[best]["ok"]:
            flagged.append(i)
        lines.append((i, best, res))
    rep = []
    for i, best, res in lines:
        for tag, r in res.items():
            mark = "PASS" if r["ok"] else "FAIL"
            star = " ← pick" if tag == best else ""
            rep.append(f"{i:>2}{tag} {mark}  line {r['whole']:.2f}  missing: {', '.join(r['miss']) or '-'}"
                       f"{'  ' + ','.join(r['flags']) if r['flags'] else ''}{star}\n     heard: {r['tr']}")
    rep.append("")
    rep.append("FLAGGED (no take passed — listen): " + (", ".join(map(str, flagged)) if flagged else "none"))
    rep.append("PICKS: " + " ".join(picks))
    (OUT / "asr.txt").write_text("\n".join(rep) + "\n")
    print("\n".join(rep))


if __name__ == "__main__":
    {"transcribe": transcribe, "analyze": analyze}[sys.argv[1] if len(sys.argv) > 1 else "analyze"]()
