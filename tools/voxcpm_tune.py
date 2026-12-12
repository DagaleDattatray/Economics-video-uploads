"""Try several VoxCPM generation settings on one short script, same seed for each.
Usage: python tools/voxcpm_tune.py MODEL_ID SCRIPT REF_WAV VARIANTS_JSON SEED OUT_DIR
Prints nothing about the private reference (logs in this repo are public).
"""
import os, sys, json, time, numpy as np, soundfile as sf, torch
from voxcpm import VoxCPM

model_id, script, ref, vfile, seed, out_dir = sys.argv[1:7]
seed = int(seed)
os.makedirs(out_dir, exist_ok=True)
prompt_text = open(ref.rsplit(".", 1)[0] + ".txt").read().strip()
raw = [l.strip() for l in open(script, encoding="utf-8") if l.strip()]

def chunks(limit):
    out, cur = [], ""
    for l in raw:
        if cur and len(cur) + len(l) + 1 > limit:
            out.append(cur); cur = l
        else:
            cur = (cur + " " + l).strip()
    if cur: out.append(cur)
    return out

torch.set_num_threads(os.cpu_count() or 2)
extra = {"lora_weights_path": os.environ["LORA"]} if os.environ.get("LORA") else {}
model = VoxCPM.from_pretrained(model_id, load_denoiser=False, **extra)
sr = model.tts_model.sample_rate
cache = model.tts_model.build_prompt_cache(prompt_text=prompt_text, prompt_wav_path=ref)
for v in json.load(open(vfile)):
    t0 = time.time(); pieces = []
    for i, line in enumerate(chunks(v.get("chunk", 220))):
        res = model.tts_model._generate_with_prompt_cache(
            target_text=line, prompt_cache=cache, min_len=2, max_len=4096,
            inference_timesteps=v.get("steps", 10), cfg_value=v.get("cfg", 2.0),
            retry_badcase=True, retry_badcase_max_times=3, retry_badcase_ratio_threshold=6.0,
            streaming=False, seed=seed + i)
        wav = next(res)[0].squeeze(0).cpu().numpy(); res.close()
        pieces += [np.asarray(wav, dtype=np.float32).reshape(-1), np.zeros(int(sr * v.get("gap", 0.35)), dtype=np.float32)]
    audio = np.concatenate(pieces)
    sf.write(f"{out_dir}/{v['name']}-s{seed}.wav", audio, sr)
    print(f"{v['name']} seed {seed}: {len(audio)/sr:.1f}s in {time.time()-t0:.0f}s", flush=True)
