"""Second listener for the voice check: transcribe final video audio with Whisper large-v3-turbo.
No script is given to the model, so it writes what it hears. Usage: python tools/asr_check.py OUTDIR file1.mp3 [file2.mp3 ...]"""
import json, os, sys
from faster_whisper import WhisperModel
out = sys.argv[1]; os.makedirs(out, exist_ok=True)
m = WhisperModel("large-v3-turbo", device="cpu", compute_type="int8", cpu_threads=4)
for f in sys.argv[2:]:
    segs, info = m.transcribe(f, language="en", beam_size=5, word_timestamps=True,
                              vad_filter=False, condition_on_previous_text=False)
    S, W = [], []
    for s in segs:
        S.append({"s": round(s.start, 2), "e": round(s.end, 2), "text": s.text, "lp": round(s.avg_logprob, 3),
                  "nsp": round(s.no_speech_prob, 3), "cr": round(s.compression_ratio, 2)})
        for w in s.words or []:
            W.append({"w": w.word.strip(), "s": round(w.start, 2), "e": round(w.end, 2), "p": round(w.probability, 3)})
    name = os.path.splitext(os.path.basename(f))[0]
    json.dump({"model": "large-v3-turbo", "duration": info.duration, "segments": S, "words": W},
              open(os.path.join(out, name + ".json"), "w"), indent=0)
    print(name, len(W), "words", flush=True)
