"""Word-by-word timings of a voiceover, for video captions.
Usage: python tools/word_timings.py AUDIO.mp3 OUT.json
"""
import json, sys
from faster_whisper import WhisperModel
audio, out = sys.argv[1:3]
m = WhisperModel("medium.en", device="cpu", compute_type="int8")
segs, info = m.transcribe(audio, word_timestamps=True, beam_size=5, vad_filter=False)
words = []
for s in segs:
    for w in s.words:
        words.append({"w": w.word.strip(), "s": round(w.start, 3), "e": round(w.end, 3), "p": round(w.probability, 3)})
json.dump({"duration": info.duration, "words": words}, open(out, "w"), indent=0)
print(len(words), "words,", round(info.duration, 1), "s")
