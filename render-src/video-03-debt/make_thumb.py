import cairo, math
from common import *
from fx import rtext, stamp
from fx3 import file_tower, lk_flag
FILEC = (0.93, 0.89, 0.80, 1)
W2, H2 = 1280, 720
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W2, H2); c = cairo.Context(s)
g = cairo.LinearGradient(0, 0, W2, H2); g.add_color_stop_rgb(0, *NAVY1[:3]); g.add_color_stop_rgb(1, *NAVY0[:3]); c.set_source(g); c.paint()
glow(c, 990, 380, 430, CORAL, 0.22)
glow(c, 990, 300, 300, AMBER, 0.18)
# one strong object: a tall tower of loan files, cracked and leaning
file_tower(c, 990, 690, 300, 560, FILEC, 1.0, crack=1.0, tilt=0.07)
# falling files
for k, (x, y, r) in enumerate([(1180, 170, 0.5), (1210, 290, -0.4), (800, 120, 0.3)]):
    c.save(); c.translate(x, y); c.rotate(r)
    c.set_source_rgba(*FILEC[:3], 0.95); rrect(c, -70, -14, 140, 28, 5); c.fill()
    c.set_source_rgba(1, 1, 1, 0.8); c.rectangle(10, -12, 12, 24); c.fill(); c.restore()
stamp(c, "STOPPED PAYING", 1000, 420, 9, 0, size=50, col=CORAL)
# headline: 3 big words, one in an amber box
font(c, 122, "Black"); text(c, "WHEN", 58, 172, WHITE, shadow=1)
text(c, "DEBT", 58, 296, WHITE, shadow=1)
c.set_source_rgba(*AMBER[:3], 1); rrect(c, 48, 326, 520, 132, 16); c.fill()
font(c, 108, "Black"); text(c, "BREAKS", 70, 432, INK)
# the wrong answer, struck through
font(c, 44, "ExtraBold"); text(c, "It is just the size", 62, 536, AMBER2, shadow=1)
c.set_source_rgba(*CORAL[:3], 1); c.set_line_width(7); c.move_to(54, 522); c.line_to(448, 514); c.stroke()
# one flag
lk_flag(c, 104, 624, 40, 1.0)
font(c, 30, "Bold"); text(c, "What Sri Lanka shows", 160, 636, MUTED)
s.write_to_png("/home/user/v3/thumbnail.png")
