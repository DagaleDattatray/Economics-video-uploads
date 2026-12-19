import json, os, re, difflib
ROOT = os.path.dirname(os.path.abspath(__file__)) + "/"
RAW = [l.strip() for l in open(ROOT + "spoken.txt") if l.strip()]
DISP = [l.replace("G D P", "GDP").replace("F D I", "FDI").replace("B S N L", "BSNL").replace("D I C G C", "DICGC").replace("N B F C", "NBFC").replace("P L I", "PLI").replace("U P I", "UPI").replace("ee Shram", "e-Shram") for l in RAW]

def norm(w):
    return re.sub(r"[^a-z0-9]", "", w.lower())

def provisional():
    t = 0.6; lines = []
    for l in DISP:
        ws = l.split(); out = []
        for w in ws:
            d = 0.12 + 0.055 * len(re.sub(r"[^A-Za-z]", "", w)) + (0.18 if w[-1] in ",.?:" else 0)
            out.append({"w": w, "s": t, "e": t + d}); t += d
        lines.append({"text": l, "start": out[0]["s"], "end": out[-1]["e"], "words": out}); t += 0.45
    return {"duration": t + 0.5, "lines": lines}

def aligned(wjson, audio_dur):
    ww = json.load(open(wjson))["words"]
    wt = [norm(w["w"]) for w in ww]
    st = []; idx = []
    for li, l in enumerate(DISP):
        for wi, w in enumerate(l.split()):
            st.append(norm(w)); idx.append((li, wi))
    sm = difflib.SequenceMatcher(None, st, wt, autojunk=False)
    times = [None] * len(st)
    for a, b, n in sm.get_matching_blocks():
        for k in range(n):
            times[a + k] = (ww[b + k]["s"], ww[b + k]["e"])
    # interpolate gaps by character weight between anchors
    i = 0; N = len(st)
    while i < N:
        if times[i] is not None: i += 1; continue
        j = i
        while j < N and times[j] is None: j += 1
        t0 = times[i - 1][1] if i > 0 else 0.3
        t1 = times[j][0] if j < N else min(audio_dur - 0.2, t0 + 0.4 * (j - i))
        wts = [max(2, len(st[k])) + 1 for k in range(i, j)]; tot = sum(wts); t = t0
        for k, wgt in zip(range(i, j), wts):
            d = (t1 - t0) * wgt / tot; times[k] = (t, t + d); t += d
        i = j
    lines = [{"text": l, "words": []} for l in DISP]
    for (li, wi), (s, e) in zip(idx, times):
        lines[li]["words"].append({"w": DISP[li].split()[wi], "s": s, "e": max(e, s + 0.08)})
    for l in lines:
        l["start"] = l["words"][0]["s"]; l["end"] = l["words"][-1]["e"]
    matched = sum(1 for _ in sm.get_matching_blocks() for _ in range(_.size))
    return {"duration": audio_dur, "lines": lines, "matched": matched, "total": N}

def load():
    p = ROOT + "timeline.json"
    if os.path.exists(p): return json.load(open(p))
    return provisional()

TL = load()
LINES = TL["lines"]; DUR = TL["duration"] + 4.5   # outro after the last word
def L(i): return LINES[i]["start"]
def LE(i): return LINES[i]["end"]
def wt(i, prefix, nth=0):
    k = 0
    for w in LINES[i]["words"]:
        if norm(w["w"]).startswith(norm(prefix)):
            if k == nth: return w["s"]
            k += 1
    raise KeyError((i, prefix))
