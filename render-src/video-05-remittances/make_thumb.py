import cairo, math, sys
from common import *
from obj5 import kite, envelope, string_pts, draw_string, along, cottage, palm
W2, H2 = 1280, 720
out = sys.argv[1] if len(sys.argv) > 1 else "/home/user/v5/thumbnail.png"
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W2, H2); c = cairo.Context(s)
g = cairo.LinearGradient(0, 0, W2, H2); g.add_color_stop_rgb(0, *NAVY1[:3]); g.add_color_stop_rgb(1, *NAVY0[:3]); c.set_source(g); c.paint()
glow(c, 1000, 220, 420, AMBER, 0.22); glow(c, 960, 620, 300, CORAL, 0.08)
# one strong object: a kite far away, its string running down to a home, envelopes sliding along it
c.set_source_rgba(0.08, 0.16, 0.12, 0.55); c.rectangle(0, 650, 1280, 70); c.fill()
palm(c, 1215, 650, 150, 1.0, 0.0); cottage(c, 1060, 650, 62, 1.0, lit=1.0)
pts = string_pts(1090, 170, 1020, 590, sag=0.10)
draw_string(c, pts, 1.0, lw=3.0)
for u in (0.28, 0.52, 0.76):
    x, y, ang = along(pts, u); envelope(c, x, y, 54, 1.0, rot=ang * 0.2)
kite(c, 1090, 150, 105, 1.0, rot=0.18, t=0.0)
# headline: 3 big words, one in an amber box
flag_circle(c, "in", 92, 112, 40, 1.0)
font(c, 104, "Black"); text(c, "INDIA'S", 150, 150, WHITE, shadow=1)
c.set_source_rgba(*AMBER[:3], 1); rrect(c, 46, 184, 640, 140, 16); c.fill()
font(c, 112, "Black"); text(c, "$135 BN", 74, 296, INK)
font(c, 92, "Black"); text(c, "SENT HOME", 58, 432, WHITE, shadow=1)
font(c, 34, "Bold"); text(c, "by Indians working abroad, 2024-25", 62, 482, MUTED, shadow=1)
# the wrong answer, struck through
font(c, 52, "ExtraBold"); text(c, "Small change?", 62, 590, AMBER2, shadow=1)
c.set_source_rgba(*CORAL[:3], 1); c.set_line_width(8); c.move_to(54, 572); c.line_to(400, 566); c.stroke()
font(c, 40, "Bold"); text(c, "World's number 1", 62, 650, WHITE, shadow=1)
s.write_to_png(out)
