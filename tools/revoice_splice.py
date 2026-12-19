"""Swap re-made lines into a finished voiceover. Usage: python tools/revoice_splice.py NAME NEW_WAV
NEW_WAV (+ .json sentence marks) holds the new takes of some lines, made with voxcpm_speak2.py at normal pace.
Each line's speech span in voiceovers-v3/NAME.mp3 (from NAME.sentences.json) is replaced by the new take,
slowed by the same 6%, matched in loudness, with 10 ms fades. Later sentence times are shifted."""
import json, subprocess, sys, numpy as np, soundfile as sf
name, new = sys.argv[1:3]; V = f"voiceovers-v3/{name}"
TEMPO, SR = 0.94, 48000
def load(path, extra=""):
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", path] + (["-af", extra] if extra else []) + ["-ac", "1", "-ar", str(SR), "/tmp/s.wav"], check=True)
    return sf.read("/tmp/s.wav", dtype="float32")[0]
old = load(V + ".mp3"); marks = json.load(open(V + ".sentences.json"))
nm = json.load(open(new + ".json")); nsr = nm["sr"]
raw, _ = sf.read(new, dtype="float32")
def rms(x):
    hop = 480; n = len(x) // hop; e = np.sqrt((x[: n * hop].reshape(n, hop) ** 2).mean(1)); a = e[e > e.max() * 0.1]
    return float(np.sqrt((a ** 2).mean())) if len(a) else 1e-6
for line in sorted({s["line"] for s in nm["sentences"]}, reverse=True):   # from the end, so earlier times stay valid
    ns = [s for s in nm["sentences"] if s["line"] == line]
    seg = raw[int(ns[0]["s"] * nsr): int(ns[-1]["e"] * nsr)]
    sf.write("/tmp/seg.wav", seg, nsr); seg = load("/tmp/seg.wav", f"atempo={TEMPO}")
    os_ = [s for s in marks["sentences"] if s["line"] == line]
    a, b = int(os_[0]["s"] * SR), int(os_[-1]["e"] * SR)
    seg *= rms(old[a:b]) / rms(seg)
    f = int(0.01 * SR); seg[:f] *= np.linspace(0, 1, f); seg[-f:] *= np.linspace(1, 0, f)
    old = np.concatenate([old[:a], seg, old[b:]]); d = len(seg) / SR - (b - a) / SR
    # new marks for this line (scaled), shift the rest
    t0 = os_[0]["s"]; base = ns[0]["s"]
    keep = [s for s in marks["sentences"] if s["line"] != line]
    for s in keep:
        if s["s"] > t0: s["s"] = round(s["s"] + d, 3); s["e"] = round(s["e"] + d, 3)
    keep += [{"line": line, "sent": s["sent"], "s": round(t0 + (s["s"] - base) / TEMPO, 3), "e": round(t0 + (s["e"] - base) / TEMPO, 3)} for s in ns]
    marks["sentences"] = sorted(keep, key=lambda s: (s["line"], s["sent"]))
    print(f"{name}: line {line} replaced ({d:+.2f}s)")
old = np.clip(old, -0.99, 0.99); sf.write("/tmp/spliced.wav", old, SR)
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", "/tmp/spliced.wav", "-b:a", "192k", V + ".mp3"], check=True)
marks.setdefault("fixed_lines", []).extend(sorted({s["line"] for s in nm["sentences"]}))
json.dump(marks, open(V + ".sentences.json", "w"), indent=0)
