"""A/B test of voice settings on one passage (test only, nothing here is used for real videos yet).
Usage: python tools/voice_ab.py MODEL_ID SCRIPT REF_WAV VARIANT SEED OUT_WAV
VARIANT is one of:
  current   - exactly like the live job: lines joined into chunks of up to 220 characters,
              cfg 2.0, 10 steps, a fixed 0.35 s gap between chunks, words as written
  s25       - one sentence per call, cfg 2.0, 25 steps, respelled hard words,
              silence trimmed around each sentence and natural pauses between them
  s25c16    - the same with cfg 1.6
Prints nothing about the private reference (logs in this repo are public).
"""
import os, re, sys, json, time, numpy as np, soundfile as sf, torch
from voxcpm import VoxCPM

model_id, script, ref, variant, seed, out = sys.argv[1:7]
seed = int(seed)
prompt_text = open(ref.rsplit(".", 1)[0] + ".txt").read().strip()
lines = [l.strip() for l in open(script, encoding="utf-8") if l.strip()]

CFG = {"current": (2.0, 10), "s25": (2.0, 25), "s25c16": (1.6, 25)}[variant]

def respell(s):
    table = json.load(open(os.path.join(os.path.dirname(__file__), "..", "tune-ab", "respell.json")))
    for k in sorted(table, key=len, reverse=True):
        s = re.sub(r"(?<![A-Za-z])" + re.escape(k) + r"(?![A-Za-z])", table[k], s)
    return s

torch.set_num_threads(os.cpu_count() or 2)
extra = {"lora_weights_path": os.environ["LORA"]} if os.environ.get("LORA") else {}
model = VoxCPM.from_pretrained(model_id, load_denoiser=False, **extra)
sr = model.tts_model.sample_rate
cache = model.tts_model.build_prompt_cache(prompt_text=prompt_text, prompt_wav_path=ref)

def gen(text, i):
    res = model.tts_model._generate_with_prompt_cache(
        target_text=text, prompt_cache=cache, min_len=2, max_len=4096,
        inference_timesteps=CFG[1], cfg_value=CFG[0],
        retry_badcase=True, retry_badcase_max_times=3, retry_badcase_ratio_threshold=6.0,
        streaming=False, seed=seed + i)
    wav = next(res)[0].squeeze(0).cpu().numpy(); res.close()
    return np.asarray(wav, dtype=np.float32).reshape(-1)

def trim(w):
    """Cut silence and stray sounds at both ends, keep a short natural lead-in and tail."""
    hop = int(0.01 * sr); n = len(w) // hop
    e = 20 * np.log10(np.sqrt((w[: n * hop].reshape(n, hop) ** 2).mean(1)) + 1e-9)
    act = np.where(e > e.max() - 42)[0]
    if len(act) == 0: return w
    # drop a short blip (under 0.15 s) that comes after a silence of over 0.3 s at the very end:
    # a stray murmur after the sentence
    runs = np.split(act, np.where(np.diff(act) > 30)[0] + 1)
    while len(runs) > 1 and len(runs[-1]) < 15:
        runs = runs[:-1]
    last = runs[-1][-1]
    a = max(0, (act[0] - 5) * hop); b = min(len(w), (last + 12) * hop)
    w = w[a:b].copy()
    fi, fo = int(0.008 * sr), int(0.03 * sr)
    w[:fi] *= np.linspace(0, 1, fi); w[-fo:] *= np.linspace(1, 0, fo)
    return w

def sil(sec): return np.zeros(int(sr * sec), dtype=np.float32)

t0 = time.time(); pieces = []
if variant == "current":
    chunks, cur = [], ""
    for l in lines:
        if cur and len(cur) + len(l) + 1 > 220: chunks.append(cur); cur = l
        else: cur = (cur + " " + l).strip()
    if cur: chunks.append(cur)
    for i, c in enumerate(chunks):
        pieces += [gen(c, i), sil(0.35)]
else:
    i = 0
    for l in lines:
        sents = [s for s in re.split(r"(?<=[.!?])\s+", l) if s.strip()]
        for j, s in enumerate(sents):
            pieces.append(trim(gen(respell(s), i))); i += 1
            last_in_line = j == len(sents) - 1
            if not last_in_line: gap = 0.42
            elif s.endswith("?"): gap = 0.65
            elif len(l.split()) <= 7: gap = 0.75
            else: gap = 0.58
            pieces.append(sil(gap))
audio = np.concatenate(pieces)
sf.write(out, audio, sr)
print(f"{variant} seed {seed}: {len(audio) / sr:.1f}s in {time.time() - t0:.0f}s", flush=True)
