import cairo, math, sys
from common import *
from fx import *
from obj10 import tent_bg, wire, acrobat, net, platform, wire_y
W2, H2 = 1280, 720
out = sys.argv[1] if len(sys.argv) > 1 else "/home/user/v10/thumbnail.png"
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W2, H2); c = cairo.Context(s)
g = cairo.LinearGradient(0, 0, W2, H2); g.add_color_stop_rgb(0, *NAVY1[:3]); g.add_color_stop_rgb(1, *NAVY0[:3]); c.set_source(g); c.paint()
c.save(); c.scale(W2 / 1920, H2 / 1080)
tent_bg(c, 0.8, 1.0)
X0, X1, WY = 980, 1900, 380
wire(c, X0, X1, WY, 1.0, 10, 1.0)
net(c, X0 + 40, (X0 + X1) / 2 - 40, 700, 110, 1.0)
acrobat(c, 1200, wire_y(1200, X0, X1, WY), 64, hexc("9FC0FF"), 1.0, 1.0)
acrobat(c, 1650, wire_y(1650, X0, X1, WY), 64, AMBER2, 1.0, 1.0, wob=0.25)
font(c, 40, "Black"); text(c, "NO NET", 1650, 820, CORAL, align="center", spacing=4)
c.set_source_rgba(*CORAL[:3], 0.8); c.set_line_width(4); c.set_dash([14, 10]); c.move_to(1500, 760); c.line_to(1800, 760); c.stroke(); c.set_dash([])
c.restore()
gl = cairo.LinearGradient(0, 0, 720, 0); gl.add_color_stop_rgba(0, *NAVY0[:3], 0.96); gl.add_color_stop_rgba(0.8, *NAVY0[:3], 0.85); gl.add_color_stop_rgba(1, *NAVY0[:3], 0.0)
c.set_source(gl); c.rectangle(0, 0, 680, 720); c.fill()
flag_circle(c, "in", 92, 112, 40, 1.0)
font(c, 92, "Black"); text(c, "WORKING", 150, 146, WHITE, shadow=1)
font(c, 92, "Black"); text(c, "WITHOUT A", 58, 270, WHITE, shadow=1)
c.set_source_rgba(*AMBER[:3], 1); rrect(c, 46, 306, 330, 140, 16); c.fill()
font(c, 112, "Black"); text(c, "NET", 74, 418, INK)
font(c, 34, "Bold"); text(c, "India's informal economy", 62, 500, MUTED, shadow=1)
font(c, 52, "ExtraBold"); text(c, "Salary = safe?", 62, 600, AMBER2, shadow=1)
c.set_source_rgba(*CORAL[:3], 1); c.set_line_width(8); c.move_to(54, 584); c.line_to(440, 578); c.stroke()
font(c, 40, "Bold"); text(c, "Only 24 in 100 get one", 62, 660, WHITE, shadow=1)
s.write_to_png(out)
