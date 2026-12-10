import sys, json, re
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
R = Path(__file__).resolve().parents[3]
txt = ""
for f in ["data/he/p065.txt", "data/he/p066.txt", "data/he/p067.txt", "data/work/part2/p068.A.txt"]:
    lines = (R / f).read_text(encoding="utf-8").splitlines()
    lines = [l for l in lines if not l.startswith("@")]
    txt += "\n".join(lines) + ("\n" if txt == "" or True else "")
units = [u for u in re.split(r"\n\s*\n", txt) if u.strip()]
print("he units", len(units))
for u in units:
    s = u.replace("\n", " ").strip()
    if not (s.endswith(":") or s.startswith("#")):
        print("NOT ENDING IN COLON:", s[-40:])
    if ":" in s[:-1].replace("# ", ""):
        print("INNER COLON:", s[:60])
en = (R / "data/en/part-12.en.txt").read_text(encoding="utf-8").strip()
blocks = re.split(r"\n\s*\n", en)
print("en blocks", len(blocks))
calls = [int(x) for x in re.findall(r"⚠(\d+)", en)]
notes = json.loads((R / "data/en/part-12.notes.json").read_text(encoding="utf-8"))
print("calls", calls)
print("notes", list(notes))
