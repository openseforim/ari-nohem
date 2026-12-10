import sys, json, re
sys.stdout.reconfigure(encoding="utf-8")
C = "C:/Users/ezrab/Ezra Brandt/Claude/judaica/corpora/sefaria/"


def plain(s):
    s = re.sub(r"<[^>]+>|&[a-z]+;", " ", s)
    s = re.sub("[\u0591-\u05C7]", "", s)
    return re.sub(r"\s+", " ", s).strip()


def flat(x):
    if isinstance(x, str):
        return plain(x)
    if isinstance(x, dict):
        return " ".join(flat(v) for v in x.values())
    return " ".join(flat(v) for v in x)


def show(s, w, n=300):
    j = s.find(w)
    return s[max(0, j - n):j + n] if j >= 0 else "NOTFOUND " + w


g = json.load(open(C + "Jewish Thought/Guide for the Perplexed.json", encoding="utf-8"))["text"]
p2 = g["Part 2"]
print(type(p2), len(p2) if not isinstance(p2, dict) else list(p2.keys())[:5])
p2l = p2 if isinstance(p2, list) else list(p2.values())
for i, ch in enumerate(p2l):
    s = flat(ch)
    if "מרכז הארץ" in s and "גלגל הירח" in s:
        print("Part2 idx", i, show(s, "מרכז הארץ", 400))
p1 = g["Part 1"]
p1l = p1 if isinstance(p1, list) else list(p1.values())
for i, ch in enumerate(p1l):
    s = flat(ch)
    if "קליפות" in s and "מוסרין" in s:
        print("Part1 idx", i, show(s, "מוסרין", 600))
a = json.load(open(C + "Kabbalah/Avodat HaKodesh (Ibn Gabbai).json", encoding="utf-8"))["text"][""]
print("AH parts", len(a), [len(x) for x in a])
for pi, part in enumerate(a):
    for ci, ch in enumerate(part):
        s = flat(ch)
        if "ראיתי לאחרונים מחכמי" in s:
            print("AH part", pi + 1, "ch", ci + 1, show(s, "ראיתי לאחרונים", 50))
pr = json.load(open(C + "Kabbalah/Pardes Rimmonim.json", encoding="utf-8"))["text"]
print(type(pr), list(pr.keys())[:3] if isinstance(pr, dict) else len(pr))
prl = pr if isinstance(pr, list) else list(pr.values())
if len(prl) < 5:
    prl = prl[-1]
g4 = prl[3]
print("Pardes gate4 chapters", len(g4))
for ci, ch in enumerate(g4):
    s = flat(ch)
    for w in ["מאציל ונאצל", "עלה ועלול", "עגולים", "במדרגה"]:
        if w in s:
            print("  ch", ci + 1, w, ":", show(s, w, 150))
