# Writes script.md, description.txt and the chapter list from the aligned timeline.  usage: python3 make_docs.py outdir
import sys, json
from timeline import LINES, L, LE, DUR
out = sys.argv[1]
SPOKEN = [l.strip() for l in open("/home/user/v2/spoken.txt") if l.strip()]
SECTIONS = [
    ("The common belief", 0, 3, "\"A tariff is a tax a foreign country pays\" struck out · US trade commission report · stamp: IMPORTERS PAID · Title: Who really pays for a tariff?"),
    ("What a tariff is", 4, 8, "Container ship sails in, crane unloads · callout: collected when goods arrive · money flows from importer to its own government · parcel with a customs charge reaches a door: seller ✗, receiver ✓"),
    ("A made-up example", 9, 12, "EXAMPLE tag · bicycle drawn line by line · price tag ₹10,000 · stamp +20% TARIFF · counter to ₹12,000 · +₹2,000 before a single sale"),
    ("Three choices", 13, 19, "A ₹2,000 block drops in · camera moves across Customer, Shop, Foreign maker · block splits three ways · Who has a choice?"),
    ("The palanquin", 20, 23, "Four bearers carry a palanquin with weight meters · one steps away, the others carry 33% each · bearers become customer, shop and maker"),
    ("Choices decide the share", 24, 25, "Customer has other choices: share falls · maker has buyers worldwide: share falls · the shop carries the most"),
    ("The US study", 26, 28, "So what happens in real life? · USITC Publication 5405 · steel, aluminium, Chinese goods, 2018 to 2021 · chart: 1% tariff, about 1% higher import price"),
    ("Who paid", 29, 31, "Bar: US importers paid nearly all · foreign sellers little to none · In effect, a tax on American buyers"),
    ("Steel prices and steel makers", 32, 35, "Imported and home-made steel both get price tags · +2.4% steel, +1.6% aluminium · US steel production +1.9%, about $1.3 billion in 2021"),
    ("The businesses that use steel", 36, 39, "3 steel makers next to 30 steel users · arrows of costlier metal · bars: +$1.3 billion vs −$3.5 billion · The fall was bigger than the gain"),
    ("The boomerang", 40, 44, "Boomerang thrown from the US · six partners light up, including India · counter: $27 billion+ US farm exports lost, mid 2018 to end of 2019 · farmers paid for a tariff"),
    ("India's average tariff", 45, 47, "Globe turns to India · 16% simple average tariff (WTO, 2025 data) · every product counts once"),
    ("Farm goods and China", 48, 50, "Bars: India farm goods 36.4%, other goods 12.8% · meant to protect farm incomes · China 7.5%"),
    ("India's ceiling", 51, 54, "Gauge: applied 16% under a ceiling of about 51% · tea packet with MRP ₹120 · ₹100 ✓, ₹140 ✗ · room to raise"),
    ("Why governments use tariffs", 55, 58, "Cards: protect farmers, protect young industries, raise money · ₹2,33,201 crore customs duty in 2024-25 · donut: about 6% of gross tax revenue"),
    ("Indians pay too", 59, 62, "Indian buyers and firms carry the cost · phone opens into imported parts · + TARIFF stamp, price up · Is it worth it?"),
    ("One idea to keep", 63, 67, "A tariff is collected at the border, but paid by whoever has the fewest choices · Who here buys this, and can they buy it somewhere else?"),
]
def mmss(x): x = max(0, int(round(x))); return f"{x // 60}:{x % 60:02d}"
words = sum(len(s.split()) for s in SPOKEN)
md = ["# Video 02: Who really pays for a tariff?", "",
      f"Length: {mmss(DUR)}  ·  Spoken words: {words}  ·  Voice: Dattatray's cloned voice (VoxCPM 1.5)", ""]
chap = []
for k, (title, a, b, scr) in enumerate(SECTIONS, 1):
    t0 = 0 if k == 1 else L(a) - 0.3; t1 = LE(b)
    md += [f"## {k}. {title}  ({mmss(t0)} to {mmss(t1)}, {round(t1 - t0)}s)", "", "**Spoken**", "", " ".join(SPOKEN[a:b + 1]), "", "**On screen**", "", scr, ""]
CH = [("Who pays a tariff?", 0), ("What a tariff is", 4), ("A simple example", 9), ("Who carries the cost", 20), ("The US evidence", 26),
      ("Steel makers and steel users", 32), ("The boomerang", 40), ("India's tariffs", 45), ("Why governments use tariffs", 55),
      ("When India raises a tariff", 59), ("One idea to keep", 63)]
chapters = [f"{mmss(0 if i == 0 else L(a) - 0.3)} {n}" for i, (n, a) in enumerate(CH)]
open(f"{out}/script.md", "w").write("\n".join(md))
open(f"{out}/chapters.txt", "w").write("\n".join(chapters) + "\n")
print("\n".join(chapters)); print("length", mmss(DUR), "words", words)
