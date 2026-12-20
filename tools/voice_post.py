"""Finish A/B clips: loudness and optional pace and polish. Usage: python tools/voice_post.py RAW_WAV CHAIN OUT_MP3
CHAIN: live (single-pass loudnorm, exactly like the live join step), plain, calm (6% slower), calmpolish."""
import json, subprocess, sys
raw, chain, out = sys.argv[1:4]
POLISH = ("highpass=f=75,equalizer=f=220:t=q:w=1.0:g=-2.5,equalizer=f=3200:t=q:w=1.1:g=2,"
          "treble=g=2:f=7500,deesser=i=0.3:m=0.5:f=0.5,"
          "acompressor=threshold=-22dB:ratio=2.2:attack=10:release=180:makeup=2")
SOFT = ("highpass=f=70,equalizer=f=250:t=q:w=1.0:g=-1.5,deesser=i=0.25:m=0.5:f=0.5,"
        "acompressor=threshold=-20dB:ratio=1.8:attack=12:release=200:makeup=1.5")
pre = {"live": "", "plain": "", "calm": "atempo=0.94", "calmpolish": "atempo=0.94," + POLISH,
       "soft": SOFT, "calmsoft": "atempo=0.94," + SOFT}[chain]
def ff(args): return subprocess.run(["ffmpeg", "-hide_banner", "-y"] + args, capture_output=True, text=True)
if chain == "live":
    r = ff(["-loglevel", "error", "-i", raw, "-af", "loudnorm=I=-16:TP=-1.5", "-b:a", "192k", out])
else:
    a = (pre + "," if pre else "") + "loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json"
    r = ff(["-i", raw, "-af", a, "-f", "null", "-"])
    m = json.loads(r.stderr[r.stderr.rfind("{"):r.stderr.rfind("}") + 1])
    ln = ("loudnorm=I=-16:TP=-1.5:LRA=11:linear=true:measured_I={input_i}:measured_TP={input_tp}:"
          "measured_LRA={input_lra}:measured_thresh={input_thresh}:offset={target_offset}").format(**m)
    r = ff(["-loglevel", "error", "-i", raw, "-af", (pre + "," if pre else "") + ln, "-ar", "48000", "-b:a", "192k", out])
if r.returncode: print(r.stderr); sys.exit(1)
print("made", out)
