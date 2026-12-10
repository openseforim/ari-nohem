import sys
sys.stdout.reconfigure(encoding="utf-8")
ROOT = "C:/Users/ezrab/Ezra Brandt/Claude/judaica/ari-nohem/data/"
checks = [(2, 11, ["נקראו", "כופרים"]), (4, 1, ["בטבעיות"]), (4, 5, ["להבל"]), (12, 30, ["פשטה"]),
          (13, 8, ["ומגדף", "המורה", "מחרף"]), (34, 2, ["בוטריל"]), (36, 13, ["וחמס"]), (39, 19, ["אלהות"]),
          (41, 7, ["צבי"]), (41, 1, ["ממש", "בהפך"])]
for pg, ln, ws in checks:
    stem = "p%03d" % (pg + 38)
    raw = open(ROOT + "he_raw/" + stem + ".txt", encoding="utf-8").read().split("\n")
    print("==", pg, ln, ws, stem)
    for i, l in enumerate(raw):
        if any(w in l for w in ws):
            print("  raw", i + 1, l)
    print("  raw line", ln, "+1:", raw[ln] if ln < len(raw) else "-")
    print("  raw head:", raw[0][:40], "|", raw[1][:40])
