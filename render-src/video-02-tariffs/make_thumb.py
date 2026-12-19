import cairo, math
from common import *
from fx import rtext, rw
from objects import container, crane, price_tag, person
W2, H2 = 1280, 720
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W2, H2); c = cairo.Context(s)
g = cairo.LinearGradient(0, 0, W2, H2); g.add_color_stop_rgb(0, *NAVY1[:3]); g.add_color_stop_rgb(1, *NAVY0[:3]); c.set_source(g); c.paint()
glow(c, 930, 330, 420, AMBER, 0.28)
# crane + container on the right
crane(c, 1150, 640, 560, 900, 330)
c.save(); c.translate(900, 470); c.rotate(-0.05)
container(c, -230, -90, 460, 180, CCOLS[0] if False else AMBER, 1.0)
font(c, 74, "Black"); text(c, "TARIFF", 0, 26, INK, align="center", spacing=8)
c.restore()
# price tag falling onto buyers
c.save(); c.translate(980, 640); c.rotate(-0.12)
price_tag(c, -120, -48, 250, 96, 1.0, CORAL)
font(c, 52, "Black"); rtext(c, "₹ ↑", -80, 20, WHITE)
c.restore()
# headline
font(c, 120, "Black"); text(c, "WHO", 60, 200, WHITE, shadow=1)
text(c, "PAYS", 60, 320, WHITE, shadow=1)
c.set_source_rgba(*AMBER[:3], 1); rrect(c, 52, 350, 470, 120, 16); c.fill()
font(c, 92, "Black"); text(c, "TARIFFS?", 72, 446, INK)
font(c, 40, "ExtraBold"); text(c, "The other country", 64, 540, AMBER2, shadow=1)
c.set_source_rgba(*CORAL[:3], 1); c.set_line_width(7); c.move_to(56, 527); c.line_to(420, 521); c.stroke()
flag(c, "in", 64, 590, 84)
font(c, 30, "Bold"); text(c, "India in the data", 164, 637, MUTED)
s.write_to_png("/home/user/v2/thumbnail.png")
