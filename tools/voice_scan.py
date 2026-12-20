"""Sound check for one voiceover: chunk joins, level / pitch / brightness / speed jumps, clicks,
cut-off endings, long or missing pauses, stray sounds, mumbled stretches and clipping.

Reusable for re-voiced videos. Times are in seconds from the start of the voiceover, which is
also the start of the video (voice is placed at 0 in every final mix).

Usage:
  python3 voice_scan.py VOICE.mp3 SPOKEN.txt WORDS.json [WORDS2.json] > result.json
WORDS.json   word timings from the voice job (faster-whisper medium.en): {"words":[{"w","s","e","p"}]}
WORDS2.json  optional second listener (tools in repo: tools/asr_check.py, large-v3-turbo)

A computer check finds likely spots, not confirmed ones. Each flag carries a short reason.
"""
import json, re, subprocess, sys, difflib
import numpy as np

SR = 24000
HOP = 240            # 10 ms frames
f32 = np.float32


def load(path):
    raw = subprocess.run(["ffmpeg", "-nostdin", "-loglevel", "error", "-i", path, "-ac", "1",
                          "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, f32).copy()


def frames(x, win=HOP):
    n = len(x) // HOP
    return x[: n * HOP].reshape(n, HOP)


def runs(mask, min_len=1):
    """(start, end) index pairs of True runs."""
    out = []
    m = np.concatenate([[False], mask, [False]]).astype(np.int8)
    d = np.diff(m)
    st, en = np.where(d == 1)[0], np.where(d == -1)[0]
    for s, e in zip(st, en):
        if e - s >= min_len:
            out.append((int(s), int(e)))
    return out


def f0_track(x, db):
    """Median-free autocorrelation pitch per 10 ms frame (40 ms window), 70-320 Hz. NaN if unvoiced."""
    W = 960
    n = len(db)
    f0 = np.full(n, np.nan)
    lo, hi = SR // 320, SR // 70
    pad = np.concatenate([np.zeros(W // 2, f32), x, np.zeros(W, f32)])
    idx = np.where(db > -32)[0]
    win = np.hanning(W).astype(f32)
    for chunk in np.array_split(idx, max(1, len(idx) // 2000)):
        if len(chunk) == 0:
            continue
        seg = np.stack([pad[i * HOP: i * HOP + W] for i in chunk]) * win
        spec = np.fft.rfft(seg, 2 * W)
        ac = np.fft.irfft(np.abs(spec) ** 2)[:, : W]
        ac /= ac[:, :1] + 1e-9
        part = ac[:, lo:hi]
        k = part.argmax(1)
        peak = part[np.arange(len(k)), k]
        lag = k + lo
        ok = peak > 0.45
        f0[chunk[ok]] = SR / lag[ok]
    return f0


def centroid(fr, db):
    spec = np.abs(np.fft.rfft(fr * np.hanning(fr.shape[1]), axis=1))
    freqs = np.fft.rfftfreq(fr.shape[1], 1 / SR)
    c = (spec * freqs).sum(1) / (spec.sum(1) + 1e-9)
    c[db < -35] = np.nan
    return c


def norm(w):
    return re.sub(r"[^a-z0-9]", "", w.lower())


def map_lines(script_lines, words):
    """Line index for each listener word (None if not matched)."""
    st, li = [], []
    for i, l in enumerate(script_lines):
        for w in l.replace("-", " ").split():
            if norm(w):
                st.append(norm(w)); li.append(i)
    wt = [norm(w["w"]) for w in words]
    sm = difflib.SequenceMatcher(None, st, wt, autojunk=False)
    out = [None] * len(words)
    for a, b, n in sm.get_matching_blocks():
        for k in range(n):
            out[b + k] = li[a + k]
    # fill unmatched words from neighbours
    last = 0
    for i in range(len(out)):
        if out[i] is None:
            out[i] = last
        last = out[i]
    return out


def fmt(t):
    return f"{int(t // 60)}:{t % 60:04.1f}"


def main():
    voice, spoken, wpath = sys.argv[1:4]
    w2path = sys.argv[4] if len(sys.argv) > 4 else None
    x = load(voice)
    dur = len(x) / SR
    fr = frames(x)
    db = 10 * np.log10((fr.astype(np.float64) ** 2).mean(1) + 1e-12)
    n = len(db)
    lines = [l.strip() for l in open(spoken, encoding="utf-8") if l.strip()]
    W = json.load(open(wpath))
    words = W["words"] if isinstance(W, dict) else W
    words = [w for w in words if norm(w["w"])]
    W2 = []
    if w2path:
        W2 = [w for w in json.load(open(w2path))["words"] if norm(w["w"])]
    flags = []

    def flag(t, kind, sev, text):
        flags.append({"t": round(float(t), 2), "time": fmt(t), "kind": kind, "sev": sev, "note": text})

    speech_db = np.median(db[db > -35]) if (db > -35).any() else -20

    # ---- chunk joins: exact digital silence of 0.2 s or more
    zero = db < -95
    joins = [(s, e) for s, e in runs(zero, 20) if s > 5 and e < n - 5]
    bounds = [0] + [j for s, e in joins for j in (s, e)] + [n]
    chunks = [(bounds[i], bounds[i + 1]) for i in range(0, len(bounds), 2)]

    f0 = f0_track(x, db)
    cen = centroid(fr, db)

    def stats(a, b):
        a, b = max(0, a), min(n, b)
        seg = db[a:b]
        loud = seg[seg > speech_db - 15]
        p = f0[a:b]; p = p[~np.isnan(p)]
        c = cen[a:b]; c = c[~np.isnan(c)]
        return (np.median(loud) if len(loud) > 20 else np.nan,
                12 * np.log2(np.median(p) / 100) if len(p) > 20 else np.nan,
                np.median(c) if len(c) > 20 else np.nan)

    wmid = np.array([(w["s"] + w["e"]) / 2 for w in words]) if words else np.zeros(0)
    chunk_info = []
    for a, b in chunks:
        lv, st_, ce = stats(a, b)
        t0, t1 = a / 100, b / 100
        k = ((wmid >= t0) & (wmid < t1)).sum()
        talk = (db[a:b] > -45).sum() / 100
        rate = k / talk * 60 if talk > 1 else np.nan
        chunk_info.append({"s": t0, "e": t1, "level": lv, "pitch": st_, "bright": ce, "wpm_talk": rate})

    def med(key):
        v = np.array([c[key] for c in chunk_info], float)
        v = v[~np.isnan(v)]
        return float(np.median(v)) if len(v) else np.nan

    m_lv, m_p, m_c, m_r = med("level"), med("pitch"), med("bright"), med("wpm_talk")

    # ---- jumps across each join: whole piece before vs whole piece after
    for ji, (s, e) in enumerate(joins):
        b1, a1 = chunk_info[ji], chunk_info[ji + 1]
        dl, dp = a1["level"] - b1["level"], a1["pitch"] - b1["pitch"]
        dc = a1["bright"] / b1["bright"] if b1["bright"] else np.nan
        bits = []
        if abs(dp) >= 2.5:
            bits.append(f"voice pitch {'goes up' if dp > 0 else 'goes down'} {abs(dp):.1f} semitones")
        if abs(dl) >= 3:
            bits.append(f"loudness {'jumps up' if dl > 0 else 'drops'} {abs(dl):.1f} dB")
        if dc >= 1.25 or dc <= 0.8:
            bits.append(f"tone gets {'brighter' if dc > 1 else 'duller'} ({(dc - 1) * 100:+.0f}%)")
        if bits:
            sev = 2 if (abs(dp) >= 4 or abs(dl) >= 5) else 1
            flag(e / 100, "join_jump", sev, "Voice changes at a join between voice pieces: " + ", ".join(bits))
        gap = (e - s) / 100
        if gap >= 1.1:
            flag(s / 100, "long_pause", 1, f"Silent gap of {gap:.1f} s at a join between voice pieces")
        # abrupt end into digital silence (sample just before the zero run)
        last = x[max(0, s * HOP - 48): s * HOP]
        tail_db = 20 * np.log10(np.abs(last).max() + 1e-9)
        if tail_db > -26:
            flag(s / 100, "cut_end", 2, f"Sound stops abruptly before a join (still at {tail_db:.0f} dBFS), may click or cut the last word")
        head = x[e * HOP: e * HOP + 48]
        head_db = 20 * np.log10(np.abs(head).max() + 1e-9)
        if head_db > -26:
            flag(e / 100, "cut_start", 1, f"Sound starts abruptly after a join ({head_db:.0f} dBFS), may click")

    # ---- whole voice pieces that sound different from the rest of the video
    for c in chunk_info:
        bits = []
        if not np.isnan(c["pitch"]) and abs(c["pitch"] - m_p) >= 2.5:
            bits.append(f"pitch {c['pitch'] - m_p:+.1f} semitones vs the rest")
        if not np.isnan(c["level"]) and abs(c["level"] - m_lv) >= 3.0:
            bits.append(f"loudness {c['level'] - m_lv:+.1f} dB vs the rest")
        if not np.isnan(c["wpm_talk"]) and m_r and abs(c["wpm_talk"] / m_r - 1) >= 0.3 and (c["e"] - c["s"]) > 4:
            bits.append(f"speed {(c['wpm_talk'] / m_r - 1) * 100:+.0f}% vs the rest")
        if not np.isnan(c["bright"]) and m_c and (c["bright"] / m_c >= 1.3 or c["bright"] / m_c <= 0.77):
            bits.append(f"tone {(c['bright'] / m_c - 1) * 100:+.0f}% brighter/duller")
        if bits:
            flag(c["s"], "odd_piece", 1, f"Voice piece {fmt(c['s'])} to {fmt(c['e'])} differs: " + ", ".join(bits))

    # ---- clicks: sharp spikes in the second difference, in quiet parts or right at piece edges
    d2 = np.zeros_like(x); d2[1:-1] = x[2:] - 2 * x[1:-1] + x[:-2]
    fd = frames(np.abs(d2))
    peak = fd.max(1)
    rms = np.sqrt((fd.astype(np.float64) ** 2).mean(1)) + 1e-9
    ctx = np.convolve(rms, np.ones(9) / 9, "same")
    quiet = np.convolve((db < -40).astype(float), np.ones(11) / 11, "same")   # share of quiet frames in +-50 ms
    cand = np.where((peak > 0.04) & (peak > 10 * ctx) & (db < -30) & (quiet >= 0.7))[0]
    last_c = -100
    for i in cand:
        if i - last_c < 30:
            continue
        last_c = i
        flag(i / 100, "click", 2 if peak[i] > 0.15 else 1, f"Short click or pop in a silent spot (spike {peak[i]:.2f})")

    # ---- clipping
    clip = runs(np.abs(x) >= 0.995, 2)
    if clip:
        flag(clip[0][0] / SR, "clipping", 1, f"Voice hits the maximum level in {len(clip)} places (first here)")

    # ---- pauses between and inside sentences, using listener word times
    if words:
        li = map_lines(lines, words)

        def silent_run(t0, t1, thr=-38):
            a, b = int(t0 * 100), int(t1 * 100)
            r = runs(db[a:b] < thr, 1)
            return max([(e - s) / 100 for s, e in r], default=0.0)
        for i in range(1, len(words)):
            gap = words[i]["s"] - words[i - 1]["e"]
            endp = words[i - 1]["w"].rstrip('"\'')[-1:] in ".?!:;"
            same = li[i] == li[i - 1] and not endp
            t = words[i - 1]["e"]
            in_join = any(s / 100 - 0.1 <= t + 0.05 and t <= e / 100 + 0.1 for s, e in joins) if gap > 0.3 else False
            mids = ((words[i - 1]["s"] + words[i - 1]["e"]) / 2, (words[i]["s"] + words[i]["e"]) / 2)
            sil = silent_run(*mids)
            if same and gap >= 0.75 and sil < 0.6:
                gap = 0
            if same and gap >= 0.75 and not in_join:
                flag(t, "mid_pause", 1, f"Pause of {gap:.1f} s in the middle of a sentence, before \"{words[i]['w']}\"")
            if same and gap >= 0.75 and in_join:
                flag(t, "mid_pause", 2, f"A join between voice pieces splits a sentence ({gap:.1f} s pause before \"{words[i]['w']}\"), tone may change mid-sentence")
            if endp and sil < 0.08:
                flag(t, "no_pause", 1, f"Next sentence starts with almost no pause ({sil:.2f} s of silence) before \"{words[i]['w']}\"")
            if not same and gap >= 1.6 and not in_join:
                flag(t, "long_pause", 1, f"Long silence of {gap:.1f} s between sentences")

        # ---- mumbled stretches: low listener confidence on 3+ words in a row, or stretched words
        low = [w["p"] < 0.45 for w in words]
        for s, e in runs(np.array(low), 3):
            seg = " ".join(w["w"] for w in words[s:e])
            flag(words[s]["s"], "mumble", 2, f"Listener unsure of several words in a row: \"{seg}\"")
        for w in words:
            L = len(norm(w["w"]))
            d = w["e"] - w["s"]
            if L <= 6 and d > 1.1 and w["p"] < 0.8 and not re.search(r"\d", w["w"]):
                flag(w["s"], "stretched", 1, f"Word \"{w['w']}\" lasts {d:.1f} s, may be dragged or garbled")

        # ---- stray sounds: blobs of sound with no word from any listener near them
        allw = words + W2
        def has_word(t0, t1):
            return any(w["s"] - 0.15 < t1 and w["e"] + 0.15 > t0 for w in allw)
        loud = db > max(-42, speech_db - 22)
        for s, e in runs(loud, 3):
            t0, t1 = s / 100, e / 100
            if t1 - t0 > 0.8 or t1 - t0 < 0.08:
                continue
            if not any(w["s"] - 0.35 < t1 and w["e"] + 0.35 > t0 for w in allw):
                flag(t0, "stray", 2 if t0 > words[-1]["e"] else 1,
                     f"Sound with no word ({(t1 - t0) * 1000:.0f} ms){', after the last line' if t0 > words[-1]['e'] else ''}: breath, murmur or noise")
        # where does the script end? last listener word matched to the script's last words
        st = [norm(w) for l in lines for w in l.replace("-", " ").split() if norm(w)]
        wt = [norm(w["w"]) for w in words]
        blocks = [b for b in difflib.SequenceMatcher(None, st, wt, autojunk=False).get_matching_blocks() if b.size]
        end_t = words[blocks[-1].b + blocks[-1].size - 1]["e"] if blocks else words[-1]["e"]
        after = db[int(end_t * 100) + 50:]
        talk_after = (after > -40).sum() / 100
        if talk_after > 0.15:
            extra = [w["w"] for w in words if w["s"] > end_t + 0.3]
            flag(end_t + 0.5, "after_end", 3,
                 f"About {talk_after:.1f} s of voice sound after the script ends at {fmt(end_t)}"
                 + (f"; listener hears \"{' '.join(extra)[:80]}\"" if extra else ""))

    flags.sort(key=lambda f: f["t"])
    talk = (db > -45).sum() / 100
    out = {
        "voice": voice, "duration": round(dur, 2), "joins": len(joins),
        "words_per_min_overall": round(len(words) / dur * 60) if words else None,
        "words_per_min_while_talking": round(len(words) / talk * 60) if words and talk else None,
        "median_pitch_hz": round(100 * 2 ** (m_p / 12), 1) if not np.isnan(m_p) else None,
        "pieces": [{k: (round(float(v), 2) if v == v else None) for k, v in c.items()} for c in chunk_info],
        "flags": flags,
    }
    json.dump(out, sys.stdout, indent=1)


if __name__ == "__main__":
    main()
