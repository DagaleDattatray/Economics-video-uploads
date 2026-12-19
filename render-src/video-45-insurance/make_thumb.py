import cairo, math, sys
sys.argv = sys.argv[:2]
from common import *
from fx import *
from fx3 import umbrella
from obj45 import *
import scenes as S
out = sys.argv[1]
W2, H2 = 1280, 720
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W2, H2); c = cairo.Context(s)
c.save(); c.scale(W2 / 1920, H2 / 1080)
S.stage(c, 1.0, 0, grid=0.2)
S.ground(c, 900, 1.0)
S.rain(c, 3.0, 0.9, 700, 1960, 0, 900)
g = cairo.RadialGradient(1500, 560, 40, 1500, 560, 560); g.add_color_stop_rgba(0, *BLUE[:3], 0.22); g.add_color_stop_rgba(1, *BLUE[:3], 0.0)
c.set_source(g); c.rectangle(0, 0, 1920, 1080); c.fill()
c.save(); c.rectangle(0, 0, 1920, 898); c.clip()
umbrella(c, 1500, 640, 1.7, 1.0, 1.0, col=BLUE)
c.restore()
common_box(c, 1500, 900, 300, 340, 1.0, fill=0.55, t=1.0, amount="₹10,000")
c.restore()
gl = cairo.LinearGradient(0, 0, 760, 0); gl.add_color_stop_rgba(0, *NAVY0[:3], 0.97); gl.add_color_stop_rgba(0.8, *NAVY0[:3], 0.9); gl.add_color_stop_rgba(1, *NAVY0[:3], 0.0)
c.set_source(gl); c.rectangle(0, 0, 760, 720); c.fill()
flag_circle(c, "in", 92, 96, 38, 1.0)
font(c, 50, "Bold"); text(c, "For every 100 rupees", 148, 112, MUTED, shadow=1)
font(c, 112, "Black"); text(c, "less than 4", 44, 270, WHITE, shadow=1)
font(c, 54, "ExtraBold"); text(c, "goes on insurance", 50, 345, WHITE, shadow=1)
font(c, 72, "Black"); tw = text_w(c, "WHY SO FEW?") + 30
c.set_source_rgba(*AMBER[:3], 1); rrect(c, 44, 400, tw + 30, 120, 16); c.fill()
text(c, "WHY SO FEW?", 66, 488, INK)
s.write_to_png(out)
