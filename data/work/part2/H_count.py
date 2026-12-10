import json, re, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
R = Path(__file__).resolve().parents[3]
txt = "".join((R / "data/he" / f"p09{i}.txt").read_text(encoding="utf-8").split("\n", 1)[1] for i in (3, 4, 5))
# split into chapters at headings
chs = re.split(r"^# .*$", txt, flags=re.M)[1:]
for n, (part, body) in enumerate(zip((22, 23), chs)):
    rows = [r for r in re.split(r"\n\s*\n", body.strip()) if r.strip()]
    en = (R / "data/en" / f"part-{part}.en.txt").read_text(encoding="utf-8").strip()
    blocks = [b for b in re.split(r"\n\s*\n", en) if b.strip()]
    calls = [int(x) for x in re.findall(r"⚠(\d+)", en)]
    notes = json.loads((R / "data/en" / f"part-{part}.notes.json").read_text(encoding="utf-8"))
    print(part, "rows", len(rows), "+1 heading =", len(rows) + 1, "blocks", len(blocks), "calls", calls, "notes", sorted(int(k) for k in notes))
    colons = body.count(":")
    print("  colons", colons)
