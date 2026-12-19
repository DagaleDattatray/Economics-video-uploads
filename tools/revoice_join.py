"""Join a script's parts, slow 6% (pitch kept), two-pass loudness, MP3. Usage: python tools/revoice_join.py NAME IN_DIR OUT_MP3
Also writes OUT_MP3 with .sentences.json: start and end of every sentence in the final audio."""
import glob, json, subprocess, sys, numpy as np, soundfile as sf
name, d, out = sys.argv[1:4]
TEMPO = 0.94
files = sorted(glob.glob(f"{d}/{name}--p*.wav"))
audio, marks, off, sr = [], [], 0.0, None
for f in files:
    a, sr = sf.read(f, dtype="float32"); m = json.load(open(f + ".json"))
    for s in m["sentences"]: marks.append({**s, "s": round((s["s"] + off) / TEMPO, 3), "e": round((s["e"] + off) / TEMPO, 3)})
    audio.append(a); off += len(a) / sr
sf.write("/tmp/joined.wav", np.concatenate(audio), sr)
pre = f"atempo={TEMPO}"
r = subprocess.run(["ffmpeg", "-hide_banner", "-i", "/tmp/joined.wav", "-af", pre + ",loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"], capture_output=True, text=True)
m = json.loads(r.stderr[r.stderr.rfind("{"):r.stderr.rfind("}") + 1])
ln = ("loudnorm=I=-16:TP=-1.5:LRA=11:linear=true:measured_I={input_i}:measured_TP={input_tp}:"
      "measured_LRA={input_lra}:measured_thresh={input_thresh}:offset={target_offset}").format(**m)
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", "/tmp/joined.wav", "-af", pre + "," + ln, "-ar", "48000", "-b:a", "192k", out], check=True)
json.dump({"tempo": TEMPO, "parts": len(files), "sentences": marks}, open(out[:-4] + ".sentences.json", "w"), indent=0)
print(name, len(files), "parts,", round(off / TEMPO, 1), "s")
