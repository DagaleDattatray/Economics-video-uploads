import cairo, math, sys
sys.argv = sys.argv[:2]
from common import *
from fx import *
from obj44 import *
import scenes as S
out = sys.argv[1]
W2, H2 = 1280, 720
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W2, H2); c = cairo.Context(s)
c.save(); c.scale(W2 / 1920, H2 / 1080)
S.village_bg(c, 0.0, 1.0, 6.2)
g = cairo.RadialGradient(1500, 600, 40, 1500, 600, 560); g.add_color_stop_rgba(0, *WATER4[:3], 0.25); g.add_color_stop_rgba(1, *WATER4[:3], 0.0)
c.set_source(g); c.rectangle(0, 0, 1920, 1080); c.fill()
woman(c, 1420, 1000, 190, 1.0, 0.3, walk=0.0, pots=2, face=1)
tap(c, 1660, 640, 170, 1.0, 1.0, 0.4, base=1000, stream_to=900)
matka(c, 1790, 940, 70, 1.0, water=1.0)
c.restore()
gl = cairo.LinearGradient(0, 0, 780, 0); gl.add_color_stop_rgba(0, *NAVY0[:3], 0.97); gl.add_color_stop_rgba(0.78, *NAVY0[:3], 0.9); gl.add_color_stop_rgba(1, *NAVY0[:3], 0.0)
c.set_source(gl); c.rectangle(0, 0, 780, 720); c.fill()
flag_circle(c, "in", 92, 96, 38, 1.0)
font(c, 54, "Bold"); text(c, "A tap at home", 148, 114, MUTED, shadow=1)
font(c, 110, "Black"); text(c, "5.5 crore", 46, 270, WHITE, shadow=1)
font(c, 54, "ExtraBold"); text(c, "hours saved a day", 50, 345, WHITE, shadow=1)
font(c, 64, "Black"); tw = text_w(c, "WHAT IS IT WORTH?") + 30
c.set_source_rgba(*AMBER[:3], 1); rrect(c, 44, 400, tw + 30, 116, 16); c.fill()
text(c, "WHAT IS IT WORTH?", 66, 480, INK)
s.write_to_png(out)
