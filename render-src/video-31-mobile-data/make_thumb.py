import cairo, math, sys
from common import *
from fx import *
from obj31 import bus, sig_bars, DATA
out = sys.argv[1]
W2, H2 = 1280, 720
GY = 560
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W2, H2); c = cairo.Context(s)
# early-morning sky, low sun behind the bus, one road line
g = cairo.LinearGradient(0, 0, 0, GY)
g.add_color_stop_rgba(0, *hexc("0A1428")[:3], 1); g.add_color_stop_rgba(0.75, *hexc("1D3557")[:3], 1); g.add_color_stop_rgba(1, *hexc("3A4A6B")[:3], 1)
c.set_source(g); c.rectangle(0, 0, W2, GY); c.fill()
sp = cairo.RadialGradient(1060, GY - 10, 20, 1060, GY - 10, 640)
sp.add_color_stop_rgba(0, *AMBER[:3], 0.38); sp.add_color_stop_rgba(0.4, *AMBER[:3], 0.12); sp.add_color_stop_rgba(1, *AMBER[:3], 0)
c.set_source(sp); c.rectangle(0, 0, W2, H2); c.fill()
g = cairo.LinearGradient(0, GY, 0, H2)
g.add_color_stop_rgba(0, *hexc("18233A")[:3], 1); g.add_color_stop_rgba(1, *hexc("0C1322")[:3], 1)
c.set_source(g); c.rectangle(0, GY, W2, H2 - GY); c.fill()
c.set_source_rgba(1, 1, 1, 0.5)
for k in range(9):
    c.rectangle(640 + k * 80, GY + 52, 44, 6); c.fill()
# the bus, full of riders, lights on
bus(c, 975, GY + 30, 520, 1.0, riders=1.0, door=0.0, wheel=0.3, board="DATA", lights=1.0, t=0.0, glow_win=0.6)
# full signal above it
glow(c, 1000, 175, 190, DATA, 0.22)
sig_bars(c, 890, 290, 230, 4.0, 1.0)
# left panel for the words
gl = cairo.LinearGradient(0, 0, 700, 0); gl.add_color_stop_rgba(0, *NAVY0[:3], 0.97); gl.add_color_stop_rgba(0.8, *NAVY0[:3], 0.82); gl.add_color_stop_rgba(1, *NAVY0[:3], 0.0)
c.set_source(gl); c.rectangle(0, 0, 700, 720); c.fill()
flag_circle(c, "in", 92, 96, 38, 1.0)
font(c, 44, "Bold"); text(c, "1 GB of data, 2014", 148, 112, MUTED, shadow=1)
font(c, 170, "Black"); w = rtext(c, "₹269", 52, 300, WHITE, shadow=1)
strike(c, 46, 52 + w + 6, 245, 1.0, CORAL, 16)
font(c, 96, "Black"); tw = rw(c, "UNDER ₹7")
c.set_source_rgba(*AMBER[:3], 1); rrect(c, 46, 344, tw + 48, 140, 16); c.fill()
rtext(c, "UNDER ₹7", 70, 450, INK)
font(c, 52, "ExtraBold"); text(c, "Why so cheap?", 60, 590, WHITE, shadow=1)
s.write_to_png(out)
