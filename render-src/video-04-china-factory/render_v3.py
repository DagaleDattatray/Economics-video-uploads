import math, sys, subprocess
import cairo
from multiprocessing import Pool
from common import *
import scenes as S
from fx3 import tracker, bokeh, iris_path
from timeline import L, LE, LINES, DUR, wt

NF = int(math.ceil(DUR * FPS))
OUT_T = LE(74) + 0.7
# (start, scene, transition into it, transition length)
TABLE = [
    (0.0, S.scene_hook, None, 0),
    (L(5) - 0.3, S.scene_budget, "iris", 0.6), (L(9) - 0.2, S.scene_house, "whip", 0.34),
    (L(12) - 0.15, S.scene_bond, "cut", 0.18), (L(15) - 0.3, S.scene_reasons, "wipe", 0.55),
    (L(22) - 0.3, S.scene_ratio, "zoom", 0.45), (L(25) - 0.2, S.scene_rank, "whip", 0.34),
    (L(33) - 0.4, S.scene_thali, "fade", 0.6), (L(41) - 0.3, S.scene_snowball, "iris", 0.6),
    (L(47) - 0.3, S.scene_owe, "whip", 0.34), (L(51) - 0.15, S.scene_lanka, "cut", 0.18),
    (L(54) - 0.3, S.scene_dominoes, "zoom", 0.45), (L(60) - 0.15, S.scene_callback, "cut", 0.18),
    (L(61) - 0.3, S.scene_world, "iris", 0.6), (L(65) - 0.3, S.scene_india, "wipe", 0.55),
    (L(70) - 0.5, S.scene_takeaway, "fade", 0.7), (OUT_T - 0.2, S.scene_outro, "fade", 0.9),
]
CHAPTERS = [(0, ""), (L(5), "Why governments borrow"), (L(15), "Three reasons"), (L(22), "Measuring debt"), (L(25), "Who owes most"),
            (L(33), "Sign 1: interest"), (L(41), "Sign 2: growth"), (L(47), "Sign 3: who is owed"), (L(51), "Sri Lanka"),
            (L(61), "The whole world"), (L(65), "Where India stands"), (L(70), "Three questions"), (OUT_T, "")]
HIDE = [(L(3) - 0.3, L(5) - 0.2), (L(15) - 0.2, L(16) - 0.3), (L(21) - 0.2, LE(21) + 0.3), (L(33) - 0.3, LE(34) + 0.3),
        (L(41) - 0.2, LE(41) + 0.3), (L(47) - 0.2, LE(47) + 0.3), (L(70) - 0.3, DUR + 1)]
TRACK = (L(34) - 0.2, LE(50) + 0.6)

def tracker_overlay(ctx, t):
    a = P(t, TRACK[0], TRACK[0] + 0.5) * (1 - P(t, TRACK[1] - 0.4, TRACK[1]))
    if a <= 0: return
    # hidden while each sign's own title card is up
    for li in (34, 41, 47):
        if L(li) - 0.2 <= t < L(li + 1) - 0.3: a *= 0.0 if li != 34 else 0.0
    if a <= 0: return
    st = []
    for k, (s0, s1) in enumerate(((L(34), L(41)), (L(41), L(47)), (L(47), LE(50) + 0.2))):
        st.append((P(t, s0, s0 + 0.4), P(t, s1 - 0.4, s1)))
    tracker(ctx, t, a, st)

def brand(ctx, t, a):
    if a <= 0: return
    x, y = 80, 72
    for i, hgt in enumerate([14, 22, 30]):
        ctx.set_source_rgba(*AMBER[:3], a); rrect(ctx, x + i * 9, y - hgt, 6, hgt, 2); ctx.fill()
    font(ctx, 21, "SemiBold"); text(ctx, "ECONOMICS IN PLAIN WORDS", x + 40, y - 4, A_(WHITE, 0.8 * a), spacing=3)
    cur = None
    for ts, nm in CHAPTERS:
        if t >= ts: cur = (ts, nm)
    if cur and cur[1]:
        p = P(t, cur[0] + 0.2, cur[0] + 0.8, eo5)
        font(ctx, 20, "Bold"); w = text_w(ctx, cur[1].upper(), 2) + 30
        ctx.save(); ctx.translate(-(1 - p) * 30, 0)
        ctx.set_source_rgba(*AMBER[:3], 0.14 * p * a); rrect(ctx, x, y + 20, w, 36, 18); ctx.fill()
        text(ctx, cur[1].upper(), x + 15, y + 45, A_(AMBER2, p * a), spacing=2); ctx.restore()

def captions(ctx, t):
    for a, b in HIDE:
        if a <= t < b: return
    for li, ln in enumerate(LINES):
        ws = ln["words"]
        if not (ws[0]["s"] - 0.1 <= t < ws[-1]["e"] + 0.35): continue
        groups = []; cur = []
        for w in ws:
            cur.append(w)
            if len(cur) >= 6 or (w["w"][-1] in ",.?:" and len(cur) >= 3): groups.append(cur); cur = []
        if cur:
            if len(cur) <= 2 and groups: groups[-1] = groups[-1] + cur
            else: groups.append(cur)
        g = None
        for gi, gg in enumerate(groups):
            end = groups[gi + 1][0]["s"] if gi + 1 < len(groups) else gg[-1]["e"] + 0.35
            if gg[0]["s"] - 0.1 <= t < end: g = gg; break
        if not g: return
        p = P(t, g[0]["s"] - 0.1, g[0]["s"] + 0.1)
        font(ctx, 44, "ExtraBold"); sp = 16
        widths = [text_w(ctx, w["w"]) for w in g]; tot = sum(widths) + sp * (len(g) - 1)
        x = W / 2 - tot / 2; y = 1022 + (1 - p) * 12
        ctx.set_source_rgba(0.02, 0.04, 0.09, 0.7 * p); rrect(ctx, x - 26, y - 52, tot + 52, 72, 18); ctx.fill()
        for w, ww in zip(g, widths):
            if w["s"] <= t < w["e"] + 0.05:
                k = P(t, w["s"], w["s"] + 0.12, eback)
                ctx.save(); ctx.translate(x + ww / 2, y - 16); s = mix(0.92, 1.0, clamp(k, 0, 1.2)); ctx.scale(s, s); ctx.translate(-(x + ww / 2), -(y - 16))
                ctx.set_source_rgba(*AMBER[:3], 0.24 * p); rrect(ctx, x - 6, y - 44, ww + 12, 58, 10); ctx.fill()
                text(ctx, w["w"], x, y, A_(AMBER2, p), shadow=p); ctx.restore()
            else:
                text(ctx, w["w"], x, y, A_(WHITE, (1.0 if t >= w["s"] else 0.55) * p), shadow=p)
            x += ww + sp
        return

def scene_at(t):
    idx = 0
    for i, row in enumerate(TABLE):
        if t >= row[0]: idx = i
    return idx

def group(ctx, i, t):
    ctx.push_group(); ctx.save(); TABLE[i][1](ctx, t); ctx.restore(); return ctx.pop_group()

def shake(t):
    dx = dy = 0.0
    for t0, s in S.SHAKE:
        u = t - t0
        if 0 <= u < 0.45:
            a = s * 18 * math.exp(-u * 9)
            dx += a * math.sin(u * 95 + t0 * 7); dy += a * math.cos(u * 83 + t0 * 3)
    return dx, dy

def transition(ctx, kind, old, new, p):
    if kind == "fade":       # dip: old out, then new in, no text on text
        ctx.set_source(old); ctx.paint_with_alpha(1 - eio(clamp(p * 1.8)))
        q = eio(clamp(p * 1.8 - 0.8))
        ctx.save(); ctx.translate(W / 2, H / 2); s = mix(1.05, 1.0, q); ctx.scale(s, s); ctx.translate(-W / 2, -H / 2)
        ctx.set_source(new); ctx.paint_with_alpha(q); ctx.restore()
    elif kind == "zoom":     # push into old, new settles from slightly small
        q = p ** 2
        ctx.save(); ctx.translate(W / 2, H / 2); s = 1 + 0.9 * q; ctx.scale(s, s); ctx.translate(-W / 2, -H / 2)
        ctx.set_source(old); ctx.paint_with_alpha(1 - eio(clamp(p * 1.6 - 0.3))); ctx.restore()
        r = eo5(clamp(p * 1.4 - 0.4))
        ctx.save(); ctx.translate(W / 2, H / 2); s = mix(0.82, 1.0, r); ctx.scale(s, s); ctx.translate(-W / 2, -H / 2)
        ctx.set_source(new); ctx.paint_with_alpha(r); ctx.restore()
        if 0.3 < p < 0.7:
            ctx.set_source_rgba(1, 1, 1, 0.12 * math.sin(math.pi * (p - 0.3) / 0.4)); ctx.paint()
    elif kind == "whip":     # fast pan with smear
        q = eio(p); off = -q * W
        for k in range(6):
            d = (k - 2.5) * 38 * math.sin(math.pi * p)
            for pat, base in ((old, 0), (new, W)):
                ctx.save(); ctx.translate(off + base + d, 0); ctx.set_source(pat); ctx.paint_with_alpha(0.2 if 0.05 < p < 0.95 else (1 if k == 0 else 0)); ctx.restore()
    elif kind == "cut":      # hard cut + flash
        ctx.set_source(new if p > 0.0 else old); ctx.paint()
        ctx.set_source_rgba(1, 0.96, 0.88, 0.55 * (1 - p) ** 2); ctx.paint()
    elif kind == "iris":     # circle opens from the centre, ring of amber on its edge
        q = eio(p); r = mix(0, 1250, q)
        ctx.set_source(old); ctx.paint()
        ctx.set_source_rgba(0.02, 0.04, 0.09, 0.5 * math.sin(math.pi * p)); ctx.paint()
        ctx.save(); iris_path(ctx, W / 2, H / 2, r); ctx.clip(); background(ctx, 0); ctx.set_source(new); ctx.paint(); ctx.restore()
        ctx.set_source_rgba(*AMBER[:3], 0.9 * (1 - q)); ctx.set_line_width(14 * (1 - q) + 2); iris_path(ctx, W / 2, H / 2, r); ctx.stroke()
        ctx.set_source_rgba(*AMBER2[:3], 0.4 * (1 - q)); ctx.set_line_width(4); iris_path(ctx, W / 2, H / 2, r + 30); ctx.stroke()
    elif kind == "wipe":     # diagonal amber band reveals the new scene
        q = eio(p); x = mix(-500, W + 500, q)
        ctx.set_source(old); ctx.paint()
        ctx.save(); ctx.move_to(-600, 0); ctx.line_to(x + 200, 0); ctx.line_to(x - 200, H); ctx.line_to(-600, H); ctx.close_path(); ctx.clip()
        background(ctx, 0); ctx.set_source(new); ctx.paint(); ctx.restore()
        for w_, a_, dd in ((90, 1.0, 0), (26, 0.6, 120)):
            ctx.move_to(x + 200 + dd, 0); ctx.line_to(x + 200 + dd + w_, 0); ctx.line_to(x - 200 + dd + w_, H); ctx.line_to(x - 200 + dd, H); ctx.close_path()
            ctx.set_source_rgba(*AMBER[:3], a_); ctx.fill()

def render_frame(fi):
    t = fi / FPS
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(surf)
    background(ctx, t)
    dx, dy = shake(t)
    ctx.save(); ctx.translate(dx, dy)
    i = scene_at(t); ts, _, kind, dur = TABLE[i]
    if i > 0 and kind and t < ts + dur:
        p = lin(t, ts, ts + dur)
        old = group(ctx, i - 1, t); new = group(ctx, i, t)
        transition(ctx, kind, old, new, p)
    else:
        ctx.set_source(group(ctx, i, t)); ctx.paint()
    ctx.restore()
    bokeh(ctx, t, 0.8 * (1 - P(t, L(33) - 0.4, L(33))) + 0.8 * P(t, L(61), L(61) + 0.5))
    tracker_overlay(ctx, t)
    brand(ctx, t, P(t, 1.0, 2.0) * (1 - P(t, OUT_T - 0.3, OUT_T + 0.2)))
    captions(ctx, t)
    fade_in = P(t, 0, 0.4); fade_out = P(t, DUR - 0.8, DUR)
    if fade_in < 1 or fade_out > 0:
        ctx.set_source_rgba(0, 0, 0, max(1 - fade_in, fade_out)); ctx.paint()
    finish(ctx, fi)
    return bytes(surf.get_data())

if __name__ == "__main__":
    if sys.argv[1] == "still":
        for ts in sys.argv[3:]:
            t = float(ts); fi = int(round(t * FPS))
            data = render_frame(fi)
            s = cairo.ImageSurface.create_for_data(bytearray(data), cairo.FORMAT_ARGB32, W, H)
            s.write_to_png(f"{sys.argv[2]}/f_{t:07.2f}.png")
    else:
        out = sys.argv[2]; a = int(sys.argv[3]) if len(sys.argv) > 3 else 0; b = int(sys.argv[4]) if len(sys.argv) > 4 else NF
        ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS),
                               "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "12", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
        with Pool(4) as pool:
            for k, d in enumerate(pool.imap(render_frame, range(a, b), chunksize=8)):
                ff.stdin.write(d)
                if k % 900 == 0: print("frame", a + k, "/", b, flush=True)
        ff.stdin.close(); ff.wait(); print("done", out)
