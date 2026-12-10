import sys, re, json
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
R = Path(r"C:/Users/ezrab/Ezra Brandt/Claude/judaica/ari-nohem")
pages = [R / "data" / "he" / f"p0{n}.txt" for n in range(34, 39)]
text = "\n".join(p.read_text(encoding="utf-8").replace("\r\n", "\n").rstrip("\n") + ("\n" if p.read_text(encoding="utf-8").rstrip().endswith(":") else "") for p in pages)
# join pages: a page that ends mid-row continues on the next page
units = []
cur = []
for line in text.split("\n"):
    if line.startswith("@"):
        continue
    if line.startswith("#"):
        if cur: units.append(" ".join(cur)); cur = []
        units.append(line); continue
    if not line.strip():
        if cur: units.append(" ".join(cur)); cur = []
        continue
    cur.append(line)
if cur: units.append(" ".join(cur))
en = (R / "data/work/part4/S2.en.txt").read_text(encoding="utf-8").strip().split("\n\n")
print("he units", len(units), "en blocks", len(en))
for i, (h, e) in enumerate(zip(units, en), 1):
    if h.startswith("#") != e.startswith(("Chapter", "The last")):
        print("MISMATCH", i, h[:40], "|", e[:40])
calls = [int(x) for x in re.findall(r"⚠(\d+)", "\n".join(en))]
notes = json.loads((R / "data/work/part4/S2.notes.json").read_text(encoding="utf-8"))
print("calls", calls, "notes", list(notes))
for p in pages:
    b = p.read_bytes()
    if b"\r\n" not in b:
        p.write_bytes(b.replace(b"\n", b"\r\n"))
