"""Part Two: join the boundary pages, add the part title, and print the break number of each chapter start."""
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
R = Path(__file__).resolve().parents[3]
W = R / "data" / "work" / "part2"
HE = R / "data" / "he"

for stem, a, b in [("p068", "A", "B"), ("p080", "D", "E"), ("p085", "E", "F")]:
    ta = (W / f"{stem}.{a}.txt").read_text(encoding="utf-8").rstrip("\n")
    tb = (W / f"{stem}.{b}.txt").read_text(encoding="utf-8").strip("\n")
    assert ta.startswith("@"), stem
    assert tb.startswith("#"), (stem, tb[:20])
    assert ta.endswith(":"), (stem, ta[-20:])
    (HE / f"{stem}.txt").write_text(ta + "\n\n" + tb + "\n", encoding="utf-8")
    print(stem, len(ta.splitlines()), "+", len(tb.splitlines()), "lines")

p = HE / "p065.txt"
s = p.read_text(encoding="utf-8")
if "# חלק שני" not in s:
    s = s.replace("@ 27\n", "@ 27\n# חלק שני\n\n", 1)
    p.write_text(s, encoding="utf-8")

# for each page that holds a chapter heading not at its top: the number of the paragraph break before the heading
for i in range(65, 100):
    stem = f"p{i:03d}"
    lines = (HE / f"{stem}.txt").read_text(encoding="utf-8").splitlines()
    if lines and lines[0].startswith("@"):
        lines = lines[1:]
    br = [k for k, l in enumerate(lines) if not l.strip() and any(x.strip() for x in lines[:k])]
    for k, l in enumerate(lines):
        if l.startswith("#"):
            n = sum(1 for x in br if x < k)
            print(stem, "heading", l, "| breaks before it:", n, "| total breaks:", len(br),
                  "| ends with colon:", "".join(lines).rstrip().endswith(":"))
