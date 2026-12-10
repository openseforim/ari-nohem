import sys, re, json
sys.stdout.reconfigure(encoding="utf-8")
R = "C:/Users/ezrab/Ezra Brandt/Claude/judaica/ari-nohem/data/"
text = ""
for p in ["p119", "p120", "p121", "p122"]:
    t = open(R + "he/" + p + ".txt", encoding="utf-8").read()
    t = "\n".join(l for l in t.split("\n") if not l.startswith("@"))
    text += t if text.endswith("\n\n") or not text else "\n" + t
units = [u.strip() for u in re.split(r"\n\s*\n", text) if u.strip()]
# headings on own line
out = []
for u in units:
    lines = u.split("\n")
    if lines[0].startswith("# ") and len(lines) > 1:
        out.append(lines[0]); out.append("\n".join(lines[1:]))
    else:
        out.append(u)
en = [b for b in open(R + "work/part4/N1.en.txt", encoding="utf-8").read().split("\n\n") if b.strip()]
print("he units", len(out), "en blocks", len(en))
for i, (h, e) in enumerate(zip(out, en)):
    print(i + 1, h.replace("\n", " ")[:45], "||", e[:50])
calls = [int(x) for x in re.findall(r"⚠(\d+)", "\n".join(en))]
notes = json.load(open(R + "work/part4/N1.notes.json", encoding="utf-8"))
print("calls", calls, "notes", list(notes.keys()))
# colons check: each unit should end with ':' except last
for i, h in enumerate(out):
    if not h.startswith("#") and not h.rstrip().endswith(":"):
        print("no colon end:", i + 1, h[-30:])
    inner = h.rstrip()[:-1]
    inner = re.sub(r"^\d+, \d+\.", "", inner)
    if ":" in inner:
        print("inner colon:", i + 1)
