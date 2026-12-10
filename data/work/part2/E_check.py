import json, re, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
R = Path(sys.argv[1])
W = R / "data/work/part2"; H = R / "data/he"
p16 = (W/"p080.E.txt").read_text(encoding="utf-8") + "".join((H/f"p{n}.txt").read_text(encoding="utf-8").split("\n",1)[1] for n in ("081","082"))
p83 = (H/"p083.txt").read_text(encoding="utf-8").split("\n",1)[1]
a, b = p83.split("# פרק ששה עשר")
p16 += a
p17 = "# פרק ששה עשר" + b + (H/"p084.txt").read_text(encoding="utf-8").split("\n",1)[1] + (W/"p085.E.txt").read_text(encoding="utf-8").split("\n",1)[1]
for name, t in (("16", p16), ("17", p17)):
    units = [u for u in re.split(r"\n\s*\n", t) if u.strip()]
    colons = sum(1 for u in units if u.strip().endswith(":"))
    en = (R/f"data/en/part-{name}.en.txt").read_text(encoding="utf-8")
    blocks = [x for x in re.split(r"\n\s*\n", en) if x.strip()]
    notes = json.loads((R/f"data/en/part-{name}.notes.json").read_text(encoding="utf-8"))
    calls = [int(x) for x in re.findall(r"⚠(\d+)", en)]
    print(name, "units", len(units), "rows ending ':'", colons, "blocks", len(blocks), "calls", calls, "notes", sorted(map(int, notes)))
    for u in units:
        s = u.strip()
        if not s.startswith("#") and not s.endswith(":"): print("  unit not ending in colon:", s[-40:])
        inner = re.sub(r":\s*\]", "]", s[:-1])
        if ":" in inner: print("  inner colon:", s[:50])
