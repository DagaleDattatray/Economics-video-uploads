"""Compare what two speech-to-text listeners heard with the script, to find words the voice may have
said wrongly, dropped, clipped or added. Reusable for re-voiced videos.

Usage: python3 speech_check.py SCRIPT.txt LISTENER_A.json [LISTENER_B.json] > result.json
SCRIPT.txt     the spoken script (one sentence per line is fine; or any plain text)
LISTENER_*.json  {"words":[{"w","s","e","p"}]}  A = voice job's medium.en timings, B = large-v3-turbo on the final video

A spot heard differently by BOTH listeners is "likely"; by one listener only is "possible".
Listeners also mishear correct Indian words, so every spot is a place to listen, not a confirmed mistake.
"""
import json, re, sys, difflib

NUMW = set("zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen "
           "seventeen eighteen nineteen twenty thirty forty fifty sixty seventy eighty ninety hundred thousand lakh "
           "lakhs crore crores million millions billion billions trillion trillions point oh first second third "
           "fourth fifth sixth seventh eighth ninth tenth eleventh twelfth thirteenth fourteenth fifteenth sixteenth "
           "seventeenth eighteenth nineteenth twentieth thirtieth tens twenties thirties forties fifties sixties seventies "
           "eighties nineties hundreds thousands quarter half cents cent".split())
GLUE = set("percent per cent dollars dollar rupees rupee rs and a half".split())
# the same word written two ways (listeners write units short and American spellings)
EQUIV = {"kg": "kilograms", "kgs": "kilograms", "kilogram": "kilograms", "km": "kilometres", "kms": "kilometres",
         "kilometer": "kilometres", "kilometers": "kilometres", "kilometre": "kilometres", "gw": "gigawatt",
         "gigawatts": "gigawatt", "mw": "megawatt", "kmpl": "kilometresperlitre", "ton": "tonne", "tons": "tonnes",
         "tire": "tyre", "tires": "tyres", "gb": "gigabyte", "t": "tea", "flower": "flour", "ores": "oars", "ore": "oar"}
FILLER = set("the a an and of to is in it that so are was on for".split())


def norm(t):
    t = t.lower().replace("’", "'")
    t = re.sub(r"[^a-z0-9'%.$₹]", "", t)
    return t.strip(".'")


def isnum(n):
    return bool(re.search(r"\d", n)) or n in NUMW or n in ("%", "$", "₹")


def tokens(items):
    """items: list of (raw, start, end, prob). Numbers and their unit words collapse to one <NUM> token."""
    flat = []
    for raw, s, e, p in items:
        for part in re.split(r"[-–/]", raw):
            if norm(part):
                flat.append((part, s, e, p))
    out = []
    for idx, (part, s, e, p) in enumerate(flat):
        n = norm(part)
        nxt = norm(flat[idx + 1][0]) if idx + 1 < len(flat) else ""
        if n in ("a", "to", "and", "rs", "rs.", "₹") and nxt and isnum(nxt):
            if out and out[-1]["k"] == "<NUM>" or n in ("a", "rs", "rs.", "₹"):
                if out and out[-1]["k"] == "<NUM>":
                    out[-1]["raw"] += " " + part
                else:
                    out.append({"k": "<NUM>", "raw": part, "s": s, "e": e, "p": p})
                continue
        if len(n) == 1 and n.isalpha() and part.strip(".,").isupper() and n != "a":
            if nxt and isnum(nxt):            # E twenty -> E20
                out.append({"k": "<NUM>", "raw": part, "s": s, "e": e, "p": p}); continue
            if out and out[-1].get("caps"):   # P M J A Y -> pmjay
                out[-1]["k"] += n; out[-1]["raw"] += " " + part; continue
            out.append({"k": n, "raw": part, "s": s, "e": e, "p": p, "caps": True}); continue
        n = EQUIV.get(n, n)
        if True:
            if isnum(n) or (n in GLUE and out and out[-1]["k"] == "<NUM>"):
                if out and out[-1]["k"] == "<NUM>":
                    out[-1]["raw"] += " " + part; out[-1]["e"] = e; continue
                out.append({"k": "<NUM>", "raw": part, "s": s, "e": e, "p": p}); continue
            out.append({"k": n.replace("%", "").replace("$", "").replace("₹", "").replace("'", ""), "raw": part, "s": s, "e": e, "p": p})
    return out


def letters(z):
    return re.sub(r"[^a-z]", "", z.lower())


def same(a, b):
    if a == b:
        return True
    if a == "<NUM>" or b == "<NUM>":
        return False
    return len(a) > 5 and difflib.SequenceMatcher(None, a, b).ratio() >= 0.8   # labour/labor, organise/organize


def diff(script, heard):
    """Per script token: None if heard the same, else the heard text; plus insertions keyed to script index."""
    a = [x["k"] for x in script]; b = [x["k"] for x in heard]
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    res = [None] * len(a)
    when = [None] * len(a)
    ins = {}
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op == "equal":
            for k in range(i2 - i1):
                when[i1 + k] = heard[j1 + k]
                if heard[j1 + k]["p"] < 0.25 and len(a[i1 + k]) > 3 and a[i1 + k] != "<NUM>":
                    res[i1 + k] = ("unsure", heard[j1 + k]["raw"])
            continue
        hs = " ".join(x["raw"] for x in heard[j1:j2])
        ss = " ".join(x["raw"] for x in script[i1:i2])
        if op == "insert":
            ins[i1] = (hs, heard[j1]["s"])
            continue
        ls_, lh_ = letters(ss), letters(hs)
        ls_ = "".join(EQUIV.get(w, w) for w in re.findall(r"[a-z']+", ss.lower().replace("'s", "is")))
        lh_ = "".join(EQUIV.get(w, w) for w in re.findall(r"[a-z']+", hs.lower().replace("'s", "is")))
        ls_, lh_ = letters(ls_), letters(lh_)
        if ls_ == lh_ or (len(ls_) > 6 and difflib.SequenceMatcher(None, ls_, lh_).ratio() >= 0.9):
            continue
        if op == "replace" and i2 - i1 == j2 - j1 and all(same(a[i1 + k], b[j1 + k]) for k in range(i2 - i1)):
            continue
        for k in range(i1, i2):
            res[k] = (op, hs)
            when[k] = heard[j1] if j1 < len(heard) else None
    return res, when, ins


def fmt(t):
    return f"{int(t // 60)}:{int(t % 60):02d}"


def main():
    script_path, apath = sys.argv[1:3]
    bpath = sys.argv[3] if len(sys.argv) > 3 else None
    text = open(script_path, encoding="utf-8").read()
    line_of = []
    sitems = []
    for li, line in enumerate([l for l in text.splitlines() if l.strip()]):
        for w in line.split():
            sitems.append((w, li, li, 1.0))
    script = tokens(sitems)
    L = [json.load(open(p))["words"] for p in [apath] + ([bpath] if bpath else [])]
    heard = [tokens([(w["w"], w["s"], w["e"], w.get("p", 1)) for w in ws]) for ws in L]
    diffs = [diff(script, h) for h in heard]

    # group consecutive flagged script tokens into spots
    flagged = [any(d[0][i] for d in diffs) for i in range(len(script))]
    spots = []
    i = 0
    while i < len(script):
        if not flagged[i]:
            i += 1; continue
        j = i
        while j < len(script) and flagged[j]:
            j += 1
        said = " ".join(x["raw"] for x in script[i:j])
        keys = [x["k"] for x in script[i:j]]
        votes, heards, t = 0, [], None
        all_unsure = True
        for d in diffs:
            hit = [d[0][k] for k in range(i, j) if d[0][k]]
            if hit:
                votes += 1
                heards.append(hit[0][1] if hit[0][1] else "(nothing)")
                if any(h[0] != "unsure" for h in hit):
                    all_unsure = False
            else:
                heards.append("(as written)")
            for k in range(i, j):
                if d[1][k] and t is None:
                    t = d[1][k]["s"]
        if t is None:   # take neighbour time
            for d in diffs:
                for k in range(i - 1, -1, -1):
                    if d[1][k]:
                        t = d[1][k]["e"]; break
                if t is not None:
                    break
        only_num = all(k == "<NUM>" for k in keys)
        only_filler = all(k in FILLER for k in keys)
        if all_unsure and votes < len(diffs):
            i = j; continue
        if not only_num and not (only_filler and votes < 2):
            spots.append({"t": t or 0, "time": fmt(t or 0), "said": said, "heard": heards,
                          "listeners_disagreeing": votes, "of": len(diffs),
                          "level": ("both unsure" if all_unsure else "likely") if votes == len(diffs) and len(diffs) > 1 else "possible",
                          "line": script[i]["s"] + 1})
        i = j
    # extra words heard by every listener at the same script position
    extra = []
    common = set(diffs[0][2])
    for d in diffs[1:]:
        common &= set(d[2])
    for k in sorted(common):
        hs = [d[2][k][0] for d in diffs]
        if all(letters(h) and letters(h) not in FILLER for h in hs):
            t = diffs[0][2][k][1]
            extra.append({"t": t, "time": fmt(t), "heard": hs, "before_script_word": script[k]["raw"] if k < len(script) else "(end)"})
    out = {"script_tokens": len(script), "listeners": len(diffs),
           "match": [round(difflib.SequenceMatcher(None, [x["k"] for x in script], [x["k"] for x in h], autojunk=False).ratio(), 3) for h in heard],
           "spots": spots, "extra_words": extra}
    json.dump(out, sys.stdout, indent=1, ensure_ascii=False)


if __name__ == "__main__":
    main()
