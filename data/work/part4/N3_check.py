import sys, json, re
sys.stdout.reconfigure(encoding="utf-8")
root = r"C:\Users\ezrab\Ezra Brandt\Claude\judaica\ari-nohem"
text = ""
for p in (127, 128, 129, 130):
    t = open(rf"{root}\data\he\p{p}.txt", encoding="utf-8").read()
    lines = t.split("\n")[1:]  # drop @ line
    text += "\n".join(lines)
units = [u for u in re.split(r"\n\s*\n", text) if u.strip()]
print("Hebrew units:", len(units))
en = open(rf"{root}\data\work\part4\N3.en.txt", encoding="utf-8").read()
blocks = [b for b in en.split("\n\n") if b.strip()]
print("English blocks:", len(blocks))
calls = [int(x) for x in re.findall(r"⚠(\d+)", en)]
notes = json.load(open(rf"{root}\data\work\part4\N3.notes.json", encoding="utf-8"))
print("calls:", calls, "notes:", list(notes))
print("colons per unit ok:", all(u.count(":") <= 1 for u in units))
for i, u in enumerate(units[1:], 1):
    print(i, u.replace("\n", " ")[:40], "|", blocks[i - 1][:40])
onk = json.load(open(r"C:\Users\ezrab\Ezra Brandt\Claude\judaica\corpora\sefaria\Onkelos\Onkelos Genesis.json", encoding="utf-8"))
print(onk["text"][0][0])
