"""Finish a voice 4 voiceover with automatic checks and fixes (his rule, 20 Dec 2026: no mistakes in sound).
Usage: python tools/voice4_finish.py NAME PARTS_DIR REF_WAV OUT_DIR
1. Join the raw parts (VoxCPM2 takes from voice4_speak.py).
2. Finish: 6% slower (pitch kept), light polish, two-pass loudness to -16 LUFS, 48 kHz MP3.
3. Check: two listeners (Whisper medium.en and large-v3-turbo) against the script (speech_check.py) and a sound scan
   (voice_scan.py: clicks, cut words, mumbles, stray sounds, odd pauses, clipping), plus loudness and true peak.
4. Every take with a spot that BOTH listeners heard wrong, a serious sound flag, a last word cut short, or a join where the
   voice jumps in pitch (2.5 semitones), tone (25%) or level (3 dB), is re-made with a new seed and spliced in (his report
   22 Dec 2026: "so many glitch in voice", the voice jumped where takes met; the old scan only listed joins as notes). The
   voice itself is never pitch-shifted or filtered per take (his words the same day: "completely robotic voice"). Up to 3 fix rounds. What is still flagged after that is listed in NAME.check.json as "listen here".
Writes OUT_DIR/NAME.mp3, NAME.words.json (captions), NAME.takes.json, NAME.check.json."""
import json, os, re, subprocess, sys, glob, numpy as np, soundfile as sf
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import voice4_speak as V
import voice4_match as VM
from voice4_pauses import room_tone
name, pdir, ref, odir = sys.argv[1:5]
os.makedirs(odir, exist_ok=True)
TEMPO, ROUNDS = 0.94, 3
POLISH = ("highpass=f=70,equalizer=f=250:t=q:w=1.0:g=-1.5,treble=g=3.5:f=6000,deesser=i=0.25:m=0.5:f=0.5,"
          "acompressor=threshold=-20dB:ratio=1.8:attack=12:release=200:makeup=1.5")
SERIOUS = {"cut_end", "click", "mumble", "stray", "after_end", "clipping", "stretched", "join_jump"}
script = f"voice4/scripts/{name}.txt"
lines = [l.strip() for l in open(script, encoding="utf-8") if l.strip()]

# ---- 1. raw takes as separate arrays (so a bad take can be swapped)
takes, sr = [], None
for f in sorted(glob.glob(f"{pdir}/{name}--p*.wav")):
    a, sr = sf.read(f, dtype="float32"); m = json.load(open(f + ".json"))
    for t in m["takes"]:
        s, e = int(round(t["s"] * sr)), int(round(t["e"] * sr))
        text = t.get("text") or " ".join(lines[i] for i in t["lines"])
        takes.append({"lines": t["lines"], "text": text, "raw": a[s:e], "tries": 0})
print(name, len(takes), "takes", flush=True)

def ff(args): return subprocess.run(["ffmpeg", "-hide_banner", "-nostdin"] + args, capture_output=True, text=True)

MATCH = {}
def even_out():
    """No processing of the voice (his words, 22 Dec 2026: "no you messed up this - its completely robotic voice" after
    pitch and tone matching with Rubber Band). Takes are used as the model made them, as in Stats Ep 1. This only works out
    the median pitch, tone and level of all takes, which the join check uses to pick which take of a jumping pair to re-make."""
    for t in takes: t["audio"] = t["raw"]
    st = [VM.measure(t["raw"], sr) for t in takes]
    MATCH["target"] = VM.targets(st, [len(t["raw"]) for t in takes])
    return 0

def build(out):
    pieces, marks, pos = [], [], 0
    for t in takes:
        marks.append({"lines": t["lines"], "s": pos / sr / TEMPO, "e": (pos + len(t["audio"])) / sr / TEMPO})
        # pause between takes: the voice's own room tone, 0.40 s (0.50 after a question), so it matches the pauses
        # inside takes (24 Dec 2026, his words: "there are gaps and voice is cutted out" - joins were 0.7 s of zeros)
        g = room_tone(t["raw"], int(sr * (0.50 if t["text"].rstrip().endswith("?") else 0.40)), sr)
        f = int(0.01 * sr); g[:f] *= np.linspace(0, 1, f); g[-f:] *= np.linspace(1, 0, f)
        pieces += [t["audio"], g]; pos += len(t["audio"]) + len(g)
    a = np.concatenate(pieces); pk = float(np.abs(a).max())
    if pk > 0.99: a = a * (0.99 / pk)   # evening out can lift a take; loudnorm sets the final level
    sf.write("/tmp/joined.wav", a, sr, subtype="FLOAT")
    pre = f"atempo={TEMPO},{POLISH}"
    r = ff(["-i", "/tmp/joined.wav", "-af", pre + ",loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"])
    m = json.loads(r.stderr[r.stderr.rfind("{"):r.stderr.rfind("}") + 1])
    ln = ("loudnorm=I=-16:TP=-1.5:LRA=11:linear=true:measured_I={input_i}:measured_TP={input_tp}:"
          "measured_LRA={input_lra}:measured_thresh={input_thresh}:offset={target_offset}").format(**m)
    r = ff(["-y", "-loglevel", "error", "-i", "/tmp/joined.wav", "-af", pre + "," + ln, "-ar", "48000", "-b:a", "192k", out])
    assert r.returncode == 0, r.stderr
    return marks

def loudness(f):
    r = ff(["-i", f, "-af", "ebur128=peak=true", "-f", "null", "-"])
    i = re.findall(r"I:\s+(-?[\d.]+) LUFS", r.stderr); tp = re.findall(r"Peak:\s+(-?[\d.]+) dBFS", r.stderr)
    return float(i[-1]), float(tp[-1])

def listen(mp3, words, asr):
    subprocess.run([sys.executable, f"{HERE}/word_timings.py", mp3, words], check=True)
    subprocess.run([sys.executable, f"{HERE}/asr_check.py", "/tmp/asr", mp3], check=True)
    os.replace(f"/tmp/asr/{os.path.splitext(os.path.basename(mp3))[0]}.json", asr)
    sc = json.loads(subprocess.run([sys.executable, f"{HERE}/speech_check.py", script, words, asr], capture_output=True, text=True, check=True).stdout)
    vs = json.loads(subprocess.run([sys.executable, f"{HERE}/voice_scan.py", mp3, script, words, asr], capture_output=True, text=True, check=True).stdout)
    return sc, vs

import difflib
letters = lambda x: re.sub(r"[^a-z]", "", x.lower())
def name_heard_close(said, heard):
    """A hard Indian name (one in respell.json) that a listener wrote phonetically, close to the script or to our
    respelling, was said right: the listener just cannot spell it. Such spots are listed, not re-made."""
    for k, v in V.table.items():
        if k[:1].isupper() and letters(k) and letters(k) in letters(said):   # names and acronyms only
            if all(h == "(as written)" or max(difflib.SequenceMatcher(None, letters(h), letters(x)).ratio() for x in (k, v)) >= 0.7
                   for h in heard):
                return True
    return False

# words that sound the same: a listener writing one for the other heard the voice right (27 Dec 2026: "wait" heard as
# "weight" made one take be re-made three times for nothing)
HOMOPHONES = [{"wait", "weight"}, {"weigh", "way"}, {"their", "there"}, {"two", "to", "too"}, {"four", "for"}, {"right", "write"},
              {"whole", "hole"}, {"sum", "some"}, {"mean", "mien"}, {"fair", "fare"}, {"rows", "rose"}, {"site", "sight"}, {"z", "zed", "zee"}]
def homophone(said, heard):
    s = letters(said)
    return all(h == "(as written)" or any(s in g and letters(h) in g for g in HOMOPHONES) for h in heard)

def click_in_word(t, words_path):
    W = json.load(open(words_path))["words"]
    return any(w["s"] - 0.08 <= t <= w["e"] + 0.02 for w in W)

def take_at(marks, t=None, line=None):
    for k, m in enumerate(marks):
        if line is not None and line in m["lines"]: return k
        if t is not None and m["s"] - 0.3 <= t <= m["e"] + 0.7: return k
    return None

loaded = False
mp3 = f"{odir}/{name}.mp3"; words = f"{odir}/{name}.words.json"; asr = f"/tmp/{name}.asr.json"
history = []
for rnd in range(ROUNDS + 1):
    even_out()
    marks = build(mp3)
    sc, vs = listen(mp3, words, asr)
    lufs, tp = loudness(mp3)
    bad, names = {}, []
    for s in sc["spots"]:
        dropped = "(nothing)" in s["heard"] and len(s["said"].split()) >= 2
        if s["level"] == "likely" or dropped:
            if not dropped and homophone(s["said"], s["heard"]): continue
            if not dropped and name_heard_close(s["said"], s["heard"]):
                names.append({"time": s["time"], "said": s["said"], "heard": s["heard"]}); continue
            k = take_at(marks, line=s["line"] - 1)
            why = "a listener heard nothing for" if dropped else "heard \"" + " / ".join(s["heard"]) + "\" for"
            if k is not None: bad.setdefault(k, []).append(f"{why} \"{s['said']}\"")
    for f in vs["flags"]:
        if f["kind"] == "click" and click_in_word(f["t"], words): continue   # a word's own onset, not a click
        if f["kind"] in SERIOUS and f["sev"] >= 2 or f["kind"] in ("after_end", "clipping"):
            k = take_at(marks, t=f["t"])
            if k is not None: bad.setdefault(k, []).append(f["note"])
    for k, t in enumerate(takes):   # guard (22 Dec 2026): last word of a take cut short by the model
        if V.cut_at_end(t["raw"], sr): bad.setdefault(k, []).append("last word cut short (voice stops mid-word)")
    joins, jstats, jtgt = VM.join_problems([t["audio"] for t in takes], sr)   # join check (22 Dec 2026): a fail, not a note
    for k0, kb, why in joins: bad.setdefault(kb, []).append(why)
    history.append({"round": rnd, "takes_flagged": len(bad), "joins_changing": len(joins), "lufs": lufs, "true_peak": tp})
    print(f"round {rnd}: {len(bad)} takes flagged ({len(joins)} joins change), {lufs} LUFS, peak {tp} dBFS", flush=True)
    fixable = [k for k in bad if takes[k]["tries"] < ROUNDS]
    if not fixable or rnd == ROUNDS: break
    if not loaded: V.load(ref); loaded = True
    tg = MATCH["target"]
    for k in fixable:
        t = takes[k]; t["tries"] += 1
        new = V.take(t["text"], t["lines"][0], 4242 + 977 * t["tries"])
        only_join = all(w.startswith("voice changes at the join") for w in bad[k])
        if only_join:   # keep the new take only if it sits nearer the voiceover's median pitch and tone
            if VM.distance(VM.measure(new, sr), tg) >= VM.distance(VM.measure(t["raw"], sr), tg):
                print(f"  re-made lines {t['lines']} (try {t['tries']}): kept the old take, the new one was no closer", flush=True); continue
        t["raw"] = new
        print(f"  re-made lines {t['lines']} (try {t['tries']}): {bad[k][0][:90]}", flush=True)

# rushed pauses between sentences inside a take are widened (voice4_pauses.py); words and takes are shifted with it
json.dump({"takes": marks}, open("/tmp/marks.json", "w"))
r = subprocess.run([sys.executable, f"{HERE}/voice4_pauses.py", mp3, words, "/tmp/marks.json", script, "/tmp/paused.mp3"], capture_output=True, text=True)
if r.returncode == 0:
    os.replace("/tmp/paused.mp3", mp3); marks = json.load(open("/tmp/marks.json"))["takes"]; lufs, tp = loudness(mp3)
    print(r.stdout.strip(), flush=True)
else:
    print("pause widening skipped:", r.stderr[-300:], flush=True)
listen_here = [{"time": f"{int(marks[k]['s'] // 60)}:{int(marks[k]['s'] % 60):02d}", "lines": [i + 1 for i in marks[k]["lines"]],
                "why": v} for k, v in sorted(bad.items())]
minor = [{"time": f["time"], "kind": f["kind"], "note": f["note"]} for f in vs["flags"] if f["kind"] not in SERIOUS]
ok = not listen_here and -17 <= lufs <= -15 and tp <= -1.0
json.dump({"name": name, "passed": ok, "loudness_lufs": lufs, "true_peak_dbfs": tp, "rounds": history,
           "listeners_match": sc["match"], "listen_here": listen_here,
           "names_listeners_spell_differently": names,
           "possible_spots_one_listener": [{"time": s["time"], "said": s["said"], "heard": s["heard"]} for s in sc["spots"] if s["level"] != "likely"],
           "minor_sound_notes": minor, "takes_remade": sum(t["tries"] for t in takes),
           "median_take": {"pitch_st": MATCH["target"][0], "bright_hz": MATCH["target"][1], "level_db": MATCH["target"][2]}},
          open(f"{odir}/{name}.check.json", "w"), indent=1, ensure_ascii=False)
json.dump({"tempo": TEMPO, "takes": marks}, open(f"{odir}/{name}.takes.json", "w"), indent=0)
print("PASSED" if ok else "NEEDS A LISTEN", name, flush=True)
