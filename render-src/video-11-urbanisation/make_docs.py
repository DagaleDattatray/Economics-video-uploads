# Writes script.md and chapters.txt from the aligned timeline.  usage: python3 make_docs.py outdir
import sys, os
from timeline import L, LE, DUR
out = sys.argv[1]
SPOKEN = [l.strip() for l in open(os.path.dirname(os.path.abspath(__file__)) + "/spoken.txt") if l.strip()]
SECTIONS = [
    ("The hook", 0, 4, "A sign that reads VILLAGE | TOWN · two counters: about 36 in 100 urban (India's definition) vs only about 1 in 6 rural (UN method) · the line between village and town slides"),
    ("Three questions", 5, 6, "Focus-pull transition · the word card: Urbanisation, the share of people who live in towns and cities · three question chips"),
    ("How India counts", 7, 13, "Zoom transition · a town hall (STATUTORY TOWN, declared urban, has a municipality) vs a CENSUS TOWN that passes three tests: 5,000 people, 400 per sq km, 3 in 4 working men outside farming · miss one test and the place stays a village"),
    ("Towns in the census", 14, 18, "Whip transition · Census 2011: about 4,041 statutory and 3,894 census towns; 2001: 1,362 census towns (NEARLY 3 TIMES AS MANY) · urban share 31 in 2011, about 36 today (World Bank, India's definition) · NEXT CENSUS 2027"),
    ("The UN method", 19, 28, "Tiles transition · India cut into 1 km squares · dense clusters light up as cities, smaller clusters as towns, the rest rural · about 589 million in cities (about 4 in 10), about 44 in 100 in towns, about 1 in 6 rural (UN World Urbanization Prospects 2025)"),
    ("Which number is right", 29, 32, "Hard cut · two rulers: India's ruler asks 'Is it run and working like a town?', the UN ruler asks 'How crowded is the ground?'"),
    ("A village on a highway", 33, 37, "Dip transition · EXAMPLE: a village on a highway grows over 20 years (year counter) into shops, workshops and rented rooms · the board still says VILLAGE · gram panchayat"),
    ("Run like a village", 38, 41, "Doors transition · a municipality's job (roads, drains, water pipes, rubbish) vs a village council with a smaller budget"),
    ("Why it matters: money", 42, 47, "Iris transition · spending per person per month, 2023-24: urban about ₹6,996, rural about ₹4,122 · urban higher by about 70%, down from 84% in 2011-12 (HCES, MoSPI)"),
    ("Being close together", 48, 53, "Wipe transition · a network of people, shops and firms: links between people multiply · ECONOMISTS CALL IT agglomeration"),
    ("Planning and the future", 54, 59, "Shutter transition · a place counted as a village without drains or buses · UN: India one of a few countries adding the most city dwellers by 2050 · costs of crowding: traffic, smog, rent"),
    ("Recap", 60, 65, "Whip transition · recap cards"),
    ("One thing to take", 66, 68, "WHEN YOU HEAR \"India is only one third urban\" · ASK: urban by whose rule? · and is the place planned for the people who live there?"),
]
def mmss(x): x = max(0, int(round(x))); return f"{x // 60}:{x % 60:02d}"
words = sum(len(s.split()) for s in SPOKEN)
md = ["# Video 11: How urban is India? It depends on who is counting", "",
      f"Length: {mmss(DUR)}  ·  Spoken words: {words}  ·  Voice: Dattatray's cloned voice (VoxCPM 1.5)", ""]
for k, (title, a, b, scr) in enumerate(SECTIONS, 1):
    t0 = 0 if k == 1 else L(a) - 0.3; t1 = LE(b)
    md += [f"## {k}. {title}  ({mmss(t0)} to {mmss(t1)}, {round(t1 - t0)}s)", "", "**Spoken**", "", " ".join(SPOKEN[a:b + 1]), "", "**On screen**", "", scr, ""]
CH = [("36% urban or 5 in 6?", 0), ("Three questions", 5), ("How India counts a town", 7), ("Towns in the census", 14),
      ("The UN method", 19), ("Which number is right", 29), ("A village on a highway", 33), ("Run like a village", 38),
      ("Why it matters: money", 42), ("Being close together", 48), ("Planning and the future", 54), ("The costs of crowding", 58),
      ("Recap", 60), ("One thing to take with you", 66)]
chapters = [f"{mmss(0 if i == 0 else L(a) - 0.3)} {n}" for i, (n, a) in enumerate(CH)]
open(f"{out}/script.md", "w").write("\n".join(md))
open(f"{out}/chapters.txt", "w").write("\n".join(chapters) + "\n")
print("\n".join(chapters)); print("length", mmss(DUR), "words", words)
