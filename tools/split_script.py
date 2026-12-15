"""Split a script into N parts of about equal length, one sentence per line.
Usage: python tools/split_script.py SCRIPT N OUT_DIR   (prints a JSON list of part numbers)
"""
import json, os, re, sys
src, n, out = sys.argv[1], int(sys.argv[2]), sys.argv[3]
text = open(src, encoding="utf-8").read()
sents = [s.strip() for s in re.split(r"(?<=[.!?])\s+|\n+", text) if s.strip()]
n = max(1, min(n, len(sents)))
total = sum(len(s) for s in sents); target = total / n
os.makedirs(out, exist_ok=True)
parts, cur, size = [], [], 0
for s in sents:
    cur.append(s); size += len(s)
    if size >= target and len(parts) < n - 1:
        parts.append(cur); cur, size = [], 0
if cur: parts.append(cur)
for i, p in enumerate(parts):
    open(os.path.join(out, f"part{i:02d}.txt"), "w", encoding="utf-8").write("\n".join(p) + "\n")
print(json.dumps([f"{i:02d}" for i in range(len(parts))]))
