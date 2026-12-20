"""Check voice-lab clips. Usage: python tools/lab_eval.py DIR PASSAGE REF_WAV -> DIR/metrics.json (numbers only).
readback_match: Whisper medium.en hears the script (1.0 = word for word). voice_match: Resemblyzer likeness to
his real recording. wpm: words a minute. tone_step: median pitch jump between Whisper segments (semitones).
brightness: 4-8 kHz level vs 300-1000 Hz (dB, his real voice is about -15). top_khz: highest band with real energy."""
import glob, json, os, re, sys, difflib, numpy as np, librosa
from faster_whisper import WhisperModel
d, passage, ref = sys.argv[1:4]
norm = lambda s: re.sub(r"[^a-z0-9 ]", " ", s.lower().replace("-", " ")).split()
expect = norm(open(passage).read())
m = WhisperModel("medium.en", device="cpu", compute_type="int8")
from resemblyzer import VoiceEncoder, preprocess_wav
enc = VoiceEncoder("cpu"); er = enc.embed_utterance(preprocess_wav(ref))
def spec(y, sr):
    S = np.abs(librosa.stft(y, n_fft=4096)) ** 2; f = librosa.fft_frequencies(sr=sr, n_fft=4096); p = S.mean(1)
    band = lambda a, b: 10 * np.log10(p[(f >= a) & (f < b)].mean() + 1e-20)
    ref_lvl = band(300, 1000); top = 0
    for k in range(4, int(sr / 2000)):
        if band(k * 1000, (k + 1) * 1000) > ref_lvl - 60: top = k + 1
    return round(float(band(4000, 8000) - ref_lvl), 1), int(top)
res = {}
y, sr = librosa.load(ref, sr=None); res["_his_real_reference"] = {"brightness": spec(y, sr)[0], "top_khz": spec(y, sr)[1]}
for f in sorted(glob.glob(os.path.join(d, "*.mp3"))):
    segs, _ = m.transcribe(f, beam_size=5, word_timestamps=True); segs = list(segs)
    words = [w for s in segs for w in s.words]
    heard = norm(" ".join(w.word for w in words)); sm = difflib.SequenceMatcher(None, expect, heard)
    diffs = [(" ".join(expect[a:b]), " ".join(heard[c:e])) for op, a, b, c, e in sm.get_opcodes() if op != "equal"]
    span = words[-1].end - words[0].start if words else 1
    y, sr = librosa.load(f, sr=None)
    f0, vf, _ = librosa.pyin(librosa.resample(y, orig_sr=sr, target_sr=16000), fmin=60, fmax=300, sr=16000, hop_length=160)
    meds = []
    for s in segs:
        a, b = int(s.start * 100), int(s.end * 100); seg = f0[a:b]; seg = seg[~np.isnan(seg)]
        if len(seg) > 20: meds.append(12 * np.log2(np.median(seg)))
    steps = np.abs(np.diff(meds)) if len(meds) > 1 else [0]
    vo = f0[~np.isnan(f0)]
    br, top = spec(y, sr)
    res[os.path.basename(f)] = {"seconds": round(span, 1), "wpm": round(len(words) / span * 60),
        "readback_match": round(sm.ratio(), 3), "differences": diffs,
        "voice_match": round(float(np.dot(er, enc.embed_utterance(preprocess_wav(f)))), 3),
        "tone_step": round(float(np.median(steps)), 2), "pitch_range_st": round(float(np.std(12 * np.log2(vo))), 2) if len(vo) else 0,
        "brightness": br, "top_khz": top, "sample_rate": sr}
    print(os.path.basename(f), json.dumps(res[os.path.basename(f)]), flush=True)
json.dump(res, open(os.path.join(d, "metrics.json"), "w"), indent=1)
