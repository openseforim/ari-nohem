import sys, json, re
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parents[3]
text = ""
for p in ["p029", "p030", "p031", "p032", "p033"]:
    lines = (ROOT / "data" / "he" / f"{p}.txt").read_text(encoding="utf-8").split("\n")
    lines = [l for l in lines if not l.startswith("@ ")]
    text += "\n".join(lines)
units = []
cur = []
for l in text.split("\n"):
    if l.startswith("# "):
        if cur: units.append(" ".join(cur)); cur = []
        units.append(l)
    elif l.strip() == "":
        if cur: units.append(" ".join(cur)); cur = []
    else:
        cur.append(l.strip())
if cur: units.append(" ".join(cur))
en = (ROOT / "data/work/part4/S1.en.txt").read_text(encoding="utf-8").strip().split("\n\n") if (ROOT / "data/work/part4/S1.en.txt").exists() else []
print("he units", len(units), "en blocks", len(en))
for i, u in enumerate(units):
    print(i + 1, u[:60])
    if i < len(en):
        print("   ", en[i][:90])
calls = re.findall(r"⚠(\d+)", "\n".join(en))
notes = json.loads((ROOT / "data/work/part4/S1.notes.json").read_text(encoding="utf-8")) if (ROOT / "data/work/part4/S1.notes.json").exists() else {}
print("calls", calls)
print("notes", list(notes))
print("ok order", [int(c) for c in calls] == list(range(1, len(calls) + 1)) and sorted(map(int, notes)) == list(range(1, len(calls) + 1)))
