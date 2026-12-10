import json, re, sys
sys.stdout.reconfigure(encoding="utf-8")
def plain(s):
    s = re.sub(r"<[^>]+>|&[a-z]+;", " ", s)
    s = re.sub("[־׀׃]", " ", s)
    s = re.sub("[֑-ׇ]", "", s)
    return re.sub(r"\s+", " ", s).strip()
Z = json.load(open(r"C:/Users/ezrab/Ezra Brandt/Claude/judaica/corpora/sefaria/Kabbalah/Zohar.json", encoding="utf-8"))["text"]
for spec in sys.argv[1:]:
    k, a, b = spec.split(".")
    print("==", spec)
    print(plain(Z[k][int(a) - 1][int(b) - 1])[:1500])
