import json, re, sys
sys.stdout.reconfigure(encoding="utf-8")
def units(pages):
    t = "\n".join(open(f"data/he/{p}.txt", encoding="utf-8").read() for p in pages)
    t = "\n".join(l for l in t.splitlines() if not l.startswith("@"))
    return [b for b in re.split(r"\n\s*\n", t) if b.strip()]
for part, pages in (("20", ["p089", "p090", "p091"]), ("21", ["p092"])):
    u = units(pages)
    en = [b for b in open(f"data/en/part-{part}.en.txt", encoding="utf-8").read().split("\n\n") if b.strip()]
    calls = [int(x) for x in re.findall(r"⚠(\d+)", "\n".join(en))]
    notes = json.load(open(f"data/en/part-{part}.notes.json", encoding="utf-8"))
    print(part, "units", len(u), "blocks", len(en), "calls", calls, "notes", list(notes))
    colons = sum(len(re.findall(r":(?!\s*\])", x)) for x in u)
    print(" colons", colons)
