import cairo, math, sys
from common import *
from fx import *
from obj17 import adapter, plug
out = sys.argv[1]
W2, H2 = 1280, 720
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W2, H2); c = cairo.Context(s)
g = cairo.LinearGradient(0, 0, W2, H2); g.add_color_stop_rgb(0, *NAVY1[:3]); g.add_color_stop_rgb(1, *NAVY0[:3]); c.set_source(g); c.paint()
glow(c, 960, 400, 420, AMBER, 0.2)
for (x, y, k, r) in ((760, 600, "IN", -0.3), (1160, 600, "UK", 0.3), (720, 230, "JP", -0.5), (1200, 230, "EU", 0.5), (960, 640, "BR", 0)):
    plug(c, x, y, 90, k, 1.0, rot=r, cable=False)
adapter(c, 960, 400, 330, 1.0, 0.0, kind="US", label="$", glow_=1.0)
gl = cairo.LinearGradient(0, 0, 680, 0); gl.add_color_stop_rgba(0, *NAVY0[:3], 0.96); gl.add_color_stop_rgba(0.8, *NAVY0[:3], 0.82); gl.add_color_stop_rgba(1, *NAVY0[:3], 0.0)
c.set_source(gl); c.rectangle(0, 0, 680, 720); c.fill()
flag_circle(c, "us", 92, 96, 38, 1.0)
font(c, 40, "Bold"); text(c, "Currency trades, 2025", 148, 110, MUTED, shadow=1)
font(c, 132, "Black"); text(c, "89", 54, 280, WHITE, shadow=1)
font(c, 40, "Bold"); text(c, "of every 100", 254, 262, WHITE, shadow=1)
font(c, 40, "Bold"); text(c, "have the dollar on one side", 60, 350, WHITE, shadow=1)
c.set_source_rgba(*AMBER[:3], 1); rrect(c, 46, 390, 580, 130, 16); c.fill()
font(c, 76, "Black"); text(c, "WHY DOLLAR?", 72, 482, INK)
font(c, 44, "ExtraBold"); text(c, "The world's plug adapter", 58, 620, WHITE, shadow=1)
s.write_to_png(out)
