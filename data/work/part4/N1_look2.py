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
p2 = g["Part 2"][""]
print("II ch22 has rule:", "מרכז הארץ" in flat(p2[21]), "| II 22 end:", flat(p2[21])[-400:])
p1 = g["Part 1"][""]
s = flat(p1[70])
print("I 71:", show(s, "קליפ", 500))
pr = json.load(open(C + "Kabbalah/Pardes Rimmonim.json", encoding="utf-8"))["text"]
print(list(pr.keys()))
for k, v in pr.items():
    if isinstance(v, list) and len(v) > 5:
        g4 = v[3]
        for ci, ch in enumerate(g4):
            s = flat(ch)
            for w in ["מאציל ונאצל", "עלה ועלול", "עילה ועלול", "העגולים", "במדרגה"]:
                if w in s:
                    print(k, "gate 4 ch", ci + 1, w, ":", show(s, w, 150))
tz = json.load(open(C + "Kabbalah/Tikkunei Zohar.json", encoding="utf-8"))["text"]
s = flat(tz)
for w in ["אורח רמז", "עסקין ישראל בחכמת הקבלה", "בחכמת הקבלה", "אילנא דחיי ועסקין", "אתעבידו מיין"]:
    print("TZ", w, ":", show(s, w, 200))
z = json.load(open(C + "Kabbalah/Zohar.json", encoding="utf-8"))["text"]
s = flat(z.get("Ki Teitzei", ""))
for w in ["תבן", "קלין וחמירין", "קל וחומר"]:
    print("Zohar KT", w, ":", show(s, w, 200))
s = flat(z.get("Idra Rabba", ""))
print("Idra:", show(s, "פסל ומסכה", 250))
