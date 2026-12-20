"""Join a script's voice 4 parts: 6% slower (pitch kept), light polish (the chain in his voice-4 sample:
highpass 70 Hz, -1.5 dB at 250 Hz, +3.5 dB treble from 6 kHz, de-ess, gentle 1.8:1 compressor), two-pass
loudness to -16 LUFS, 48 kHz MP3. Usage: python tools/voice4_join.py NAME IN_DIR OUT_MP3
Also writes NAME.takes.json (start/end of every take in the final audio, with its script line numbers)."""
import glob, json, subprocess, sys, numpy as np, soundfile as sf
name, d, out = sys.argv[1:4]
TEMPO = 0.94
POLISH = ("highpass=f=70,equalizer=f=250:t=q:w=1.0:g=-1.5,treble=g=3.5:f=6000,deesser=i=0.25:m=0.5:f=0.5,"
          "acompressor=threshold=-20dB:ratio=1.8:attack=12:release=200:makeup=1.5")
files = sorted(glob.glob(f"{d}/{name}--p*.wav"))
audio, marks, off, sr = [], [], 0.0, None
for f in files:
    a, sr = sf.read(f, dtype="float32"); m = json.load(open(f + ".json"))
    for s in m["takes"]: marks.append({**s, "s": round((s["s"] + off) / TEMPO, 3), "e": round((s["e"] + off) / TEMPO, 3)})
    audio.append(a); off += len(a) / sr
sf.write("/tmp/joined.wav", np.concatenate(audio), sr)
pre = f"atempo={TEMPO},{POLISH}"
r = subprocess.run(["ffmpeg", "-hide_banner", "-i", "/tmp/joined.wav", "-af", pre + ",loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"], capture_output=True, text=True)
m = json.loads(r.stderr[r.stderr.rfind("{"):r.stderr.rfind("}") + 1])
ln = ("loudnorm=I=-16:TP=-1.5:LRA=11:linear=true:measured_I={input_i}:measured_TP={input_tp}:"
      "measured_LRA={input_lra}:measured_thresh={input_thresh}:offset={target_offset}").format(**m)
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", "/tmp/joined.wav", "-af", pre + "," + ln, "-ar", "48000", "-b:a", "192k", out], check=True)
json.dump({"tempo": TEMPO, "parts": len(files), "takes": marks}, open(out[:-4] + ".takes.json", "w"), indent=0)
print(name, len(files), "parts,", round(off / TEMPO, 1), "s")
