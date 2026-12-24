"""Ep 2 v4 post step: the run-together "...an hour late. Add up..." (no pause; the earlier added pause had landed inside
"late") gets a 0.35 s pause of room tone after the release of the final t (found by hand at 180.335 s, -38 dB).
usage: python3 addpause.py IN.wav WORDS.json TAKES.json AT_SECONDS SECONDS OUT.wav (rewrites WORDS/TAKES in place)"""
import json, sys, numpy as np
from scipy.io import wavfile
sys.path.insert(0, "/home/user/evu/tools"); from voice4_pauses import room_tone
inp, wj, tj, at, d, out = sys.argv[1], sys.argv[2], sys.argv[3], float(sys.argv[4]), float(sys.argv[5]), sys.argv[6]
sr, a = wavfile.read(inp); a = a.astype(np.float32); k = int(at * sr); f = int(0.01 * sr); n = int(d * sr)
pre = a[:k].copy(); post = a[k:].copy(); pre[-f:] *= np.linspace(1, 0, f); post[:f] *= np.linspace(0, 1, f)
tn = room_tone(a, n + 2 * f, sr); tn[:f] *= np.linspace(0, 1, f); tn[-f:] *= np.linspace(1, 0, f)
pre[-f:] += tn[:f]; post[:f] += tn[-f:]
b = np.concatenate([pre, tn[f:f + n], post]); wavfile.write(out, sr, b)
W = json.load(open(wj)); K = json.load(open(tj))
for w in W["words"]:
    if w["s"] >= at - 0.03: w["s"] = round(w["s"] + d, 3); w["e"] = round(w["e"] + d, 3)
    elif w["e"] > at: w["e"] = at
W["duration"] = len(b) / sr
for t in K["takes"]:
    if t["s"] >= at: t["s"] += d
    if t["e"] >= at: t["e"] += d
json.dump(W, open(wj, "w"), indent=0); json.dump(K, open(tj, "w"), indent=0); print(f"added {d} s at {at} s")
