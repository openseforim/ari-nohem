import sys, json, re
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
R = Path(r"C:/Users/ezrab/Ezra Brandt/Claude/judaica/ari-nohem")
txt = ""
for f in [R/"data/he/p102.txt", R/"data/he/p103.txt", R/"data/he/p104.txt", R/"data/work/part3/p105.B.txt"]:
    txt += "\n".join(l for l in f.read_text(encoding="utf-8").split("\n") if not l.startswith("@"))
units = [u for u in re.split(r"\n\s*\n", txt) if u.strip()]
en = [b for b in (R/"data/en/part-26.en.txt").read_text(encoding="utf-8").strip().split("\n\n")]
print("he units", len(units), "en blocks", len(en))
for i, u in enumerate(units):
    u1 = " ".join(u.split())
    if ":" in u1[:-1]:
        print("INNER COLON", i+1, u1[:60])
    if not u1.endswith(":") and not u1.startswith("#"):
        print("NO END COLON", i+1, u1[-40:])
calls = [int(x) for x in re.findall(r"⚠(\d+)", "\n".join(en))]
notes = json.loads((R/"data/en/part-26.notes.json").read_text(encoding="utf-8"))
print("calls", calls == list(range(1, len(calls)+1)), len(calls), "notes", sorted(map(int, notes)) == calls)
for i, (u, e) in enumerate(zip(units, en)):
    print(i+1, " ".join(u.split())[:35], "|", e[:45])
