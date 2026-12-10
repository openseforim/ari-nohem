import json
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
R = Path(__file__).resolve().parents[2]
txt = (R / "work" / "part2" / "p068.B.txt").read_text(encoding="utf-8")
for p in ["p069", "p070", "p071", "p072"]:
    t = (R / "he" / f"{p}.txt").read_text(encoding="utf-8")
    t = "\n".join(l for l in t.split("\n") if not l.startswith("@"))
    txt = txt.rstrip("\n") + ("\n\n" if txt.endswith("\n\n") else "\n") + t.lstrip("\n")
units = [u for u in re.split(r"\n\s*\n", txt.strip()) if u.strip()]
en = [b for b in re.split(r"\n\s*\n", (R / "en" / "part-13.en.txt").read_text(encoding="utf-8").strip()) if b.strip()]
print("he units", len(units), "en blocks", len(en))
for i, u in enumerate(units):
    last = u.strip().split("\n")[-1]
    print(i, u.replace("\n", " ")[:40], "...", last[-20:], "|", en[i][:50] if i < len(en) else "--")
    if i and not u.strip().endswith(":") and i != len(units) - 1:
        print("   !! no colon end")
    if u.count(":") > 1 or (u.count(":") == 1 and not u.strip().endswith(":")):
        print("   !! inner colon")
calls = [int(x) for x in re.findall(r"⚠(\d+)", "\n".join(en))]
notes = json.loads((R / "en" / "part-13.notes.json").read_text(encoding="utf-8"))
print("calls", calls, "notes", len(notes), calls == list(range(1, len(notes) + 1)))
