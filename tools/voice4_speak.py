"""Voice 4 (his pick, 20 Dec 2026): his own voice with VoxCPM2 (Apache-2.0, 48 kHz), hi-fi clone from his
"New voice sample" reference, two script lines per take (smoother pitch than one sentence per take), cfg 2.0,
16 steps, hard words respelled (voice4/respell.json), silence and stray sounds trimmed, 0.7 s between takes.
A take that is far too short or long for its text is re-made (up to 3 tries).
Usage: python tools/voice4_speak.py PART_TXT REF_WAV OUT_WAV   (PART_TXT rows: "<line>\t<text>")
Writes OUT_WAV and OUT_WAV.json (start/end of each take with its line numbers).
Prints nothing about the private reference (logs in this repo are public)."""
import os, re, sys, json, time, numpy as np, soundfile as sf, torch
from voxcpm import VoxCPM
part, ref, out = sys.argv[1:4]
CFG, STEPS, SEED, MAXC = 2.0, 16, int(os.environ.get("SEED", "42")), 300
prompt_text = open(ref.rsplit(".", 1)[0] + ".txt").read().strip()
rows = [l.rstrip("\n").split("\t", 1) for l in open(part, encoding="utf-8") if l.strip()]
table = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "voice4", "respell.json")))
def respell(s):
    for k in sorted(table, key=len, reverse=True):
        s = re.sub(r"(?<![A-Za-z])" + re.escape(k) + r"(?![A-Za-z])", table[k], s)
    return s
torch.set_num_threads(os.cpu_count() or 2)
m = VoxCPM.from_pretrained("openbmb/VoxCPM2", load_denoiser=False)
sr = m.tts_model.sample_rate
def gen(text, seed):
    torch.manual_seed(seed); np.random.seed(seed)
    w = m.generate(text=text, prompt_wav_path=ref, prompt_text=prompt_text, reference_wav_path=ref,
                   cfg_value=CFG, inference_timesteps=STEPS)
    return np.asarray(w, np.float32).reshape(-1)
def trim(w):
    hop = int(0.01 * sr); n = len(w) // hop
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
def sane(w, text):
    exp = max(0.8, len(text) / 15.0); d = len(w) / sr
    return 0.45 * exp < d < 2.0 * exp
# two lines per take, unless together they are too long; a question ends a take
takes, i = [], 0
while i < len(rows):
    ln, t = rows[i]
    if i + 1 < len(rows) and len(t) + len(rows[i + 1][1]) <= MAXC and not t.rstrip().endswith("?"):
        takes.append(([int(ln), int(rows[i + 1][0])], t + " " + rows[i + 1][1])); i += 2
    else:
        takes.append(([int(ln)], t)); i += 1
t0 = time.time(); pieces, marks, pos = [], [], 0
for lines, text in takes:
    say = respell(text)
    for attempt in range(3):
        w = trim(gen(say, SEED + 1000 * attempt + lines[0] * 10))
        if sane(w, say): break
        print(f"lines {lines}: retake {attempt + 1}", flush=True)
    marks.append({"lines": lines, "s": pos / sr, "e": (pos + len(w)) / sr})
    pieces.append(w); pos += len(w)
    gap = 0.75 if text.rstrip().endswith("?") else 0.7
    pieces.append(np.zeros(int(sr * gap), np.float32)); pos += int(sr * gap)
    print(f"lines {lines} done", flush=True)
a = np.concatenate(pieces); sf.write(out, a, sr)
json.dump({"sr": sr, "duration": len(a) / sr, "takes": marks}, open(out + ".json", "w"))
print(f"DONE {len(a) / sr:.1f}s of audio in {time.time() - t0:.0f}s, {len(takes)} takes")
