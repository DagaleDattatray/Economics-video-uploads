# print still times: one per spoken line (start + 0.7 s and line end - 0.2 s), plus mid-transition and the last frame before each transition
import sys, os
src = sys.argv[1]; sys.path.insert(0, src); os.chdir(src); sys.argv = ['x']
import scenes as S
from timeline import L, LE, DUR
ts = set()
i = 0
while True:
    try: a = L(i); b = LE(i)
    except Exception: break
    ts.add(round(a + 0.7, 2)); ts.add(round(b - 0.2, 2)); i += 1
for row in S.TABLE[1:]:
    t0, dur = row[0], row[3]
    ts.add(round(t0 + dur / 2, 2)); ts.add(round(t0 - 0.05, 2))
ts.add(round(DUR - 1, 2))
print(" ".join(f"{t:.2f}" for t in sorted(x for x in ts if 0 <= x < DUR)))
