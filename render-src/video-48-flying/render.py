import math, sys, subprocess
import cairo
from multiprocessing import Pool
from common import *
import scenes as S
from fx3 import bokeh, iris_path
from fx import tick_mark
from timeline import L, LE, LINES, DUR, wt

NF = int(math.ceil(DUR * FPS))
OUT_T = S.OUT_T
TABLE, CHAPTERS, HIDE, QSPAN, QLAB = S.TABLE, S.CHAPTERS, S.HIDE, S.QSPAN, S.QLAB

def tracker_overlay(ctx, t):
    """the three questions from the hook, top right: the one being answered glows, answered ones get a tick"""
    a = P(t, QSPAN[0][0] - 0.2, QSPAN[0][0] + 0.4) * (1 - P(t, S.TRACK_END - 0.4, S.TRACK_END))
    for t0, t1 in S.TRACK_HIDE:
        if t0 <= t < t1: a = 0
    if a <= 0: return
    font(ctx, 19, "Bold"); ws = [text_w(ctx, l, 2) + 70 for l in QLAB]
    x0, y = W - 80, 150
    xx = x0 - sum(ws) - 24
    ctx.set_source_rgba(0.02, 0.04, 0.09, 0.72 * a); rrect(ctx, xx - 16, y - 30, sum(ws) + 56, 60, 30); ctx.fill()
    for k, (lab, w) in enumerate(zip(QLAB, ws)):
        s0, s1 = QSPAN[k]
        act = P(t, s0, s0 + 0.4) * (1 - P(t, s1 - 0.3, s1)); done = P(t, s1 - 0.3, s1)
        if t > s1: act = 0
        lv = max(act, done)
        if act > 0:
            ctx.set_source_rgba(*AMBER[:3], 0.18 * act * a); rrect(ctx, xx - 6, y - 24, w, 48, 24); ctx.fill()
        ctx.set_source_rgba(*mixc(SLATE, AMBER, lv)[:3], a); ctx.arc(xx + 18, y, 14, 0, 6.283); ctx.fill()
        font(ctx, 18, "Black"); text(ctx, "?", xx + 18, y + 7, A_(INK, a), align="center")
        font(ctx, 19, "Bold"); text(ctx, lab, xx + 42, y + 7, A_(mixc(MUTED, WHITE, lv), a), spacing=2)
        if done > 0: tick_mark(ctx, xx + w - 16, y, 22, done * a, GREEN)
        xx += w + 12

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
    elif kind == "focus":    # tenth kind: focus pull, old scene blurs out while the new one sharpens in
        ctx.set_source(old); S.paint_blur(ctx, old, 26 * eio(clamp(p * 1.6)), 1 - eio(clamp(p * 1.6 - 0.4)))
        q = eio(clamp(p * 1.5 - 0.5)); S.paint_blur(ctx, new, 26 * (1 - q), q)
    elif kind == "dip":      # dip to dark
        ctx.set_source(old); ctx.paint_with_alpha(1 - eio(clamp(p * 2)))
        ctx.set_source(new); ctx.paint_with_alpha(eio(clamp(p * 2 - 1)))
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
    elif kind == "gear":     # a turning gear-shaped hole opens on the new scene
        q = eio(p); r = mix(0, 1500, q); rot = p * 2.2
        ctx.set_source(old); ctx.paint()
        ctx.set_source_rgba(0.02, 0.04, 0.09, 0.45 * math.sin(math.pi * p)); ctx.paint()
        ctx.save(); S.gear_mask_path(ctx, W / 2, H / 2, max(1, r), rot); ctx.clip(); background(ctx, 0); ctx.set_source(new); ctx.paint(); ctx.restore()
        S.gear_mask_path(ctx, W / 2, H / 2, max(1, r), rot); ctx.set_source_rgba(*AMBER[:3], 0.9 * (1 - q)); ctx.set_line_width(12 * (1 - q) + 2); ctx.stroke()
    elif kind == "shutter":  # ninth kind: a roller shutter rattles down over the old scene, then rolls up on the new one
        if p < 0.5:
            ctx.set_source(old); ctx.paint(); S.shutter_cover(ctx, eio(p * 2))
        else:
            ctx.set_source(new); ctx.paint(); S.shutter_cover(ctx, 1 - eio((p - 0.5) * 2))
    elif kind == "doors":    # the old frame splits into two doors that slide apart
        S.door_split(ctx, old, new, p, lambda c: background(c, 0))
    elif kind == "flood":    # eleventh kind: water rises over the old scene, the new one is seen through it, then it drains
        y = mix(H + 80, -120, eio(clamp(p * 1.15)))
        ctx.set_source(old); ctx.paint()
        def edge(off):
            ctx.move_to(-20, H + 200)
            for x in range(-20, W + 40, 20): ctx.line_to(x, y + off + 22 * math.sin(x * 0.012 + p * 18) + 9 * math.sin(x * 0.031 - p * 25))
            ctx.line_to(W + 40, H + 200); ctx.close_path()
        ctx.save(); edge(0); ctx.clip(); background(ctx, 0); ctx.set_source(new); ctx.paint()
        ctx.set_source_rgba(0.12, 0.36, 0.62, 0.42 * (1 - eio(clamp(p * 1.6 - 0.6)))); ctx.paint(); ctx.restore()
        edge(0); ctx.set_source_rgba(0.75, 0.88, 1.0, 0.85 * (1 - clamp(p * 1.3 - 0.3))); ctx.set_line_width(6); ctx.stroke()
        edge(-26); ctx.set_source_rgba(0.75, 0.88, 1.0, 0.25 * (1 - clamp(p * 1.3 - 0.3))); ctx.set_line_width(3); ctx.stroke()
        for k in range(14):
            bx = (k * 151 + 40) % W; by = y + 60 + ((k * 97 + p * 900) % 500)
            ctx.set_source_rgba(1, 1, 1, 0.25 * (1 - p)); ctx.arc(bx, by, 4 + k % 5, 0, 6.283); ctx.fill()
    elif kind == "tip":      # twelfth kind: the old frame tips down like a loaded scale pan, the new one swings up level
        q = eio(clamp(p * 1.3)); r = eo5(clamp(p * 1.4 - 0.4))
        ctx.save(); ctx.translate(W / 2, H * 0.4); ctx.rotate(0.22 * q); ctx.translate(0, q * H * 1.1); ctx.translate(-W / 2, -H * 0.4)
        ctx.set_source(old); ctx.paint_with_alpha(1 - clamp(p * 1.5 - 0.5)); ctx.restore()
        ctx.save(); ctx.translate(W / 2, H * 0.6); ctx.rotate(-0.16 * (1 - r)); ctx.translate(0, -(1 - r) * H * 0.9); ctx.translate(-W / 2, -H * 0.6)
        ctx.set_source(new); ctx.paint_with_alpha(clamp(r * 1.6)); ctx.restore()
        ctx.set_source_rgba(*AMBER[:3], 0.5 * math.sin(math.pi * p)); ctx.set_line_width(10)
        yb = mix(-40, H * 0.55, q); ctx.move_to(-20, yb + 140); ctx.line_to(W + 20, yb - 140); ctx.stroke()
    elif kind == "curtain":  # thirteenth kind: red circus curtains close over the old scene, then open on the new one
        if p < 0.5:
            ctx.set_source(old); ctx.paint(); S.curtains(ctx, eio(p * 2), p)
        else:
            ctx.set_source(new); ctx.paint(); S.curtains(ctx, 1 - eio((p - 0.5) * 2), p)
    elif kind == "tiles":    # fourteenth kind: the frame splits into 1 km squares that flip over one by one
        S.tiles_cover(ctx, old, new, p)
    elif kind == "revolve":  # fifteenth kind: the frame swings round a revolving-door post
        import obj12; obj12.revolve_cover(ctx, old, new, p)
    elif kind == "steam":    # sixteenth kind: a cloud of steam from the pot fills the frame, then clears on the new scene
        S.steam_cover(ctx, old, new, p)
    elif kind == "furrow":   # seventeenth kind: a plough drags across, the furrows open on the new scene
        S.furrow_cover(ctx, old, new, p)
    elif kind == "sift":     # eighteenth kind: the old frame turns to flour and drains through a mesh
        S.sift_cover(ctx, old, new, p)
    elif kind == "drawer":   # nineteenth kind: the old scene slides shut like a steel drawer, the new one is pulled out
        S.drawer_cover(ctx, old, new, p)
    elif kind == "cloche":   # twenty-second kind: a glass cover comes down over the old scene, mists over, and lifts off the new one
        S.cloche_cover(ctx, old, new, p)
    elif kind == "slats":    # twenty-eighth kind: wooden crate slats slide across the old scene, then slide away off the new one
        S.slats_cover(ctx, old, new, p)
    elif kind == "oil":      # twenty-seventh kind: a drop of oil falls and spreads in rings, showing the new scene
        S.oil_cover(ctx, old, new, p)
    elif kind == "lid":      # video 43: a huge steel pot lid clanks down over the old scene, then lifts off the new one
        S.lid_cover(ctx, old, new, p, lambda c: background(c, 0))
    elif kind == "winnow":   # video 43: a winnowing basket tosses grain across and leaves the new scene behind it
        S.winnow_cover(ctx, old, new, p, lambda c: background(c, 0))
    elif kind == "canopy":  # video 45: a big umbrella snaps open over the old scene and folds shut off the new one
        S.umbrella_cover(ctx, old, new, p, lambda c: background(c, 0))
    elif kind == "tapflow":  # video 44: a gush of tap water falls over the old scene and drains away off the new one
        S.tapflow_cover(ctx, old, new, p, lambda c: background(c, 0))
    elif kind == "leaves":   # video 42: a gust of mango leaves blows across and leaves the new scene behind it
        S.leaf_cover(ctx, old, new, p, lambda c: background(c, 0))
    elif kind == "well":     # video 41: looking down a stone well, the ring closes on the old scene and opens on the new one
        S.well_cover(ctx, old, new, p, lambda c: background(c, 0))
    elif kind == "bricks":   # video 41: bricks are laid over the old scene, then the wall drops away from the new one
        S.brick_cover(ctx, old, new, p, lambda c: background(c, 0))
    elif kind == "pageturn":   # video 40: a passport page turns over to show the new scene
        S.page_turn_cover(ctx, old, new, p, lambda c: background(c, 0))
    elif kind == "ripple":   # video 39: a drop falls and a ring of water reveals the new scene
        S.ripple_cover(ctx, old, new, p, lambda c: background(c, 0))
    elif kind == "tyre":     # video 38: a big tyre rolls across and leaves the new scene behind it
        S.tyre_cover(ctx, old, new, p, lambda c: background(c, 0))
    elif kind == "puzzle":   # video 37: the old frame breaks into jigsaw pieces that drop away
        S.puzzle_cover(ctx, old, new, p, lambda c: background(c, 0))
    elif kind == "sonar":    # video 36: a light pulse races along an undersea cable; the new scene opens behind it in sonar rings
        S.sonar_cover(ctx, old, new, p)
    elif kind == "ice":      # frost spreads, the old scene cracks and its shards fall away to show the new one
        S.ice_cover(ctx, old, new, p)
    elif kind == "blister":  # pills pop out of a foil sheet; each hole shows the next scene
        S.blister_cover(ctx, old, new, p)
    elif kind == "knife":    # a knife cuts the old scene along a diagonal and the halves slide apart
        S.knife_cover(ctx, old, new, p)
    elif kind == "gauge":    # a giant fuel gauge needle sweeps from E to F, filling the screen with the new scene
        S.gauge_cover(ctx, old, new, p)
    elif kind == "paddle":   # bidding paddle swings across the screen, the new scene on the side it has swept
        S.paddle_cover(ctx, old, new, p)
    elif kind == "grain":    # twenty-sixth kind: grain pours down over the old scene, then drains away to show the new one
        S.grain_cover(ctx, old, new, p)
    elif kind == "dusk":     # twenty-fifth kind: the sun sets on the old scene and rises on the new one
        S.dusk_cover(ctx, old, new, p)
    elif kind == "polaroid":     # twenty-fourth kind: flash, the old scene shrinks into an instant photo and drops away
        S.polaroid_cover(ctx, old, new, p)
    elif kind == "highbar":  # twenty-third kind: a high-jump bar is raised up the screen, the new scene below it
        S.highbar_cover(ctx, old, new, p)
    elif kind == "train":    # twenty-first kind: a train rushes across the platform, the new scene is there when it has passed
        S.train_cover(ctx, old, new, p)
    elif kind == "capsule":  # batch 8: a capsule rolls in, fills the frame, clicks, and splits open on the new scene
        S.capsule_cover(ctx, old, new, p)
    elif kind == "window":   # batch 8: a plane window, the shade comes down and goes up on the new scene
        S.window_cover(ctx, old, new, p)
    elif kind == "paperfold":  # batch 8: the old scene folds away like paper, corners first, then a crease
        S.paperfold_cover(ctx, old, new, p, lambda c: background(c, 0))
    elif kind == "plug":     # twentieth kind: a travel adapter plugs in with a spark, the new scene opens through its face
        S.plug_cover(ctx, old, new, p)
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
    bokeh(ctx, t, S.bokeh_amt(t))
    S.overlay(ctx, t)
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
