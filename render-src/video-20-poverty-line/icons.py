import math, cairo
from common import *
def icon(ctx, kind, cx, cy, s, col, a=1.0):
    ctx.save(); ctx.translate(cx, cy); ctx.scale(s / 100, s / 100)
    ctx.set_source_rgba(*col[:3], a); ctx.set_line_width(9); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    if kind == "tools":   # gear
        for k in range(8):
            ang = k * math.pi / 4
            ctx.save(); ctx.rotate(ang); rrect(ctx, -9, -50, 18, 22, 4); ctx.fill(); ctx.restore()
        ctx.arc(0, 0, 32, 0, 6.283); ctx.stroke(); ctx.arc(0, 0, 11, 0, 6.283); ctx.fill()
    elif kind == "skills":  # graduation cap
        ctx.move_to(-50, -8); ctx.line_to(0, -32); ctx.line_to(50, -8); ctx.line_to(0, 16); ctx.close_path(); ctx.fill()
        ctx.move_to(-28, 6); ctx.line_to(-28, 28); ctx.curve_to(-10, 42, 10, 42, 28, 28); ctx.line_to(28, 6); ctx.stroke()
        ctx.move_to(44, -6); ctx.line_to(44, 26); ctx.stroke()
    elif kind == "rules":  # scales
        ctx.move_to(0, -44); ctx.line_to(0, 40); ctx.stroke(); ctx.move_to(-30, 40); ctx.line_to(30, 40); ctx.stroke()
        ctx.move_to(-44, -26); ctx.line_to(44, -26); ctx.stroke()
        for sx in (-40, 40):
            ctx.move_to(sx - 22, 4); ctx.line_to(sx, -26); ctx.line_to(sx + 22, 4); ctx.stroke()
            ctx.arc(sx, 4, 22, 0, math.pi); ctx.fill()
    elif kind == "road":
        ctx.move_to(-20, 46); ctx.line_to(-8, -46); ctx.stroke(); ctx.move_to(20, 46); ctx.line_to(8, -46); ctx.stroke()
        for y in (-30, -6, 20): ctx.move_to(0, y); ctx.line_to(0, y + 12); ctx.stroke()
    elif kind == "port":   # ship
        ctx.move_to(-50, 6); ctx.line_to(50, 6); ctx.line_to(36, 32); ctx.line_to(-38, 32); ctx.close_path(); ctx.fill()
        for i, h in enumerate((22, 30, 22)): rrect(ctx, -34 + i * 24, 2 - h, 20, h, 3); ctx.fill()
        ctx.move_to(-56, 46); ctx.curve_to(-30, 38, -10, 54, 10, 46); ctx.curve_to(30, 38, 46, 52, 56, 46); ctx.stroke()
    elif kind == "power":
        ctx.move_to(10, -50); ctx.line_to(-26, 6); ctx.line_to(2, 6); ctx.line_to(-10, 50); ctx.line_to(28, -8); ctx.line_to(0, -8); ctx.close_path(); ctx.fill()
    elif kind == "net":
        for r in (16, 34, 52):
            ctx.arc(0, 30, r, -math.pi * 0.78, -math.pi * 0.22); ctx.stroke()
        ctx.arc(0, 30, 7, 0, 6.283); ctx.fill()
    elif kind == "factory":
        ctx.move_to(-50, 44); ctx.line_to(-50, -6); ctx.line_to(-20, 12); ctx.line_to(-20, -6); ctx.line_to(10, 12); ctx.line_to(10, -6); ctx.line_to(50, 14); ctx.line_to(50, 44); ctx.close_path(); ctx.fill()
        rrect(ctx, 24, -46, 14, 50, 3); ctx.fill()
    elif kind == "chip":
        rrect(ctx, -30, -30, 60, 60, 8); ctx.fill()
        for k in range(-2, 3):
            ctx.move_to(k * 12, -30); ctx.line_to(k * 12, -46); ctx.stroke(); ctx.move_to(k * 12, 30); ctx.line_to(k * 12, 46); ctx.stroke()
            ctx.move_to(-30, k * 12); ctx.line_to(-46, k * 12); ctx.stroke(); ctx.move_to(30, k * 12); ctx.line_to(46, k * 12); ctx.stroke()
    elif kind == "car":
        ctx.move_to(-52, 16); ctx.line_to(-46, -4); ctx.line_to(-24, -8); ctx.line_to(-10, -26); ctx.line_to(22, -26); ctx.line_to(36, -8); ctx.line_to(52, -2); ctx.line_to(52, 16); ctx.close_path(); ctx.fill()
        ctx.set_source_rgba(*NAVY0[:3], a)
        for x in (-28, 30): ctx.arc(x, 18, 14, 0, 6.283); ctx.fill()
        ctx.set_source_rgba(*col[:3], a)
        for x in (-28, 30): ctx.arc(x, 18, 9, 0, 6.283); ctx.fill()
    elif kind == "farm":  # sprout
        ctx.move_to(0, 44); ctx.line_to(0, -10); ctx.stroke()
        ctx.move_to(0, 4); ctx.curve_to(-40, 0, -44, -30, -36, -40); ctx.curve_to(-10, -36, 0, -16, 0, 4); ctx.fill()
        ctx.move_to(0, -10); ctx.curve_to(36, -14, 44, -42, 38, -50); ctx.curve_to(12, -46, 0, -30, 0, -10); ctx.fill()
        ctx.move_to(-40, 44); ctx.line_to(40, 44); ctx.stroke()
    elif kind == "health":
        rrect(ctx, -14, -44, 28, 88, 6); ctx.fill(); rrect(ctx, -44, -14, 88, 28, 6); ctx.fill()
    elif kind == "land":  # house
        ctx.move_to(-46, -2); ctx.line_to(0, -44); ctx.line_to(46, -2); ctx.stroke()
        rrect(ctx, -32, -4, 64, 48, 4); ctx.fill()
    elif kind == "savings":  # piggy / coins stack
        for i in range(4): rrect(ctx, -34, 30 - i * 20, 68, 16, 8); ctx.fill()
    elif kind == "business":  # shop awning
        rrect(ctx, -46, -40, 92, 22, 4); ctx.fill(); rrect(ctx, -40, -14, 80, 56, 4); ctx.stroke()
        rrect(ctx, -12, 10, 24, 32, 2); ctx.fill()
    elif kind == "sea":
        for y in (-18, 6, 30):
            ctx.move_to(-50, y); ctx.curve_to(-30, y - 14, -10, y + 14, 10, y); ctx.curve_to(30, y - 14, 44, y + 10, 52, y); ctx.stroke()
    elif kind == "oil":
        ctx.move_to(0, -48); ctx.curve_to(26, -10, 38, 6, 38, 20); ctx.arc(0, 20, 38, 0, math.pi); ctx.curve_to(-38, 6, -26, -10, 0, -48); ctx.fill()
    elif kind == "history":  # scroll / book
        rrect(ctx, -44, -36, 88, 72, 8); ctx.stroke(); ctx.move_to(0, -36); ctx.line_to(0, 36); ctx.stroke()
        for y in (-16, 0, 16): ctx.move_to(-32, y); ctx.line_to(-12, y); ctx.stroke(); ctx.move_to(12, y); ctx.line_to(32, y); ctx.stroke()
    ctx.restore()

# ------------------------------------------------------------------ G three reasons
