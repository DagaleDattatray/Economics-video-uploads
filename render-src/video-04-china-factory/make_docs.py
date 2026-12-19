# Writes script.md and chapters.txt from the aligned timeline.  usage: python3 make_docs.py outdir
import sys
from timeline import L, LE, DUR
out = sys.argv[1]
SPOKEN = [l.strip() for l in open("/home/user/v4/spoken.txt") if l.strip()]
SECTIONS = [
    ("India and China, 1990 and today", 0, 3, "Two hot-air balloons on one honest scale: India $371 and China $319 in 1990 · the camera pulls out as China's balloon rises to $13,862 against India's $2,702 (2025) · ABOUT 5x · factories rise on the ground · title: How did China become the world's factory? And can India catch up?"),
    ("Made in China", 4, 9, "A clothes rack of 20 shirts, one shirt = 5% of the value added by the world's factories · labels: charger, toy, shirt · NITI Aayog report card · shirts turn red: China 32%, India 3% (2023) · rewind to 1995: China 5%, India 1.5%"),
    ("Value added", 10, 12, "EXAMPLE tag · a sweet shop buys milk and sugar for ₹300, sells a box of pedas for ₹500 · VALUE ADDED: ₹200"),
    ("Four gears", 13, 15, "NOT LUCK stamp · a machine of four gears: one gear alone barely turns, all four together spin fast · a four-gear tracker appears top right"),
    ("Gear 1: people", 16, 19, "Gear card · a farm field and an isometric factory with 100 worker dots · China's farm workers fall from 60 (1991) to 22 of every 100 (2025) · dots walk to factory jobs that paid more"),
    ("Gear 2: opening up", 20, 24, "Gear card · padlock and key, 1978 · Shenzhen, August 1980: a small town becomes a city in a time-lapse with a year counter · SPECIAL ECONOMIC ZONE seal · foreign factories arrive · 3.46 trillion yuan (2023)"),
    ("Gear 3: roads, power and ports", 25, 30, "Gear card · trucks with motion trails leave a factory · a stopwatch with boxes dropping two a second: 55,000,000+ containers at Shanghai (2025) · 16 ticks: busiest port 16 years in a row · box stacks: Shanghai 55 million vs Jawaharlal Nehru Port 7.3 million (2024-25)"),
    ("Gear 4: world market", 31, 34, "Gear card · WTO seal: MEMBER SINCE 11 DEC 2001 · arrows fan out across the world · China's exports grow MORE THAN 4x (2000 to 2007)"),
    ("All four together", 35, 41, "All four gears spin fast · a split-flap board of the top sellers of goods in 2025: China 14.4%, US 8.3%, Germany 6.7%, Vietnam 1.8% (18th), India 1.7% (19th) · people rise above the poverty line: close to 800 million"),
    ("Where India stands", 42, 50, "India's map with a padlock, 1991 · a runner on a treadmill labelled INDIA'S FACTORIES · line chart: manufacturing 16.6% of GDP (1990) to 13.5% (2025), China 24.7% as a dashed line · SAME PLACE · an abacus of 100 workers: 43 agriculture, 12 manufacturing, 45 other (2025)"),
    ("Phones and PLI", 51, 57, "India's gear turns faster · phone stacks, one icon = ₹18,000 crore: 1 icon (2014-15) to about 30 (2024-25), ₹5.45 lakh crore · about ₹2 lakh crore exported · 14 PLI sector tiles · ₹2.58 lakh crore invested by June 2026"),
    ("Made or put together?", 58, 62, "The sweet box comes back · an exploded phone: glass, display, chips and board, battery, camera, body · value meter: 18 to 20% added in India · imported parts fly in"),
    ("Can India catch up?", 63, 71, "NO GUESSES HERE stamp · the same four gears in a column with what each would take · China's own manufacturing share falls from 31.1% (2010) to 24.7% (2025)"),
    ("One thing to take", 72, 75, "A hanging label reads MADE IN, then flips: MADE HERE? OR ONLY PUT TOGETHER HERE? · How much of the factory really lives in that country"),
]
def mmss(x): x = max(0, int(round(x))); return f"{x // 60}:{x % 60:02d}"
words = sum(len(s.split()) for s in SPOKEN)
md = ["# Video 04: Why did China become the world's factory, and can India catch up?", "",
      f"Length: {mmss(DUR)}  ·  Spoken words: {words}  ·  Voice: Dattatray's cloned voice (VoxCPM 1.5)", ""]
for k, (title, a, b, scr) in enumerate(SECTIONS, 1):
    t0 = 0 if k == 1 else L(a) - 0.3; t1 = LE(b)
    md += [f"## {k}. {title}  ({mmss(t0)} to {mmss(t1)}, {round(t1 - t0)}s)", "", "**Spoken**", "", " ".join(SPOKEN[a:b + 1]), "", "**On screen**", "", scr, ""]
CH = [("India and China, 1990 and today", 0), ("Made in China", 4), ("What value added means", 10), ("Four gears", 13), ("Gear 1: people", 16),
      ("Gear 2: opening up", 20), ("Gear 3: roads, power and ports", 25), ("Gear 4: the world market", 31), ("All four gears together", 35),
      ("Where India stands", 42), ("Mobile phones and PLI", 51), ("Made here, or put together here?", 58), ("Can India catch up?", 63), ("One thing to take with you", 72)]
chapters = [f"{mmss(0 if i == 0 else L(a) - 0.3)} {n}" for i, (n, a) in enumerate(CH)]
open(f"{out}/script.md", "w").write("\n".join(md))
open(f"{out}/chapters.txt", "w").write("\n".join(chapters) + "\n")
print("\n".join(chapters)); print("length", mmss(DUR), "words", words)
