"""Clean a voice file with ClearerVoice-Studio (Apache-2.0): MossFormer2_SE_48K denoise and/or MossFormer2_SR_48K
bandwidth extension (rebuilds the missing high frequencies so a 16-24 kHz voice sounds like a 48 kHz one).
Usage: python tools/enhance.py IN_WAV OUT_WAV [se|sr|se+sr]"""
import os, sys, shutil, subprocess, tempfile
from clearvoice import ClearVoice
src, dst, mode = sys.argv[1], sys.argv[2], (sys.argv[3] if len(sys.argv) > 3 else "sr")
d = tempfile.mkdtemp(); cur = os.path.join(d, "in.wav")
subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", src, "-ac", "1", "-ar", "48000", cur], check=True)
for step in mode.split("+"):
    task, name = {"se": ("speech_enhancement", "MossFormer2_SE_48K"), "sr": ("speech_super_resolution", "MossFormer2_SR_48K")}[step]
    cv = ClearVoice(task=task, model_names=[name])
    o = cv(input_path=cur, online_write=False)
    nxt = os.path.join(d, step + ".wav"); cv.write(o, output_path=nxt); cur = nxt
shutil.copy(cur, dst); print("enhanced", mode)
