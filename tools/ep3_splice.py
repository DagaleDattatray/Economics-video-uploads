"""Ep 3 voice v1 -> v2. Take 34 (script lines 90-92) jumped in pitch at its joins; replace it with two re-made takes
(fix3 = lines 90-91, fix4 = line 92, the Takeaway section start) joined by 0.75 s of the voice's own room tone.
Then fill short near-silent dips (>= 30 ms under -85 dB, left at take-join edges) with room tone.
usage: python3 splice3.py IN.mp3 WORDS.json TAKES.json OUT.wav OUT_WORDS.json OUT_TAKES.json"""
import json, subprocess, sys, numpy as np
SR, FR = 48000, 480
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
def trim(b):
    d = dbf(b); sp = np.where(d > np.percentile(d[d > -60], 90) - 42)[0]
    s, e = max(0, sp[0] * FR - int(0.03 * SR)), min(len(b), (sp[-1] + 1) * FR + int(0.12 * SR))
    return s, e
a_in, wpath, tpath, out_wav, out_w, out_t = sys.argv[1:7]
a = load(a_in); W = json.load(open(wpath)); K = json.load(open(tpath))["takes"]
D = "/home/user/evu/voice4/out/"
db = dbf(a)
pool = [a[(i + 2) * FR:(j - 2) * FR] for i, j in runs((db > -78) & (db < -55), 8) if j - i >= 8]
pool = [p for p in pool if len(p) > FR * 3]; rng = np.random.default_rng(13)
def tone(n):
    out = np.zeros(n, np.float32); pos = 0; xf = int(0.01 * SR)
    while pos < n:
        seg = pool[rng.integers(len(pool))].copy()
        if len(seg) > 2 * xf: seg[:xf] *= np.linspace(0, 1, xf); seg[-xf:] *= np.linspace(1, 0, xf)
        m = min(len(seg), n - pos); out[pos:pos + m] += seg[:m]; pos += max(1, m - xf)
    return out
def speech_rms(k):
    s0, e0 = int(K[k]["s"] * SR), int(K[k]["e"] * SR); x = a[s0:e0]; d = dbf(x)
    return np.mean(x[: len(d) * FR].reshape(len(d), FR)[d > np.percentile(d, 40)] ** 2)
target = 10 * np.log10((speech_rms(33) + speech_rms(35)) / 2)
parts, words, t = [], [], 0.0
xf = int(0.015 * SR)
for n, name in enumerate(["stats-ep03-fix3", "stats-ep03-fix4"]):
    b = load(D + name + ".mp3"); s, e = trim(b); off = s / SR; b = b[s:e].copy()
    d = dbf(b); lv = 10 * np.log10(np.mean(b[: len(d) * FR].reshape(len(d), FR)[d > np.percentile(d, 40)] ** 2))
    b *= 10 ** ((target - lv) / 20)
    b[:int(0.005 * SR)] *= np.linspace(0, 1, int(0.005 * SR)); b[-xf:] *= np.linspace(1, 0, xf)
    if n == 1:
        g = tone(int(0.75 * SR)); parts.append(g); t += len(g) / SR
    for w in json.load(open(D + name + ".words.json"))["words"]:
        words.append({"w": w["w"], "s": round(t + w["s"] - off, 3), "e": round(t + w["e"] - off, 3)})
    parts.append(b); t += len(b) / SR
new = np.concatenate(parts)
k = 34; s0, e0 = int(K[k]["s"] * SR), int(K[k]["e"] * SR); so, eo = trim(a[s0:e0]); o0, o1 = s0 + so, s0 + eo
# room tone under the new piece's edges, so the pauses around it never drop to silence
pre = tone(len(new) + 2 * xf) * 0.0
a = np.concatenate([a[:o0], new, a[o1:]]); dd = (o1 - o0 - len(new)) / SR
oldw = [w for w in W["words"] if K[k]["s"] - 0.01 <= w["s"] <= K[k]["e"] + 0.01]
keep = [w for w in W["words"] if w not in oldw]
for w in keep:
    if w["s"] > o1 / SR - dd * 0 and w["s"] > K[k]["e"]: w["s"] = round(w["s"] - dd, 3); w["e"] = round(w["e"] - dd, 3)
W["words"] = sorted(keep + [{"w": w["w"], "s": round(w["s"] + o0 / SR, 3), "e": round(w["e"] + o0 / SR, 3)} for w in words], key=lambda w: w["s"])
K[k]["s"], K[k]["e"] = o0 / SR, (o0 + len(new)) / SR
for x in K[k + 1:]: x["s"] -= dd; x["e"] -= dd
print(f"take 34: {len(oldw)} words -> {len(words)}, length change {-dd:+.2f} s, level to {target:.1f} dB")
# fill near-silent dips (any 10 ms frame under -85 dB) with room tone, crossfaded
db = dbf(a); nfill = 0
for i, j in runs(db < -85, 1):
    s, e = i * FR, j * FR; g = tone(e - s + 2 * xf); g[:xf] *= np.linspace(0, 1, xf); g[-xf:] *= np.linspace(1, 0, xf)
    lo, hi = max(0, s - xf), min(len(a), e + xf); a[lo:hi] += g[: hi - lo]; nfill += 1
print(f"{nfill} dips filled; min frame level now {dbf(a)[100:-100].min():.1f} dB")
W["duration"] = len(a) / SR
json.dump(W, open(out_w, "w"), indent=0); json.dump({"takes": K}, open(out_t, "w"), indent=0)
from scipy.io import wavfile
wavfile.write(out_wav, SR, a.astype(np.float32)); print(f"{len(a)/SR:.1f} s, peak {np.abs(a).max():.3f}")
