import re, sys
d = sys.argv[1]
lines = open(d + '/spoken.txt').read().strip().split('\n')
src = open(d + '/body.py').read()
seen = set()
for m in re.finditer(r'W_\((\d+),\s*"([^"]+)"\s*(,\s*(\d+))?', src):
    i, pre, nth = int(m.group(1)), m.group(2).lower(), m.group(4)
    if nth is not None or (i, pre) in seen: continue
    seen.add((i, pre))
    words = re.findall(r"[a-z']+", lines[i].lower())
    hits = [k for k, w in enumerate(words) if w.startswith(pre)]
    if len(hits) > 1:
        ln = src[:m.start()].count('\n') + 1
        ctx = [' '.join(words[max(0, h - 2):h + 3]) for h in hits]
        print(f'line {ln}: L{i} "{pre}" x{len(hits)}: ' + ' | '.join(ctx))
