import sys, json, re
sys.stdout.reconfigure(encoding="utf-8")
def units(text):
    return [u for u in re.split(r"\n\s*\n", text.strip()) if u.strip()]
he116 = open("data/work/part3/p116.F.txt", encoding="utf-8").read()
he117 = open("data/he/p117.txt", encoding="utf-8").read().split("\n",1)[1]
he118 = open("data/he/p118.txt", encoding="utf-8").read().split("\n",1)[1]
full = he116.rstrip("\n") + "\n" + he117.rstrip("\n") + "\n" + he118
p32, p33 = full.split("# חתימת האגרת")
p33 = "# חתימת האגרת" + p33
for name, he in (("32", p32), ("33", p33)):
    hu = units(he)
    en = units(open(f"data/en/part-{name}.en.txt", encoding="utf-8").read())
    notes = json.load(open(f"data/en/part-{name}.notes.json", encoding="utf-8"))
    calls = [int(x) for x in re.findall(r"⚠(\d+)", "\n".join(en))]
    print(name, "he units", len(hu), "en blocks", len(en), "calls", calls, "notes", list(notes))
    for h, e in zip(hu, en):
        print("  ", h.replace("\n", " ")[:40], "|", e[:40])
    print("  colons in he:", sum(he.count(c) for c in ":"))
