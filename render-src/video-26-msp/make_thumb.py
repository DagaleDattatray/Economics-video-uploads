import cairo, math, sys
from common import *
from fx import *
from obj26 import paddle, wheat_ear
from obj23 import jute_sack
out = sys.argv[1]
W2, H2 = 1280, 720
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W2, H2); c = cairo.Context(s)
g = cairo.LinearGradient(0, 0, W2, H2); g.add_color_stop_rgb(0, *NAVY1[:3]); g.add_color_stop_rgb(1, *NAVY0[:3]); c.set_source(g); c.paint()
glow(c, 980, 300, 380, AMBER, 0.28)
c.set_source_rgba(*hexc("1E3A2C")[:3], 1); c.rectangle(0, 600, W2, 120); c.fill()
for k in range(18): wheat_ear(c, 620 + k * 38, 690, 120 + 25 * math.sin(k * 1.9), 0.9, sway=math.sin(k))
jute_sack(c, 760, 712, 190, 1.0, label="WHEAT", lsize=30)
paddle(c, 1010, 680, 640, 1.0, rot=0.12, label="MSP", lsize=110)
gl = cairo.LinearGradient(0, 0, 640, 0); gl.add_color_stop_rgba(0, *NAVY0[:3], 0.96); gl.add_color_stop_rgba(0.85, *NAVY0[:3], 0.75); gl.add_color_stop_rgba(1, *NAVY0[:3], 0.0)
c.set_source(gl); c.rectangle(0, 0, 640, 720); c.fill()
flag_circle(c, "in", 92, 96, 38, 1.0)
font(c, 40, "Bold"); text(c, "Minimum price for crops", 148, 110, MUTED, shadow=1)
font(c, 120, "Black"); rtext(c, "₹2,610", 56, 270, WHITE, shadow=1)
font(c, 84, "Black"); tw = text_w(c, "WHO GETS IT?")
c.set_source_rgba(*AMBER[:3], 1); rrect(c, 46, 330, tw + 44, 136, 16); c.fill()
text(c, "WHO GETS IT?", 68, 428, INK)
font(c, 56, "ExtraBold"); text(c, "And who pays?", 60, 580, WHITE, shadow=1)
s.write_to_png(out)
