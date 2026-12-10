import sys, re, json
sys.stdout.reconfigure(encoding="utf-8")
txt = ""
for p in ["data/he/p077.txt","data/he/p078.txt","data/he/p079.txt","data/work/part2/p080.D.txt"]:
    lines = open(p, encoding="utf-8").read().split("\n")
    lines = [l for l in lines if not l.startswith("@ ")]
    txt += "\n".join(lines)
units = [u for u in re.split(r"\n\s*\n", txt) if u.strip()]
print("he units", len(units))
for u in units: print("  ", u.replace("\n"," ")[:50], "...", u.replace("\n"," ")[-25:])
en = open("data/en/part-15.en.txt", encoding="utf-8").read()
blocks = [b for b in en.split("\n\n") if b.strip()]
print("en blocks", len(blocks))
calls = [int(x) for x in re.findall(r"⚠(\d+)", en)]
notes = json.load(open("data/en/part-15.notes.json", encoding="utf-8"))
print(calls, calls == list(range(1, len(calls)+1)), sorted(map(int, notes)) == calls)
for k, v in notes.items():
    if v["he"].replace("\n"," ") not in txt.replace("\n"," "): print("he not found", k, v["he"])
