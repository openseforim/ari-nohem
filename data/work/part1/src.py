import json, sys, re
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
C = Path(sys.argv[1]).resolve().parent / "corpora" / "sefaria"
sys.path.insert(0, "scripts")
def plain(s):
    s = re.sub(r"<[^>]+>|&[a-z]+;", " ", s); s = re.sub("[־׀׃]", " ", s); s = re.sub("[֑-ׇ]", "", s)
    return re.sub(r"\s+", " ", s).strip()
def get(f, *path):
    x = json.load(open(C / f, encoding="utf-8"))["text"]
    for k in path: x = x[k] if isinstance(k, str) else x[k - 1]
    return x
def show(label, x, n=900):
    if isinstance(x, list): x = " ".join(map(str, x))
    print("##", label, "\n", plain(x)[:n], "\n")
Z = "Kabbalah/Zohar.json"
show("Zohar Yitro 24.2-3", get(Z, "Yitro", 24)[1:3])
show("Zohar Behaalotekha 12.3-4", get(Z, "Beha'alotcha", 12)[2:4], 1300)
# search helper
def find(f, pats, n=260, maxhits=4):
    d = json.load(open(C / f, encoding="utf-8"))["text"]
    def walk(x, p):
        if isinstance(x, str): yield p, x
        elif isinstance(x, list):
            for i, y in enumerate(x): yield from walk(y, p + [i + 1])
        else:
            for k, y in x.items(): yield from walk(y, p + [k])
    for pat in pats:
        h = 0
        for p, s in walk(d, []):
            t = plain(s); m = re.search(pat, t)
            if m:
                print("##", f.split("/")[-1], pat, p, "\n", t[max(0, m.start() - 80):m.start() + n], "\n"); h += 1
                if h >= maxhits: break
        if not h: print("## NO HIT", f, pat, "\n")
find(Z, ["גופא דאורייתא", "חמרא לא יתיב אלא בקנקן"], 400, 2)
find("Tanakh commentary/Ramban on Genesis.json", ["שמותיו של הק", "אולת"], 300, 2)
find("Jewish Thought/Akeidat Yitzchak.json", ["בן שלש שנים הכיר", "משוטט בדעתו|שוטט בדעתו"], 300, 2)
find("Kabbalah/Avodat HaKodesh (Ibn Gabbai).json", ["רזיאל", "יופיאל"], 300, 3)
find("Jewish Thought/Duties of the Heart.json", ["האחד האמת", "יחוד האל בלב שלם|היחוד בלב שלם|גדר היחוד"], 350, 2)
find("Kabbalah/Tikkunei Zohar.json", ["אמוראים", "תנאים"], 250, 2)
find("Kabbalah/Recanati on the Torah.json", ["שמותיו של הק"], 250, 1)
