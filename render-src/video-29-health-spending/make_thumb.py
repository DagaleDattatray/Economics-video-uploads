import cairo, math, sys
from common import *
from fx import *
from obj29 import pill_strip, strip_colors
out = sys.argv[1]
W2, H2 = 1280, 720
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W2, H2); c = cairo.Context(s)
g = cairo.LinearGradient(0, 0, W2, H2); g.add_color_stop_rgb(0, *NAVY1[:3]); g.add_color_stop_rgb(1, *NAVY0[:3]); c.set_source(g); c.paint()
glow(c, 1000, 360, 420, AMBER, 0.2)
C23 = strip_colors([("pocket", 43), ("govt", 44), ("ins", 10), ("other", 3)])
c.save(); c.translate(960, 330); c.rotate(-0.1); c.translate(-960, -330)
pill_strip(c, 690, 240, 26.5, C23, 1.0, rows=5, ncol=20)
c.restore()
gl = cairo.LinearGradient(0, 0, 660, 0); gl.add_color_stop_rgba(0, *NAVY0[:3], 0.96); gl.add_color_stop_rgba(0.85, *NAVY0[:3], 0.75); gl.add_color_stop_rgba(1, *NAVY0[:3], 0.0)
c.set_source(gl); c.rectangle(0, 0, 660, 720); c.fill()
flag_circle(c, "in", 92, 96, 38, 1.0)
font(c, 44, "Bold"); text(c, "From your pocket", 148, 112, MUTED, shadow=1)
font(c, 140, "Black"); text(c, "64 to 43", 56, 280, WHITE, shadow=1)
font(c, 80, "Black"); tw = text_w(c, "OUT OF 100")
c.set_source_rgba(*AMBER[:3], 1); rrect(c, 46, 320, tw + 44, 130, 16); c.fill()
text(c, "OUT OF 100", 68, 414, INK)
font(c, 58, "ExtraBold"); text(c, "Who pays now?", 60, 560, WHITE, shadow=1)
s.write_to_png(out)
