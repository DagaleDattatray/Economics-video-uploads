import cairo, math, sys
sys.argv = sys.argv[:2]
from common import *
from fx import *
from obj43 import *
import scenes as S
out = sys.argv[1]
W2, H2 = 1280, 720
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W2, H2); c = cairo.Context(s)
c.save(); c.scale(W2 / 1920, H2 / 1080)
S.stage(c, 1.0, 0, grid=0.0, warm=0.2)
c.set_source_rgba(1, 1, 1, 0.035)
for x in range(0, 1920, 90):
    for y in range(40, 760, 90): c.new_path(); rrect(c, x + 4, y + 4, 82, 82, 6); c.fill()
g = cairo.RadialGradient(1600, 560, 40, 1600, 560, 560); g.add_color_stop_rgba(0, *AMBER[:3], 0.28); g.add_color_stop_rgba(1, *AMBER[:3], 0.0)
c.set_source(g); c.rectangle(0, 0, 1920, 1080); c.fill()
counter_top(c, 1200, 1920, 820, 1.0, depth=200)
rice_pot(c, 1585, 820, 300, 1.0, 0.0, lid=0.55, label="INDIA", fill=0.95, steam_a=1.0, lsize=50, flag="in")
for k, (x, y) in enumerate(((1350, 960), (1830, 960))):
    plate(c, x, y, 90, 1.0, rice=0.4)
c.restore()
gl = cairo.LinearGradient(0, 0, 760, 0); gl.add_color_stop_rgba(0, *NAVY0[:3], 0.97); gl.add_color_stop_rgba(0.78, *NAVY0[:3], 0.88); gl.add_color_stop_rgba(1, *NAVY0[:3], 0.0)
c.set_source(gl); c.rectangle(0, 0, 760, 720); c.fill()
flag_circle(c, "in", 92, 96, 38, 1.0)
font(c, 54, "Bold"); text(c, "India's rice", 148, 114, MUTED, shadow=1)
font(c, 110, "Black"); text(c, "4 in 10", 46, 270, WHITE, shadow=1)
font(c, 54, "ExtraBold"); text(c, "bags sold worldwide", 50, 345, WHITE, shadow=1)
font(c, 68, "Black"); tw = text_w(c, "WHAT IF IT STOPS?") + 30
c.set_source_rgba(*AMBER[:3], 1); rrect(c, 44, 400, tw + 30, 116, 16); c.fill()
text(c, "WHAT IF IT STOPS?", 66, 482, INK)
s.write_to_png(out)
