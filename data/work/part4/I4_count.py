import sys, json, re
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
R = Path(__file__).resolve().parents[3]
units = 0
text = ""
for n in range(22, 27):
    lines = (R / "data" / "he" / f"p0{n}.txt").read_text(encoding="utf-8").splitlines()
    lines = lines[1:]
    if "---" in [l.strip() for l in lines]:
        lines = lines[:[l.strip() for l in lines].index("---")]
    text += "\n".join(lines) + "\n"
# units: headings + rows (rows end with colon)
heads = [l for l in text.splitlines() if l.startswith("#")]
body = "\n".join(l for l in text.splitlines() if not l.startswith("#"))
rows = body.count(":")
print("headings", len(heads), "colons in body", rows, "units", len(heads) + rows)
en = (R / "data/work/part4/I4.en.txt").read_text(encoding="utf-8").strip().split("\n\n")
print("blocks", len(en))
calls = re.findall(r"⚠(\d+)", "\n".join(en))
notes = json.loads((R / "data/work/part4/I4.notes.json").read_text(encoding="utf-8"))
print("calls", calls, "notes", list(notes))
