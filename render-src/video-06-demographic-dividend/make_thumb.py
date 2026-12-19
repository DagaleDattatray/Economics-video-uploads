import cairo, math, sys
from common import *
from obj6 import porter, hourglass, window_frame
W2, H2 = 1280, 720
out = sys.argv[1] if len(sys.argv) > 1 else "/home/user/v6/thumbnail.png"
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W2, H2); c = cairo.Context(s)
g = cairo.LinearGradient(0, 0, W2, H2); g.add_color_stop_rgb(0, *NAVY1[:3]); g.add_color_stop_rgb(1, *NAVY0[:3]); c.set_source(g); c.paint()
glow(c, 1010, 300, 430, AMBER, 0.22); glow(c, 1150, 120, 220, CORAL, 0.08)
# one strong object: an open window with a porter carrying the load, and an hourglass running out
window_frame(c, 1000, 330, 400, 420, 0.38, 1.0, light=1.0, t=0.0)
c.set_source_rgba(*SLATE[:3], 1); c.rectangle(720, 660, 560, 8); c.fill()
porter(c, 930, 660, 175, 4.6, 1.0, 0.22, walk=1.0)
hourglass(c, 1190, 560, 150, 0.25, 1.0, 0.0)
# headline: 3 big words, one in an amber box
flag_circle(c, "in", 92, 112, 40, 1.0)
font(c, 104, "Black"); text(c, "INDIA'S", 150, 150, WHITE, shadow=1)
c.set_source_rgba(*AMBER[:3], 1); rrect(c, 46, 184, 520, 140, 16); c.fill()
font(c, 112, "Black"); text(c, "BONUS", 74, 296, INK)
font(c, 92, "Black"); text(c, "DEADLINE", 58, 432, WHITE, shadow=1)
font(c, 34, "Bold"); text(c, "the demographic dividend", 62, 482, MUTED, shadow=1)
# the wrong answer, struck through
font(c, 52, "ExtraBold"); text(c, "Young forever?", 62, 590, AMBER2, shadow=1)
c.set_source_rgba(*CORAL[:3], 1); c.set_line_width(8); c.move_to(54, 572); c.line_to(440, 566); c.stroke()
font(c, 40, "Bold"); text(c, "The window closes", 62, 650, WHITE, shadow=1)
s.write_to_png(out)
