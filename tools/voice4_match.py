"""NOTE (22 Dec 2026): match() made the voice sound robotic (his words: "completely robotic voice"). voice4_finish.py no longer
calls it; only measure(), targets(), distance() and join_problems() are used, to find and re-make takes that jump.

Even out voice 4 takes so the voice does not change where one take meets the next (his report, 22 Dec 2026:
"so many glitch in voice" in Stats Ep 2; the glitch was a jump in pitch and tone at joins between takes).
Each take gets three small corrections towards the median of all takes in the voiceover:
  pitch: shifted with Rubber Band, formants kept, only when it is more than PITCH_MIN semitones off, at most PITCH_MAX;
  tone:  a high shelf at 2.5 kHz (-10 to +10 dB, 0.5 dB steps) chosen so the take's brightness matches the median;
  level: a plain gain so the take's speech level matches the median.
measure() and match() are used by voice4_finish.py on the raw takes before they are joined.
CLI (for a finished voiceover):  python tools/voice4_match.py IN.wav TAKES.json OUT.wav"""
import json, os, subprocess, sys, tempfile, numpy as np
from scipy.signal import lfilter, resample_poly
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import voice_scan as VS
PITCH_MIN, PITCH_MAX, JOIN_PITCH, JOIN_TONE, JOIN_LEVEL = 0.8, 3.5, 2.5, 1.25, 3.0

def _to24(a, sr):
    return a if sr == VS.SR else resample_poly(a, VS.SR, sr).astype(np.float32)

def measure(a, sr):
    """(pitch in semitones re 100 Hz, brightness in Hz, speech level in dB) of one take; NaN where unknown."""
    x = _to24(np.asarray(a, np.float32), sr)
    fr = VS.frames(x); db = 10 * np.log10((fr.astype(np.float64) ** 2).mean(1) + 1e-12)
    if len(db) < 30: return np.nan, np.nan, np.nan
    sp = db > db.max() - 25
    f0 = VS.f0_track(x, db); p = f0[~np.isnan(f0)]
    c = VS.centroid(fr, db); c = c[~np.isnan(c)]
    return (12 * np.log2(np.median(p) / 100) if len(p) > 15 else np.nan,
            float(np.median(c)) if len(c) > 15 else np.nan,
            float(np.median(db[sp])) if sp.sum() > 15 else np.nan)

def shelf(a, sr, gain_db, f0=2500.0):
    """RBJ high shelf, slope 1."""
    A = 10 ** (gain_db / 40); w = 2 * np.pi * f0 / sr; cw, sw = np.cos(w), np.sin(w); al = sw / 2 * np.sqrt(2)
    b = [A * ((A + 1) + (A - 1) * cw + 2 * np.sqrt(A) * al), -2 * A * ((A - 1) + (A + 1) * cw), A * ((A + 1) + (A - 1) * cw - 2 * np.sqrt(A) * al)]
    c = [(A + 1) - (A - 1) * cw + 2 * np.sqrt(A) * al, 2 * ((A - 1) - (A + 1) * cw), (A + 1) - (A - 1) * cw - 2 * np.sqrt(A) * al]
    return lfilter(np.array(b) / c[0], np.array(c) / c[0], a).astype(np.float32)

def pitch_shift(a, sr, st):
    from scipy.io import wavfile
    with tempfile.TemporaryDirectory() as d:
        wavfile.write(f"{d}/i.wav", sr, np.asarray(a, np.float32))
        r = subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f"{d}/i.wav", "-af",
                            f"rubberband=pitch={2 ** (st / 12):.6f}:formant=preserved:pitchq=quality:transients=smooth",
                            "-ar", str(sr), "-c:a", "pcm_f32le", f"{d}/o.wav"], capture_output=True, text=True)
        if r.returncode: raise RuntimeError("rubberband: " + r.stderr[-300:])
        b = wavfile.read(f"{d}/o.wav")[1].astype(np.float32)
    n = len(a); b = b[:n] if len(b) >= n else np.concatenate([b, np.zeros(n - len(b), np.float32)])
    return b

def targets(stats, lens):
    """Duration-weighted medians of pitch, brightness and level over takes."""
    out = []
    for j in range(3):
        v = np.array([s[j] for s in stats], float); w = np.array(lens, float); ok = ~np.isnan(v)
        if not ok.any(): out.append(np.nan); continue
        o = np.argsort(v[ok]); cw = np.cumsum(w[ok][o]); out.append(float(v[ok][o][np.searchsorted(cw, cw[-1] / 2)]))
    return out

def voiced_seconds(a, sr):
    fr = int(0.01 * sr); n = len(a) // fr
    if n < 10: return len(a) / sr
    db = 20 * np.log10(np.sqrt((a[: n * fr].reshape(n, fr) ** 2).mean(1)) + 1e-9)
    return float((db > db.max() - 35).sum()) / 100

def slow_down(a, sr, factor):
    """Rubber Band tempo change (pitch and formants kept), speech level kept."""
    from scipy.io import wavfile
    with tempfile.TemporaryDirectory() as d:
        wavfile.write(f"{d}/i.wav", sr, np.asarray(a, np.float32))
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f"{d}/i.wav", "-af",
                        f"rubberband=tempo={factor:.4f}:pitchq=quality:transients=smooth:formant=preserved", "-c:a", "pcm_f32le", f"{d}/o.wav"], check=True)
        b = wavfile.read(f"{d}/o.wav")[1].astype(np.float32)
    la, lb = measure(a, sr)[2], measure(b, sr)[2]
    if not np.isnan(la) and not np.isnan(lb): b = b * 10 ** ((la - lb) / 20)
    return b

def match(takes, sr, tgt=None, texts=None):
    """takes: list of float32 arrays; texts: the words of each take (to find takes the model rushed).
    Returns (new takes, report rows, targets)."""
    if texts:   # a take spoken 20% faster than the rest (characters per second of voice) is slowed to 1.1 times the median
        rate = [len(t) / max(0.5, voiced_seconds(a, sr)) for a, t in zip(takes, texts)]; m = float(np.median(rate))
        takes = [slow_down(a, sr, max(1 / 1.25, 1.1 * m / r)) if r > 1.2 * m else a for a, r in zip(takes, rate)]
    stats = [measure(a, sr) for a in takes]
    tgt = tgt or targets(stats, [len(a) for a in takes])
    out, rep = [], []
    for a, (p, c, l) in zip(takes, stats):
        b, row = a.copy(), {"pitch_off": None, "shelf_db": 0.0, "gain_db": 0.0}
        if not np.isnan(p) and abs(p - tgt[0]) > PITCH_MIN:
            st = float(np.clip(tgt[0] - p, -PITCH_MAX, PITCH_MAX)); b = pitch_shift(b, sr, st); row["pitch_off"] = round(p - tgt[0], 2); row["pitch_shift"] = round(st, 2)
        if not np.isnan(c):
            best = (abs(np.log(c / tgt[1])), 0.0)
            for g in np.arange(-10, 10.01, 0.5):
                if g == 0: continue
                c2 = measure(shelf(b, sr, g), sr)[1]
                if not np.isnan(c2) and abs(np.log(c2 / tgt[1])) < best[0]: best = (abs(np.log(c2 / tgt[1])), float(g))
            if best[1]: b = shelf(b, sr, best[1]); row["shelf_db"] = best[1]
        l2 = measure(b, sr)[2]
        if not np.isnan(l2):
            g = float(np.clip(tgt[2] - l2, -9, 9)); b = (b * 10 ** (g / 20)).astype(np.float32); row["gain_db"] = round(g, 1)
        out.append(b); rep.append(row)
    return out, rep, tgt

def distance(st, tgt):
    """How far one take sits from the voiceover's median: 2 semitones of pitch count as much as 20% of tone."""
    p, c, _ = st; d = 0.0
    if not np.isnan(p): d += abs(p - tgt[0]) / 2
    if not np.isnan(c): d += abs(np.log(c / tgt[1])) / np.log(1.2)
    return d

def join_problems(takes, sr):
    """Joins where the voice still changes after matching: [(k, k+1, text)]; the later index is the take to re-make
    unless the earlier one is further from the median."""
    stats = [measure(a, sr) for a in takes]; tgt = targets(stats, [len(a) for a in takes]); out = []
    for k in range(len(takes) - 1):
        (p1, c1, l1), (p2, c2, l2) = stats[k], stats[k + 1]; bits = []
        if not np.isnan(p1) and not np.isnan(p2) and abs(p2 - p1) >= JOIN_PITCH: bits.append(f"pitch {p2 - p1:+.1f} semitones")
        if not np.isnan(c1) and not np.isnan(c2) and (c2 / c1 >= JOIN_TONE or c1 / c2 >= JOIN_TONE): bits.append(f"tone {(c2 / c1 - 1) * 100:+.0f}%")
        if not np.isnan(l1) and not np.isnan(l2) and abs(l2 - l1) >= JOIN_LEVEL: bits.append(f"level {l2 - l1:+.1f} dB")
        if bits:
            bad = k if distance(stats[k], tgt) > distance(stats[k + 1], tgt) else k + 1
            out.append((k, bad, "voice changes at the join: " + ", ".join(bits)))
    return out, stats, tgt

if __name__ == "__main__":
    from scipy.io import wavfile
    sr, a = wavfile.read(sys.argv[1]); a = a.astype(np.float32) / (32768.0 if a.dtype == np.int16 else 1.0)
    if a.ndim > 1: a = a.mean(1)
    T = json.load(open(sys.argv[2]))["takes"]
    cuts = [(int(t["s"] * sr), int(t["e"] * sr)) for t in T]
    takes = [a[s:e] for s, e in cuts]
    new, rep, tgt = match(takes, sr)
    b = a.copy()
    for (s, e), x in zip(cuts, new): b[s:e] = x
    pk = np.abs(b).max()
    if pk > 0.95: b *= 0.95 / pk
    wavfile.write(sys.argv[3], sr, b.astype(np.float32))
    probs, _, _ = join_problems(new, sr)
    print("targets", [round(x, 2) for x in tgt], "takes", len(takes), "pitch-shifted", sum(1 for r in rep if r.get("pitch_shift")),
          "joins still changing", len(probs))
    for k, bad, txt in probs: print("  join", k, "->", k + 1, txt)
