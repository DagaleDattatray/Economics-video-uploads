import cairo, math, sys
sys.argv_out = sys.argv[1]
from common import *
from fx import *
import obj16
from obj16 import almirah, passbook, policy_paper, pension_slip, share_cert, deed, house
out = sys.argv_out
W2, H2 = 1280, 720
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W2, H2); c = cairo.Context(s)
g = cairo.LinearGradient(0, 0, W2, H2); g.add_color_stop_rgb(0, *NAVY1[:3]); g.add_color_stop_rgb(1, *NAVY0[:3]); c.set_source(g); c.paint()
glow(c, 960, 400, 420, AMBER, 0.22)
def money_items(ctx, cx, top, w, a):
    passbook(ctx, cx - w * 0.3, top - 34, 92, a, -0.12); policy_paper(ctx, cx - w * 0.1, top - 40, 96, a, 0.05)
    pension_slip(ctx, cx + w * 0.1, top - 22, 96, a, -0.06); share_cert(ctx, cx + w * 0.3, top - 24, 96, a, 0.1)
def prop_items(ctx, cx, top, w, a):
    deed(ctx, cx - w * 0.28, top - 40, 96, a, -0.1)
    house(ctx, cx, top - 8, 70 / 240.0, 1.0, WHITE, a, hexc("E8D7B9"), 5)
    deed(ctx, cx + w * 0.28, top - 36, 90, a, 0.12)
c.save(); c.translate(960, 700); c.scale(0.62, 0.62); c.translate(-960, -700)
almirah(c, 960, 700, 640, 860, 1.0, 0.0, door=1.0, d_money=0.5, d_prop=1.0, lock_o=1.0, slip_a=1.0, hi_prop=1.0, labels=0.0,
        money_items=money_items, prop_items=prop_items)
c.restore()
gl = cairo.LinearGradient(0, 0, 680, 0); gl.add_color_stop_rgba(0, *NAVY0[:3], 0.96); gl.add_color_stop_rgba(0.8, *NAVY0[:3], 0.82); gl.add_color_stop_rgba(1, *NAVY0[:3], 0.0)
c.set_source(gl); c.rectangle(0, 0, 680, 720); c.fill()
flag_circle(c, "in", 92, 96, 38, 1.0)
font(c, 40, "Bold"); text(c, "Indian families save", 148, 110, MUTED, shadow=1)
font(c, 132, "Black"); text(c, "21", 54, 280, WHITE, shadow=1)
font(c, 40, "Bold"); text(c, "of every 100 rupees", 240, 262, WHITE, shadow=1)
font(c, 40, "Bold"); text(c, "but in money, only", 60, 360, WHITE, shadow=1)
c.set_source_rgba(*AMBER[:3], 1); rrect(c, 46, 390, 130, 140, 16); c.fill()
font(c, 120, "Black"); text(c, "7", 76, 504, INK)
font(c, 50, "ExtraBold"); text(c, "Where is the rest?", 58, 630, WHITE, shadow=1)
s.write_to_png(out)
