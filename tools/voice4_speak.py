"""Voice 4 (his pick, 20 Dec 2026): his own voice with VoxCPM2 (Apache-2.0, 48 kHz), hi-fi clone from his
"New voice sample" reference, two script lines per take (smoother pitch than one sentence per take), cfg 2.0,
16 steps, hard words respelled (voice4/respell.json), silence and stray sounds trimmed, 0.7 s between takes.
A take that is far too short or long for its text is re-made (up to 3 tries).
Guard (his yes, 22 Dec 2026): a take where the model stopped while still sounding (last word cut short, as with
"yourself" in Stats Ep 1) is re-made too; see cut_at_end().
Usage: python tools/voice4_speak.py PART_TXT REF_WAV OUT_WAV   (PART_TXT rows: "<line>\t<text>")
Writes OUT_WAV and OUT_WAV.json (start/end of each take with its line numbers).
Prints nothing about the private reference (logs in this repo are public)."""
import os, re, sys, json, time, numpy as np, soundfile as sf
CFG, STEPS, MAXC = 2.0, 16, 300
HERE = os.path.dirname(os.path.abspath(__file__))
table = json.load(open(os.path.join(HERE, "..", "voice4", "respell.json")))
M = {}
def respell(s):
    for k in sorted(table, key=len, reverse=True):
        s = re.sub(r"(?<![A-Za-z])" + re.escape(k) + r"(?![A-Za-z])", table[k], s)
    return s
def load(ref):
    import torch
    from voxcpm import VoxCPM
    torch.set_num_threads(os.cpu_count() or 2)
    M["m"] = VoxCPM.from_pretrained("openbmb/VoxCPM2", load_denoiser=False)
    M["sr"] = M["m"].tts_model.sample_rate; M["ref"] = ref
    M["pt"] = open(ref.rsplit(".", 1)[0] + ".txt").read().strip()
    return M["sr"]
def gen(text, seed):
    import torch
    torch.manual_seed(seed); np.random.seed(seed)
    w = M["m"].generate(text=text, prompt_wav_path=M["ref"], prompt_text=M["pt"], reference_wav_path=M["ref"],
                        cfg_value=CFG, inference_timesteps=STEPS,
                        retry_badcase=True, retry_badcase_max_times=2, retry_badcase_ratio_threshold=6.0)
    return np.asarray(w, np.float32).reshape(-1)
def trim(w):
    sr = M["sr"]; hop = int(0.01 * sr); n = len(w) // hop
    if n < 5: return w
    e = 20 * np.log10(np.sqrt((w[: n * hop].reshape(n, hop) ** 2).mean(1)) + 1e-9)
    act = np.where(e > e.max() - 42)[0]
    if len(act) == 0: return w
    runs = np.split(act, np.where(np.diff(act) > 30)[0] + 1)
    while len(runs) > 1 and len(runs[-1]) < 15: runs = runs[:-1]
    a = max(0, (act[0] - 5) * hop); b = min(len(w), (runs[-1][-1] + 12) * hop)
    w = w[a:b].copy(); fi, fo = int(0.008 * sr), int(0.03 * sr)
    w[:fi] *= np.linspace(0, 1, fi); w[-fo:] *= np.linspace(1, 0, fo)
    return w
def cut_at_end(w, sr=None):
    """True when the model's output stops while the voice is still sounding, so the last word is cut short.
    trim() keeps 0.12 s after the last frame within 42 dB of the loudest; on a natural end that tail is quiet. If a
    frame 40 to 110 ms before the end (before the 30 ms fade) is still within 25 dB of the loudest, the voice was
    still going when the output ran out. Tested on the Stats Ep 1 raw takes (63): it flags the take with the cut
    "that range" (-17.6 dB) and 3 others between -19 and -22 dB; natural ends sit at -27 dB or lower."""
    sr = sr or M["sr"]; hop = int(0.01 * sr); n = len(w) // hop
    if n < 20: return False
    e = 20 * np.log10(np.sqrt((w[: n * hop].reshape(n, hop) ** 2).mean(1)) + 1e-9)
    return bool(e[-11:-4].max() > e.max() - 25)
def sane(w, text):
    exp = max(0.8, len(text) / 15.0); d = len(w) / M["sr"]
    return 0.45 * exp < d < 2.0 * exp
def take(text, first_line, seed0):
    """One take of the text, made again (up to 2 more times) if its length is far off or its last word is cut short."""
    say = respell(text); best = None
    for attempt in range(3):
        w = trim(gen(say, seed0 + 1000 * attempt + first_line * 10))
        ok_len, cut = sane(w, say), cut_at_end(w)
        if ok_len and not cut: return w
        if best is None or (ok_len and not sane(best, say)): best = w
        print(f"line {first_line}: retake {attempt + 1} ({'last word cut short' if cut else 'length off'})", flush=True)
    return best
def plan_takes(rows):
    """Two lines per take unless together too long; a question ends a take; a short line (6 words or fewer,
    like a heading "Third, what the risks are.") is its own take, because the model rushes it when it leads
    into a long sentence. rows: [(line_no, text)]"""
    short = lambda x: len(x.split()) <= 6
    takes, i = [], 0
    while i < len(rows):
        ln, t = rows[i]
        if (i + 1 < len(rows) and len(t) + len(rows[i + 1][1]) <= MAXC and not t.rstrip().endswith("?")
                and not short(t) and not short(rows[i + 1][1])):
            takes.append(([int(ln), int(rows[i + 1][0])], t + " " + rows[i + 1][1])); i += 2
        else:
            takes.append(([int(ln)], t)); i += 1
    return takes
gap_after = lambda text: 0.75 if text.rstrip().endswith("?") else 0.7

if __name__ == "__main__":
    part, ref, out = sys.argv[1:4]
    SEED = int(os.environ.get("SEED", "42"))
    rows = [l.rstrip("\n").split("\t", 1) for l in open(part, encoding="utf-8") if l.strip()]
    sr = load(ref); t0 = time.time(); pieces, marks, pos = [], [], 0
    takes = plan_takes(rows)
    for lines, text in takes:
        w = take(text, lines[0], SEED)
        marks.append({"lines": lines, "text": text, "s": pos / sr, "e": (pos + len(w)) / sr})
        pieces.append(w); pos += len(w)
        g = int(sr * gap_after(text)); pieces.append(np.zeros(g, np.float32)); pos += g
        print(f"lines {lines} done", flush=True)
    a = np.concatenate(pieces); sf.write(out, a, sr)
    json.dump({"sr": sr, "duration": len(a) / sr, "takes": marks}, open(out + ".json", "w"))
    print(f"DONE {len(a) / sr:.1f}s of audio in {time.time() - t0:.0f}s, {len(takes)} takes")
