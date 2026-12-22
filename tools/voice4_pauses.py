"""Widen pauses between sentences inside a take that the model ran together (Stats Ep 2, 22 Dec 2026: some
sentences followed each other with 0 to 0.2 s of pause, which sounds rushed). For every sentence boundary inside a
take whose pause (stretch 35 dB under the speech level) is under MIN_PAUSE, silence is added at the quietest 10 ms
near the boundary until the pause is TARGET, but only where that spot is 30 dB under speech (never inside a sound). Word and take times are shifted to match.
usage: python tools/voice4_pauses.py IN.mp3 WORDS.json TAKES.json SCRIPT.txt OUT.mp3   (rewrites WORDS/TAKES in place)"""
import json, re, subprocess, sys, difflib, numpy as np
MIN_PAUSE, TARGET, SR = 0.25, 0.40, 48000
def load(f):
    return np.frombuffer(subprocess.run(["ffmpeg", "-loglevel", "error", "-i", f, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                                        capture_output=True, check=True).stdout, np.float32).copy()
def sentence_bounds(words, lines):
    """(end of sentence i, start of sentence i+1) in seconds, from listener words aligned to the script."""
    norm = lambda w: re.sub(r"[^a-z0-9]", "", w.lower())
    toks = [(norm(w), i) for i, l in enumerate(lines) for w in l.split()]
    ws = [norm(w["w"]) for w in words]
    sm = difflib.SequenceMatcher(None, [t for t, _ in toks], ws, autojunk=False)
    first, last = {}, {}
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag != "equal": continue
        for k in range(i2 - i1):
            li = toks[i1 + k][1]; w = words[j1 + k]
            first.setdefault(li, w["s"]); last[li] = w["e"]
    return {i: (last[i], first[i + 1]) for i in range(len(lines) - 1) if i in last and i + 1 in first}
def main():
    mp3, wpath, tpath, spath, out = sys.argv[1:6]
    a = load(mp3); W = json.load(open(wpath)); T = json.load(open(tpath)); lines = [l.strip() for l in open(spath, encoding="utf-8") if l.strip()]
    fr = 480; n = len(a) // fr; db = 20 * np.log10(np.sqrt((a[: n * fr].reshape(n, fr) ** 2).mean(1)) + 1e-9)
    ref = np.percentile(db[db > -60], 90)
    take_of = {i: k for k, t in enumerate(T["takes"]) for i in t["lines"]}
    inserts, skipped = [], []
    for i, (e, s) in sentence_bounds(W["words"], lines).items():
        if take_of.get(i) != take_of.get(i + 1): continue
        lo, hi = max(0, int((e - 0.3) * 100)), min(n, int((s + 0.3) * 100))
        q = db[lo:hi] < ref - 35; best = cur = 0
        for v in q: cur = cur + 1 if v else 0; best = max(best, cur)
        p = best / 100
        if p >= MIN_PAUSE: continue
        a0, b0 = max(0, int(e * 100) - 5), min(n, int(s * 100) + 5)   # quietest frame between the two sentences
        if b0 <= a0: continue
        k = a0 + int(np.argmin(db[a0:b0]))
        if db[k] > ref - 30:   # no quiet spot: adding silence here would chop a sound, so leave it
            skipped.append(i); continue
        inserts.append((k * fr + fr // 2, TARGET - p, i))
    inserts.sort(); pieces, pos = [], 0; f = int(0.015 * SR); rng = np.random.default_rng(7)
    for at, add, i in inserts:
        seg = a[pos:at].copy(); seg[-f:] *= np.linspace(1, 0, f); pieces.append(seg)
        pieces.append((rng.standard_normal(int(add * SR)) * 1e-5).astype(np.float32)); pos = at   # near-silent, not digital zero
        nxt = a[pos:pos + f].copy()   # fade back in
        a[pos:pos + f] = nxt * np.linspace(0, 1, f)
    pieces.append(a[pos:]); b = np.concatenate(pieces)
    def shift(t):
        return t + sum(add for at, add, _ in inserts if at / SR <= t)
    for w in W["words"]: w["s"], w["e"] = round(shift(w["s"]), 3), round(shift(w["e"]), 3)
    W["duration"] = len(b) / SR
    for t in T["takes"]: t["s"], t["e"] = shift(t["s"]), shift(t["e"])
    json.dump(W, open(wpath, "w"), indent=0); json.dump(T, open(tpath, "w"), indent=0)
    enc = ["-c:a", "pcm_f32le"] if out.endswith(".wav") else ["-b:a", "192k"]
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-"] + enc + [out],
                   input=b.tobytes(), check=True)
    print(f"widened {len(inserts)} pauses, +{sum(x[1] for x in inserts):.1f} s; left {len(skipped)} with no quiet spot (lines {[i + 1 for i in skipped]})")
if __name__ == "__main__": main()
