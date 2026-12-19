import cairo, math, sys
from common import *
from fx import *
from obj37 import puzzle, piece_kind, HARD_KINDS, table_top, mini_piece
out = sys.argv[1]
W2, H2 = 1280, 720
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W2, H2); c = cairo.Context(s)
c.save(); c.scale(W2 / 1920, H2 / 1080); table_top(c, 1.0); c.restore()
glow(c, 1075, 370, 380, AMBER, 0.18)
place = lambda i, j: ((1.0, 0, 0, 0) if piece_kind(i, j) not in HARD_KINDS else (1.0, 25 + 10 * i, -30 - 8 * j, 0.2))
ol = lambda i, j: (CORAL, 1.0) if piece_kind(i, j) in HARD_KINDS else None
puzzle(c, 1060, 380, 80, 0.0, place, 1.0, outline=ol)
gl = cairo.LinearGradient(0, 0, 720, 0); gl.add_color_stop_rgba(0, *NAVY0[:3], 0.97); gl.add_color_stop_rgba(0.78, *NAVY0[:3], 0.85); gl.add_color_stop_rgba(1, *NAVY0[:3], 0.0)
c.set_source(gl); c.rectangle(0, 0, 720, 720); c.fill()
flag_circle(c, "in", 92, 96, 38, 1.0)
font(c, 54, "Bold"); text(c, "Made in India?", 148, 114, MUTED, shadow=1)
font(c, 132, "Black"); rtext(c, "₹100 phone", 46, 290, WHITE, shadow=1)
font(c, 84, "Black"); tw = text_w(c, "₹18–20 HERE") + 40
c.set_source_rgba(*AMBER[:3], 1); rrect(c, 44, 340, tw + 60, 140, 16); c.fill()
rtext(c, "₹18–20 HERE", 70, 440, INK)
font(c, 46, "ExtraBold"); text(c, "The rest comes from abroad", 50, 580, WHITE, shadow=1)
s.write_to_png(out)
