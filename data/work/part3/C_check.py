import sys, re, json
sys.stdout.reconfigure(encoding="utf-8")
base = "C:/Users/ezrab/Ezra Brandt/Claude/judaica/ari-nohem/data/"
txt = "".join(open(base + f, encoding="utf-8").read() for f in ["work/part3/p105.C.txt", "he/p106.txt", "he/p107.txt", "work/part3/p108.C.txt"])
lines = [l for l in txt.split("\n") if not l.startswith("@")]
units = re.split(r"\n\s*\n", "\n".join(lines).strip())
en = open(base + "en/part-27.en.txt", encoding="utf-8").read().strip().split("\n\n")
print("he units", len(units), "en blocks", len(en))
calls = [int(x) for x in re.findall(r"⚠(\d+)", "\n".join(en))]
notes = json.load(open(base + "en/part-27.notes.json", encoding="utf-8"))
print(calls == list(range(1, len(notes) + 1)), len(calls), len(notes))
for u, e in zip(units, en):
    print(u.replace("\n", " ")[:50], "||", e[:50])
