import json, re, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parents[3]
W = ROOT / "data" / "work" / "part1"
for part in ("07", "08"):
    notes = {}
    for line in (W / f"notesC{part}.txt").read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        n, he, note = [x.strip() for x in line.split("|||")]
        notes[n] = {"he": he, "note": note}
    (ROOT / "data" / "en" / f"part-{part}.notes.json").write_text(
        json.dumps(notes, ensure_ascii=False, indent=1), encoding="utf-8")
    (ROOT / "data" / "en" / f"part-{part}.fn.en.txt").write_text("", encoding="utf-8")
    en = (ROOT / "data" / "en" / f"part-{part}.en.txt").read_text(encoding="utf-8").strip()
    blocks = [b for b in re.split(r"\n\s*\n", en) if b.strip()]
    calls = [int(x) for x in re.findall(r"⚠(\d+)", en)]
    print(part, "blocks", len(blocks), "calls", calls == list(range(1, len(notes) + 1)), len(calls), len(notes))

def units(files):
    txt = ""
    for f in files:
        t = Path(f).read_text(encoding="utf-8")
        t = re.sub(r"^@ \d+\n", "", t)
        txt += t
    return txt

he = ROOT / "data" / "he"
allt = units([W / "p051.C.txt", he / "p052.txt", he / "p053.txt", he / "p054.txt", he / "p055.txt", W / "p056.C.txt"])
ch6, ch7 = allt.split("# פרק שביעי")
for name, t in (("ch6", ch6), ("ch7", "# פרק שביעי" + ch7)):
    us = [u for u in re.split(r"\n\s*\n", t.strip()) if u.strip()]
    print(name, "units", len(us), [len(u.split()) for u in us])
