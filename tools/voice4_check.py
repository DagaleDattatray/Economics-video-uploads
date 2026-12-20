"""Read-back check for a voice 4 voiceover: compares Whisper's words (NAME.words.json) with the script, take by
take, and lists takes where the heard words differ (numbers written as digits are normalised away).
Usage: python tools/voice4_check.py SCRIPT_TXT TAKES_JSON WORDS_JSON OUT_JSON"""
import json, re, sys, difflib
script, takes, words, out = sys.argv[1:5]
lines = [l.strip() for l in open(script, encoding="utf-8") if l.strip()]
T = json.load(open(takes))["takes"]; W = json.load(open(words))["words"]
NUM = set("zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen twenty thirty forty fifty sixty seventy eighty ninety hundred thousand lakh lakhs crore crores million billion point percent first second third eleventh and".split())
norm = lambda s: [w for w in re.sub(r"[^a-z ]", " ", s.lower().replace("-", " ").replace("%", " percent")).split() if w not in NUM]
bad = []
for t in T:
    exp = norm(" ".join(lines[i] for i in t["lines"]))
    heard = norm(" ".join(w["w"] for w in W if t["s"] - 0.15 <= w["s"] < t["e"] + 0.1))
    r = difflib.SequenceMatcher(None, exp, heard).ratio()
    if r < 0.9: bad.append({"lines": t["lines"], "at": round(t["s"], 1), "match": round(r, 2), "heard": " ".join(heard)})
json.dump({"takes": len(T), "to_check": bad}, open(out, "w"), indent=1)
print(f"{len(T)} takes, {len(bad)} to check")
for b in bad: print(b["at"], b["lines"], b["match"])
