import cairo, math, sys
from common import *
from obj4 import gear, factory
W2, H2 = 1280, 720
out = sys.argv[1] if len(sys.argv) > 1 else "/home/user/v4/thumbnail.png"
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W2, H2); c = cairo.Context(s)
g = cairo.LinearGradient(0, 0, W2, H2); g.add_color_stop_rgb(0, *NAVY1[:3]); g.add_color_stop_rgb(1, *NAVY0[:3]); c.set_source(g); c.paint()
glow(c, 960, 360, 460, AMBER, 0.20); glow(c, 1050, 520, 300, CORAL, 0.12)
# one strong object: four meshing gears behind a factory
GC = [hexc("3FA34D"), hexc("3D6BD8"), hexc("2BA89A"), AMBER]
import math as m
th = m.pi / 12
for k, (x, y, r, rot) in enumerate([(830, 210, 150, 0.0), (1062, 372, 132, th), (1180, 130, 112, 0.2), (900, 560, 128, th + 0.1)]):
    gear(c, x, y, r, 12, rot, GC[k], 1.0, glowa=0.4, num=k + 1)
# headline: 3 big words, one in an amber box
flag_circle(c, "cn", 92, 120, 40, 1.0)
font(c, 118, "Black"); text(c, "CHINA", 150, 160, WHITE, shadow=1)
font(c, 74, "Black"); text(c, "THE WORLD'S", 58, 262, WHITE, shadow=1)
c.set_source_rgba(*AMBER[:3], 1); rrect(c, 46, 288, 590, 136, 16); c.fill()
font(c, 106, "Black"); text(c, "FACTORY", 70, 396, INK)
# the wrong answer, struck through
font(c, 52, "ExtraBold"); text(c, "Just luck?", 62, 510, AMBER2, shadow=1)
c.set_source_rgba(*CORAL[:3], 1); c.set_line_width(8); c.move_to(54, 494); c.line_to(330, 486); c.stroke()
flag_circle(c, "in", 92, 616, 36, 1.0)
font(c, 40, "Bold"); text(c, "Can India catch up?", 146, 630, WHITE, shadow=1)
s.write_to_png(out)
