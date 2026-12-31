"""Clean-reference test (31 Dec 2026): one paragraph per take, no slowing, no EQ, 3 seeds. Usage: speak_test.py REF.wav PASSAGE OUTDIR SEED"""
import sys, os, numpy as np, soundfile as sf, torch
from voxcpm import VoxCPM
ref, passage, out, seed = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4])
torch.set_num_threads(os.cpu_count() or 2)
m = VoxCPM.from_pretrained("openbmb/VoxCPM2", load_denoiser=False); sr = m.tts_model.sample_rate
pt = open(ref[:-4] + ".txt").read().strip(); a = []
for t in [l.strip() for l in open(passage) if l.strip()]:
    torch.manual_seed(seed); np.random.seed(seed)
    w = np.asarray(m.generate(text=t, prompt_wav_path=ref, prompt_text=pt, reference_wav_path=ref, cfg_value=2.0, inference_timesteps=16,
        retry_badcase=True, retry_badcase_max_times=2, retry_badcase_ratio_threshold=6.0), np.float32).reshape(-1)
    a += [w, np.zeros(int(.35 * sr), np.float32)]
os.makedirs(out, exist_ok=True); n = os.path.basename(ref)[:-4]
sf.write(f"{out}/{n}-{seed}.wav", np.concatenate(a), sr); print(n, seed, sr, sum(map(len, a)) / sr)
