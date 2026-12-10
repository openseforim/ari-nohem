import sys, re
sys.stdout.reconfigure(encoding="utf-8")
ROOT = "C:/Users/ezrab/Ezra Brandt/Claude/judaica/ari-nohem/data/he/"
checks = [(2, 11, "כל זה נקראו"), (4, 1, "שצדק בטבעיות"), (4, 5, "להבל דמה"), (12, 30, "אלא פשטה"),
          (13, 8, "חרב המורה"), (34, 2, "בוטריל"), (36, 13, "וחמס"), (39, 19, "עצם אלהות"),
          (41, 7, "צבי ומוסיף"), (41, 1, "שהיא ממש דעת")]
for pg, ln, w in checks:
    f = ROOT + "p%03d.txt" % (pg + 38)
    lines = [l for l in open(f, encoding="utf-8").read().split("\n") if l.strip() and not l.startswith("@")]
    hits = [(i + 1, l) for i, l in enumerate(lines) if w.split()[0] in l and (len(w.split()) == 1 or w.split()[-1] in l)]
    print(pg, ln, w, "->", [(i, l) for i, l in hits] or "NOT FOUND (single-line)")
    if not hits:
        txt = " ".join(lines)
        print("   in page text:", w in txt)
    print("   line", ln, ":", lines[ln - 1] if ln <= len(lines) else "-")
