import sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
R = Path(sys.argv[1])
for n in range(43, 65):
    p = R / f"data/he/p{n:03d}.txt"
    if not p.exists(): print(n, "missing"); continue
    lines = p.read_text(encoding="utf-8").splitlines()[1:]
    br = [i for i, l in enumerate(lines) if not l.strip() and any(x.strip() for x in lines[:i])]
    for i, l in enumerate(lines):
        if l.startswith("#"):
            k = [j for j, b in enumerate(br, 1) if b < i]
            print(f"p{n:03d}", l, "| heading after break", k[-1] if k else 0, "of", len(br))
