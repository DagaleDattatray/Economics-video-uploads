# usage: python3 stills.py <srcdir> <outdir> t1 t2 ... ; 4 processes, prints ERR per frame
import sys, os, subprocess
src, out = os.path.abspath(sys.argv[1]), os.path.abspath(sys.argv[2]); ts = sys.argv[3:]
os.makedirs(out, exist_ok=True)
code = """
import sys, os, traceback, cairo
sys.path.insert(0, SRC); os.chdir(SRC); sys.argv = ['render.py', 'x']
import render
for ts in TS:
    t = float(ts)
    try:
        d = render.render_frame(int(round(t * render.FPS)))
        cairo.ImageSurface.create_for_data(bytearray(d), cairo.FORMAT_ARGB32, render.W, render.H).write_to_png(f"{OUT}/f_{t:07.2f}.png")
    except Exception as e:
        print('ERR t=%s %r' % (ts, e)); traceback.print_exc(limit=4)
"""
ps = []
for i in range(4):
    c = ts[i::4]
    if c: ps.append(subprocess.Popen([sys.executable, "-c", f"SRC={src!r}; OUT={out!r}; TS={c!r}\n" + code]))
for p in ps: p.wait()
