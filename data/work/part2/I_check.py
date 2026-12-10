import json, re, sys
sys.stdout.reconfigure(encoding="utf-8")
he = ""
for p in ["p096", "p097", "p098", "p099"]:
    t = open(f"data/he/{p}.txt", encoding="utf-8").read()
    t = "\n".join(l for l in t.split("\n") if not l.startswith("@"))
    he += t if he.endswith("\n\n") or not he else "\n" + t if False else t
units = [u for u in re.split(r"\n\s*\n", he) if u.strip()]
en = [b for b in open("data/en/part-24.en.txt", encoding="utf-8").read().split("\n\n") if b.strip()]
print("he units", len(units), "en blocks", len(en))
calls = [int(x) for x in re.findall(r"⚠(\d+)", "\n".join(en))]
notes = json.load(open("data/en/part-24.notes.json", encoding="utf-8"))
print("calls", calls, "notes", sorted(int(k) for k in notes))
for u, e in zip(units, en):
    print(u.replace("\n", " ")[:40], "|", e[:50])
