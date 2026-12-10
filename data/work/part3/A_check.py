import sys, re, json
sys.stdout.reconfigure(encoding="utf-8")
he = open("data/he/p100.txt", encoding="utf-8").read().split("\n",1)[1] + open("data/he/p101.txt", encoding="utf-8").read().split("\n",1)[1]
units = [u for u in re.split(r"\n\s*\n", he) if u.strip()]
en = [b for b in open("data/en/part-25.en.txt", encoding="utf-8").read().split("\n\n") if b.strip()]
print("he units", len(units), "en blocks", len(en))
calls = [int(x) for x in re.findall(r"⚠(\d+)", "\n".join(en))]
notes = json.load(open("data/en/part-25.notes.json", encoding="utf-8"))
print(calls, sorted(map(int, notes)))
for u, e in zip(units, en): print(u.replace("\n"," ")[:40], "|", e[:40])
