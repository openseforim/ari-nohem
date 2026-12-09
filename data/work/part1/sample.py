import sys, re, json, subprocess
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
R = Path(sys.argv[1]); sys.path.insert(0, str(R / "scripts")); import config
picks = {3: [3, 17], 4: [2, 9], 5: [2, 14], 6: [4, 11], 7: [5], 8: [9, 15], 9: [8], 10: [13, 29], 11: [7, 20]}
import split_colons as sc
for n, (title, sub, pages) in config.PARTS.items():
    if n < 3: continue
    rows, cur = [], []
    for spec in pages:
        for l in sc.body(spec):
            s = l.strip()
            if not s or s.startswith("#"):
                if cur: rows.append(" ".join(cur)); cur = []
                if s.startswith("#"): rows.append(s)
            else: cur.append(s)
    if cur: rows.append(" ".join(cur))
    en = [b.strip() for b in (R / f"data/en/part-{n:02d}.en.txt").read_text(encoding="utf-8").split("\n\n") if b.strip()]
    notes = json.loads((R / f"data/en/part-{n:02d}.notes.json").read_text(encoding="utf-8"))
    calls = re.findall(r"⚠(\d+)", "\n".join(en))
    print(f"=== part {n}: {len(rows)} he / {len(en)} en; notes {len(notes)}; calls ok {calls == [str(i) for i in range(1, len(notes)+1)]}; words he {sum(len(r.split()) for r in rows)} en {sum(len(e.split()) for e in en)}")
    ratios = [(len(e.split()) / max(1, len(r.split())), i) for i, (r, e) in enumerate(zip(rows, en)) if len(r.split()) > 6]
    print("   en/he word ratio min", "%.2f row %d" % min(ratios), "max", "%.2f row %d" % max(ratios))
    for i in picks[n]:
        print(f"--- row {i+1}\n{rows[i]}\n{en[i]}")
