"""Split each listed script into parts of whole lines. Usage: python tools/revoice_plan.py LIST OUT_DIR
Prints JSON {"parts": [{"name", "part"}...], "names": [...]}"""
import json, os, sys
lst, out = sys.argv[1:3]; os.makedirs(out, exist_ok=True)
parts, names = [], []
for name in [l.strip() for l in open(lst) if l.strip() and not l.startswith("#")]:
    lines = [l.strip() for l in open(f"revoice/scripts/{name}.txt", encoding="utf-8") if l.strip()]
    total = sum(len(l) for l in lines); n = max(1, round(total / 750)); target = total / n
    cur, size, k = [], 0, 0
    def flush():
        global cur, size, k
        open(f"{out}/{name}--p{k:02d}.txt", "w", encoding="utf-8").write("".join(f"{i}\t{t}\n" for i, t in cur))
        parts.append({"name": name, "part": f"{k:02d}"}); cur, size, k = [], 0, k + 1
    for i, l in enumerate(lines):
        cur.append((i, l)); size += len(l)
        if size >= target and k < n - 1: flush()
    if cur: flush()
    names.append(name)
print(json.dumps({"parts": parts, "names": names}))
