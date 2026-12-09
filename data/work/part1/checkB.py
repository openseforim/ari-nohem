import json, re, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
R = Path(__file__).resolve().parents[3]
# fix note 14 wording
p = R / "data/en/part-06.notes.json"
t = p.read_text(encoding="utf-8")
old = "Cordovero proves the unknown thing (that the sefirot are Oral Torah) from the known thing (that he who denies the Oral Torah is a heretic)."
new = "Cordovero makes a thing that is taught (he who denies the Oral Torah is a heretic) depend on a thing that is not taught (that the sefirot are Oral Torah)."
assert old in t
p.write_text(t.replace(old, new), encoding="utf-8")
for n in ("05", "06"):
    (R / f"data/en/part-{n}.fn.en.txt").write_text("", encoding="utf-8")


def units(files):
    txt = ""
    for f, cont in files:
        s = (R / f).read_text(encoding="utf-8")
        s = re.sub(r"^@ \d+\n", "", s)
        txt += s if cont else s
    txt = txt.strip("\n")
    us = [u for u in re.split(r"\n\s*\n", txt) if u.strip()]
    return us


ch4 = units([("data/work/part1/p047.B.txt", 0), ("data/he/p048.txt", 1), ("data/he/p049.txt", 1)])
i = next(k for k, u in enumerate(ch4) if u.startswith("# פרק חמישי"))
ch5 = ch4[i:] + []
ch4 = ch4[:i]
rest = units([("data/he/p050.txt", 1), ("data/work/part1/p051.B.txt", 1)])
# p049 ends mid-row; p050 continues it; p050 ends mid-row; p051 continues
a = units([("data/he/p050.txt", 1)])
b = units([("data/work/part1/p051.B.txt", 1)])
ch5[-1] += "\n" + a[0]
ch5 += a[1:]
ch5[-1] += "\n" + b[0]
ch5 += b[1:]
for name, he, n in (("ch4", ch4, "05"), ("ch5", ch5, "06")):
    en = (R / f"data/en/part-{n}.en.txt").read_text(encoding="utf-8").strip().split("\n\n")
    notes = json.loads((R / f"data/en/part-{n}.notes.json").read_text(encoding="utf-8"))
    calls = [int(x) for x in re.findall(r"⚠(\d+)", "\n".join(en))]
    print(name, "he units", len(he), "en blocks", len(en), "calls", calls == list(range(1, len(notes) + 1)), len(notes))
    for u, e in zip(he, en):
        print("  ", len(u.split()), "w |", u.split("\n")[0][:30], "|", e[:40])
