"""Check A/B clips: read back with Whisper, speaking pace, and voice match to the reference.
Usage: python tools/voice_eval.py DIR PASSAGE HARDWORDS REF_WAV  (writes DIR/metrics.json; prints numbers only)"""
import glob, json, os, re, sys, difflib, numpy as np
from faster_whisper import WhisperModel
d, passage, hard, ref = sys.argv[1:5]
norm = lambda s: re.sub(r"[^a-z0-9 ]", " ", s.lower()).split()
m = WhisperModel("medium.en", device="cpu", compute_type="int8")
try:
    from resemblyzer import VoiceEncoder, preprocess_wav
    enc = VoiceEncoder("cpu"); er = enc.embed_utterance(preprocess_wav(ref))
except Exception as e:
    print("no voice match check:", e); enc = None
res = {}
for f in sorted(glob.glob(os.path.join(d, "*.mp3"))):
    name = os.path.basename(f)
    expect = norm(open(hard if "words" in name else passage).read())
    segs, _ = m.transcribe(f, beam_size=5, word_timestamps=True)
    words = [w for s in segs for w in s.words]
    heard = norm(" ".join(w.word for w in words))
    sm = difflib.SequenceMatcher(None, expect, heard)
    diffs = [(" ".join(expect[a:b]), " ".join(heard[c:e])) for op, a, b, c, e in sm.get_opcodes() if op != "equal"]
    span = words[-1].end - words[0].start if words else 1
    talk = sum(w.end - w.start for w in words)
    r = {"seconds": round(span, 1), "wpm_overall": round(len(words) / span * 60), "wpm_while_talking": round(len(words) / talk * 60),
         "readback_match": round(sm.ratio(), 3), "differences": diffs}
    if enc:
        r["voice_match"] = round(float(np.dot(er, enc.embed_utterance(preprocess_wav(f)))), 3)
    res[name] = r
    print(name, json.dumps(r))
json.dump(res, open(os.path.join(d, "metrics.json"), "w"), indent=1)
