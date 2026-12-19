# usage: evcheck.py <src>  -> EV kinds missing from audio GEN, and GEN functions that raise
import sys, os, re, traceback
src = sys.argv[1]; os.chdir(src); sys.path.insert(0, src)
code = open("audio.py").read()
cut = code.index("add(0.05, boom(2.2, 40), 0.5)")
sys.argv = ["audio.py", "x.mp3", "/tmp/x.wav"]
g = {"__name__": "audio_check"}
exec(compile(code[:cut], "audio.py", "exec"), g)
GEN = g["GEN"]
import scenes
kinds = sorted({e[1] for e in scenes.EV})
print("EV kinds missing", [k for k in kinds if k not in GEN])
bad = []
for k in kinds:
    if k in GEN:
        try: GEN[k]()
        except Exception as ex: bad.append((k, repr(ex)))
print("GEN errors", bad)
