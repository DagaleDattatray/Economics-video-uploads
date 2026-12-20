"""Split each script named in a voice4 batch list into parts of whole lines.
Usage: python tools/voice4_plan.py LIST OUT_DIR -> prints {"parts": [{"name","part"}], "names": [...]}"""
import json, os, sys
lst, out = sys.argv[1:3]; os.makedirs(out, exist_ok=True)
parts, names = [], []
for name in [l.strip() for l in open(lst) if l.strip() and not l.startswith("#")]:
    lines = [l.strip() for l in open(f"voice4/scripts/{name}.txt", encoding="utf-8") if l.strip()]
    total = sum(len(l) for l in lines); n = max(1, round(total / 600)); target = total / n
    cur, size, k = [], 0, 0
    for i, l in enumerate(lines):
        cur.append((i, l)); size += len(l)
        if (size >= target and k < n - 1) or i == len(lines) - 1:
            open(f"{out}/{name}--p{k:02d}.txt", "w", encoding="utf-8").write("".join(f"{a}\t{t}\n" for a, t in cur))
            parts.append({"name": name, "part": f"{k:02d}"}); cur, size, k = [], 0, k + 1
    names.append(name)
print(json.dumps({"parts": parts, "names": names}))
