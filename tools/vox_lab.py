"""Voice lab (test only, 20 Dec 2026): try new free voice models on one short passage.
Usage: python tools/vox_lab.py VARIANT PASSAGE REF_WAV OUT_WAV
VARIANTS
  v15-v3      VoxCPM 1.5 + his LoRA, one sentence per call, cfg 1.6, 25 steps (= live "version 3")
  v2-sent     VoxCPM2 hi-fi clone (prompt audio + transcript + reference), one sentence per call
  v2-para     VoxCPM2 hi-fi clone, two lines per call (more natural flow, no tone steps inside a paragraph)
  v2-style    VoxCPM2 controllable clone (reference only) with a style instruction, two lines per call
  qwen3       Qwen3-TTS 1.7B Base voice clone, two lines per call
Env REF_CLEAN=1 means REF_WAV was already cleaned (denoised + widened to 48 kHz) by tools/enhance.py.
Prints nothing about the private reference (logs in this repo are public)."""
import os, re, sys, json, time, numpy as np, soundfile as sf, torch
variant, passage, ref, out = sys.argv[1:5]
SEED = 42
prompt_text = open(os.environ.get("REF_TXT", ref.rsplit(".", 1)[0] + ".txt")).read().strip()
lines = [l.strip() for l in open(passage, encoding="utf-8") if l.strip()]
table = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "revoice", "respell.json")))
def respell(s):
    for k in sorted(table, key=len, reverse=True):
        s = re.sub(r"(?<![A-Za-z])" + re.escape(k) + r"(?![A-Za-z])", table[k], s)
    return s
torch.set_num_threads(os.cpu_count() or 2)

def trim(w, sr):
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

def units():
    """(text, gap after) list. Sentence mode for v15-v3 / v2-sent, else two lines per unit."""
    u = []
    if variant in ("v15-v3", "v2-sent"):
        for l in lines:
            ss = [s for s in re.split(r"(?<=[.!?])\s+", l) if s.strip()]
            for j, s in enumerate(ss):
                last = j == len(ss) - 1
                u.append((s, 0.42 if not last else 0.65 if s.endswith("?") else 0.75 if len(l.split()) <= 7 else 0.58))
    else:
        for i in range(0, len(lines), 2):
            u.append((" ".join(lines[i:i + 2]), 0.7))
    return u

t0 = time.time()
if variant == "v15-v3":
    from voxcpm import VoxCPM
    m = VoxCPM.from_pretrained("openbmb/VoxCPM1.5", load_denoiser=False, lora_weights_path=os.environ["LORA"])
    sr = m.tts_model.sample_rate
    cache = m.tts_model.build_prompt_cache(prompt_text=prompt_text, prompt_wav_path=ref)
    def gen(text, i):
        r = m.tts_model._generate_with_prompt_cache(target_text=text, prompt_cache=cache, min_len=2, max_len=4096,
            inference_timesteps=25, cfg_value=1.6, retry_badcase=True, retry_badcase_max_times=3,
            retry_badcase_ratio_threshold=6.0, streaming=False, seed=SEED + i)
        w = next(r)[0].squeeze(0).cpu().numpy(); r.close(); return np.asarray(w, np.float32).reshape(-1)
elif variant.startswith("v2"):
    from voxcpm import VoxCPM
    m = VoxCPM.from_pretrained("openbmb/VoxCPM2", load_denoiser=False)
    sr = m.tts_model.sample_rate
    STYLE = "(Calm, warm and clear explainer voice, steady unhurried pace, friendly teacher)"
    def gen(text, i):
        torch.manual_seed(SEED + i); np.random.seed(SEED + i)
        if variant == "v2-style":
            w = m.generate(text=STYLE + text, reference_wav_path=ref, cfg_value=2.0, inference_timesteps=16)
        else:
            w = m.generate(text=text, prompt_wav_path=ref, prompt_text=prompt_text, reference_wav_path=ref,
                           cfg_value=2.0, inference_timesteps=16)
        return np.asarray(w, np.float32).reshape(-1)
elif variant == "qwen3":
    from qwen_tts import Qwen3TTSModel
    m = Qwen3TTSModel.from_pretrained("Qwen/Qwen3-TTS-12Hz-1.7B-Base", device_map="cpu", dtype=torch.float32)
    def gen(text, i):
        global sr
        torch.manual_seed(SEED + i)
        ws, sr = m.generate_voice_clone(text=text, language="English", ref_audio=ref, ref_text=prompt_text)
        return np.asarray(ws[0], np.float32).reshape(-1)
pieces = []
for i, (text, gap) in enumerate(units()):
    t1 = time.time(); w = trim(gen(respell(text), i), sr)
    print(f"unit {i}: {len(w) / sr:.1f}s audio in {time.time() - t1:.0f}s", flush=True)
    pieces += [w, np.zeros(int(sr * gap), np.float32)]
a = np.concatenate(pieces); sf.write(out, a, sr)
print(f"DONE {variant}: {len(a) / sr:.1f}s at {sr} Hz in {time.time() - t0:.0f}s", flush=True)
