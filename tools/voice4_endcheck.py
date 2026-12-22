"""Run the cut-word guard (voice4_speak.cut_at_end) over the raw takes of an earlier Voice 4 run.
Usage: python tools/voice4_endcheck.py PARTS_DIR NAME OUT_JSON"""
import glob, json, os, sys, numpy as np, soundfile as sf
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import voice4_speak as V
pdir, name, out = sys.argv[1:4]
res = []
for f in sorted(glob.glob(f"{pdir}/{name}--p*.wav")):
    a, sr = sf.read(f, dtype="float32"); m = json.load(open(f + ".json"))
    for t in m["takes"]:
        w = a[int(round(t["s"] * sr)):int(round(t["e"] * sr))]
        hop = int(0.01 * sr); n = len(w) // hop
        e = 20 * np.log10(np.sqrt((w[: n * hop].reshape(n, hop) ** 2).mean(1)) + 1e-9)
        res.append({"lines": t["lines"], "cut": V.cut_at_end(w, sr), "tail_vs_peak_db": round(float(e[-11:-4].max() - e.max()), 1)})
json.dump({"name": name, "takes": len(res), "cut": [r for r in res if r["cut"]], "all": res}, open(out, "w"), indent=0)
print(name, len(res), "takes,", sum(r["cut"] for r in res), "cut")
