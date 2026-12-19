import cairo, math, sys
from common import *
from fx import *
from obj8 import dam, gold_stack
from obj8 import FCA_C, GOLD_C, IMF_C
LAYERS = [(91.2 / 699.4, GOLD_C, "GOLD"), (585.0 / 699.4, FCA_C, "FOREIGN CURRENCY ASSETS"), (23.2 / 699.4, IMF_C, "WITH THE IMF")]
W2, H2 = 1280, 720
out = sys.argv[1] if len(sys.argv) > 1 else "/home/user/v8/thumbnail.png"
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W2, H2); c = cairo.Context(s)
g = cairo.LinearGradient(0, 0, W2, H2); g.add_color_stop_rgb(0, *NAVY1[:3]); g.add_color_stop_rgb(1, *NAVY0[:3]); c.set_source(g); c.paint()
glow(c, 1000, 300, 420, AMBER, 0.20)
# one strong object: a full dam of dollars
c.save(); c.rectangle(560, 0, 720, 720); c.clip()
c.translate(560, 70); c.scale(0.62, 0.62)
dam(c, 760, 900, 640, 0.9, 0.0, 1.0, inflow=0.4, layers=LAYERS, fields=True, x_left=60, x_right=1200)
c.restore()
# left dark panel so text reads
gl = cairo.LinearGradient(0, 0, 720, 0); gl.add_color_stop_rgba(0, *NAVY0[:3], 0.96); gl.add_color_stop_rgba(0.8, *NAVY0[:3], 0.85); gl.add_color_stop_rgba(1, *NAVY0[:3], 0.0)
c.set_source(gl); c.rectangle(0, 0, 720, 720); c.fill()
flag_circle(c, "in", 92, 112, 40, 1.0)
font(c, 96, "Black"); text(c, "INDIA'S", 150, 146, WHITE, shadow=1)
c.set_source_rgba(*AMBER[:3], 1); rrect(c, 46, 182, 560, 140, 16); c.fill()
font(c, 108, "Black"); text(c, "$700 BN", 70, 292, INK)
font(c, 96, "Black"); text(c, "DAM", 58, 424, WHITE, shadow=1)
font(c, 34, "Bold"); text(c, "forex reserves, explained", 62, 476, MUTED, shadow=1)
font(c, 52, "ExtraBold"); text(c, "Just savings?", 62, 590, AMBER2, shadow=1)
c.set_source_rgba(*CORAL[:3], 1); c.set_line_width(8); c.move_to(54, 572); c.line_to(400, 566); c.stroke()
font(c, 40, "Bold"); text(c, "Why India keeps it full", 62, 650, WHITE, shadow=1)
s.write_to_png(out)
