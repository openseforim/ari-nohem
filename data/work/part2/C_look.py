import json, re, sys
sys.stdout.reconfigure(encoding="utf-8")
COR = "C:/Users/ezrab/Ezra Brandt/Claude/judaica/corpora/sefaria/"


def plain(s):
    s = re.sub(r"<[^>]+>|&[a-z]+;", " ", s)
    s = re.sub("[\u0591-\u05C7]", "", s)
    return re.sub(r"\s+", " ", s)


def flat(t):
    if isinstance(t, str):
        return t
    if isinstance(t, list):
        return " ".join(flat(x) for x in t)
    if isinstance(t, dict):
        return " ".join(flat(x) for x in t.values())
    return ""


def show(path, keys, words, w=300):
    t = json.load(open(COR + path, encoding="utf-8"))["text"]
    for k in keys:
        t = t[k]
    txt = plain(flat(t))
    for wd in words:
        for m in re.finditer(wd, txt):
            print("--", path, keys, wd, ":", txt[max(0, m.start() - w): m.end() + w])
            print()


show("Responsa/Teshuvot HaRivash.json", [156], ["יזיק", "שהיו אנשים", "עניני הקבלה"], 200)
ik = json.load(open(COR + "Jewish Thought/Sefer HaIkkarim.json", encoding="utf-8"))["text"]["Maamar 4"]
print(len(ik))
show("Jewish Thought/Sefer HaIkkarim.json", ["Maamar 4"], ["הגלגול"], 250)
