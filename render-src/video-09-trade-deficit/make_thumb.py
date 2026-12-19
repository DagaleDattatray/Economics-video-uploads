import cairo, math, sys
from common import *
from fx import *
from obj9 import balance_scale, crate_stack
W2, H2 = 1280, 720
out = sys.argv[1] if len(sys.argv) > 1 else "/home/user/v9/thumbnail.png"
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W2, H2); c = cairo.Context(s)
g = cairo.LinearGradient(0, 0, W2, H2); g.add_color_stop_rgb(0, *NAVY1[:3]); g.add_color_stop_rgb(1, *NAVY0[:3]); c.set_source(g); c.paint()
glow(c, 980, 330, 420, AMBER, 0.20)
c.save(); c.translate(600, 110); c.scale(0.5, 0.5)
def L_(ctx, x, y): crate_stack(ctx, x - 130, y - 46, 4, 1.0, per_row=4)
def R_(ctx, x, y): crate_stack(ctx, x - 130, y - 46, 12, 1.0, per_row=4)
balance_scale(c, 680, 300, 0.32, 1.0, 0.0, floor=1100, left=L_, right=R_)
font(c, 56, "Black"); text(c, "SOLD", 160, 560, WHITE, align="center"); text(c, "BOUGHT", 1200, 780, CORAL, align="center")
c.restore()
gl = cairo.LinearGradient(0, 0, 720, 0); gl.add_color_stop_rgba(0, *NAVY0[:3], 0.96); gl.add_color_stop_rgba(0.8, *NAVY0[:3], 0.85); gl.add_color_stop_rgba(1, *NAVY0[:3], 0.0)
c.set_source(gl); c.rectangle(0, 0, 640, 720); c.fill()
flag_circle(c, "in", 92, 112, 40, 1.0)
font(c, 96, "Black"); text(c, "INDIA'S", 150, 146, WHITE, shadow=1)
c.set_source_rgba(*AMBER[:3], 1); rrect(c, 46, 182, 560, 140, 16); c.fill()
font(c, 108, "Black"); text(c, "$333 BN", 70, 292, INK)
font(c, 96, "Black"); text(c, "GAP", 58, 424, WHITE, shadow=1)
font(c, 34, "Bold"); text(c, "the trade deficit, explained", 62, 476, MUTED, shadow=1)
font(c, 52, "ExtraBold"); text(c, "Always bad?", 62, 590, AMBER2, shadow=1)
c.set_source_rgba(*CORAL[:3], 1); c.set_line_width(8); c.move_to(54, 572); c.line_to(370, 566); c.stroke()
font(c, 40, "Bold"); text(c, "What really fills the gap", 62, 650, WHITE, shadow=1)
s.write_to_png(out)
