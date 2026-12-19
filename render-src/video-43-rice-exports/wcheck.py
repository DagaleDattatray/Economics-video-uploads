# list W_(i, "word"[, nth]) calls in body.py whose word is not found in the aligned timeline
import re, sys, os
sys.path.insert(0, os.path.abspath(sys.argv[1])); os.chdir(sys.argv[1])
from timeline import wt
src = open("body.py").read()
bad = set()
for m in re.finditer(r'W_\((\d+),\s*"([^"]+)"(?:,\s*(\d+))?', src):
    i, w, n = int(m.group(1)), m.group(2), int(m.group(3) or 0)
    try: wt(i, w, n)
    except Exception as e: bad.add((i, w, n))
print("missing:", sorted(bad) if bad else "none")
