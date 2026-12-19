import cairo, math, sys
from common import *
from fx import *
from obj30 import sky, sea, iceberg, urea_sack, ICE
out = sys.argv[1]
W2, H2 = 1280, 720
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W2, H2); c = cairo.Context(s)
WLt = 300
c.save(); c.rectangle(0, 0, W2, H2); c.clip()
sky(c, WLt, 1.0); sea(c, WLt, 0.0, 1.0, rays=0.8)
iceberg(c, 960, WLt, 235, 1.0, 1.0, 0.0)
urea_sack(c, 985, WLt - 0.53 * 235 + 5, 110, 1.0, kg="", tilt=0.18)
c.restore()
glow(c, 960, 520, 260, ICE, 0.18)
font(c, 30, "Black"); text(c, "THE HIDDEN COST", 960, 560, WHITE, align="center", spacing=3, shadow=1)
gl = cairo.LinearGradient(0, 0, 690, 0); gl.add_color_stop_rgba(0, *NAVY0[:3], 0.96); gl.add_color_stop_rgba(0.82, *NAVY0[:3], 0.8); gl.add_color_stop_rgba(1, *NAVY0[:3], 0.0)
c.set_source(gl); c.rectangle(0, 0, 690, 720); c.fill()
flag_circle(c, "in", 92, 96, 38, 1.0)
font(c, 44, "Bold"); text(c, "A ₹242 bag of urea", 148, 112, MUTED, shadow=1)
font(c, 138, "Black"); text(c, "Who pays", 52, 280, WHITE, shadow=1)
font(c, 88, "Black"); tw = text_w(c, "THE REST?")
c.set_source_rgba(*AMBER[:3], 1); rrect(c, 46, 318, tw + 44, 134, 16); c.fill()
text(c, "THE REST?", 68, 418, INK)
font(c, 52, "ExtraBold"); text(c, "Cheap price, big cost", 60, 560, WHITE, shadow=1)
s.write_to_png(out)
