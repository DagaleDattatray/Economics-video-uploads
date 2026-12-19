import cairo, math, sys
from common import *
from fx import *
from obj38 import taxi_big, meter_box, city_night, road
out = sys.argv[1]
W2, H2 = 1280, 720
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W2, H2); c = cairo.Context(s)
c.save(); c.scale(W2 / 1920, H2 / 1080)
background(c, 0) if 'background' in globals() else None
city_night(c, 0.7, 0.0, base=860)
road(c, 900, 0.0)
glow(c, 1520, 640, 460, AMBER, 0.16)
taxi_big(c, 1520, 900, 58, 1.0, 0.0, boot=1.0, spare=0.0, passenger=0.0, meter_on=0.0)
c.set_source_rgba(*CORAL[:3], 0.95); c.set_line_width(9); c.set_dash([22, 14]); c.arc(1760, 470, 92, 0, 2*math.pi); c.stroke(); c.set_dash([])
c.set_line_width(5); c.arc(1760, 470, 40, 0, 2*math.pi); c.stroke()
font(c, 64, 'Black'); w = text_w(c, '?'); text(c, '?', 1760 - w/2, 494, CORAL)
c.restore()
gl = cairo.LinearGradient(0, 0, 760, 0); gl.add_color_stop_rgba(0, *NAVY0[:3], 0.97); gl.add_color_stop_rgba(0.75, *NAVY0[:3], 0.88); gl.add_color_stop_rgba(1, *NAVY0[:3], 0.0)
c.set_source(gl); c.rectangle(0, 0, 760, 720); c.fill()
flag_circle(c, "in", 92, 96, 38, 1.0)
font(c, 54, "Bold"); text(c, "Gig workers", 148, 114, MUTED, shadow=1)
font(c, 124, "Black"); text(c, "Paid per ride", 46, 290, WHITE, shadow=1)
font(c, 86, "Black"); tw = text_w(c, "NO SPARE TYRE") + 40
c.set_source_rgba(*AMBER[:3], 1); rrect(c, 44, 340, tw + 60, 140, 16); c.fill()
text(c, "NO SPARE TYRE", 70, 442, INK)
font(c, 46, "ExtraBold"); text(c, "What the new labour codes add", 50, 580, WHITE, shadow=1)
s.write_to_png(out)
