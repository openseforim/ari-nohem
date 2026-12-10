import sys, json, re
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
R = Path(__file__).resolve().parents[3]
he = R / "data" / "he"; w = R / "data" / "work" / "part2"
txt = (w / "p085.F.txt").read_text(encoding="utf-8")
for p in ("p086", "p087", "p088"):
    t = (he / f"{p}.txt").read_text(encoding="utf-8")
    lines = [l for l in t.split("\n") if l.strip() and not l.startswith("@") and not l.startswith("#")]
    print(p, "printed lines:", len(lines))
    t = re.sub(r"^@ \d+\n", "", t)
    txt += t
units = []
cur = []
for l in txt.split("\n"):
    if not l.strip():
        if cur: units.append(" ".join(cur)); cur = []
    else:
        cur.append(l)
if cur: units.append(" ".join(cur))
parts = {}
k = None
for u in units:
    if u.startswith("# "):
        k = u; parts[k] = [u]
    else:
        parts[k].append(u)
for k, us in parts.items():
    print(k, "units", len(us))
    for u in us:
        n = len(re.findall(r":(?!\s*\])", u))
        if n != 1 and not u.startswith("#"):
            print("  colons", n, u[:60])
        if not u.startswith("#") and not u.rstrip().endswith(":"):
            print("  no colon end:", u[-40:])
for n, k in ((18, "# פרק שבעה עשר"), (19, "# פרק שמנה עשר")):
    en = (R / "data" / "en" / f"part-{n}.en.txt").read_text(encoding="utf-8").strip().split("\n\n")
    notes = json.loads((R / "data" / "en" / f"part-{n}.notes.json").read_text(encoding="utf-8"))
    calls = [int(x) for x in re.findall(r"⚠(\d+)", "\n".join(en))]
    print(n, "blocks", len(en), "units", len(parts[k]), "calls", calls, "notes", sorted(int(x) for x in notes))
    for i, (e, u) in enumerate(zip(en, parts[k])):
        print(f"  {i}: {u[:30]} || {e[:50]}")
