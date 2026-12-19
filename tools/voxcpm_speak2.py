"""Voice part of a script with VoxCPM, sentence by sentence (the voice he picked on 19 Dec 2026, "version 3").
cfg 1.6, 25 steps, one sentence per call, hard words respelled, silence and stray sounds trimmed at both ends,
pauses chosen by punctuation. The 6% slower pace and loudness are applied later, in the join step.
Usage: python tools/voxcpm_speak2.py MODEL_ID PART_TXT REF_WAV OUT_WAV
PART_TXT lines look like "<line number>\t<text>". Writes OUT_WAV and OUT_WAV.json (sentence times).
Prints nothing about the private reference (logs in this repo are public).
"""
import os, re, sys, json, time, numpy as np, soundfile as sf, torch
from voxcpm import VoxCPM

model_id, part, ref, out = sys.argv[1:5]
CFG, STEPS, SEED = 1.6, 25, int(os.environ.get("SEED", "42"))
prompt_text = open(ref.rsplit(".", 1)[0] + ".txt").read().strip()
rows = [l.rstrip("\n").split("\t", 1) for l in open(part, encoding="utf-8") if l.strip()]
table = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "revoice", "respell.json")))

def respell(s):
    for k in sorted(table, key=len, reverse=True):
        s = re.sub(r"(?<![A-Za-z])" + re.escape(k) + r"(?![A-Za-z])", table[k], s)
    return s

torch.set_num_threads(os.cpu_count() or 2)
extra = {"lora_weights_path": os.environ["LORA"]} if os.environ.get("LORA") else {}
model = VoxCPM.from_pretrained(model_id, load_denoiser=False, **extra)
sr = model.tts_model.sample_rate
cache = model.tts_model.build_prompt_cache(prompt_text=prompt_text, prompt_wav_path=ref)

def gen(text, seed):
    res = model.tts_model._generate_with_prompt_cache(
        target_text=text, prompt_cache=cache, min_len=2, max_len=4096,
        inference_timesteps=STEPS, cfg_value=CFG,
        retry_badcase=True, retry_badcase_max_times=3, retry_badcase_ratio_threshold=6.0,
        streaming=False, seed=seed)
    wav = next(res)[0].squeeze(0).cpu().numpy(); res.close()
    return np.asarray(wav, dtype=np.float32).reshape(-1)

def trim(w):
    hop = int(0.01 * sr); n = len(w) // hop
    if n < 5: return w
    e = 20 * np.log10(np.sqrt((w[: n * hop].reshape(n, hop) ** 2).mean(1)) + 1e-9)
    act = np.where(e > e.max() - 42)[0]
    if len(act) == 0: return w
    runs = np.split(act, np.where(np.diff(act) > 30)[0] + 1)
    while len(runs) > 1 and len(runs[-1]) < 15:   # short blip after a long silence at the end
        runs = runs[:-1]
    a = max(0, (act[0] - 5) * hop); b = min(len(w), (runs[-1][-1] + 12) * hop)
    w = w[a:b].copy()
    fi, fo = int(0.008 * sr), int(0.03 * sr)
    w[:fi] *= np.linspace(0, 1, fi); w[-fo:] *= np.linspace(1, 0, fo)
    return w

def sane(w, text):
    """Rough length check: about 15 characters a second; far off means a runaway or cut take."""
    exp = max(0.8, len(text) / 15.0); d = len(w) / sr
    return 0.45 * exp < d < 2.2 * exp

t0 = time.time(); pieces, marks, pos, k = [], [], 0, 0
for ln, line in rows:
    sents = [s for s in re.split(r"(?<=[.!?])\s+", line.strip()) if s.strip()]
    for j, s in enumerate(sents):
        text = respell(s); w = None
        for attempt in range(3):
            w = trim(gen(text, SEED + 1000 * attempt + int(ln) * 10 + j))
            if sane(w, text): break
            print(f"line {ln}: retake {attempt + 1} ({len(w) / sr:.1f}s for {len(text)} chars)", flush=True)
        marks.append({"line": int(ln), "sent": j, "s": pos / sr, "e": (pos + len(w)) / sr})
        pieces.append(w); pos += len(w)
        last = j == len(sents) - 1
        gap = 0.42 if not last else 0.65 if s.endswith("?") else 0.75 if len(line.split()) <= 7 else 0.58
        pieces.append(np.zeros(int(sr * gap), np.float32)); pos += int(sr * gap); k += 1
    print(f"line {ln} done", flush=True)
audio = np.concatenate(pieces)
sf.write(out, audio, sr)
json.dump({"sr": sr, "duration": len(audio) / sr, "sentences": marks}, open(out + ".json", "w"))
print(f"DONE {len(audio) / sr:.1f}s of audio in {time.time() - t0:.0f}s, {k} sentences")
