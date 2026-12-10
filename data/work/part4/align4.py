"""Flag rows whose English/Hebrew word ratio is far from the part's median (a sign of a shifted or dropped row)."""
import re
import statistics
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
R = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(R / "scripts"))
import config as C
import split_colons as SC

tot_he = tot_en = rows = notes = 0
for num in range(34, 39):
    units, cur = [], []
    for spec in C.PARTS[num][2]:
        for l in SC.body(spec):
            s = l.strip()
            if s == "---":
                break
            if not s or s.startswith("#"):
                if cur:
                    units.append(" ".join(cur)); cur = []
                if s.startswith("#"):
                    units.append(s)
            else:
                cur.append(s)
    if cur:
        units.append(" ".join(cur))
    en = [b.strip() for b in (R / f"data/en/part-{num:02d}.en.txt").read_text(encoding="utf-8").split("\n\n") if b.strip()]
    assert len(units) == len(en), (num, len(units), len(en))
    ratios = []
    for h, e in zip(units, en):
        e2 = re.sub(r"\[[^\]]*\]", "", e)
        ratios.append(len(e2.split()) / max(1, len(h.split())))
    med = statistics.median(ratios)
    tot_he += sum(len(h.split()) for h in units); tot_en += sum(len(e.split()) for e in en)
    rows += sum(1 for u in units if not u.startswith("#"))
    notes += len(re.findall(r"⚠\d+", " ".join(en)))
    bad = [(i + 1, round(r, 2), units[i][:40], en[i][:60]) for i, r in enumerate(ratios)
           if (r > med * 1.7 or r < med / 1.7) and len(units[i].split()) > 6]
    print(f"part {num}: {len(units)} units, median ratio {med:.2f}, flagged {len(bad)}")
    for b in bad:
        print("   ", b)
    print("    last:", units[-1][-45:], "||", en[-1][-70:])
print("rows", rows, "he words", tot_he, "en words", tot_en, "notes in text", notes)
