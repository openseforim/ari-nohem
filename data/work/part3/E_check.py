import json, re, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
R = Path(__file__).resolve().parents[3]
files = [R/"data/work/part3/p112.E.txt", R/"data/he/p113.txt", R/"data/he/p114.txt", R/"data/he/p115.txt", R/"data/work/part3/p116.E.txt"]
text = ""
for f in files:
    lines = [l for l in f.read_text(encoding="utf-8").split("\n") if not l.startswith("@")]
    t = "\n".join(lines)
    text += t if text.endswith("\n\n") or not text else ("\n" + t if not text.endswith("\n") else t)
# split chapters
parts = re.split(r"^# .*$", text, flags=re.M)
units = []
for p in parts[1:]:
    rows = [r for r in re.split(r"\n\s*\n", p.strip()) if r.strip()]
    units.append(rows)
for n, rows in zip((30, 31), units):
    en = [b for b in (R/f"data/en/part-{n}.en.txt").read_text(encoding="utf-8").strip().split("\n\n")]
    print(n, "hebrew rows", len(rows), "+heading =", len(rows)+1, "english blocks", len(en))
    for r in rows:
        body = r.replace("\n", " ")
        if not body.rstrip().endswith(":") and r is not rows[-1]:
            print("  ROW NOT ENDING IN COLON:", body[-40:])
        if re.search(r":\s+\S", body):
            print("  COLON INSIDE ROW:", body[:60])
    calls = [int(x) for x in re.findall(r"⚠(\d+)", "\n".join(en))]
    notes = json.loads((R/f"data/en/part-{n}.notes.json").read_text(encoding="utf-8"))
    print("  calls", calls, "notes", list(notes))
