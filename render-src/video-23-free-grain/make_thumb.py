import cairo, math, sys
from common import *
from fx import *
from obj23 import kothi, grain_stream, grain_heap, ration_card
out = sys.argv[1]
W2, H2 = 1280, 720
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W2, H2); c = cairo.Context(s)
g = cairo.LinearGradient(0, 0, W2, H2); g.add_color_stop_rgb(0, *NAVY1[:3]); g.add_color_stop_rgb(1, *NAVY0[:3]); c.set_source(g); c.paint()
glow(c, 940, 380, 380, AMBER, 0.2)
c.save(); c.translate(380, 40); c.scale(0.62, 0.62)
m = kothi(c, 960, 860, 380, 760, 1.0, 0.85, 0.3, cut=1.0, plug=1.0)
grain_heap(c, m[0] + 90, 1010, 420, 150, 1.0)
grain_stream(c, m[0] + 14, m[1] + 6, 960, 16, 1.0, 0.3, seed=9)
c.restore()
ration_card(c, 760, 610, 190, 1.0, rot=0.12)
gl = cairo.LinearGradient(0, 0, 660, 0); gl.add_color_stop_rgba(0, *NAVY0[:3], 0.96); gl.add_color_stop_rgba(0.82, *NAVY0[:3], 0.8); gl.add_color_stop_rgba(1, *NAVY0[:3], 0.0)
c.set_source(gl); c.rectangle(0, 0, 660, 720); c.fill()
flag_circle(c, "in", 92, 96, 38, 1.0)
font(c, 40, "Bold"); text(c, "Free grain, every month", 148, 110, MUTED, shadow=1)
font(c, 120, "Black"); text(c, "81 crore", 54, 266, WHITE, shadow=1)
font(c, 40, "Bold"); text(c, "people get it", 60, 340, WHITE, shadow=1)
c.set_source_rgba(*AMBER[:3], 1); rrect(c, 46, 370, 545, 130, 16); c.fill()
font(c, 92, "Black"); text(c, "Who pays?", 70, 468, INK)
s.write_to_png(out)
