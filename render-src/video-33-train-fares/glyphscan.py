# usage: python3 glyphscan.py <srcdir> <step_s> [nproc]; lists every string drawn with a glyph the font lacks
import sys, os, subprocess
src = os.path.abspath(sys.argv[1]); step = float(sys.argv[2]); n = int(sys.argv[3]) if len(sys.argv) > 3 else 2
code = r"""
import sys, os
sys.path.insert(0, SRC); os.chdir(SRC); sys.argv = ['render.py', 'x']
import render, common
seen = {}; cache = {}
orig = common._draw_text
def chk(ctx, s, x, y, spacing):
    key = (ctx.get_font_face().get_family() if hasattr(ctx.get_font_face(),'get_family') else id(ctx.get_font_face()), s)
    if key not in cache:
        gl = ctx.get_scaled_font().text_to_glyphs(0, 0, s, False)
        g = gl[0] if isinstance(gl, tuple) else gl
        cache[key] = any(gg.index == 0 for gg in g) and s.strip() != ''
    if cache[key] and s not in seen: seen[s] = T[0]
    return orig(ctx, s, x, y, spacing)
common._draw_text = chk
T = [0]
for f in FR:
    T[0] = f / render.FPS
    render.render_frame(f)
for s, t in seen.items(): print('MISSING t=%.1f %r' % (t, s))
"""
import importlib
sys.path.insert(0, src); os.chdir(src)
dur = float(open(os.path.join(src, 'timeline.json')).read() and __import__('json').load(open('timeline.json')).get('duration', 0) or 0)
fps = 30
frames = [int(k * step * fps) for k in range(int(dur / step) + 1)]
ps = [subprocess.Popen([sys.executable, "-c", f"SRC={src!r}; FR={frames[i::n]!r}\n" + code]) for i in range(n)]
for p in ps: p.wait()
