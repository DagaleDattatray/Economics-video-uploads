"""Ep 2 voice v3 -> v4 (his report, 24 Dec 2026: "there are gaps and voice is cutted out"). The voice itself is not
processed. Fixes:
 1. Take joins were 0.75 s of digital silence (room tone vanishes, sounds like the voice cut out) and 0.9 s long while
    pauses inside takes are ~0.35 s: fill with the voice's own room tone and shorten to JOIN (JOIN_Q after a question,
    JOIN_SEC where a new section starts). Never lengthened.
 2. Pauses added by voice4_pauses.py were near-silent noise: filled with room tone.
 3. Two of those pauses landed inside a word ("an hour la..te", "Th..at"): removed again.
 4. Optional: replace one take (its last word was cut short by the model) with a re-made take.
usage: python3 fixgaps.py IN.mp3 WORDS.json TAKES.json SCRIPT.txt OUT.wav OUT_WORDS.json OUT_TAKES.json [K NEW.mp3 NEW_WORDS.json]"""
import json, subprocess, sys, numpy as np
SR = 48000; FR = 480
JOIN, JOIN_Q, JOIN_SEC = 0.55, 0.65, 0.75
REMOVE_IN_WORD = [185.8]   # start of the pause that split "an hour la..te" (checked by hand)
CUT_TAKE_START = {45: 0.55}   # take 45 opened with a 60 ms click, then an added pause, then "That": cut both (checked by hand)

def load(f):
    return np.frombuffer(subprocess.run(["ffmpeg", "-loglevel", "error", "-i", f, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                                        capture_output=True, check=True).stdout, np.float32).copy()
def dbf(a):
    n = len(a) // FR; return 20 * np.log10(np.sqrt((a[: n * FR].reshape(n, FR) ** 2).mean(1)) + 1e-12)
def runs(mask, minlen):
    out, i, n = [], 0, len(mask)
    while i < n:
        if mask[i]:
            j = i
            while j < n and mask[j]: j += 1
            if j - i >= minlen: out.append((i, j))
            i = j
        else: i += 1
    return out

a_in, wpath, tpath, spath, out_wav, out_w, out_t = sys.argv[1:8]
a = load(a_in); W = json.load(open(wpath)); K = json.load(open(tpath))["takes"]
lines = [l.strip() for l in open(spath, encoding="utf-8") if l.strip()]
secs = json.load(open("/home/user/ep2/sentence_secnums.json"))

# optional take replacement (done first, so later steps see the final audio)
edits = []   # (time in the CURRENT audio, seconds removed (+) or added (-)) applied in order, for shifting word times
if len(sys.argv) > 8:
    k, nmp3, nwj = int(sys.argv[8]), sys.argv[9], sys.argv[10]
    b = load(nmp3); bw = json.load(open(nwj))["words"]
    db_b = dbf(b); sp = np.where(db_b > np.percentile(db_b[db_b > -60], 90) - 42)[0]
    b = b[max(0, sp[0] * FR - int(0.03 * SR)): min(len(b), (sp[-1] + 1) * FR + int(0.12 * SR))]
    off_b = max(0, sp[0] * FR - int(0.03 * SR)) / SR
    f = int(0.03 * SR); b[-f:] *= np.linspace(1, 0, f); b[:int(0.005 * SR)] *= np.linspace(0, 1, int(0.005 * SR))
    s0, e0 = int(K[k]["s"] * SR), int(K[k]["e"] * SR)
    old = a[s0:e0]; db_o = dbf(old); spo = np.where(db_o > np.percentile(db_o[db_o > -60], 90) - 42)[0]
    o0, o1 = s0 + max(0, spo[0] * FR - int(0.03 * SR)), s0 + min(len(old), (spo[-1] + 1) * FR + int(0.12 * SR))
    # level match on speech loudness only (a plain gain, the same as the finish step's loudness pass)
    lo = 10 * np.log10(np.mean(a[o0:o1] ** 2)); ln = 10 * np.log10(np.mean(b ** 2)); b *= 10 ** ((lo - ln) / 20)
    a = np.concatenate([a[:o0], b, a[o1:]])
    d = (o1 - o0 - len(b)) / SR
    oldw = [w for w in W["words"] if K[k]["s"] - 0.01 <= w["s"] <= K[k]["e"] + 0.01]
    keep = [w for w in W["words"] if w not in oldw]
    neww = [{"w": w["w"], "s": round(o0 / SR + w["s"] - off_b, 3), "e": round(o0 / SR + w["e"] - off_b, 3)} for w in bw]
    for w in keep:
        if w["s"] > o1 / SR: w["s"] = round(w["s"] - d, 3); w["e"] = round(w["e"] - d, 3)
    W["words"] = sorted(keep + neww, key=lambda w: w["s"])
    K[k]["s"], K[k]["e"] = o0 / SR, (o0 + len(b)) / SR
    for t in K[k + 1:]: t["s"] -= d; t["e"] -= d
    print(f"take {k} replaced: {len(oldw)} words -> {len(neww)}, length change {-d:+.2f} s")

for k, d in CUT_TAKE_START.items():
    s0 = int(K[k]["s"] * SR); n0 = int(d * SR); a = np.concatenate([a[:s0], a[s0 + n0:]])
    f = int(0.01 * SR); a[s0:s0 + f] *= np.linspace(0, 1, f)
    for w in W["words"]:
        if w["s"] > K[k]["s"]: w["s"] = round(max(K[k]["s"], w["s"] - d), 3); w["e"] = round(w["e"] - d, 3)
    K[k]["e"] -= d
    for t in K[k + 1:]: t["s"] -= d; t["e"] -= d
    print(f"take {k}: cut {d} s from its start")
db = dbf(a); ref = np.percentile(db[db > -60], 90)

# room tone: the voice's own pauses inside takes (10 ms frames between -78 and -55 dB, in runs of >= 80 ms)
pool = []
for i, j in runs((db > -78) & (db < -55), 8):
    if j - i >= 8: pool.append(a[(i + 2) * FR:(j - 2) * FR])
pool = [p for p in pool if len(p) > FR * 3]
rng = np.random.default_rng(11)
def tone(n):
    out = np.zeros(n, np.float32); pos = 0; xf = int(0.01 * SR)
    while pos < n:
        p = pool[rng.integers(len(pool))]; seg = p.copy()
        if len(seg) > 2 * xf: seg[:xf] *= np.linspace(0, 1, xf); seg[-xf:] *= np.linspace(1, 0, xf)
        m = min(len(seg), n - pos); out[pos:pos + m] += seg[:m]; pos += max(1, m - xf)
    return out
level = 10 * np.log10(np.mean(np.concatenate(pool) ** 2)); print(f"room tone from {len(pool)} pauses, {level:.1f} dB")

# find what to change: (start, end) sample spans, with an action
ops = []
for i, j in runs((db > -112) & (db < -85), 8):   # near-silent fills added by the pause step
    t = i / 100
    act = "remove" if any(abs(t - x) < 0.15 for x in REMOVE_IN_WORD) else "fill"
    ops.append((i * FR, j * FR, act, None))
starts = {round(t["s"], 1): n for n, t in enumerate(K)}
for i, j in runs(db < -120, 20):   # digital silence between takes
    t1 = j / 100
    nxt = min(range(len(K)), key=lambda n: abs(K[n]["s"] - t1))
    if nxt == 0 or abs(K[nxt]["s"] - t1) > 0.4: continue
    prev_line, next_line = K[nxt - 1]["lines"][-1], K[nxt]["lines"][0]
    # pause as heard: from the end of speech before (ref - 35) to the start of speech after
    e = i
    while e > 0 and db[e - 1] < ref - 35: e -= 1
    s = j
    while s < len(db) and db[s] < ref - 35: s += 1
    heard = (s - e) / 100
    want = JOIN_SEC if secs[next_line] != secs[prev_line] else (JOIN_Q if lines[prev_line].endswith("?") else JOIN)
    cut = max(0.0, min(heard - want, (j - i) / 100 - 0.12))
    ops.append((i * FR, j * FR, "join", cut))
ops.sort()
print(f"{sum(o[2]=='join' for o in ops)} joins, {sum(o[2]=='fill' for o in ops)} added pauses filled, "
      f"{sum(o[2]=='remove' for o in ops)} removed from inside words")

pieces, pos, shifts = [], 0, []
xf = int(0.015 * SR)
for s, e, act, cut in ops:
    pieces.append(a[pos:s]); pos = e
    if act == "remove":   # rejoin the two faded halves of the word with an overlap
        prev = pieces[-1]; nxt = a[e:e + xf].copy()
        prev[-xf:] = prev[-xf:] + nxt; pos = e + xf
        shifts.append((s / SR, (e - s + xf) / SR)); continue
    n = e - s
    if act == "join":
        drop = int(cut * SR); n -= drop; shifts.append((s / SR, drop / SR))
    tn = tone(n + 2 * xf)
    tn[:xf] *= np.linspace(0, 1, xf); tn[-xf:] *= np.linspace(1, 0, xf)
    # room tone under the faded edges of the voice on both sides
    prev = pieces[-1]; prev[-xf:] += tn[:xf]
    pieces.append(tn[xf:xf + n].copy())
    a[e:e + xf] += tn[xf + n:]
pieces.append(a[pos:]); out = np.concatenate(pieces)

def shift(t):
    return t - sum(d for at, d in shifts if at < t - 1e-4)
for w in W["words"]: w["s"], w["e"] = round(shift(w["s"]), 3), round(shift(w["e"]), 3)
for t in K: t["s"], t["e"] = shift(t["s"]), shift(t["e"])
W["duration"] = len(out) / SR
json.dump(W, open(out_w, "w"), indent=0); json.dump({"takes": K}, open(out_t, "w"), indent=0)
from scipy.io import wavfile
wavfile.write(out_wav, SR, out.astype(np.float32))
print(f"{len(a) / SR:.1f} s -> {len(out) / SR:.1f} s; peak {np.abs(out).max():.3f}")
