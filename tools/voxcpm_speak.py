"""Voice a script with VoxCPM (Apache-2.0, code and weights).
Copied from the private voice repo; prints nothing about the private reference.
Usage: python tools/voxcpm_speak.py MODEL_ID SCRIPT REF_WAV OUT_WAV
"""
import os, sys, time, numpy as np, soundfile as sf
from faster_whisper import WhisperModel
from voxcpm import VoxCPM

model_id, script, ref, out = sys.argv[1:5]
import os
txt = ref.rsplit(".", 1)[0] + ".txt"
if os.path.exists(txt):
    prompt_text = open(txt).read().strip()
else:
    segs, _ = WhisperModel("small.en", device="cpu", compute_type="int8").transcribe(ref, beam_size=5)
    prompt_text = " ".join(s.text.strip() for s in segs)
# The reference transcript is private, so it is never printed (logs in this repo are public).
raw = [l.strip() for l in open(script, encoding="utf-8") if l.strip()]
# Join short lines into chunks: fewer calls, fewer runaway retries on very short sentences.
limit = int(os.environ.get("CHUNK_CHARS", "220"))
lines, cur = [], ""
for l in raw:
    if cur and len(cur) + len(l) + 1 > limit:
        lines.append(cur); cur = l
    else:
        cur = (cur + " " + l).strip()
if cur: lines.append(cur)
import torch
torch.set_num_threads(os.cpu_count() or 2)
t0 = time.time()
extra = {}
if os.environ.get("LORA"):
    extra["lora_weights_path"] = os.environ["LORA"]
model = VoxCPM.from_pretrained(model_id, load_denoiser=False, **extra)
gen_extra = {}
if os.environ.get("CFG"): gen_extra["cfg_value"] = float(os.environ["CFG"])
if os.environ.get("STEPS"): gen_extra["inference_timesteps"] = int(os.environ["STEPS"])
sr = model.tts_model.sample_rate
print(f"model loaded in {time.time() - t0:.0f}s")
pieces, t1 = [], time.time()
cache = None
if "VoxCPM2" not in model_id and hasattr(model.tts_model, "build_prompt_cache"):
    cache = model.tts_model.build_prompt_cache(prompt_text=prompt_text, prompt_wav_path=ref)
    print(f"reference prepared once in {time.time() - t1:.0f}s", flush=True)
for n, line in enumerate(lines, 1):
    ls = time.time()
    if cache is not None:
        res = model.tts_model._generate_with_prompt_cache(
            target_text=line, prompt_cache=cache, min_len=2, max_len=4096,
            inference_timesteps=gen_extra.get("inference_timesteps", 10), cfg_value=gen_extra.get("cfg_value", 2.0),
            retry_badcase=True, retry_badcase_max_times=3, retry_badcase_ratio_threshold=6.0, streaming=False)
        out_wav = next(res); res.close()
        wav = out_wav[0].squeeze(0).cpu().numpy()
    else:
        kw = dict(text=line, prompt_wav_path=ref, prompt_text=prompt_text, **gen_extra)
        wav = model.generate(reference_wav_path=ref, **kw) if "VoxCPM2" in model_id else model.generate(**kw)
    wav = np.asarray(wav, dtype=np.float32).reshape(-1)
    pieces += [wav, np.zeros(int(sr * 0.35), dtype=np.float32)]
    print(f"line {n}/{len(lines)}: {len(wav) / sr:.1f}s of audio in {time.time() - ls:.0f}s", flush=True)
audio = np.concatenate(pieces)
sf.write(out, audio, sr)
secs = len(audio) / sr; took = time.time() - t1
print(f"DONE voxcpm {model_id}: {secs:.1f}s of audio in {took:.0f}s on CPU ({took / secs:.1f}x real time)")
