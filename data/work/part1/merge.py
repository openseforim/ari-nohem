import sys
from pathlib import Path
R = Path(sys.argv[1])
for stem, a, b in [x.split(",") for x in sys.argv[2:]]:
    ta = (R / f"data/work/part1/{stem}.{a}.txt").read_text(encoding="utf-8").rstrip("\n")
    tb = (R / f"data/work/part1/{stem}.{b}.txt").read_text(encoding="utf-8").strip("\n")
    assert ta.startswith("@"), stem
    assert tb.startswith("#"), (stem, tb[:20])
    (R / f"data/he/{stem}.txt").write_text(ta + "\n\n" + tb + "\n", encoding="utf-8")
    print(stem, len(ta.splitlines()), "+", len(tb.splitlines()), "lines")
