# Music + SFX made in code, voice ducking, mix.  usage: python3 audio.py voice.mp3 out.wav
import sys, numpy as np, subprocess
from scipy.io import wavfile as _wf
from scipy.signal import butter, sosfilt, fftconvolve, lfilter
from timeline import L, LE, wt, DUR
from render import TABLE
import scenes as S
A = S.AUD   # per-video music plan lives in scenes.py
DROPS = A['drops']   # music drops out a beat before these reveals

SR = 48000
N = int((DUR + 0.5) * SR)
t = (np.arange(N) / SR).astype(np.float32)
rng = np.random.default_rng(11)
f32 = np.float32

def env(keys):
    ks = np.array(sorted(keys), float); return np.interp(t, ks[:, 0], ks[:, 1]).astype(f32)
def note(n): return 440.0 * 2 ** ((n - 69) / 12)
def lp(x, f, o=2): return sosfilt(butter(o, f, "low", fs=SR, output="sos"), x).astype(f32)
def hp(x, f, o=2): return sosfilt(butter(o, f, "high", fs=SR, output="sos"), x).astype(f32)
def bp(x, a, b, o=2): return sosfilt(butter(o, [a, b], "band", fs=SR, output="sos"), x).astype(f32)

# ---------------- music: three moods by section ----------------
BAR = 2.4; SEG = 2 * BAR
PROG_A = ([[50, 53, 57, 62], [46, 50, 53, 58], [53, 57, 60, 65], [48, 52, 55, 60]], [38, 34, 41, 36])   # Dm Bb F C
PROG_B = ([[43, 50, 55, 58], [50, 53, 57, 62], [46, 50, 53, 58], [48, 52, 55, 60]], [31, 38, 34, 36])   # Gm Dm Bb C (reflective, rules part)
PROG_C = ([[53, 57, 60, 65], [48, 52, 55, 60], [50, 53, 57, 62], [46, 50, 53, 58]], [41, 36, 38, 34])   # F C Dm Bb (warmer, ending)
def prog_at(sec):
    if any(a - 1 <= sec < b - 1 for a, b in A['progB']): return PROG_B
    if sec >= A['progC'] - 1: return PROG_C
    return PROG_A

pad = np.zeros((N, 2), f32); bass = np.zeros(N, f32); arp = np.zeros((N, 2), f32)
for k in range(int(np.ceil(N / SR / SEG)) + 1):
    chords, roots = prog_at(k * SEG); notes, root = chords[k % 4], roots[k % 4]
    s0 = int(max(0, k * SEG - 0.6) * SR); s1 = min(N, int(((k + 1) * SEG + 0.9) * SR))
    if s0 >= N: break
    tt = t[s0:s1] - k * SEG
    e = np.clip((tt + 0.6) / 1.2, 0, 1) * np.clip(((SEG + 0.9) - tt) / 1.4, 0, 1)
    for n in notes:
        for side, det in ((0, -5), (1, 5)):
            f = note(n) * 2 ** (det / 1200)
            sig = sum(np.sin(2 * np.pi * f * h * tt + h) / h ** 1.6 for h in range(1, 7))
            pad[s0:s1, side] += 0.05 * sig * e
    fb = note(root)
    bass[s0:s1] += 0.12 * (np.sin(2 * np.pi * fb * tt) + 0.25 * np.sin(4 * np.pi * fb * tt)) * e
pad[:, 0] = lp(pad[:, 0], 3000); pad[:, 1] = lp(pad[:, 1], 3000)

step = BAR / 8
PAT = [[0, 1, 2, 3, 2, 1, 3, 2], [0, 2, 1, 3, 0, 2, 3, 1]]
for j in range(int(N / SR / step)):
    st = j * step; k = int(st // SEG)
    chords, _ = prog_at(st); notes = chords[k % 4]
    n = notes[PAT[(k // 8) % 2][j % 8]] + 12
    s0 = int(st * SR); s1 = min(N, s0 + int(0.6 * SR)); tt = t[s0:s1] - st; f = note(n)
    sig = (np.sin(2 * np.pi * f * tt) + 0.3 * np.sin(4 * np.pi * f * tt) + 0.1 * np.sin(6 * np.pi * f * tt)) * np.exp(-tt * 7)
    pan = 0.5 + 0.3 * np.sin(j * 0.9)
    arp[s0:s1, 0] += 0.06 * sig * (1 - pan); arp[s0:s1, 1] += 0.06 * sig * pan

# sections with a light beat
BEAT_ON = A['beat']
def beat_on(x): return any(a <= x < b for a, b in BEAT_ON)
def kick(at, amp):
    s0 = int(at * SR); s1 = min(N, s0 + int(0.45 * SR)); tt = np.arange(s1 - s0) / SR
    f = 45 + 90 * np.exp(-tt * 28)
    return s0, s1, amp * 0.5 * np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * 7)
drums = np.zeros(N, f32); hats = np.zeros(N, f32); pump = np.ones(N, f32)
beat = BAR / 4
for j in range(int(N / SR / beat)):
    bt = j * beat
    if not beat_on(bt): continue
    if j % 2 == 0:
        s0, s1, k_ = kick(bt, 0.85 if j % 4 == 0 else 0.55); drums[s0:s1] += k_
        tt = np.arange(s1 - s0) / SR; pump[s0:s1] = np.minimum(pump[s0:s1], 1 - 0.4 * np.exp(-tt * 9))
    s0 = int((bt + beat / 2) * SR); s1 = min(N, s0 + int(0.06 * SR))
    if s1 > s0: hats[s0:s1] += 0.045 * rng.standard_normal(s1 - s0) * np.exp(-np.arange(s1 - s0) / SR * 70)
hats = hp(hats, 7000)

def onoff(sections, lvl=1.0, ramp=0.8):
    keys = [(0, 0)]
    for a, b in sections: keys += [(a - ramp, 0), (a, lvl), (b, lvl), (b + ramp, 0)]
    keys += [(DUR + 1, 0)]; keys.sort(); return env(keys)
_pk = [(0, 0), (0.5, 0.8), (A['intro'], 1.0)]
for d in DROPS: _pk += [(d - 1.2, 1.0), (d - 0.8, 0.15), (d - 0.05, 0.15), (d + 0.1, 1.0)]
TK = A['take']
_pk += [(TK - 1.6, 1.0), (TK - 1.1, 0.2), (TK - 0.05, 0.2), (TK + 0.1, 0.9), (DUR - 2.5, 0.9), (DUR, 0)]
e_pad = env(sorted(_pk))
e_bass = np.clip(onoff([(A['bass0'], TK - 1.2), (TK + 0.1, DUR - 1.5)], 0.8, 0.6) + onoff(BEAT_ON, 0.2), 0, 1)
for d in DROPS: e_bass *= 1 - 0.85 * onoff([(d - 0.8, d - 0.05)], 1.0, 0.3)
e_arp = np.clip(onoff(A['arp'], 0.85), 0, 1)

music = pad * (e_pad * pump)[:, None] + arp * e_arp[:, None]
dry = (bass * e_bass * pump)[:, None] + (drums * 0.9)[:, None] + hats[:, None]
Lr = int(2.4 * SR)
ir = rng.standard_normal((Lr, 2)).astype(f32) * np.exp(-np.arange(Lr) / SR * 2.6).astype(f32)[:, None]
ir[:, 0] = lp(ir[:, 0], 6000); ir[:, 1] = lp(ir[:, 1], 6000); ir /= np.sqrt((ir ** 2).sum(axis=0))
wet = np.stack([hp(fftconvolve(music[:, c], ir[:, c])[:N], 220) for c in range(2)], axis=1)
music = music * 0.8 + wet * 0.5 + dry
music = np.stack([hp(music[:, c], 40, 4) for c in range(2)], axis=1)
del wet, pad, arp

# ---------------- sfx ----------------
sfx = np.zeros((N, 2), f32)
def add(at, sig, gain=1.0, pan=0.5):
    s0 = int(at * SR)
    if s0 < 0: sig = sig[-s0:]; s0 = 0
    s1 = min(N, s0 + len(sig))
    if s1 <= s0: return
    sfx[s0:s1, 0] += gain * sig[: s1 - s0] * (1 - pan) * 1.414
    sfx[s0:s1, 1] += gain * sig[: s1 - s0] * pan * 1.414
def nz(n): return rng.standard_normal(n).astype(f32)
def tt_(dur): return np.arange(int(dur * SR)) / SR
def whoosh(dur=0.7, up=True, lo=300, hi=3500):
    n = int(dur * SR); tt = np.arange(n) / SR; x = rng.standard_normal(n + 2048)
    out = np.zeros(n); blk = 1024
    for i in range(0, n, blk):
        p = i / n; fc = lo + hi * (p if up else 1 - p) ** 1.5
        sos = butter(2, [fc * 0.6, min(fc * 1.6, 20000)], "band", fs=SR, output="sos")
        seg = sosfilt(sos, x[i:i + blk + 2048])[2048:]; out[i:i + len(seg)] = seg[: n - i]
    return out * np.sin(np.pi * tt / dur) ** 2 * 0.9
def pop(f0=700, f1=1150, dur=0.16):
    tt = tt_(dur); f = f0 + (f1 - f0) * (1 - np.exp(-tt * 60))
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * 28) * 0.5
def boom(dur=1.6, f=48):
    tt = tt_(dur); n = len(tt); fr = f + 40 * np.exp(-tt * 12)
    return (np.sin(2 * np.pi * np.cumsum(fr) / SR) * np.exp(-tt * 2.6) + lp(nz(n), 900) * np.exp(-tt * 9) * 0.5) * 0.8
def riser(dur=1.3):
    tt = tt_(dur); n = len(tt)
    return hp(nz(n), 1500) * (tt / dur) ** 2.2 * 0.35 + np.sin(2 * np.pi * np.cumsum(200 + 900 * (tt / dur) ** 2) / SR) * (tt / dur) ** 2 * 0.25
def chime(notes=(74, 77, 81, 86), gap=0.09):
    n = int(2.5 * SR); out = np.zeros(n)
    for i, m in enumerate(notes):
        s0 = int(i * gap * SR); tt = np.arange(n - s0) / SR; f = note(m)
        out[s0:] += (np.sin(2 * np.pi * f * tt) + 0.35 * np.sin(2 * np.pi * 2.01 * f * tt)) * np.exp(-tt * 2.2) * 0.22
    return out
def tick(f=2400):
    tt = tt_(0.05); return np.sin(2 * np.pi * f * tt) * np.exp(-tt * 90) * 0.4
def click(f=3000):
    tt = tt_(0.03); return (hp(nz(len(tt)), f) * np.exp(-tt * 160) * 0.6)
def thud(f=70, dur=0.5):
    tt = tt_(dur); fr = f + 60 * np.exp(-tt * 25)
    return np.sin(2 * np.pi * np.cumsum(fr) / SR) * np.exp(-tt * 9) * 0.8 + lp(nz(len(tt)), 400) * np.exp(-tt * 30) * 0.4
def stamp_():
    tt = tt_(0.45); n = len(tt)
    return thud(90, 0.45) * 0.8 + bp(nz(n), 300, 2500) * np.exp(-tt * 35) * 0.7
def metal(f=420, dur=0.9):
    tt = tt_(dur); out = np.zeros(len(tt))
    for h, a in ((1, 1), (2.76, 0.6), (5.4, 0.35), (8.9, 0.2)):
        out += a * np.sin(2 * np.pi * f * h * tt) * np.exp(-tt * (5 + h))
    return out * 0.25
def clank():
    x = metal(380, 0.8); c = click(1500); x[:len(c)] += c; return x
def coins():
    out = np.zeros(int(0.9 * SR))
    for k in range(7):
        s0 = int((k * 0.07 + rng.random() * 0.03) * SR); m = metal(2400 + rng.random() * 1500, 0.3) * 0.6
        out[s0:s0 + len(m)] += m[: len(out) - s0]
    return out
def ding(): return chime((84, 91), 0.05)[: int(1.2 * SR)] * 1.2
def err():
    tt = tt_(0.32); sq = np.sign(np.sin(2 * np.pi * 180 * tt)) * 0.18 + np.sign(np.sin(2 * np.pi * 186 * tt)) * 0.18
    return lp(sq, 2500) * np.where(tt < 0.12, 1, np.where(tt < 0.16, 0, 1)) * np.exp(-tt * 4)
def horn():
    tt = tt_(1.6); f = 82
    x = sum(np.sin(2 * np.pi * f * h * tt) / h for h in range(1, 8)); e = np.clip(tt / 0.15, 0, 1) * np.clip((1.6 - tt) / 0.5, 0, 1)
    return lp(x * e, 900) * 0.35
def crane_():
    tt = tt_(1.8); n = len(tt); hum = np.sin(2 * np.pi * (90 + 30 * tt) * tt) * 0.2 + bp(nz(n), 600, 1400) * 0.15 * (0.6 + 0.4 * np.sin(tt * 40))
    return hum * np.clip(tt / 0.2, 0, 1) * np.clip((1.8 - tt) / 0.4, 0, 1)
def doorbell(): return chime((76, 72), 0.35)[: int(1.6 * SR)] * 1.2
def draw_():
    tt = tt_(1.4); n = len(tt); return bp(nz(n), 2500, 7000) * 0.18 * (0.5 + 0.5 * np.abs(np.sin(tt * 14))) * np.clip((1.4 - tt) / 0.3, 0, 1)
def roll(dur=1.0):
    out = np.zeros(int((dur + 0.1) * SR)); k = 0; at = 0.0
    while at < dur:
        s0 = int(at * SR); c = tick(2200 + 300 * (k % 3)); out[s0:s0 + len(c)] += c * 0.7
        at += 0.035 + 0.09 * (at / dur) ** 2; k += 1
    return out
def creak():
    tt = tt_(0.9); f = 140 + 40 * np.sin(tt * 9); ph = np.cumsum(f) / SR
    return lp(np.sign(np.sin(2 * np.pi * ph)) * 0.12 * (0.5 + 0.5 * np.sin(tt * 60)), 1800) * np.sin(np.pi * tt / 0.9)
def scratch():
    tt = tt_(0.35); n = len(tt); return bp(nz(n), 1200, 5000) * 0.6 * np.exp(-tt * 5) * (0.5 + 0.5 * np.sin(tt * 90))
def paper():
    tt = tt_(0.5); n = len(tt); return hp(nz(n), 2500) * 0.25 * np.exp(-tt * 7) * (0.4 + 0.6 * np.abs(np.sin(tt * 37)))
def fill_(dur=1.0):
    tt = tt_(dur); return np.sin(2 * np.pi * np.cumsum(300 + 500 * tt / dur) / SR) * 0.12 * np.clip(tt / 0.05, 0, 1) * np.clip((dur - tt) / 0.2, 0, 1)
def drop_():
    tt = tt_(0.9); return np.sin(2 * np.pi * np.cumsum(700 - 550 * tt / 0.9) / SR) * 0.18 * np.exp(-tt * 2.5)
def cascade():
    out = np.zeros(int(1.4 * SR))
    for k in range(12):
        s0 = int(k * 0.07 * SR); p = pop(500 + 60 * k, 900 + 70 * k, 0.12) * 0.5; out[s0:s0 + len(p)] += p
    return out
def boomer(): return whoosh(2.2, True, 400, 2000) * (0.6 + 0.4 * np.sin(np.arange(int(2.2 * SR)) / SR * 2 * np.pi * 6))
def explode_(): return whoosh(0.5, True, 800, 5000) * 0.8
def fall_(): return whoosh(0.5, False, 600, 3000)
def split_(): return whoosh(0.6, True, 500, 3500) * 0.7

# ---- new SFX for video 3 ----
def stack_():  # wooden file box set down
    return thud(90, 0.35) * 0.8 + np.pad(bp(nz(int(0.12 * SR)) * np.exp(-tt_(0.12) * 40).astype(f32), 600, 2500) * 0.5, (0, int(0.23 * SR)))
def crack_():
    n = int(0.5 * SR); x = np.zeros(n, f32)
    for k in range(9):
        s = int(rng.uniform(0, 0.25) * SR); m = int(0.02 * SR)
        x[s:s + m] += nz(m) * np.exp(-np.arange(m) / SR * 200).astype(f32) * rng.uniform(0.4, 1)
    return hp(x, 1500) * 1.4 + thud(80, 0.5) * 0.4
def steps_():
    n = int(0.9 * SR); x = np.zeros(n, f32)
    for k in range(5):
        s = int(k * 0.16 * SR); m = int(0.12 * SR); x[s:s + m] += thud(140 + k * 30, 0.12) * 0.8
    return x
def flip_(): return np.pad(bp(nz(int(0.18 * SR)), 1500, 6000) * np.exp(-tt_(0.18) * 18).astype(f32), (0, 0)) * 0.9 + pop(900, 1300, 0.18) * 0.3
def tear_():
    d = 0.45; x = bp(nz(int(d * SR)), 1200, 7000); m = (0.5 + 0.5 * np.sign(np.sin(tt_(d) * 2 * np.pi * 38))) * env_(d, 0.03, 0.15)
    return (x * m).astype(f32) * 0.9
def env_(d, a, r):
    tt = tt_(d); return np.clip(tt / a, 0, 1) * np.clip((d - tt) / r, 0, 1)
def train_():
    d = 2.4; tt = tt_(d); x = lp(nz(len(tt)), 400) * 1.5
    clk = np.zeros(len(tt), f32)
    for k in range(int(d / 0.22)):
        s = int(k * 0.22 * SR); m = int(0.05 * SR)
        if s + m < len(tt): clk[s:s + m] += bp(nz(m), 800, 3000) * np.exp(-np.arange(m) / SR * 80).astype(f32)
    return ((x + clk * 0.6) * env_(d, 0.6, 0.8)).astype(f32)
def thunder_():
    d = 3.0; x = lp(nz(int(d * SR)), 300) * 3.0; tt = tt_(d)
    e = np.exp(-tt * 1.3) * (0.6 + 0.4 * np.abs(np.sin(tt * 7))); e[: int(0.05 * SR)] *= np.linspace(0, 1, int(0.05 * SR))
    return (x * e).astype(f32)
def rainloop_():
    d = 3.5; x = bp(nz(int(d * SR)), 1500, 9000) * 0.5
    for k in range(60):
        s = int(rng.uniform(0, d - 0.02) * SR); m = int(0.01 * SR); x[s:s + m] += nz(m) * 0.6
    return (x * env_(d, 0.8, 1.0)).astype(f32)
def umbrella_(): return whoosh(0.35, True, 300, 2500) * 0.8 + np.pad(thud(160, 0.2) * 0.8, (int(0.28 * SR), 0))[: int(0.35 * SR)]
def alarm_():
    d = 1.0; tt = tt_(d); f = np.where((tt * 4).astype(int) % 2 == 0, 880, 660)
    return (np.sin(2 * np.pi * np.cumsum(f) / SR) * 0.35 * env_(d, 0.02, 0.2)).astype(f32)
def plate_(): return metal(1250, 1.0) * 0.6
def ladle_(): return metal(1800, 0.6) * 0.5
def wind_(): d = 2.0; return (bp(nz(int(d * SR)), 300, 1200) * env_(d, 0.7, 0.9) * (0.7 + 0.3 * np.sin(tt_(d) * 3))).astype(f32)
def rollsnow_(): d = 1.6; return (lp(nz(int(d * SR)), 500) * 1.6 * env_(d, 0.3, 0.6)).astype(f32)
def runsteps_():
    d = 1.2; x = np.zeros(int(d * SR), f32)
    for k in range(int(d / 0.17)):
        s = int(k * 0.17 * SR); m = int(0.06 * SR); x[s:s + m] += bp(nz(m), 400, 2500) * np.exp(-np.arange(m) / SR * 60).astype(f32)
    return x
def rewind_():
    d = 0.8; tt = tt_(d); f = 300 + 2500 * tt / d
    return (np.sin(2 * np.pi * np.cumsum(f) / SR) * 0.25 * env_(d, 0.05, 0.1) + bp(nz(len(tt)), 2000, 6000) * 0.2 * env_(d, 0.05, 0.1)).astype(f32)
def printer_():
    d = 1.4; tt = tt_(d); x = bp(nz(len(tt)), 600, 2500) * (0.5 + 0.5 * np.sign(np.sin(tt * 2 * np.pi * 9)))
    return (x * 0.5 * env_(d, 0.05, 0.2)).astype(f32)
def jam_():
    e = err() * 0.7; c = crack_(); n = min(len(e), len(c)); e[:n] += c[:n] * 0.3; return e
def domino_set(): return pop(1400, 1800, 0.08) * 0.6
def clack_(): return np.pad(bp(nz(int(0.06 * SR)), 1500, 5000) * np.exp(-tt_(0.06) * 70).astype(f32), (0, int(0.2 * SR))) + thud(180, 0.26) * 0.5
def slowfall_(): return whoosh(1.8, False, 150, 900) * 0.8
def slowboom_(): return boom(2.6, 34) * 1.1
def drain_(): d = 1.6; tt = tt_(d); f = 900 - 600 * tt / d; return (np.sin(2 * np.pi * np.cumsum(f) / SR) * 0.15 * env_(d, 0.05, 0.4) + bp(nz(len(tt)), 300, 1500) * 0.3 * env_(d, 0.1, 0.4)).astype(f32)
def water_(): d = 2.0; return (bp(nz(int(d * SR)), 200, 1400) * 0.7 * env_(d, 0.4, 0.6) * (0.75 + 0.25 * np.sin(tt_(d) * 11))).astype(f32)
def gauge_(): return np.concatenate([tick(3000) * 0.6, np.zeros(int(0.06 * SR), f32)] * 6)
def type_():
    x = np.zeros(int(0.9 * SR), f32)
    for k in range(10):
        s = int(k * 0.08 * SR + rng.uniform(0, 0.02) * SR); c = click(2800 + 300 * (k % 3))
        x[s:s + len(c)] += c[: len(x) - s] * 0.7
    return x
def crumble_():
    d = 1.2; x = np.zeros(int(d * SR), f32)
    for k in range(14):
        s = int(rng.uniform(0, 0.9) * SR); y = thud(rng.uniform(70, 160), 0.25) * rng.uniform(0.3, 0.9)
        x[s:s + len(y)] += y[: len(x) - s]
    return x + lp(nz(len(x)), 800) * 0.4 * env_(d, 0.05, 0.6)

GEN = {"swish": lambda: whoosh(0.35, True, 800, 6000), "scratch": scratch, "slide": lambda: whoosh(0.5, False, 500, 2500),
       "impact": lambda: boom(1.6, 46), "stamp": stamp_, "riser": lambda: riser(1.0), "horn": horn, "crane": crane_,
       "clank": clank, "pop": lambda: pop(), "coins": coins, "whooshup": lambda: whoosh(0.7, True), "error": err, "ding": ding,
       "doorbell": doorbell, "draw": draw_, "roll": lambda: roll(0.9), "fall": fall_, "split": split_, "hit": lambda: thud(60, 0.6) * 0.9 + boom(0.8, 55)[: int(0.6 * SR)] * 0.4,
       "creak": creak, "thud": lambda: thud(55, 0.5), "rise": lambda: fill_(0.9), "paper": paper, "fill": lambda: fill_(1.1),
       "cascade": cascade, "drop": drop_, "boomer": boomer, "whoosh": lambda: whoosh(0.6, True), "explode": explode_,
       "chime": lambda: chime((74, 79, 83), 0.08),
       "stack": stack_, "crack": crack_, "steps": steps_, "flip": flip_, "tear": tear_, "train": train_, "thunder": thunder_,
       "rainloop": rainloop_, "umbrella": umbrella_, "alarm": alarm_, "plate": plate_, "ladle": ladle_, "wind": wind_,
       "rollsnow": rollsnow_, "runsteps": runsteps_, "rewind": rewind_, "printer": printer_, "jam": jam_, "domino_set": domino_set,
       "clack": clack_, "slowfall": slowfall_, "slowboom": slowboom_, "drain": drain_, "water": water_, "gauge": gauge_,
       "type": type_, "crumble": crumble_}

# ---- new sounds for video 4 ----
def ratchet(n=8, gap=0.07, f=2200):
    x = np.zeros(int((n * gap + 0.2) * SR), f32)
    for k in range(n):
        c = click(f + 200 * (k % 2)); s0 = int(k * gap * SR); x[s0:s0 + len(c)] += c[: len(x) - s0] * 0.8
    return x
def gear_(): return ratchet(10, 0.09, 1800) * 0.8
def gearfast_():
    x = ratchet(30, 0.035, 2000) * 0.6; d = len(x) / SR
    return x + (bp(nz(len(x)), 200, 900) * 0.25 * env_(d, 0.2, 0.3)).astype(f32)
def gearin_(): return mixs(thud(90, 0.4), np.concatenate([np.zeros(int(0.05 * SR), f32), metal(520, 0.7) * 0.35]), whoosh(0.8, True, 300, 2500) * 0.3)
def mixs(*xs):
    n = max(len(x) for x in xs); o = np.zeros(n, f32)
    for x in xs: o[: len(x)] += x
    return o
def clunk_(): return mixs(thud(110, 0.35) * 0.9, metal(700, 0.3) * 0.3)
def burner_(): d = 1.2; return (bp(nz(int(d * SR)), 150, 900) * 1.3 * env_(d, 0.08, 0.5) * (0.8 + 0.2 * np.sin(tt_(d) * 40))).astype(f32)
def rack_(): return mixs(metal(900, 0.9) * 0.5, whoosh(0.9, False, 400, 2000) * 0.4)
def hangers_():
    x = np.zeros(int(1.2 * SR), f32)
    for k in range(9):
        c = metal(1800 + 150 * (k % 4), 0.4) * 0.25; s0 = int(rng.uniform(0, 0.7) * SR); x[s0:s0 + len(c)] += c[: len(x) - s0]
    return x
def lid_(): return np.concatenate([pop(500, 300, 0.12) * 0.6, thud(200, 0.2) * 0.5])
def keyturn_(): return np.concatenate([click(3500) * 0.5, np.zeros(int(0.1 * SR), f32), click(2800) * 0.6, np.zeros(int(0.1 * SR), f32), click(2400) * 0.7])
def unlock_(): return np.concatenate([metal(1300, 0.15) * 0.4, thud(160, 0.3) * 0.6])
def pin_(): return pop(1500, 2000, 0.1) * 0.7
def build_():
    x = np.zeros(int(2.0 * SR), f32)
    for k in range(10):
        y = mixs(thud(90 + 10 * k, 0.25) * 0.5, click(1500 + 100 * k) * 0.2); s0 = int(k * 0.17 * SR); x[s0:s0 + len(y)] += y[: len(x) - s0]
    return x
def truck_(): d = 1.6; return mixs(lp(nz(int(d * SR)), 300) * 1.2 * env_(d, 0.5, 0.7), (np.sin(2 * np.pi * 55 * tt_(d)) * 0.12).astype(f32) * env_(d, 0.5, 0.7))
def boxdrop_(): return mixs(thud(80, 0.3) * 0.8, click(1200) * 0.2)
def swatch_(): return click(4200) * 0.5
def boxes_():
    x = np.zeros(int(1.6 * SR), f32)
    for k in range(14):
        y = boxdrop_() * rng.uniform(0.4, 0.8); s0 = int(k * 0.09 * SR); x[s0:s0 + len(y)] += y[: len(x) - s0]
    return x
def seal_(): return mixs(stamp_(), thud(50, 0.6) * 0.4)
def flap_():
    x = np.zeros(int(1.4 * SR), f32)
    for k in range(26):
        c = flip_() * 0.25; s0 = int(k * 0.045 * SR + rng.uniform(0, 0.01) * SR); x[s0:s0 + len(c)] += c[: len(x) - s0]
    return x
def tread_(): d = 2.0; return (bp(nz(int(d * SR)), 120, 600) * 0.6 * env_(d, 0.3, 0.5) * (0.7 + 0.3 * np.sign(np.sin(tt_(d) * 2 * np.pi * 3)))).astype(f32)
def bead_(): return np.concatenate([click(2600) * 0.7, np.zeros(int(0.02 * SR), f32), click(1900) * 0.4])
def phones_():
    x = np.zeros(int(1.4 * SR), f32)
    for k in range(18):
        y = pop(900 + 40 * k, 1300 + 40 * k, 0.08) * 0.3; s0 = int(k * 0.06 * SR); x[s0:s0 + len(y)] += y[: len(x) - s0]
    return x
GEN.update({"gear": gear_, "gearfast": gearfast_, "gearin": gearin_, "clunk": clunk_, "burner": burner_, "rack": rack_, "hangers": hangers_,
            "lid": lid_, "keyturn": keyturn_, "unlock": unlock_, "pin": pin_, "build": build_, "truck": truck_, "boxdrop": boxdrop_,
            "swatch": swatch_, "boxes": boxes_, "seal": seal_, "flap": flap_, "tread": tread_, "bead": bead_, "phones": phones_, "box": boxdrop_})

def plane_(): d = 2.2; tt = tt_(d); return mixs(bp(nz(len(tt)), 250, 1400) * 0.9 * env_(d, 0.8, 0.9), (np.sin(2 * np.pi * (110 + 25 * tt / d) * tt) * 0.06).astype(f32) * env_(d, 0.8, 0.9))
def envelope_(): return mixs(paper() * 0.8, pop(600, 900, 0.1) * 0.4)
def taxi_(): d = 1.4; tt = tt_(d); return mixs(lp(nz(len(tt)), 400) * 0.8 * env_(d, 0.3, 0.6), (np.sign(np.sin(2 * np.pi * 38 * tt)) * 0.05).astype(f32) * env_(d, 0.3, 0.6), np.pad(chime((79, 79), 0.12)[: int(0.5 * SR)] * 0.25, (int(0.7 * SR), 0))[: len(tt)])
def letter_(): return mixs(whoosh(0.4, False, 1200, 5000) * 0.5, np.pad(thud(220, 0.15) * 0.4, (int(0.3 * SR), 0)))
def kite_(): d = 1.6; tt = tt_(d); return (bp(nz(len(tt)), 700, 3000) * 0.6 * env_(d, 0.4, 0.7) * (0.6 + 0.4 * np.sin(tt * 2 * np.pi * 9) ** 2)).astype(f32)
def belt_(): d = 2.0; tt = tt_(d); return mixs((bp(nz(len(tt)), 100, 500) * 0.5 * env_(d, 0.3, 0.5)).astype(f32), np.concatenate([click(1800) * 0.3, np.zeros(int(0.25 * SR), f32)] * 6)[: len(tt)])
def bag_(): return mixs(thud(95, 0.35) * 0.9, whoosh(0.25, False, 400, 1800) * 0.3)
def sand_(): d = 1.4; return (bp(nz(int(d * SR)), 2500, 9000) * 0.5 * env_(d, 0.1, 0.5) * (0.7 + 0.3 * rng.random(int(d * SR)).astype(f32))).astype(f32)
def waves_(): d = 2.4; tt = tt_(d); return (lp(nz(len(tt)), 900) * 1.4 * env_(d, 0.8, 1.0) * (0.55 + 0.45 * np.sin(tt * 2 * np.pi * 0.6) ** 2)).astype(f32)
def stone_(): return mixs(thud(55, 0.7) * 1.1, bp(nz(int(0.2 * SR)), 200, 900) * np.exp(-tt_(0.2) * 20).astype(f32) * 0.5)
def snip_(): return np.concatenate([metal(2600, 0.12) * 0.5, np.zeros(int(0.05 * SR), f32), bp(nz(int(0.08 * SR)), 3000, 9000) * np.exp(-tt_(0.08) * 40).astype(f32) * 0.8])
def ping_(): return chime((88,), 0.05)[: int(0.8 * SR)] * 0.9
GEN.update({"plane": plane_, "envelope": envelope_, "taxi": taxi_, "letter": letter_, "kite": kite_, "belt": belt_, "bag": bag_,
            "sand": sand_, "waves": waves_, "stone": stone_, "snip": snip_, "ping": ping_})

# ---- new sounds for video 6 ----
def lift_(): return mixs(whoosh(0.45, True, 300, 1800) * 0.5, np.pad(bag_() * 0.7, (int(0.3 * SR), 0)))
def shutter_():
    d = 1.1; x = np.zeros(int(d * SR), f32)
    for k in range(16):
        c = click(1400 + 90 * (k % 3)) * 0.45; s0 = int(k * 0.055 * SR); x[s0:s0 + len(c)] += c[: len(x) - s0]
    x += (bp(nz(len(x)), 300, 2500) * 0.35 * env_(d, 0.1, 0.3)).astype(f32)
    return mixs(x, np.pad(mixs(thud(75, 0.45) * 0.9, metal(380, 0.5) * 0.3), (int(0.9 * SR), 0)))
def window_(): return mixs(whoosh(0.5, True, 600, 4000) * 0.4, chime((81, 88), 0.06)[: int(0.9 * SR)] * 0.3)
def step_(): return mixs(thud(120, 0.18) * 0.7, bp(nz(int(0.06 * SR)), 800, 3000) * np.exp(-tt_(0.06) * 60).astype(f32) * 0.3)
def walk_():
    x = np.zeros(int(1.8 * SR), f32)
    for k in range(6):
        y = step_() * (0.6 + 0.2 * (k % 2)); s0 = int(k * 0.28 * SR); x[s0:s0 + len(y)] += y[: len(x) - s0]
    return x
def buzz_(): d = 0.5; tt = tt_(d); return (np.sign(np.sin(2 * np.pi * 110 * tt)) * 0.12 * env_(d, 0.02, 0.1) + np.sin(2 * np.pi * 220 * tt) * 0.08 * env_(d, 0.02, 0.1)).astype(f32)
def chair_(): return mixs(thud(140, 0.25) * 0.8, metal(950, 0.25) * 0.25, np.pad(thud(160, 0.15) * 0.4, (int(0.07 * SR), 0)))
def beads_():
    x = np.zeros(int(1.4 * SR), f32)
    for k in range(20):
        y = bead_() * rng.uniform(0.3, 0.7); s0 = int(k * 0.055 * SR); x[s0:s0 + len(y)] += y[: len(x) - s0]
    return x
GEN.update({"lift": lift_, "shutter": shutter_, "window": window_, "step": step_, "buzz": buzz_, "chair": chair_,
            "beads": beads_, "tick": lambda: tick(2600)})
# ---- new sounds for video 7 ----
def splash_(): d = 0.7; tt = tt_(d); return mixs((bp(nz(len(tt)), 600, 5000) * 0.9 * np.exp(-tt * 7)).astype(f32), thud(140, 0.2) * 0.3)
def row_():   # oar catch: a creak of the oarlock, then water
    d = 0.9; x = np.zeros(int(d * SR), f32)
    c = (bp(nz(int(0.12 * SR)), 700, 1600) * np.exp(-tt_(0.12) * 25)).astype(f32) * 0.35; x[:len(c)] += c
    s_ = splash_() * 0.6; s0 = int(0.1 * SR); x[s0:s0 + len(s_)] += s_[: len(x) - s0]
    return x
def clocktick_(): return click(3200) * 0.7
def bus_(): d = 2.2; tt = tt_(d); return mixs(lp(nz(len(tt)), 260) * 1.1 * env_(d, 0.4, 0.8), (np.sin(2 * np.pi * (48 + 6 * tt / d) * tt) * 0.12).astype(f32) * env_(d, 0.4, 0.8), np.pad(horn()[: int(0.6 * SR)] * 0.3, (int(1.2 * SR), 0))[: len(tt)])
def focus_(): return lp(whoosh(0.8, True, 200, 2500), 1800) * 0.9
GEN.update({"splash": splash_, "row": row_, "clocktick": clocktick_, "bus": bus_, "focus": focus_})
# ---- new sounds for video 8 ----
def rush_(): d = 1.6; tt = tt_(d); return (lp(nz(len(tt)), 1400) * 1.2 * env_(d, 0.5, 0.9) + bp(nz(len(tt)), 2000, 6000) * 0.25 * env_(d, 0.7, 0.6)).astype(f32)
def gate_():   # heavy sluice gate: a metal groan, a clank, then water
    d = 1.8; tt = tt_(d); x = np.zeros(int(d * SR), f32)
    g = (np.sin(2 * np.pi * (90 + 40 * tt[: int(0.7 * SR)]) * tt[: int(0.7 * SR)]) * 0.25 * np.exp(-tt[: int(0.7 * SR)] * 2)).astype(f32); x[:len(g)] += g
    c = thud(110, 0.3) * 0.5; s0 = int(0.55 * SR); x[s0:s0 + len(c)] += c[: len(x) - s0]
    w = rush_()[: len(x) - int(0.6 * SR)] * 0.7; s0 = int(0.6 * SR); x[s0:s0 + len(w)] += w
    return x
def clink_():  # gold bars touching
    d = 0.5; tt = tt_(d); return (sum(np.sin(2 * np.pi * f * tt) * a for f, a in ((2240, 0.3), (3410, 0.2), (5120, 0.12))) * np.exp(-tt * 14)).astype(f32)
def flip_():   # a calendar page torn off
    d = 0.35; tt = tt_(d); return (bp(nz(len(tt)), 1500, 7000) * 0.5 * np.exp(-tt * 12)).astype(f32)
def projector_(): # old film projector clatter for the archive look
    d = 2.4; x = np.zeros(int(d * SR), f32)
    for k in range(int(d * 18)):
        c = click(1800 + 300 * (k % 2)) * 0.25; s0 = int(k / 18 * SR); x[s0:s0 + len(c)] += c[: len(x) - s0]
    return x + (lp(nz(len(x)), 900) * 0.05).astype(f32)
def drip_(): d = 0.4; tt = tt_(d); return (np.sin(2 * np.pi * (900 + 1400 * np.exp(-tt * 30)) * tt) * 0.4 * np.exp(-tt * 18)).astype(f32)
def clank9_():  # brass scale beam settling
    d = 1.2; tt = tt_(d); return (sum(np.sin(2 * np.pi * f * tt) * g for f, g in ((330, 0.35), (742, 0.2), (1210, 0.12), (1980, 0.06))) * np.exp(-tt * 4.5) * (1 + 0.3 * np.sin(2 * np.pi * 6 * tt))).astype(f32)
def crate_():   # wooden crate landing
    d = 0.35; tt = tt_(d); return (lp(nz(len(tt)), 900) * 0.9 * np.exp(-tt * 22) + np.sin(2 * np.pi * 120 * tt) * 0.5 * np.exp(-tt * 18)).astype(f32)
def glass_():   # glass box set down, light ting
    d = 0.6; tt = tt_(d); return (sum(np.sin(2 * np.pi * f * tt) * g for f, g in ((2630, 0.22), (3950, 0.14), (5300, 0.08))) * np.exp(-tt * 9) + bp(nz(len(tt)), 3000, 8000) * 0.06 * np.exp(-tt * 40)).astype(f32)
def register_(): # cash register bell and drawer
    d = 0.9; tt = tt_(d); bell = sum(np.sin(2 * np.pi * f * tt) * g for f, g in ((1568, 0.3), (2350, 0.15))) * np.exp(-tt * 5)
    drawer = np.zeros(len(tt), f32); n = int(0.25 * SR); drawer[int(0.3 * SR):int(0.3 * SR) + n] = (lp(nz(n), 1500) * 0.4 * np.exp(-np.arange(n) / SR * 12))
    return (bell + drawer).astype(f32)
def snap_():    # a chain link snapping
    d = 0.5; tt = tt_(d); return (bp(nz(len(tt)), 1800, 9000) * 0.9 * np.exp(-tt * 30) + np.sin(2 * np.pi * (900 - 500 * tt) * tt) * 0.3 * np.exp(-tt * 8)).astype(f32)
def sew_():     # sewing machine run
    d = 1.6; x = np.zeros(int(d * SR), f32)
    for k in range(int(d * 14)):
        c = click(1200 + 150 * (k % 3)) * 0.22; s0 = int(k / 14 * SR); x[s0:s0 + len(c)] += c[: len(x) - s0]
    return x + (bp(nz(len(x)), 150, 600) * 0.08).astype(f32)
def party_():   # party popper and short cheer noise
    d = 0.9; tt = tt_(d); pop = bp(nz(len(tt)), 600, 5000) * np.exp(-tt * 35)
    cheer = bp(nz(len(tt)), 400, 2500) * 0.15 * np.exp(-((tt - 0.45) / 0.2) ** 2)
    return (pop + cheer).astype(f32)
GEN.update({"clank9": clank9_, "crate": crate_, "glass": glass_, "register": register_, "snap": snap_, "sew": sew_, "party": party_})
GEN.update({"rush": rush_, "gate": gate_, "clink": clink_, "flip": flip_, "projector": projector_, "drip": drip_})

def drumroll_(d=1.4):   # snare roll building up
    x = np.zeros(int(d * SR), f32)
    k = 0; at = 0.0
    while at < d - 0.05:
        n = int(0.06 * SR); s0 = int(at * SR); g = 0.15 + 0.35 * at / d
        x[s0:s0 + n] += (bp(nz(n), 900, 6000) * g * np.exp(-np.arange(n) / SR * 60))[: len(x) - s0]
        at += 0.045; k += 1
    return x
def cymbal_():          # crash cymbal
    d = 1.8; tt = tt_(d); return (hp(nz(len(tt)), 4000) * 0.45 * np.exp(-tt * 2.5)).astype(f32)
def twang_():           # high wire twang
    d = 1.0; tt = tt_(d); return (np.sin(2 * np.pi * (180 + 6 * np.sin(2 * np.pi * 7 * tt)) * tt) * 0.4 * np.exp(-tt * 3.5) + np.sin(2 * np.pi * 361 * tt) * 0.15 * np.exp(-tt * 5)).astype(f32)
def netbounce_():       # landing in a net: soft whump and springy rope
    d = 0.9; tt = tt_(d); return (lp(nz(len(tt)), 400) * 0.8 * np.exp(-tt * 14) + np.sin(2 * np.pi * (140 + 60 * np.sin(2 * np.pi * 4 * tt)) * tt) * 0.3 * np.exp(-tt * 4)).astype(f32)
def gasp_():            # crowd gasp
    d = 0.9; tt = tt_(d); return (bp(nz(len(tt)), 500, 2200) * 0.35 * np.exp(-((tt - 0.25) / 0.18) ** 2)).astype(f32)
def applause_():        # short applause
    d = 1.8; x = np.zeros(int(d * SR), f32)
    for k in range(160):
        at = rng.uniform(0, d - 0.05); n = int(0.02 * SR); s0 = int(at * SR)
        x[s0:s0 + n] += (bp(nz(n), 800, 5000) * 0.12 * np.exp(-np.arange(n) / SR * 200))[: len(x) - s0]
    return (x * np.minimum(1, (d - tt_(d)) * 1.5)).astype(f32)
def fog_():             # low airy fog
    d = 2.0; return (lp(nz(int(d * SR)), 600) * 0.4 * env_(d, 0.8, 0.9)).astype(f32)
GEN.update({"drumroll": drumroll_, "cymbal": cymbal_, "twang": twang_, "netbounce": netbounce_, "gasp": gasp_, "applause": applause_, "fog": fog_})

def tiles_():           # a quick run of card flips
    d = 1.0; x = np.zeros(int(d * SR), f32)
    for k in range(14):
        s0 = int((0.03 + k * 0.055 + 0.01 * np.sin(k * 3)) * SR); n = int(0.03 * SR)
        x[s0:s0 + n] += (bp(nz(n), 1500, 7000) * (0.25 + 0.15 * (k % 2)) * np.exp(-np.arange(n) / SR * 120))[: len(x) - s0]
    return x
def horn_():            # car horn, two short honks
    d = 0.7; tt = tt_(d); e = ((tt < 0.18) | ((tt > 0.26) & (tt < 0.5))).astype(f32)
    return (lp(np.sign(np.sin(2 * np.pi * 420 * tt)) * 0.18 + np.sign(np.sin(2 * np.pi * 523 * tt)) * 0.12, 2500) * e * 0.8).astype(f32)
def hammer_():          # building work: three knocks
    d = 0.8; x = np.zeros(int(d * SR), f32)
    for k in range(3):
        s0 = int((0.02 + k * 0.22) * SR); n = int(0.12 * SR); tt2 = np.arange(n) / SR
        x[s0:s0 + n] += ((np.sin(2 * np.pi * 900 * tt2) * 0.3 + bp(nz(n), 1500, 5000) * 0.4) * np.exp(-tt2 * 40))[: len(x) - s0]
    return x
def murmur_():          # crowd murmur
    d = 1.6; tt = tt_(d); return (bp(nz(len(tt)), 300, 1800) * 0.35 * np.clip(tt * 3, 0, 1) * np.clip((d - tt) * 2, 0, 1) * (0.7 + 0.3 * np.sin(2 * np.pi * 3.1 * tt))).astype(f32)
GEN.update({"tiles": tiles_, "horn": horn_, "hammer": hammer_, "murmur": murmur_})

# ---- new sounds for video 12 ----
def revolve_():         # revolving door: soft rubber sweep plus a turning swish
    d = 1.1; tt = tt_(d)
    sw = (bp(nz(len(tt)), 300, 2500) * 0.35 * (0.5 + 0.5 * np.sin(2 * np.pi * 1.8 * tt) ** 2) * np.clip(tt * 4, 0, 1) * np.clip((d - tt) * 3, 0, 1)).astype(f32)
    return mixs(sw, np.pad(thud(120, 0.25) * 0.4, (int(0.75 * SR), 0))[: len(sw)])
def bell_():            # opening bell at a stock exchange: bright ringing strikes
    d = 1.6; tt = tt_(d); x = np.zeros(len(tt), f32)
    for k in range(4):
        s0 = int(k * 0.18 * SR); n = len(tt) - s0; t2 = np.arange(n) / SR
        x[s0:] += ((np.sin(2 * np.pi * 1320 * t2) + 0.6 * np.sin(2 * np.pi * 2640 * t2 * 1.003) + 0.3 * np.sin(2 * np.pi * 3960 * t2)) * 0.18 * np.exp(-t2 * 3.5)).astype(f32)
    return x
def birds_():           # a flock taking off: wing flutters and a few chirps
    d = 1.6; x = np.zeros(int(d * SR), f32)
    for k in range(22):
        s0 = int(rng.uniform(0, 0.9) * SR); n = int(0.09 * SR); t2 = np.arange(n) / SR
        x[s0:s0 + n] += (bp(nz(n), 600, 3500) * 0.35 * np.abs(np.sin(2 * np.pi * 22 * t2)) * np.exp(-t2 * 12))[: len(x) - s0]
    for k in range(5):
        s0 = int(rng.uniform(0.1, 1.0) * SR); n = int(0.12 * SR); t2 = np.arange(n) / SR
        f = 3200 + 900 * np.sin(2 * np.pi * 9 * t2)
        x[s0:s0 + n] += (np.sin(2 * np.pi * np.cumsum(f) / SR) * 0.07 * np.exp(-t2 * 20))[: len(x) - s0]
    return x
GEN.update({"revolve": revolve_, "bell": bell_, "birds": birds_})
# ---- video 13 sounds: a wedding kitchen and feast
def sizzle_():          # oil and steam in a big brass pot: crackling hiss
    d = 1.4; x = hp(nz(int(d * SR)), 3000) * 0.35 * env_(d, 0.1, 0.5)
    for k in range(26):
        s0 = int(rng.uniform(0, d - 0.05) * SR); n = int(0.012 * SR)
        x[s0:s0 + n] += bp(nz(n), 2500, 9000) * rng.uniform(0.3, 0.9)
    return x.astype(f32)
def steamhiss_():       # a puff of steam that swells and fades
    d = 1.3; tt = tt_(d)
    return (bp(nz(int(d * SR)), 1800, 7000) * 0.8 * np.sin(np.pi * np.clip(tt / d, 0, 1)) ** 1.5).astype(f32)
def dhol_():            # two-headed drum: low dha and sharp ta, a short wedding phrase
    out = np.zeros(int(1.6 * SR), f32)
    for at, low in ((0, 1), (0.22, 0), (0.33, 0), (0.55, 1), (0.77, 0), (0.88, 1), (1.1, 0)):
        s0 = int(at * SR)
        if low:
            n = int(0.45 * SR); tt = np.arange(n) / SR; f = 95 * (1 + 0.6 * np.exp(-tt * 30))
            sig = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * 7) * 0.9
        else:
            n = int(0.15 * SR); tt = np.arange(n) / SR
            sig = (np.sin(2 * np.pi * 420 * tt) * 0.4 + bp(nz(n), 1500, 5000) * 0.5) * np.exp(-tt * 28)
        out[s0:s0 + n] += sig[: len(out) - s0].astype(f32)
    return out
def leaf_():            # banana leaves laid down: dry rustle with a soft slap
    d = 0.5; x = bp(nz(int(d * SR)), 900, 5000) * 0.6 * env_(d, 0.03, 0.3) * (0.7 + 0.3 * np.sin(tt_(d) * 60))
    return mixs(x.astype(f32), np.pad(thud(240, 0.15) * 0.4, (int(0.05 * SR), 0)))
def walk_():            # several people walking on a hard floor
    out = np.zeros(int(2.4 * SR), f32)
    for k in range(14):
        s0 = int((0.05 + k * 0.16 + rng.uniform(-0.03, 0.03)) * SR); n = int(0.08 * SR); tt = np.arange(n) / SR
        out[s0:s0 + n] += (bp(nz(n), 300, 2500) * np.exp(-tt * 45) * 0.6).astype(f32)
    return out
GEN.update({"sizzle": sizzle_, "steamhiss": steamhiss_, "dhol": dhol_, "leaf": leaf_, "walk": walk_})
# ---- video 14 sounds: a farm
def soil_():            # a plough blade dragging through soil
    d = 1.1; x = lp(nz(int(d * SR)), 900) * 1.4 * env_(d, 0.1, 0.4) * (0.75 + 0.25 * np.sin(tt_(d) * 23))
    for k in range(10):
        s0 = int(rng.uniform(0, d - 0.05) * SR); n = int(0.03 * SR)
        x[s0:s0 + n] += bp(nz(n), 600, 3000) * 0.5
    return x.astype(f32)
def cartcreak_():       # wooden wheel squeak on each turn plus a low roll
    d = 2.0; out = lp(nz(int(d * SR)), 200) * 0.6 * env_(d, 0.2, 0.5)
    for k in range(4):
        s0 = int((0.15 + k * 0.45) * SR); n = int(0.22 * SR); tt = np.arange(n) / SR
        f = 700 + 250 * np.sin(2 * np.pi * 3 * tt)
        out[s0:s0 + n] += (np.sin(2 * np.pi * np.cumsum(f) / SR) * 0.18 * np.sin(np.pi * tt / tt[-1]))[: len(out) - s0]
    return out.astype(f32)
def whistle_():         # referee whistle, short
    d = 0.5; tt = tt_(d); f = 2900 + 80 * np.sin(2 * np.pi * 38 * tt)
    return (np.sin(2 * np.pi * np.cumsum(f) / SR) * 0.25 * env_(d, 0.02, 0.15)).astype(f32)
GEN.update({"soil": soil_, "cartcreak": cartcreak_, "whistle": whistle_})

def sieve_():           # a round sieve shaken: rhythmic mesh rattle and soft flour hiss
    d = 1.3; x = (hp(nz(int(d * SR)), 2500) * 0.35 * env_(d, 0.1, 0.4)).astype(f32)
    for k in range(9):
        s0 = int(k * 0.14 * SR); n = int(0.06 * SR)
        x[s0:s0 + n] += (bp(nz(n), 1800, 7000) * np.exp(-tt_(0.06) * 50) * 0.9).astype(f32)
        x[s0:s0 + n] += (np.sin(2 * np.pi * 180 * tt_(0.06)) * np.exp(-tt_(0.06) * 60) * 0.4).astype(f32)
    return x.astype(f32)
def flour_():           # flour pouring: a soft, falling hiss
    d = 1.6; return (bp(nz(int(d * SR)), 1200, 6000) * 0.6 * env_(d, 0.3, 0.7) * (0.85 + 0.15 * np.sin(tt_(d) * 9))).astype(f32)
def scan_():            # records matched: two soft beeps and a sweep
    a = np.sin(2 * np.pi * 1760 * tt_(0.08)) * np.exp(-tt_(0.08) * 20); b = np.sin(2 * np.pi * 2350 * tt_(0.1)) * np.exp(-tt_(0.1) * 18)
    out = np.zeros(int(0.6 * SR), f32); out[:len(a)] += a * 0.4; out[int(0.14 * SR):int(0.14 * SR) + len(b)] += b * 0.4
    w = whoosh(0.4, True, 1500, 6000) * 0.3; out[int(0.2 * SR):int(0.2 * SR) + len(w)] += w[:len(out) - int(0.2 * SR)]
    return out.astype(f32)
def weigh_():           # heavy weight set on a scale pan: metal clunk and a low settle
    return (metal(300, 0.8) * 0.5 + np.pad(thud(60, 0.5), (0, int(0.3 * SR)))[: int(0.8 * SR)] * 0.8).astype(f32)
GEN.update({"sieve": sieve_, "flour": flour_, "scan": scan_, "weigh": weigh_})
def drawer_():          # a steel drawer rolling out on its runners, then a soft stop
    d = 0.75; x = (bp(nz(int(d * SR)), 300, 2500) * 0.5 * env_(d, 0.05, 0.25)).astype(f32)
    x *= (0.8 + 0.2 * np.sin(tt_(d) * 2 * np.pi * 38)).astype(f32)
    stop = metal(520, 0.35) * 0.4; out = np.zeros(int(1.0 * SR), f32); out[:len(x)] += x; out[int(0.62 * SR):int(0.62 * SR) + len(stop)] += stop[: len(out) - int(0.62 * SR)]
    return out.astype(f32)
def locker_():          # combination dial clicks, then the latch lets go
    out = np.zeros(int(0.9 * SR), f32)
    for k in range(5):
        c = click(3200 + 300 * (k % 2)) * 0.5; s0 = int(k * 0.09 * SR); out[s0:s0 + len(c)] += c[: len(out) - s0]
    m = metal(700, 0.3) * 0.5; s0 = int(0.55 * SR); out[s0:s0 + len(m)] += m[: len(out) - s0]
    return out.astype(f32)
def jingle_():          # a small bunch of keys
    out = np.zeros(int(0.7 * SR), f32)
    for k in range(7):
        f = 2600 + 900 * ((k * 37) % 5); n = int(0.18 * SR); s0 = int((0.03 + 0.08 * k + 0.02 * ((k * 13) % 3)) * SR)
        out[s0:s0 + n] += (np.sin(2 * np.pi * f * tt_(0.18)) * np.exp(-tt_(0.18) * 30) * 0.18).astype(f32)[: len(out) - s0]
    return out.astype(f32)
GEN.update({"drawer": drawer_, "locker": locker_, "jingle": jingle_})
def plugin_():          # a plug pushed home: plastic slide, a firm click, a tiny electric crackle
    d = 0.6; tt = tt_(d); n = len(tt); out = np.zeros(n)
    sl = bp(nz(int(0.18 * SR)), 900, 4000) * np.linspace(0, 1, int(0.18 * SR)) * 0.25; out[:len(sl)] += sl
    k0 = int(0.18 * SR); c = click(2600) * 1.3; out[k0:k0 + len(c)] += c; c2 = click(1500); out[k0 + 300:k0 + 300 + len(c2)] += c2 * 0.8
    tb = thud(160, 0.25) * 0.25; out[k0:k0 + len(tb)] += tb[:n - k0]
    cr = hp(nz(n - k0 - 900), 3000) * (np.random.default_rng(3).random(n - k0 - 900) > 0.93) * np.exp(-np.arange(n - k0 - 900) / SR * 12) * 0.5
    out[k0 + 900:] += cr
    return out.astype(f32)
def zap_():             # electric buzz that rises then cuts
    d = 0.45; tt = tt_(d); f = 100 + 60 * tt / d
    s = np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * 0.1 + hp(nz(len(tt)), 2500) * 0.12
    return (s * env_(d, 0.02, 0.05)).astype(f32)
def stamp_pass():       # passport stamp: a hollow knock
    return (thud(220, 0.25) * 0.6).astype(f32)
def coinflip_():        # a coin flipped: ring that wobbles
    d = 0.8; tt = tt_(d); f = 2400 + 300 * np.sin(2 * np.pi * 9 * tt)
    return (np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * 5) * 0.15).astype(f32)
def chatter_():         # many voices talking at once, low murmur with syllable bursts
    d = 1.6; tt = tt_(d); n = len(tt)
    b = bp(nz(n), 300, 1800) * (0.5 + 0.5 * np.abs(np.sin(2 * np.pi * 3.3 * tt) * np.sin(2 * np.pi * 1.7 * tt + 1)))
    return (b * 0.22 * env_(d, 0.2, 0.5)).astype(f32)
def snailslide_():      # a slow wet slide
    d = 1.4; tt = tt_(d); return (lp(nz(len(tt)), 500) * 0.18 * env_(d, 0.3, 0.6)).astype(f32)
GEN.update({"plugin": plugin_, "zap": zap_, "knock": stamp_pass, "coinflip": coinflip_, "chatter": chatter_, "snailslide": snailslide_})

def signal_():          # phone signal: three rising beeps
    out = np.zeros(int(0.7 * SR), f32)
    for k, f in enumerate((1320, 1560, 1860)):
        d = 0.09; tt = tt_(d); s = np.sin(2 * np.pi * f * tt) * env_(d, 0.005, 0.04) * 0.14
        i = int(k * 0.16 * SR); out[i:i + len(s)] += s
    return out
def jet_():             # a jet passing: filtered noise sweep
    d = 1.8; tt = tt_(d); n = len(tt)
    s = bp(nz(n), 400, 3500) * 0.25 * np.sin(np.pi * tt / d) ** 2
    return s.astype(f32)
def rattle_():          # a roller shutter rattling down
    d = 0.9; tt = tt_(d); n = len(tt)
    s = hp(nz(n), 1500) * (0.5 + 0.5 * np.sign(np.sin(2 * np.pi * 22 * tt))) * 0.2 * env_(d, 0.02, 0.15)
    return s.astype(f32)
def trainpass_():       # a train rushing past: rumble, wheel clacks, air
    d = 1.6; tt = tt_(d); n = len(tt)
    sw = np.sin(np.pi * tt / d) ** 2
    s = lp(nz(n), 260) * 0.5 * sw + bp(nz(n), 800, 4000) * 0.18 * sw
    for k in range(8):
        i = int((0.12 + k * 0.17) * SR)
        c = thud(120, 0.08) * 0.5
        s[i:i + len(c)] += c[: max(0, n - i)]
    return s.astype(f32)
def trainhorn_():       # a two-tone train horn
    d = 0.9; tt = tt_(d)
    s = (np.sign(np.sin(2 * np.pi * 311 * tt)) + np.sign(np.sin(2 * np.pi * 370 * tt))) * 0.05
    return (lp(s, 2200) * env_(d, 0.05, 0.25)).astype(f32)
GEN.update({"signal": signal_, "jet": jet_, "rattle": rattle_, "trainpass": trainpass_, "trainhorn": trainhorn_})
# ---- new sounds for video 19 ----
def vault_():          # heavy vault door: handle spin clicks, then a deep clunk and a low ring
    x = ratchet(6, 0.06, 1500) * 0.5
    y = mixs(thud(48, 0.7), np.concatenate([np.zeros(int(0.03 * SR), f32), metal(180, 1.2) * 0.25]))
    return np.concatenate([x, y])
def stopwatch_():      # stopwatch click and a fast tick
    d = 1.4; x = np.zeros(int(d * SR), f32); c = click(3200) * 0.9; x[:len(c)] += c
    for k in range(10):
        s0 = int((0.2 + k * 0.12) * SR); tk = tick(2800 + 300 * (k % 2)) * 0.5; x[s0:s0 + len(tk)] += tk[: len(x) - s0]
    return x
def bellglass_():      # the cover lands: soft glass bell
    d = 1.6; tt = tt_(d)
    s = sum(np.sin(2 * np.pi * f * tt) * np.exp(-tt * k) * g for f, k, g in ((1568, 3.0, 0.5), (2349, 4.0, 0.3), (3520, 6.0, 0.2), (4186, 8.0, 0.12)))
    return (s * 0.25).astype(f32)
GEN.update({"vault": vault_, "stopwatch": stopwatch_, "bellglass": bellglass_})
# ---- video 21: camera, film, albums
def shutter_():
    a = np.pad(click(2500) * 1.2, (0, int(0.25 * SR)))
    b = bp(nz(int(0.05 * SR)), 800, 6000) * np.exp(-tt_(0.05) * 60) * 0.5
    a[int(0.012 * SR):int(0.012 * SR) + len(b)] += b
    c = click(1800) * 0.9; a[int(0.075 * SR):int(0.075 * SR) + len(c)] += c
    return a
def wind_():
    out = np.zeros(int(0.5 * SR), f32)
    for k in range(7):
        c = click(2200 + 300 * (k % 2)) * 0.55; s0 = int((0.03 + k * 0.055) * SR); out[s0:s0 + len(c)] += c
    return out
def flashpop_():
    tt = tt_(0.5); whine = np.sin(2 * np.pi * np.cumsum(2500 + 3500 * tt / 0.5) / SR) * (tt / 0.5) ** 2 * 0.06
    p = np.pad(hp(nz(int(0.04 * SR)), 2000) * np.exp(-tt_(0.04) * 80) * 0.7, (int(0.48 * SR), 0))
    return np.pad(whine, (0, len(p) - len(whine))) + p
def scooter_():
    tt = tt_(1.4); f = 70 + 25 * np.sin(2 * np.pi * 0.7 * tt) + 30 * tt
    x = np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * 0.15
    return lp(x, 900) * env_(1.4, 0.15, 0.5) * 1.4
def sewing_():
    out = np.zeros(int(1.0 * SR), f32)
    for k in range(22):
        c = click(1500) * 0.45; s0 = int(k * 0.044 * SR); out[s0:s0 + len(c)] += c
    return out + lp(nz(len(out)), 300) * 0.05
def sand_():
    tt = tt_(1.6); return hp(nz(len(tt)), 3000) * 0.08 * env_(1.6, 0.3, 0.6) * (0.6 + 0.4 * np.sin(2 * np.pi * 13 * tt) ** 2)
def album_():
    return mixs(paper() * 0.7, thud(140, 0.25) * 0.4)
GEN.update({"shutter": shutter_, "wind": wind_, "flashpop": flashpop_, "scooter": scooter_, "sewing": sewing_, "sand": sand_, "album": album_})

# ---- video 23: clay grain bin, grain, ration shop
def pour_():
    d = 1.5; tt = tt_(d); n = len(tt)
    base = bp(nz(n), 1800, 9000) * 0.18
    gr = (rng.random(n) < 0.004).astype(f32) * (rng.random(n).astype(f32) * 2 - 1)
    gr = bp(gr, 2500, 11000) * 2.5
    return ((base + gr) * env_(d, 0.15, 0.5)).astype(f32)
def clay_():
    return mixs(thud(95, 0.4) * 0.9, bp(nz(int(0.15 * SR)), 400, 1800) * np.exp(-tt_(0.15) * 30).astype(f32) * 0.35)
def scoop_():
    d = 0.5; tt = tt_(d); return mixs(bp(nz(len(tt)), 1500, 7000) * 0.25 * env_(d, 0.05, 0.3), metal(1800, 0.2) * 0.12)
def sackdrop_():
    return mixs(thud(70, 0.5) * 1.0, bp(nz(int(0.25 * SR)), 300, 2500) * np.exp(-tt_(0.25) * 14).astype(f32) * 0.4)
def squeak_():
    tt = tt_(0.25); f = 3200 + 900 * np.sin(2 * np.pi * 9 * tt)
    return (np.sin(2 * np.pi * np.cumsum(f) / SR) * 0.08 * env_(0.25, 0.02, 0.1)).astype(f32)
GEN.update({"pour": pour_, "clay": clay_, "scoop": scoop_, "sackdrop": sackdrop_, "squeak": squeak_})

# ---- video 24: cooking oil, kadhai, cans, tanker
def sizzle_():
    d = 1.8; tt = tt_(d); n = len(tt)
    cr = (rng.random(n) < 0.012).astype(f32) * (rng.random(n).astype(f32) * 2 - 1)
    return ((bp(nz(n), 3000, 12000) * 0.12 + bp(cr, 2500, 12000) * 1.6) * env_(d, 0.2, 0.6)).astype(f32)
def glug_():
    out = []
    for k in range(4):
        d = 0.14; tt = tt_(d); f = 260 + 220 * tt / d + k * 15
        out.append((np.sin(2 * np.pi * np.cumsum(f) / SR) * 0.35 * np.exp(-tt * 18)).astype(f32))
        out.append(np.zeros(int(0.05 * SR), f32))
    return np.concatenate(out)
def oilpour_():
    d = 1.4; tt = tt_(d); return (bp(nz(len(tt)), 500, 2500) * 0.35 * env_(d, 0.15, 0.5) * (0.85 + 0.15 * np.sin(tt * 23))).astype(f32)
def tin_(): return mixs(metal(980, 0.5) * 0.45, thud(140, 0.25) * 0.5)
def shiphorn_():
    d = 1.6; tt = tt_(d)
    x = sum(np.sin(2 * np.pi * f * tt) / (k + 1) for k, f in enumerate((98, 196, 294, 392)))
    return (lp(x.astype(f32), 900) * 0.25 * env_(d, 0.1, 0.5)).astype(f32)
def plip_():
    d = 0.35; tt = tt_(d); f = 1400 - 900 * tt / d
    return (np.sin(2 * np.pi * np.cumsum(f) / SR) * 0.3 * np.exp(-tt * 12)).astype(f32)
def valve_(): return mixs(ratchet(5, 0.07, 1500) * 0.6, metal(600, 0.4) * 0.2)
GEN.update({"sizzle": sizzle_, "glug": glug_, "oilpour": oilpour_, "tin": tin_, "shiphorn": shiphorn_, "plip": plip_, "valve": valve_})

# ---- video 22: sun, gas stove, solar, night
def crickets_():
    d = 1.8; tt = tt_(d); out = np.zeros(len(tt), f32)
    for k in range(9):
        s0 = int((0.05 + k * 0.19) * SR); n = int(0.09 * SR); t2 = np.arange(n) / SR
        ch = np.sin(2 * np.pi * 4300 * t2) * (0.5 + 0.5 * np.sign(np.sin(2 * np.pi * 70 * t2))) * np.exp(-t2 * 18) * 0.12
        out[s0:s0 + n] += ch[: len(out) - s0]
    return out * env_(d, 0.3, 0.5)
def ignite_():
    c = np.pad(click(3200) * 0.8, (0, int(1.0 * SR)))
    f = bp(nz(int(0.9 * SR)), 200, 1500) * env_(0.9, 0.08, 0.5) * 0.9
    c[int(0.06 * SR):int(0.06 * SR) + len(f)] += f
    return c
def hum_():
    tt = tt_(1.2); return (np.sin(2 * np.pi * 100 * tt) * 0.12 + np.sin(2 * np.pi * 200 * tt) * 0.05) * env_(1.2, 0.2, 0.4)
def sunrise_():
    tt = tt_(2.0); s = sum(np.sin(2 * np.pi * f * tt) * g for f, g in ((220, 0.3), (277.2, 0.22), (329.6, 0.2), (440, 0.12)))
    return (s * (tt / 2.0) ** 1.5 * np.exp(-np.maximum(0, tt - 1.6) * 6) * 0.35).astype(f32)
def sunset_():
    tt = tt_(1.6); f = 330 - 140 * tt / 1.6
    s = np.sin(2 * np.pi * np.cumsum(f) / SR) * 0.15 + np.sin(2 * np.pi * np.cumsum(f * 1.5) / SR) * 0.08
    return (s * env_(1.6, 0.2, 0.7)).astype(f32)
def charge_():
    tt = tt_(0.9); f = 500 + 900 * tt / 0.9
    return (np.sin(2 * np.pi * np.cumsum(f) / SR) * 0.12 * env_(0.9, 0.1, 0.2)).astype(f32)
def pump_():
    out = np.zeros(int(1.4 * SR), f32)
    for k in range(5):
        c = thud(85, 0.22) * 0.5; s0 = int(k * 0.26 * SR); out[s0:s0 + len(c)] += c[: len(out) - s0]
    return out + bp(nz(len(out)), 300, 1200) * 0.05
def lightson_():
    out = np.zeros(int(1.0 * SR), f32)
    for k in range(6):
        c = click(2600 - 150 * k) * 0.45; s0 = int((0.04 + k * 0.13) * SR); out[s0:s0 + len(c)] += c
    return out
def panelclick_():
    return mixs(click(2000) * 0.5, metal(1200, 0.2) * 0.2)
GEN.update({"crickets": crickets_, "ignite": ignite_, "hum": hum_, "sunrise": sunrise_, "sunset": sunset_, "charge": charge_,
            "pump": pump_, "lightson": lightson_, "panelclick": panelclick_})

# ---- new sounds for video 25 ----
def squelch_():         # a soft mango going rotten: wet squish with a low slap
    d = 0.45; tt = tt_(d)
    wet = bp(nz(len(tt)), 300, 1800) * np.exp(-tt * 9).astype(f32) * (0.6 + 0.4 * np.sin(2 * np.pi * 23 * tt)).astype(f32)
    return mixs(wet * 0.9, thud(110, 0.3) * 0.5, (np.sin(2 * np.pi * (240 - 160 * tt / d) * tt) * 0.12 * np.exp(-tt * 8)).astype(f32))
def cushion_():         # something heavy landing on a fat cushion: muffled whump
    d = 0.7; tt = tt_(d)
    return mixs(lp(thud(60, 0.6), 400) * 1.2, (lp(nz(len(tt)), 600) * 0.5 * np.exp(-tt * 9)).astype(f32))
def merge_():           # many small pieces sliding together and locking
    out = np.zeros(int(1.4 * SR), f32)
    for k in range(9):
        c = click(1800 + 120 * k) * 0.35; s0 = int((0.05 + k * 0.1) * SR); out[s0:s0 + len(c)] += c[: len(out) - s0]
    return mixs(out, whoosh(1.2, True, 300, 2000) * 0.3, np.pad(thud(90, 0.4) * 0.6, (int(0.95 * SR), 0))[: len(out)])
def slats_():           # wooden slats sliding in and knocking into place
    out = np.zeros(int(0.9 * SR), f32)
    for k in range(6):
        c = mixs(thud(150 + 20 * k, 0.15) * 0.5, click(900 + 60 * k) * 0.25); s0 = int((0.05 + k * 0.08) * SR); out[s0:s0 + len(c)] += c[: len(out) - s0]
    return mixs(out, whoosh(0.8, False, 300, 2200) * 0.35)
GEN.update({"squelch": squelch_, "cushion": cushion_, "merge": merge_, "slats": slats_})

def woodknock_(f=420, d=0.18):
    tt = tt_(d); e = np.exp(-tt * 38)
    return ((np.sin(2 * np.pi * f * tt) * 0.6 + np.sin(2 * np.pi * f * 2.7 * tt) * 0.25) * e + lp(nz(len(tt)), 3000) * 0.5 * np.exp(-tt * 90)).astype(f32)
def paddle_():
    a = whoosh(0.32, True, 700, 5000) * 0.6; b = woodknock_(380, 0.2)
    out = np.zeros(int(0.55 * SR), f32); out[: len(a)] += a; k = int(0.28 * SR); out[k: k + len(b)] += b * 0.9
    return out
def gavel_():
    out = np.zeros(int(0.8 * SR), f32)
    for i, (f, g) in enumerate(((300, 1.0), (300, 0.8))):
        b = woodknock_(f, 0.3); k = int(i * 0.32 * SR); out[k: k + len(b)] += b * g
    return out
GEN.update({"paddle": paddle_, "gavel": gavel_})
def fuelpour_():   # fuel nozzle running into a cup: liquid hiss plus a low glug
    d = 1.3; tt = tt_(d); g = glug_()
    x = (bp(nz(len(tt)), 400, 1800) * 0.32 * env_(d, 0.1, 0.4) * (0.8 + 0.2 * np.sin(tt * 31))).astype(f32)
    x[: len(g)] += g * 0.5; return x
def bubbles_():    # yeast bubbles popping in a flask
    out = np.zeros(int(1.4 * SR), f32)
    for k in range(14):
        d = 0.08; tt = tt_(d); f = rng.uniform(600, 1500)
        b = (np.sin(2 * np.pi * (f + 900 * tt / d) * tt) * 0.22 * np.exp(-tt * 45)).astype(f32)
        s0 = int(rng.uniform(0, 1.25) * SR); out[s0:s0 + len(b)] += b[: len(out) - s0]
    return out
def engine_():     # small car engine starting and pulling away
    d = 2.2; tt = tt_(d); f = 38 + 30 * np.clip(tt / 1.4, 0, 1)
    ph = np.cumsum(f) / SR
    x = (np.sign(np.sin(2 * np.pi * ph)) * 0.25 + np.sin(2 * np.pi * 2 * ph) * 0.2)
    return (lp(x.astype(f32), 900) * env_(d, 0.15, 0.6) + bp(nz(len(tt)), 200, 700) * 0.12 * env_(d, 0.1, 0.5)).astype(f32)
def air_():        # gas hiss as the CO2 cloud shrinks
    d = 1.2; tt = tt_(d); return (hp(nz(len(tt)), 2500) * 0.08 * env_(d, 0.1, 0.8)).astype(f32)
def needle_():     # fuel gauge needle sweep: ratchet ticks rising, then a soft click
    out = np.zeros(int(1.0 * SR), f32)
    for k in range(10):
        c = click(1800 + 120 * k) * (0.15 + 0.03 * k); s0 = int((0.05 + k * 0.07) * SR); out[s0:s0 + len(c)] += c[: len(out) - s0]
    b = thud(140, 0.2) * 0.4; s0 = int(0.8 * SR); out[s0:s0 + len(b)] += b[: len(out) - s0]
    return out
GEN.update({"fuelpour": fuelpour_, "bubbles": bubbles_, "engine": engine_, "air": air_, "needle": needle_})
def knife_():      # knife slicing through cake: a bright metallic swish, a soft squish, then a tap on the board
    d = 0.9; tt = tt_(d)
    sw = (bp(nz(len(tt)), 2500, 7000) * 0.22 * np.exp(-((tt - 0.18) / 0.09) ** 2)).astype(f32)
    ring = (np.sin(2 * np.pi * 3100 * tt) * 0.05 * np.exp(-((tt - 0.2) / 0.05) ** 2)).astype(f32)
    sq = (lp(nz(len(tt)), 900) * 0.25 * np.exp(-((tt - 0.42) / 0.07) ** 2)).astype(f32)
    out = sw + ring + sq
    b = woodknock_(520, 0.12) * 0.5; s0 = int(0.6 * SR); out[s0:s0 + len(b)] += b[: len(out) - s0]
    return out
def squish_():     # a soft cake squish as a slice moves
    d = 0.45; tt = tt_(d); return (lp(nz(len(tt)), 700) * 0.3 * env_(d, 0.04, 0.3)).astype(f32)
GEN.update({"knife": knife_, "squish": squish_})
def foil_():       # foil blister sheet crinkle
    d = 0.7; tt = tt_(d); n = nz(len(tt))
    cr = (np.random.RandomState(29).rand(len(tt)) > 0.985).astype(f32) * 0.6
    out = (bp(n * 0.4 + cr, 2500, 9000) * 0.35 * env_(d, 0.03, 0.5)).astype(f32)
    return out
def pillpop_():    # a pill pushed through a foil blister: a sharp crack then a tiny rattle
    d = 0.35; tt = tt_(d)
    crack = (bp(nz(len(tt)), 1800, 8000) * 0.5 * np.exp(-tt / 0.012)).astype(f32)
    tick2 = np.zeros(len(tt), f32); s0 = int(0.09 * SR); c = click(4200) * 0.35; tick2[s0:s0 + len(c)] += c[: len(tt) - s0]
    s1 = int(0.16 * SR); c = click(3600) * 0.2; tick2[s1:s1 + len(c)] += c[: len(tt) - s1]
    return crack + tick2
def beep_():       # a hospital monitor: two soft beeps
    d = 1.0; tt = tt_(d); out = np.zeros(len(tt), f32)
    for t0 in (0.0, 0.5):
        m = (tt >= t0) & (tt < t0 + 0.12)
        out[m] += (np.sin(2 * np.pi * 1000 * tt[m]) * 0.18 * np.exp(-(tt[m] - t0) / 0.08)).astype(f32)
    return out
def heave_():      # many hands lift a heavy load: low swell and a settled thud
    d = 1.2; tt = tt_(d)
    sw = (lp(nz(len(tt)), 300) * 0.35 * np.sin(np.pi * np.clip(tt / 0.8, 0, 1)) ** 2).astype(f32)
    out = sw + (np.sin(2 * np.pi * 70 * tt) * 0.12 * np.exp(-((tt - 0.8) / 0.1) ** 2)).astype(f32)
    b = thud(60, 0.4) * 0.6; s0 = int(0.75 * SR); out[s0:s0 + len(b)] += b[: len(out) - s0]
    return out
GEN.update({"foil": foil_, "pillpop": pillpop_, "beep": beep_, "heave": heave_})
def icecrack_():         # a sharp crack that splits into small tinkles
    d = 0.9; tt = tt_(d)
    c = (hp(nz(len(tt)), 2500) * np.exp(-tt * 30) * 1.2).astype(f32)
    for k in range(6):
        s0 = int((0.05 + 0.09 * k) * SR); f = 2600 + 900 * ((k * 7) % 5)
        n = min(len(tt) - s0, int(0.25 * SR)); tk = tt[:n]
        c[s0:s0 + n] += (np.sin(2 * np.pi * f * tk) * np.exp(-tk * 22) * 0.18).astype(f32)
    return mixs(c, thud(110, 0.25) * 0.4)
def icetinkle_():        # shards falling and clinking
    d = 1.0; out = np.zeros(int(d * SR), f32); r = np.random.default_rng(3)
    for k in range(10):
        s0 = int(r.random() * 0.8 * SR); f = 1800 + r.random() * 3000; n = int(0.2 * SR); tk = np.arange(n) / SR
        out[s0:s0 + n] += (np.sin(2 * np.pi * f * tk) * np.exp(-tk * 30) * 0.2).astype(f32)
    return out
def underwater_():       # a deep muffled swell, like going below the waterline
    d = 1.6; tt = tt_(d)
    return mixs((lp(nz(len(tt)), 300) * 1.6 * env_(d, 0.4, 0.8)).astype(f32), (np.sin(2 * np.pi * 55 * tt) * 0.25 * env_(d, 0.3, 0.9)).astype(f32))
def sprout_():           # a soft rising pluck as a plant grows
    d = 0.6; tt = tt_(d); f = 300 + 500 * tt / d
    return (np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * 4) * 0.35).astype(f32)
def shovel_():           # a spade scraping into sand
    d = 0.55; tt = tt_(d)
    return mixs((bp(nz(len(tt)), 1200, 6000) * 0.8 * env_(d, 0.05, 0.35)).astype(f32), thud(160, 0.15) * 0.3)
def squeak_():           # a bag being squeezed smaller
    d = 0.35; tt = tt_(d); f = 900 - 500 * tt / d
    return (np.sin(2 * np.pi * np.cumsum(f) / SR) * env_(d, 0.03, 0.2) * 0.25).astype(f32)
GEN.update({"icecrack": icecrack_, "icetinkle": icetinkle_, "underwater": underwater_, "sprout": sprout_, "shovel": shovel_, "squeak": squeak_})
# ---- video 36: undersea cables
def sonar_():            # a sonar ping with a long echo tail
    d = 2.4; tt = tt_(d); f = 1180 - 60 * np.exp(-tt * 3)
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * 2.6) * 0.32
    out = x.copy()
    for k, (dl, g) in enumerate(((0.32, 0.45), (0.66, 0.25), (1.02, 0.12))):
        s0 = int(dl * SR); out[s0:] += lp(x[: len(x) - s0], 2400 - 500 * k) * g
    return (out + lp(nz(len(tt)), 300) * 0.05 * np.exp(-tt * 3)).astype(f32)
def blip_():             # a data blip: short rising FM chirp
    d = 0.14; tt = tt_(d); f = 1500 + 2200 * tt / d
    return (np.sin(2 * np.pi * np.cumsum(f) / SR + 2.0 * np.sin(2 * np.pi * 90 * tt)) * np.exp(-tt * 22) * 0.35).astype(f32)
def shimmer_():          # glassy shimmer of light blocks
    d = 1.4; tt = tt_(d); out = np.zeros(len(tt), f32)
    for k, m in enumerate((86, 90, 93, 98)):
        s0 = int(k * 0.06 * SR); t2 = tt[: len(tt) - s0]
        out[s0:] += (np.sin(2 * np.pi * note(m) * t2) * np.exp(-t2 * 3.5) * (0.5 + 0.5 * np.sin(2 * np.pi * 7 * t2)) * 0.12).astype(f32)
    return out + (hp(nz(len(tt)), 6000) * 0.05 * env_(d, 0.1, 1.0)).astype(f32)
def datarun_():          # a stream of soft data ticks racing along a cable, panned by the caller
    d = 1.6; tt = tt_(d); out = (bp(nz(len(tt)), 1800, 5000) * 0.12 * env_(d, 0.3, 0.8)).astype(f32)
    for k in range(14):
        s0 = int((0.05 + k * 0.1 + 0.02 * (k % 3)) * SR)
        b = blip_() * (0.35 + 0.25 * (k % 2)); out[s0:s0 + len(b)] += b[: len(out) - s0]
    return out
def hole_():             # the sea bed sinks: low groan and sand rush
    d = 1.6; tt = tt_(d); f = 70 - 30 * tt / d
    return mixs((np.sin(2 * np.pi * np.cumsum(f) / SR) * 0.5 * env_(d, 0.1, 0.8)).astype(f32), (lp(nz(len(tt)), 700) * 0.6 * env_(d, 0.2, 0.9)).astype(f32))
def pourlight_():        # light blocks pouring into the hole: a cascade of glassy clinks
    d = 1.8; out = np.zeros(int(d * SR), f32)
    for k in range(18):
        s0 = int((k * 0.085 + 0.01 * (k % 4)) * SR)
        c = chime((88 + (k * 5) % 9,), 0.05)[: int(0.35 * SR)] * (0.3 + 0.2 * (k % 3) / 2)
        out[s0:s0 + len(c)] += c[: len(out) - s0]
    return out + (whoosh(d, False, 300, 2500) * 0.2).astype(f32)[: len(out)]
def cablecut_():         # a cable sliced open: metal ring and a hiss
    return mixs(metal(1600, 0.8) * 0.4, (np.pad(bp(nz(int(0.5 * SR)), 2500, 8000) * np.exp(-tt_(0.5) * 8).astype(f32), (int(0.05 * SR), 0)) * 0.4).astype(f32), thud(90, 0.3) * 0.4)
def powerdown_():        # power drains from the cable
    d = 1.4; tt = tt_(d); f = 600 * np.exp(-tt * 2.2) + 60
    return (np.sin(2 * np.pi * np.cumsum(f) / SR) * 0.3 * env_(d, 0.02, 0.5) + lp(nz(len(tt)), 500) * 0.1 * env_(d, 0.05, 0.6)).astype(f32)
def servo_():            # robot arm servo whine
    d = 0.9; tt = tt_(d); f = 420 + 260 * np.sin(np.pi * tt / d)
    return (np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * 0.05 * env_(d, 0.08, 0.2) + np.sin(2 * np.pi * np.cumsum(f * 2) / SR) * 0.08 * env_(d, 0.08, 0.2)).astype(f32)
GEN.update({"sonar": sonar_, "blip": blip_, "shimmer": shimmer_, "datarun": datarun_, "hole": hole_, "pourlight": pourlight_,
            "cablecut": cablecut_, "powerdown": powerdown_, "servo": servo_})
# ---- video 38: taxi meter and spare tyre sounds ----
def tyreroll_():   # a heavy tyre rolling on tarmac: low rumble with a rubber thump each turn
    d = 1.2; tt = tt_(d); out = (lp(nz(len(tt)), 260) * 0.6 * env_(d, 0.15, 0.4)).astype(f32)
    for k in range(4):
        at = int((0.12 + k * 0.26) * SR); c = thud(58, 0.2) * 0.35
        out[at: at + len(c)] += c[: len(out) - at]
    return mixs(out, whoosh(1.0, False, 200, 1800) * 0.25)
def meter_():      # one click of a mechanical taxi meter turning over a digit
    return mixs(click(2600) * 0.5, np.pad(click(1800) * 0.3, (int(0.03 * SR), 0)))
def meterflag_():  # the meter's hire flag pulled down: a spring twang and a clack
    d = 0.4; tt = tt_(d)
    spring = (np.sin(2 * np.pi * (620 - 300 * tt) * tt) * 0.12 * np.exp(-tt * 9)).astype(f32)
    return mixs(spring, np.pad(thud(260, 0.12) * 0.5, (int(0.05 * SR), 0)), np.pad(click(2200) * 0.45, (int(0.05 * SR), 0)))
def boot_():       # a car boot lid closing or opening: a hollow thunk and a latch
    return mixs(thud(85, 0.45) * 0.7, (lp(nz(int(0.3 * SR)), 900) * 0.2 * env_(0.3, 0.005, 0.25)).astype(f32), np.pad(click(1500) * 0.35, (int(0.08 * SR), 0)))
def door_():       # a car door: short thunk
    return mixs(thud(110, 0.3) * 0.6, np.pad(click(1200) * 0.3, (int(0.02 * SR), 0)))
def brake_():      # tyres squeal softly as the car stops
    d = 0.7; tt = tt_(d)
    sq = (np.sin(2 * np.pi * (1900 + 120 * np.sin(2 * np.pi * 7 * tt)) * tt) * 0.05 * env_(d, 0.05, 0.4)).astype(f32)
    return mixs(sq, (bp(nz(len(tt)), 600, 3000) * 0.12 * env_(d, 0.05, 0.4)).astype(f32))
def ratchet_():    # a wheel wrench tightening a nut: quick ratchet clicks
    d = 0.6; out = np.zeros(int(d * SR), f32)
    for k in range(7):
        at = int(k * 0.07 * SR); c = click(3200 - k * 120) * 0.4
        out[at: at + len(c)] += c[: len(out) - at]
    return mixs(out, np.pad(metal(900, 0.25) * 0.15, (int(0.45 * SR), 0))[: len(out)])
GEN.update({"tyreroll": tyreroll_, "meter": meter_, "meterflag": meterflag_, "boot": boot_, "door": door_, "brake": brake_, "ratchet": ratchet_})
def riffle_():     # a thumb riffling through a bundle of banknotes
    d = 0.5; out = np.zeros(int(d * SR), f32)
    for k in range(9):
        at = int(k * 0.045 * SR); n_ = int(0.03 * SR)
        c = (bp(nz(n_), 1800, 7000) * np.exp(-tt_(0.03) * 90) * 0.35).astype(f32)
        out[at: at + n_] += c[: len(out) - at]
    return out
def stream_():     # water flowing past in a river: soft, moving band noise
    d = 2.2; tt = tt_(d)
    w = (bp(nz(len(tt)), 300, 2400) * (0.5 + 0.25 * np.sin(2 * np.pi * 0.7 * tt) + 0.15 * np.sin(2 * np.pi * 2.3 * tt)) * env_(d, 0.4, 0.8) * 0.4).astype(f32)
    bub = np.zeros(len(tt), f32)
    for k in range(6):
        at = int((0.2 + k * 0.31) * SR); c = drip_() * 0.12
        bub[at: at + len(c)] += c[: len(bub) - at]
    return mixs(w, bub)
def plop_():       # a drop landing in still water
    d = 0.45; tt = tt_(d)
    tone_ = (np.sin(2 * np.pi * (380 + 900 * np.exp(-tt * 25)) * tt) * 0.45 * np.exp(-tt * 12)).astype(f32)
    return mixs(tone_, (bp(nz(len(tt)), 800, 4000) * 0.12 * np.exp(-tt * 20)).astype(f32))
def fadeaway_():   # a soft breath as something disappears
    return whoosh(0.8, False, 200, 1600) * 0.5
def press_():      # a note printing press: rollers turning with steady clunks
    d = 1.4; tt = tt_(d)
    out = (lp(nz(len(tt)), 500) * 0.25 * env_(d, 0.1, 0.4)).astype(f32)
    for k in range(5):
        at = int((0.1 + k * 0.25) * SR); c = thud(95, 0.18) * 0.4
        out[at: at + len(c)] += c[: len(out) - at]
        c2 = click(1400) * 0.2; out[at: at + len(c2)] += c2[: len(out) - at]
    return out
def cross_():      # a marker drawing a quick strike
    d = 0.22; tt = tt_(d); return (bp(nz(len(tt)), 1500, 6000) * 0.4 * env_(d, 0.02, 0.15)).astype(f32)
def tinlid_():     # a steel tin lid lifted or set down
    return mixs(metal(1500, 0.4) * 0.35, click(2600) * 0.3, np.pad(metal(2300, 0.25) * 0.15, (int(0.04 * SR), 0)))
def ripplefx_():   # transition: a drop, then water spreading in rings
    d = 1.4; out = np.zeros(int(d * SR), f32)
    p_ = plop_() * 0.9; at = int(0.25 * SR); out[at: at + len(p_)] += p_[: len(out) - at]
    tt = tt_(d)
    out += (bp(nz(len(tt)), 400, 3000) * 0.18 * np.clip((tt - 0.25) * 4, 0, 1) * np.exp(-np.clip(tt - 0.3, 0, None) * 2.2)).astype(f32)
    for k in range(3):
        c = (np.sin(2 * np.pi * (1300 - k * 250) * tt_(0.5)) * 0.05 * np.exp(-tt_(0.5) * 6)).astype(f32)
        a2 = int((0.32 + k * 0.18) * SR); out[a2: a2 + len(c)] += c[: len(out) - a2]
    return out
GEN.update({"riffle": riffle_, "stream": stream_, "plop": plop_, "fade": fadeaway_, "press": press_, "cross": cross_, "tinlid": tinlid_, "ripple": ripplefx_})
def inkstamp_():   # video 40: rubber stamp pressed on a passport page: soft thump, paper slap, a tiny lift
    d = 0.5; out = np.zeros(int(d * SR), f32)
    th = thud(140, 0.3) * 0.55; out[:len(th)] += th
    sl = bp(nz(int(0.06 * SR)), 1200, 5000) * np.exp(-tt_(0.06) * 60) * 0.5; out[:len(sl)] += sl
    lf = bp(nz(int(0.08 * SR)), 600, 2500) * np.exp(-tt_(0.08) * 30) * 0.12; a2 = int(0.28 * SR); out[a2:a2 + len(lf)] += lf
    return out.astype(f32)
def pageturn_():   # video 40 transition: a stiff passport page turning over and laying flat
    d = 1.0; tt = tt_(d); n = len(tt)
    fl = bp(nz(n), 700, 5000) * (0.25 + 0.75 * np.abs(np.sin(2 * np.pi * 7 * tt))) * env_(d, 0.35, 0.45) * 0.3
    sw = whoosh(0.7, False, 300, 2600) * 0.35; out = fl.astype(f32); out[:len(sw)] += sw[:n]
    sl = bp(nz(int(0.08 * SR)), 900, 4000) * np.exp(-tt_(0.08) * 40) * 0.45; a2 = int(0.72 * SR); out[a2:a2 + len(sl)] += sl[:n - a2]
    return out.astype(f32)
def wheels_():     # video 40: a suitcase rolling over floor tiles
    d = 1.4; tt = tt_(d); out = (lp(nz(len(tt)), 260) * 0.25 * env_(d, 0.2, 0.4)).astype(f32)
    for k in range(9):
        at = int((0.12 + k * 0.14) * SR); c = click(1100) * 0.25; out[at:at + len(c)] += c[:len(out) - at]
    return out
def pachime_():    # video 40: airport announcement chime, three soft notes
    out = np.zeros(int(1.8 * SR), f32)
    for k, f in enumerate((659.3, 523.3, 784.0)):
        d = 1.1; tt = tt_(d); s = (np.sin(2 * np.pi * f * tt) + 0.3 * np.sin(2 * np.pi * 2 * f * tt)) * np.exp(-tt * 3.2) * 0.12
        at = int(k * 0.32 * SR); out[at:at + len(s)] += s[:len(out) - at].astype(f32)
    return out
def counter_():    # video 40: a note-counting machine whirring through a bundle
    d = 1.2; tt = tt_(d); n = len(tt)
    w = bp(nz(n), 1500, 6000) * (0.5 + 0.5 * np.sign(np.sin(2 * np.pi * 38 * tt))) * env_(d, 0.08, 0.2) * 0.18
    m = np.sin(2 * np.pi * 180 * tt) * 0.04 * env_(d, 0.08, 0.2)
    return (w + m).astype(f32)
def takeoff_():    # video 40: a jet taking off, rising roar that fades away
    d = 2.6; tt = tt_(d); n = len(tt)
    r = bp(nz(n), 120, 2200) * (np.clip(tt / 0.8, 0, 1) * np.exp(-np.clip(tt - 1.2, 0, None) * 1.6)) * 0.35
    wh = np.sin(2 * np.pi * np.cumsum(900 + 500 * tt / d) / SR) * 0.03 * np.exp(-np.clip(tt - 1.0, 0, None) * 2)
    return (r + wh).astype(f32)
GEN.update({"inkstamp": inkstamp_, "pageturn": pageturn_, "wheels": wheels_, "pachime": pachime_, "counter": counter_, "takeoff": takeoff_})
# ---- video 43: rice, steel pots and a winnowing basket ----
def ring43_(f, d=1.2, g=0.3):   # a struck steel rim: a few inharmonic partials with a slow decay
    tt = tt_(d); out = np.zeros(len(tt), f32)
    for k, (m, a_) in enumerate(((1.0, 1.0), (2.76, 0.5), (5.4, 0.3), (8.9, 0.15))):
        out += (np.sin(2 * np.pi * f * m * tt) * a_ * np.exp(-tt * (3.0 + k * 2.5))).astype(f32)
    return (out * g).astype(f32)
def lidclank_():   # a heavy steel lid dropped on a pot: a hard clank, a rattle as it settles, the rim ringing
    out = np.zeros(int(1.4 * SR), f32)
    hit = mixs(thud(140, 0.25) * 0.6, click(2600) * 0.5, ring43_(520, 1.3, 0.35))
    out[:len(hit)] += hit[:len(out)]
    for k, dt in enumerate((0.09, 0.16, 0.21, 0.25)):
        c = mixs(ring43_(560 + 30 * k, 0.4, 0.12 / (k + 1)), click(3000) * 0.2 / (k + 1)); at = int(dt * SR); out[at:at + len(c)] += c[:len(out) - at]
    return out
def lidlift_():   # the lid lifted off: a light scrape of metal, then a breath of steam
    d = 1.2; tt = tt_(d)
    sc = bp(nz(len(tt)), 2000, 7000) * 0.12 * np.exp(-tt * 6)
    st = bp(nz(len(tt)), 1500, 6000) * 0.22 * np.clip((tt - 0.1) / 0.2, 0, 1) * np.exp(-np.clip(tt - 0.3, 0, None) * 3)
    return mixs((sc + st).astype(f32), ring43_(700, 0.8, 0.08))
def ricepour_(d=1.2):   # dry raw rice poured into a steel pot: a dense hiss of tiny grains with a rising pitch as it fills
    r = np.random.default_rng(43); tt = tt_(d); n = len(tt)
    base = bp(nz(n), 2500, 9000) * 0.14 * env_(d, 0.1, 0.3)
    out = base.astype(f32)
    for k in range(int(160 * d)):
        at = int(r.uniform(0, d - 0.01) * SR); m = int(0.006 * SR)
        c = np.sin(2 * np.pi * r.uniform(3000, 7000) * np.arange(m) / SR) * np.exp(-np.arange(m) / SR * 900) * r.uniform(0.03, 0.12)
        out[at:at + m] += c[:n - at].astype(f32)
    return out
def plates43_():   # steel thalis set down on a counter, one after another
    out = np.zeros(int(1.0 * SR), f32)
    for k in range(5):
        c = mixs(ring43_(900 + 120 * k, 0.5, 0.12), click(3400) * 0.25); at = int((0.02 + k * 0.13) * SR); out[at:at + len(c)] += c[:len(out) - at]
    return out
def winnowfx_():   # transition: a winnowing basket shaken, grain tossed up and falling back in a dry rush
    d = 1.3; tt = tt_(d); n = len(tt)
    shake = bp(nz(n), 800, 3500) * 0.2 * (0.5 + 0.5 * np.sin(2 * np.pi * 7 * tt) ** 2) * env_(d, 0.1, 0.4)
    return mixs(shake.astype(f32), ricepour_(1.3) * 0.9, whoosh(0.8, True, 300, 2500) * 0.35)
GEN.update({"lidclank": lidclank_, "lidlift": lidlift_, "ricepour": ricepour_, "plates": plates43_, "winnow": winnowfx_})
# ---- video 44: tap water, clay pots, a gush of water ----
def potfill_(d=1.3):   # water poured into a clay pot: a hollow gurgle whose pitch rises as the pot fills
    tt = tt_(d); n = len(tt)
    body = bp(nz(n), 300, 2200) * 0.22 * env_(d, 0.08, 0.35)
    f = 220 + 520 * (tt / d) ** 1.5
    gl = np.sin(2 * np.pi * np.cumsum(f) / SR) * (0.5 + 0.5 * np.sin(2 * np.pi * 9 * tt)) * 0.06 * env_(d, 0.1, 0.3)
    return mixs(body.astype(f32), gl.astype(f32), drip_() * 0.3)
def tapgush_():   # transition: a tap opened full, a rush of falling water, then it drains away with a gurgle
    d = 1.6; tt = tt_(d); n = len(tt)
    rush = bp(nz(n), 500, 7000) * 0.3 * np.clip(tt / 0.25, 0, 1) * np.exp(-np.clip(tt - 0.6, 0, None) * 2.6)
    low = lp(nz(n), 260) * 0.25 * np.clip(tt / 0.3, 0, 1) * np.exp(-np.clip(tt - 0.5, 0, None) * 3)
    sq = (np.sin(2 * np.pi * (1800 + 600 * tt) * tt) * 0.015 * np.exp(-tt * 12)).astype(f32)
    return mixs((rush + low).astype(f32), sq, potfill_(1.0) * 0.4)
GEN.update({"potfill": potfill_, "tapgush": tapgush_})
def canopy_():   # transition: a big umbrella snapped open (fabric crack), rain drumming on it, then it folds shut
    d = 1.4; tt = tt_(d); n = len(tt)
    snap = hp(nz(n), 1500) * 0.5 * np.exp(-tt * 40)
    flap = bp(nz(n), 300, 2500) * 0.25 * np.exp(-np.abs(tt - 0.08) * 25)
    patter = np.zeros(n, f32); rng = np.random.default_rng(45)
    for k in range(90):
        i0 = int(rng.uniform(0.15, 1.2) * SR); m = int(0.02 * SR)
        if i0 + m < n: patter[i0:i0 + m] += (bp(nz(m), 1800, 6000) * np.exp(-np.linspace(0, 6, m)) * rng.uniform(0.05, 0.14)).astype(f32)
    fold = whoosh(0.45, False, 250, 2000) * 0.35
    fold = np.pad(fold, (int(0.9 * SR), 0))[:n]
    return mixs((snap + flap).astype(f32), patter, fold.astype(f32))
def notedrop_():   # a paper note slid into a steel box slot: a soft paper swish and a small tin tap
    return mixs(paper() * 0.5, np.pad(pop(900, 1300, 0.05) * 0.25, (int(0.12 * SR), 0)))
def treefall_():   # a tree cracks, creaks over and crashes onto a tiled roof
    d = 2.0; tt = tt_(d); n = len(tt)
    cr = np.pad(crack_() * 0.7, (0, max(0, n - len(crack_()))))[:n]
    groan = np.pad(creak() * 0.6, (int(0.15 * SR), 0))[:n]
    leaves = bp(nz(n), 1200, 6000) * 0.2 * np.clip((tt - 0.7) / 0.5, 0, 1) * np.exp(-np.clip(tt - 1.3, 0, None) * 4)
    crash = np.pad(thud(60, 0.6) * 1.0, (int(1.25 * SR), 0))[:n]
    tiles = np.pad(bp(nz(int(0.5 * SR)), 2000, 7000) * 0.3 * np.exp(-np.linspace(0, 5, int(0.5 * SR))), (int(1.28 * SR), 0))[:n]
    return mixs(cr.astype(f32), groan.astype(f32), leaves.astype(f32), crash.astype(f32), tiles.astype(f32))
GEN.update({"canopy": canopy_, "notedrop": notedrop_, "treefall": treefall_})
def brickclack_(seed=0):   # one brick set down on mortar: a dull clay knock with a little scrape
    r = np.random.default_rng(41 + seed)
    k = thud(r.uniform(180, 240), 0.14) * 0.6
    sc = bp(nz(int(0.07 * SR)), 1500, 5000) * np.exp(-tt_(0.07) * 45) * 0.25
    out = np.zeros(int(0.22 * SR), f32); out[:len(k)] += k[:len(out)]; out[:len(sc)] += sc
    return out.astype(f32)
def bricklay_():   # a row of bricks laid quickly
    d = 1.0; out = np.zeros(int(d * SR), f32)
    for k in range(9):
        c = brickclack_(k); at = int((0.02 + k * 0.1) * SR); out[at:at + len(c)] += c[:len(out) - at] * (0.6 + 0.4 * (k % 2))
    return out
def wallfall_():   # the wall drops away: bricks tumbling and a low thump
    d = 1.3; out = np.zeros(int(d * SR), f32); r = np.random.default_rng(7)
    for k in range(16):
        c = brickclack_(k + 20) * r.uniform(0.3, 0.7); at = int(r.uniform(0.1, 1.0) * SR); out[at:at + len(c)] += c[:len(out) - at]
    th = thud(55, 0.6) * 0.5; at = int(0.5 * SR); out[at:at + len(th)] += th[:len(out) - at]
    return out
def wellecho_():   # a pebble drops down a well: falling whistle, a far plop, the echo coming back up
    d = 1.6; tt = tt_(d); out = np.zeros(len(tt), f32)
    wh = np.sin(2 * np.pi * np.cumsum(2200 - 1600 * np.clip(tt / 0.6, 0, 1)) / SR) * 0.03 * np.clip(1 - tt / 0.6, 0, 1)
    out += wh.astype(f32)
    p_ = plop_() * 0.7
    for k, (dt, g) in enumerate(((0.6, 1.0), (0.82, 0.45), (1.02, 0.22), (1.2, 0.1))):
        at = int(dt * SR); out[at:at + len(p_)] += (p_[:len(out) - at] * g)
    return lp(out, 2500)
def pulley_():     # a rope running over a wooden pulley
    d = 1.0; tt = tt_(d)
    cr = bp(nz(len(tt)), 600, 2200) * (0.4 + 0.6 * np.abs(np.sin(2 * np.pi * 9 * tt))) * env_(d, 0.1, 0.3) * 0.25
    return (cr + np.sin(2 * np.pi * 320 * tt) * 0.02 * env_(d, 0.1, 0.3)).astype(f32)
GEN.update({"brick": brickclack_, "bricklay": bricklay_, "wallfall": wallfall_, "wellecho": wellecho_, "pulley": pulley_})
def fold_():   # a sheet of paper folded: two soft crinkles and a crease pressed flat
    d = 0.7; tt = tt_(d); n = len(tt)
    cr = hp(nz(n), 2200) * 0.22 * (np.exp(-((tt - 0.08) / 0.05) ** 2) + 0.8 * np.exp(-((tt - 0.3) / 0.06) ** 2))
    cr = cr * (0.5 + 0.5 * np.abs(np.sin(tt * 61)))
    pr = bp(nz(n), 300, 1400) * 0.18 * np.exp(-((tt - 0.5) / 0.03) ** 2)
    return (cr + pr).astype(f32)
def paperfold_():   # transition: corners fold down with crinkles, a long crease is pressed, a soft swish
    d = 1.3; tt = tt_(d); n = len(tt)
    out = np.zeros(n, f32)
    f = fold_()
    for at, g in ((0.0, 0.8), (0.18, 0.7), (0.55, 0.9)):
        a = int(at * SR); out[a:a + len(f)] += f[:n - a] * g
    sw = bp(nz(n), 500, 3000) * 0.12 * np.clip(tt / 0.4, 0, 1) * np.clip((d - tt) / 0.5, 0, 1)
    return (out + sw).astype(f32)
GEN.update({"fold": fold_, "paperfold": paperfold_})
def capclick_():   # a plastic capsule snapping shut: a bright click with a short hollow ring
    d = 0.35; tt = tt_(d); n = len(tt)
    cl = hp(nz(n), 3000) * 0.5 * np.exp(-tt / 0.006)
    ring = (np.sin(2 * np.pi * 1850 * tt) + 0.5 * np.sin(2 * np.pi * 2900 * tt)) * 0.12 * np.exp(-tt / 0.05)
    return (cl + ring).astype(f32)
def capsule_():   # transition: a capsule tumbles in with a soft roll, snaps shut, then pops open with a hollow puff
    d = 1.4; tt = tt_(d); n = len(tt)
    roll = bp(nz(n), 400, 2500) * 0.12 * np.clip(tt / 0.15, 0, 1) * np.clip((0.45 - tt) / 0.1, 0, 1) * (0.6 + 0.4 * np.abs(np.sin(tt * 38)))
    out = roll.astype(f32)
    c = capclick_(); a = int(0.47 * SR); out[a:a + len(c)] += c[:n - a] * 0.9
    pop = np.sin(2 * np.pi * (260 - 120 * np.clip((tt - 0.55) / 0.15, 0, 1)) * tt) * 0.35 * np.exp(-np.clip(tt - 0.55, 0, None) / 0.06) * (tt > 0.55)
    puff = bp(nz(n), 200, 1800) * 0.18 * np.exp(-np.clip(tt - 0.55, 0, None) / 0.12) * (tt > 0.55)
    sw = bp(nz(n), 600, 3500) * 0.08 * np.exp(-((tt - 0.8) / 0.2) ** 2)
    return (out + pop + puff + sw).astype(f32)
GEN.update({"capclick": capclick_, "capsule": capsule_})
def blind_():   # a plastic window blind sliding down a track, ending with a soft thunk
    d = 0.75; tt = tt_(d); n = len(tt)
    slide = bp(nz(n), 900, 4200) * 0.16 * np.clip(tt / 0.05, 0, 1) * np.clip((0.55 - tt) / 0.08, 0, 1) * (0.7 + 0.3 * np.abs(np.sin(tt * 90)))
    th = np.sin(2 * np.pi * 120 * tt) * 0.4 * np.exp(-np.clip(tt - 0.55, 0, None) / 0.05) * (tt > 0.55)
    tk = hp(nz(n), 1500) * 0.25 * np.exp(-np.clip(tt - 0.55, 0, None) / 0.01) * (tt > 0.55)
    return (slide + th + tk).astype(f32)
def shade_():   # transition: cabin hum, the window blind comes down, a cabin ding-dong, the blind goes up
    d = 2.0; tt = tt_(d); n = len(tt)
    hum = lp(nz(n), 260) * 0.25 * np.clip(tt / 0.3, 0, 1) * np.clip((d - tt) / 0.4, 0, 1)
    out = hum.astype(f32)
    b = blind_(); a = int(0.05 * SR); out[a:a + len(b)] += b[:n - a] * 0.9
    for at, f in ((0.62, 659.0), (0.9, 523.0)):
        a = int(at * SR); m = n - a; t2 = tt[:m]
        out[a:] += ((np.sin(2 * np.pi * f * t2) + 0.3 * np.sin(2 * np.pi * 2 * f * t2)) * 0.12 * np.exp(-t2 / 0.35)).astype(f32)
    up = bp(nz(n), 900, 4200) * 0.12 * np.exp(-((tt - 1.25) / 0.12) ** 2)
    return (out + up).astype(f32)
GEN.update({"blind": blind_, "shade": shade_})
add(0.05, boom(2.2, 40), 0.5)
# transition sounds matched to the cut type
# ---- video 42: mango leaves ----
def rustle_(d=1.2, seed=0):   # a branch of dry and green leaves shaking: many tiny clicks over soft noise
    r = np.random.default_rng(42 + seed); tt = tt_(d); n = len(tt)
    base = bp(nz(n), 2500, 9000) * 0.18 * env_(d, 0.15, 0.4)
    out = base.astype(f32)
    for k in range(int(70 * d)):
        at = int(r.uniform(0, d - 0.03) * SR); m = int(0.012 * SR)
        c = bp(nz(m), 3000, 10000) * np.exp(-np.arange(m) / SR * 300) * r.uniform(0.1, 0.35)
        out[at:at + m] += c[:n - at].astype(f32)
    return out
def gust_():   # a gust of wind that rises and falls, with leaves carried in it
    d = 1.4; tt = tt_(d)
    sw = np.sin(np.pi * np.clip(tt / d, 0, 1)) ** 2
    w = lp(nz(len(tt)), 900) * 0.5 * sw + bp(nz(len(tt)), 400, 2500) * 0.15 * sw
    return mixs(w.astype(f32), rustle_(1.4, 3) * 0.8)
GEN.update({"rustle": rustle_, "gust": gust_})
for i, (ts, _, kind, dur) in enumerate(TABLE[1:], 1):
    pan = 0.35 + 0.3 * (i % 2)
    if kind == "whip": add(ts - 0.12, whoosh(0.45, True, 900, 7000), 0.55, pan)
    elif kind == "zoom": add(ts - 0.6, riser(0.6), 0.3, 0.5); add(ts + dur * 0.5, thud(50, 0.5), 0.45)
    elif kind == "cut": add(ts, click(2500), 0.6); add(ts, thud(70, 0.3), 0.35)
    elif kind == "wipe": add(ts - 0.05, whoosh(0.6, False, 400, 3000), 0.5, pan)
    elif kind == "fade": add(ts - 0.2, whoosh(1.0, True, 200, 1500), 0.3, 0.5)
    elif kind == "iris": add(ts - 0.3, riser(0.5), 0.3, 0.5); add(ts + dur * 0.6, chime((86, 93), 0.05), 0.25)
    elif kind == "gear": add(ts - 0.1, ratchet(6, 0.05, 1900), 0.5, pan); add(ts + dur * 0.5, thud(80, 0.4), 0.4)
    elif kind == "shutter": add(ts - 0.1, shutter_(), 0.4, pan)
    elif kind == "focus": add(ts - 0.15, focus_(), 0.4, 0.5); add(ts + dur * 0.6, chime((86,), 0.05)[: int(0.8 * SR)], 0.15)
    elif kind == "flood": add(ts - 0.1, rush_(), 0.45, 0.5); add(ts + dur * 0.2, splash_(), 0.35, pan)
    elif kind == "dip": add(ts - 0.2, whoosh(1.0, False, 150, 1200), 0.35, 0.5); add(ts + dur * 0.5, thud(45, 0.6), 0.35)
    elif kind == "tip": add(ts - 0.1, clank9_(), 0.4, pan); add(ts + dur * 0.4, whoosh(0.6, False, 250, 2000), 0.4, 0.5); add(ts + dur * 0.8, thud(60, 0.4), 0.4)
    elif kind == "tiles": add(ts - 0.1, tiles_(), 0.45, pan)
    elif kind == "sift": add(ts - 0.2, sieve_(), 0.5, pan); add(ts + dur * 0.4, flour_(), 0.3, pan)
    elif kind == "drawer": add(ts - 0.15, drawer_(), 0.55, pan); add(ts + dur * 0.45, thud(90, 0.3), 0.35); add(ts + dur * 0.55, drawer_(), 0.4, 1 - pan)
    elif kind == "polaroid": add(ts - 0.12, flashpop_(), 0.3, 0.5); add(ts, shutter_(), 0.6, pan); add(ts + dur * 0.3, wind_(), 0.35, 1 - pan); add(ts + dur * 0.55, whoosh(0.5, False, 300, 2500), 0.3, pan)
    elif kind == "highbar": add(ts - 0.05, whoosh(dur * 0.9, True, 300, 2600), 0.4, 0.5); add(ts + dur * 0.92, clack_(), 0.55, pan); add(ts + dur * 0.95, clack_(), 0.4, 1 - pan)
    elif kind == "slats": add(ts - 0.15, slats_(), 0.55, pan); add(ts + dur * 0.5, slats_()[::-1].copy() * 0.6, 0.4, 1 - pan)
    elif kind == "oil": add(ts - 0.05, whoosh(0.5, False, 400, 2500), 0.3, 0.5); add(ts + dur * 0.33, plip_(), 0.6, pan); add(ts + dur * 0.36, sizzle_(), 0.3, 1 - pan); add(ts + dur * 0.45, whoosh(0.8, True, 300, 2200), 0.25, 0.5)
    elif kind == "grain": add(ts - 0.05, pour_(), 0.5, pan); add(ts + dur * 0.45, clay_(), 0.45, 1 - pan); add(ts + dur * 0.55, sand_(), 0.4, pan)
    elif kind == "dusk": add(ts - 0.1, sunset_(), 0.45, pan); add(ts + dur * 0.35, crickets_(), 0.35, 1 - pan); add(ts + dur * 0.5, sunrise_(), 0.4, pan)
    elif kind == "cloche": add(ts - 0.1, whoosh(0.7, False, 200, 1800), 0.45, 0.5); add(ts + dur * 0.4, bellglass_(), 0.55, pan); add(ts + dur * 0.62, whoosh(0.6, True, 400, 3500), 0.35, 1 - pan)
    elif kind == "sonar": add(ts - 0.15, sonar_(), 0.6, 0.35); add(ts, datarun_(), 0.35, 0.2); add(ts + dur * 0.5, datarun_(), 0.3, 0.8); add(ts + dur * 0.55, whoosh(0.6, False, 300, 2500), 0.25, 0.7)
    elif kind == "ice": add(ts - 0.1, whoosh(0.5, False, 300, 2500), 0.25, 0.5); add(ts + dur * 0.3, icecrack_(), 0.6, pan); add(ts + dur * 0.45, icetinkle_(), 0.4, 1 - pan)
    elif kind == "blister":
        add(ts - 0.15, foil_(), 0.45, pan)
        for _k in range(7): add(ts + 0.12 + _k * 0.09 + 0.02 * (_k % 3), pillpop_(), 0.35, 0.2 + 0.1 * _k)
    elif kind == "knife": add(ts - 0.15, knife_(), 0.6, pan); add(ts + dur * 0.5, whoosh(0.6, True, 300, 2600), 0.3, 1 - pan); add(ts + dur * 0.8, squish_(), 0.3, pan)
    elif kind == "gauge": add(ts - 0.3, whoosh(0.7, True, 300, 3500), 0.35, pan); add(ts - 0.1, needle_(), 0.55); add(ts + dur * 0.6, fuelpour_()[: int(0.6 * SR)], 0.3, 1 - pan)
    elif kind == "paddle": add(ts - 0.2, whoosh(0.6, True, 300, 4000), 0.45, pan); add(ts + dur * 0.55, woodknock_(360, 0.25), 0.5, 1 - pan); add(ts + dur * 0.9, thud(75, 0.3), 0.25)
    elif kind == "train": add(ts - 0.5, trainhorn_(), 0.3, pan); add(ts - 0.2, trainpass_(), 0.6, pan); add(ts + dur * 0.8, thud(70, 0.3), 0.3)
    elif kind == "plug": add(ts - 0.1, whoosh(0.4), 0.35, pan); add(ts + dur * 0.38, plugin_(), 0.6); add(ts + dur * 0.5, zap_(), 0.3); add(ts + dur * 0.55, riser(0.5), 0.2)
    elif kind == "furrow": add(ts - 0.1, soil_(), 0.5, pan); add(ts + dur * 0.8, thud(80, 0.3), 0.3)
    elif kind == "steam": add(ts - 0.25, steamhiss_(), 0.5, pan); add(ts + dur * 0.5, chime((81, 88), 0.06)[: int(0.9 * SR)], 0.14)
    elif kind == "curtain": add(ts - 0.6, drumroll_(0.8), 0.4, 0.5); add(ts + dur * 0.5, cymbal_(), 0.3, pan)
    elif kind == "revolve": add(ts - 0.1, revolve_(), 0.45, pan); add(ts + dur * 0.8, thud(70, 0.35), 0.3)
    elif kind == "ripple": add(ts - 0.25, ripplefx_(), 0.6, 0.5); add(ts + dur * 0.5, whoosh(0.6, False, 250, 2000), 0.2, pan)
    elif kind == "pageturn": add(ts - 0.15, pageturn_(), 0.6, 0.6); add(ts + dur * 0.85, thud(120, 0.2), 0.2)
    elif kind == "tyre": add(ts - 0.2, tyreroll_(), 0.6, pan); add(ts + dur * 0.5, whoosh(0.5, True, 300, 2500), 0.25, 1 - pan); add(ts + dur * 0.9, thud(70, 0.3), 0.3)
    elif kind == "doors": add(ts - 0.15, creak() * 0.5, 0.35, pan); add(ts, whoosh(0.7, True, 300, 2500), 0.4, 0.5); add(ts + dur * 0.7, thud(65, 0.45), 0.45)
# ---- video 37: jigsaw puzzle sounds ----
def piece_():   # a cardboard jigsaw piece pressed into place: soft tap, then a little click
    return mixs(np.pad(thud(240, 0.12) * 0.5, (0, int(0.1 * SR))), np.pad(click(3400) * 0.45, (int(0.06 * SR), 0))[: int(0.22 * SR)])
def pieces_():  # a handful of pieces tipped out of the box and shuffled on the table
    d = 1.1; out = np.zeros(int(d * SR), f32); r = np.random.default_rng(37)
    for k in range(26):
        at = int(r.uniform(0, d - 0.08) * SR); c = (click(r.uniform(1800, 4200)) * r.uniform(0.15, 0.45))
        out[at: at + len(c)] += c[: len(out) - at]
    return (out + (bp(nz(len(out)), 1500, 5000) * 0.12 * env_(d, 0.1, 0.5)).astype(f32)).astype(f32)
def puzzlefx_():  # transition: the frame cracks along the piece lines and the pieces rattle down
    return mixs(whoosh(0.9, False, 400, 3000) * 0.45, pieces_() * 0.9, np.pad(thud(90, 0.4) * 0.5, (int(0.55 * SR), 0)))
def jigsaw_():  # an electric jigsaw cutting: a buzzing reciprocating saw
    d = 1.6; tt = tt_(d)
    buzz = np.sign(np.sin(2 * np.pi * 52 * tt)) * 0.10 + np.sin(2 * np.pi * 104 * tt) * 0.08
    grit = bp(nz(len(tt)), 1200, 6000) * 0.35 * (0.6 + 0.4 * np.sin(2 * np.pi * 26 * tt) ** 2)
    return ((buzz + grit) * env_(d, 0.08, 0.3)).astype(f32)
def cleanroom_():   # the steady hiss of filtered air in a chip plant, with a low machine hum
    d = 2.2; tt = tt_(d)
    return mixs((bp(nz(len(tt)), 3000, 9000) * 0.25 * env_(d, 0.5, 0.8)).astype(f32), (np.sin(2 * np.pi * 120 * tt) * 0.05).astype(f32) * env_(d, 0.5, 0.8))
GEN.update({"piece": piece_, "pieces": pieces_, "puzzle": puzzlefx_, "jigsaw": jigsaw_, "cleanroom": cleanroom_})

# ---- video 41: well and brick sounds ----
for i, (ts, _, kind, dur) in enumerate(TABLE[1:], 1):
    pan = 0.35 + 0.3 * (i % 2)
    if kind == "leaves": add(ts - 0.1, gust_(), 0.55, pan); add(ts + dur * 0.4, rustle_(1.0, i), 0.4, 1 - pan)
    elif kind == "well": add(ts - 0.2, pulley_(), 0.4, pan); add(ts + dur * 0.1, wellecho_(), 0.6, 0.5); add(ts + dur * 0.6, whoosh(0.6, True, 250, 2200), 0.25, 1 - pan)
    elif kind == "paperfold": add(ts - 0.15, paperfold_(), 0.6, pan)
    elif kind == "window": add(ts - 0.1, shade_(), 0.6, pan)
    elif kind == "capsule": add(ts - 0.05, capsule_(), 0.6, pan)
    elif kind == "bricks": add(ts - 0.05, bricklay_(), 0.55, pan); add(ts + dur * 0.45, wallfall_(), 0.5, 1 - pan)

for i, (ts, _, kind, dur) in enumerate(TABLE[1:], 1):
    pan = 0.35 + 0.3 * (i % 2)
    if kind == "lid": add(ts - 0.2, whoosh(0.6, False, 200, 1600), 0.35, pan); add(ts + dur * 0.42, lidclank_(), 0.6, 0.5); add(ts + dur * 0.6, lidlift_(), 0.45, 1 - pan)
    elif kind == "winnow": add(ts - 0.1, winnowfx_(), 0.55, pan)
    elif kind == "tapflow": add(ts - 0.2, tapgush_(), 0.6, pan); add(ts + dur * 0.55, drip_(), 0.3, 1 - pan)
    elif kind == "canopy": add(ts - 0.1, canopy_(), 0.6, pan)

last = {}
for at, kind, g in sorted(S.EV):
    if at - last.get(kind, -9) < 0.12: continue
    last[kind] = at
    add(at, GEN[kind](), 0.55 * g, 0.3 + 0.4 * ((int(at * 7)) % 10) / 10)
# counter ticks under the big numbers
for t0, t1 in [(w - 0.3, w + 0.9) for w in A['ticks']]:
    k = 0; x = t0
    while x < t1: add(x, tick(2600 + 200 * (k % 2)), 0.25); x += 0.05 + 0.1 * ((x - t0) / (t1 - t0)) ** 2; k += 1
for c in A['chimes']: add(c, chime((74, 77, 81, 86), 0.09), 0.4)
add(A['outro'], chime((74, 77, 81, 86, 89), 0.1), 0.5)
for at, sig, g in getattr(S, 'EXTRA_AUDIO', lambda: [])(): add(at, sig, g)

# ---------------- voice + ducking ----------------
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", sys.argv[1], "-ac", "1", "-ar", str(SR), "/tmp/voice48.wav"], check=True)
_r, v = _wf.read("/tmp/voice48.wav"); v = (v.astype(np.float32) / 32768.0) if v.dtype == np.int16 else v.astype(np.float32)
voice = np.zeros(N, f32); voice[: min(N, len(v))] = v[:N]
voice = hp(voice, 70)
voice = voice + 0.2 * sosfilt(butter(2, [2500, 6000], "band", fs=SR, output="sos"), voice).astype(f32)
win = int(0.03 * SR)
rms = np.sqrt(np.convolve(voice ** 2, np.ones(win, f32) / win, mode="same"))
target = 1 - 0.66 * np.clip(rms / 0.04, 0, 1)
a_att, a_rel = np.exp(-1 / (0.02 * SR)), np.exp(-1 / (0.4 * SR))
duck = np.minimum(lfilter([1 - a_rel], [1, -a_rel], target), lfilter([1 - a_att], [1, -a_att], target)).astype(f32)
mix = voice[:, None] * 1.0 + music * duck[:, None] * 0.32 + sfx * 0.6
mix = mix[: int(DUR * SR)]
fade = int(1.0 * SR); mix[-fade:] *= np.linspace(1, 0, fade, dtype=f32)[:, None]
mix /= np.max(np.abs(mix)) / 0.89
_wf.write(sys.argv[2], SR, np.clip(mix, -1, 1).astype(np.float32))
vm = rms > 0.02; mm = (music * duck[:, None] * 0.32)[:, 0]
db = lambda x: 20 * np.log10(np.sqrt((x.astype(np.float64) ** 2).mean()) + 1e-9)
print("ok %.1fs  voice dB %.1f  music under voice %.1f  music in gaps %.1f" % (mix.shape[0] / SR, db(voice[vm]), db(mm[vm]), db(mm[~vm])))
