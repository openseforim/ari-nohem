import json
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parents[3]
units, para, notes = [], [], 0
for n in range(9, 14):
    lines = (ROOT / "data" / "he" / f"p{n:03d}.txt").read_text(encoding="utf-8").splitlines()[1:]
    if "---" in lines:
        k = lines.index("---")
        notes += sum(1 for l in lines[k + 1:] if re.match(r"^\d+\)", l))
        lines = lines[:k]
    for l in lines:
        s = l.strip()
        if not s:
            if para:
                units.append(" ".join(para)); para = []
        elif s.startswith("#"):
            units.append(s)
        else:
            para.append(s)
if para:
    units.append(" ".join(para))
W = Path(__file__).parent
en = [b for b in W.joinpath("I1.en.txt").read_text(encoding="utf-8").split("\n\n") if b.strip()]
fn = [b for b in W.joinpath("I1.fn.en.txt").read_text(encoding="utf-8").split("\n\n") if b.strip()]
print("he units", len(units), "en blocks", len(en), "footnotes", notes, "fn blocks", len(fn))
for i, (h, e) in enumerate(zip(units, en), 1):
    print(i, h[:40], "|", e[:50])
print("last he:", units[-1][-60:])
warn = [int(x) for x in re.findall(r"⚠(\d+)", "\n".join(en + fn))]
js = json.loads(W.joinpath("I1.notes.json").read_text(encoding="utf-8"))
print("calls", warn, "notes", list(js))
for i, u in enumerate(units, 1):
    if ":" in u[:-1].replace(":)", ""):
        print("colon inside unit", i, u)
