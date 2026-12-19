import cairo, math, sys
sys.argv = sys.argv[:2]
from common import *
from fx import *
from obj47 import *
import scenes as S
out = sys.argv[1]
W2, H2 = 1280, 720
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W2, H2); c = cairo.Context(s)
c.save(); c.scale(W2 / 1920, H2 / 1080)
S.stage(c, 1.0, 0, grid=0.2)
g = cairo.RadialGradient(1380, 560, 40, 1380, 560, 620); g.add_color_stop_rgba(0, *AMBER[:3], 0.22); g.add_color_stop_rgba(1, *AMBER[:3], 0.0)
c.set_source(g); c.rectangle(0, 0, 1920, 1080); c.fill()
S.pill_heap(c, 1400, 1010, 1000, 220, 1.0, 1.0, 0.0)
big_pill(c, 1400, 540, 720, CAPA, 1.0, -0.4)
lock_dial(c, 1560, 330, 130, open_=1.0, a=1.0, col=AMBER2)
c.restore()
gl = cairo.LinearGradient(0, 0, 760, 0); gl.add_color_stop_rgba(0, *NAVY0[:3], 0.97); gl.add_color_stop_rgba(0.8, *NAVY0[:3], 0.9); gl.add_color_stop_rgba(1, *NAVY0[:3], 0.0)
c.set_source(gl); c.rectangle(0, 0, 760, 720); c.fill()
flag_circle(c, "in", 92, 96, 38, 1.0)
font(c, 50, "Bold"); text(c, "India makes", 148, 112, MUTED, shadow=1)
font(c, 150, "Black"); text(c, "1 in 5", 40, 290, WHITE, shadow=1)
font(c, 52, "ExtraBold"); text(c, "of the world's generics", 46, 365, WHITE, shadow=1)
font(c, 80, "Black"); tw = text_w(c, "HOW?") + 30
c.set_source_rgba(*AMBER[:3], 1); rrect(c, 44, 410, tw + 30, 126, 16); c.fill()
text(c, "HOW?", 66, 505, INK)
s.write_to_png(out)
