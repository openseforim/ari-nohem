import json, re, sys
sys.stdout.reconfigure(encoding="utf-8")
R = "C:/Users/ezrab/Ezra Brandt/Claude/judaica/ari-nohem/"
units, para, fns = [], [], []
for p in ["p073", "p074", "p075", "p076"]:
    lines = open(R + f"data/he/{p}.txt", encoding="utf-8").read().splitlines()
    assert lines[0].startswith("@"), p
    lines = lines[1:]
    if "---" in lines:
        k = lines.index("---"); fns += lines[k + 1:]; lines = lines[:k]
    for l in lines:
        s = l.strip()
        if not s:
            if para: units.append(" ".join(para)); para = []
        elif s.startswith("#"):
            if para: units.append(" ".join(para)); para = []
            units.append(s)
        else:
            para.append(s)
if para: units.append(" ".join(para))
en = [b for b in re.split(r"\n\s*\n", open(R + "data/en/part-14.en.txt", encoding="utf-8").read().strip())]
fn = [b for b in re.split(r"\n\s*\n", open(R + "data/en/part-14.fn.en.txt", encoding="utf-8").read().strip()) if b]
print("units", len(units), "en", len(en), "fn he lines", len(fns), "fn en", len(fn))
bad = [u for u in units if not u.startswith("#") and not u.rstrip().endswith(":")]
print("rows not ending in colon:", bad)
for u in units:
    if re.search(r":(?!\s*$)", u.replace("1):", "1)")):
        print("inner colon:", u[:80])
marks = [int(x) for x in re.findall(r"⚠(\d+)", " ".join(en + fn))]
notes = json.load(open(R + "data/en/part-14.notes.json", encoding="utf-8"))
print("marks", marks, "notes", len(notes), marks == list(range(1, len(notes) + 1)))
for i, (u, e) in enumerate(zip(units, en)):
    print(i, "|", u[:40], "||", e[:60])
