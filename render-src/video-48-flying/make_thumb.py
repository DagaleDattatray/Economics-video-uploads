import cairo, math, sys
sys.argv = sys.argv[:2]
from common import *
from fx import *
from obj48 import *
import scenes as S
out = sys.argv[1]
W2, H2 = 1280, 720
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W2, H2); c = cairo.Context(s)
c.save(); c.scale(W2 / 1920, H2 / 1080)
S.stage(c, 1.0, 0, grid=0.2)
g = cairo.RadialGradient(1380, 600, 40, 1380, 600, 640); g.add_color_stop_rgba(0, *AMBER[:3], 0.22); g.add_color_stop_rgba(1, *AMBER[:3], 0.0)
c.set_source(g); c.rectangle(0, 0, 1920, 1080); c.fill()
cs = 420
chappal(c, 1380 - cs * 0.24, 640, cs, 1.0, -0.12, 1.0, 0.3, flip=True)
chappal(c, 1380 + cs * 0.24, 660, cs, 1.0, 0.12, 1.0, 0.3)
turboprop(c, 1500, 230, 230, 1.0, -0.12, 0.4)
c.restore()
gl = cairo.LinearGradient(0, 0, 760, 0); gl.add_color_stop_rgba(0, *NAVY0[:3], 0.97); gl.add_color_stop_rgba(0.8, *NAVY0[:3], 0.9); gl.add_color_stop_rgba(1, *NAVY0[:3], 0.0)
c.set_source(gl); c.rectangle(0, 0, 760, 720); c.fill()
flag_circle(c, "in", 92, 96, 38, 1.0)
font(c, 50, "Bold"); text(c, "India now has", 148, 112, MUTED, shadow=1)
font(c, 130, "Black"); text(c, "166 airports", 40, 270, WHITE, shadow=1)
font(c, 60, "ExtraBold"); text(c, "So why do routes", 46, 360, WHITE, shadow=1)
font(c, 96, "Black"); tw = text_w(c, "STOP?") + 30
c.set_source_rgba(*AMBER[:3], 1); rrect(c, 44, 400, tw + 30, 140, 16); c.fill()
text(c, "STOP?", 66, 510, INK)
s.write_to_png(out)
