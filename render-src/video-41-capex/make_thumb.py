import cairo, math, sys
sys.argv = sys.argv[:2]
from common import *
from fx import *
from obj41 import *
import scenes as S
out = sys.argv[1]
W2, H2 = 1280, 720
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W2, H2); c = cairo.Context(s)
c.save(); c.scale(W2 / 1920, H2 / 1080)
S.background(c, 0)
glow(c, 1440, 620, 560, AMBER, 0.16)
c.set_source_rgba(*hexc("2A3A5C")[:3], 0.6); c.rectangle(760, 900, 1160, 180); c.fill()
brick_column(c, 1700, 900, 12.2, 1.0, bw=150, bh=52, p=1.0)
brick_column(c, 1530, 900, 2.0, 1.0, bw=150, bh=52, p=1.0)
well(c, 1240, 900, 170, 1.0, 1.0, 1.0, 0.0)
c.restore()
gl = cairo.LinearGradient(0, 0, 720, 0); gl.add_color_stop_rgba(0, *NAVY0[:3], 0.97); gl.add_color_stop_rgba(0.8, *NAVY0[:3], 0.85); gl.add_color_stop_rgba(1, *NAVY0[:3], 0.0)
c.set_source(gl); c.rectangle(0, 0, 720, 720); c.fill()
flag_circle(c, "in", 92, 96, 38, 1.0)
font(c, 54, "Bold"); text(c, "India's budget", 148, 114, MUTED, shadow=1)
font(c, 92, "Black"); text(c, "₹2 lakh crore", 46, 270, WHITE, shadow=1)
font(c, 74, "Black"); tw = text_w(c, "₹12.2 LAKH CR") + 30
c.set_source_rgba(*AMBER[:3], 1); rrect(c, 44, 320, tw + 30, 124, 16); c.fill()
text(c, "₹12.2 LAKH CR", 66, 408, INK)
font(c, 58, "ExtraBold"); text(c, "Does it pay back?", 50, 560, WHITE, shadow=1)
s.write_to_png(out)
