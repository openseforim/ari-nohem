import json, re, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
COR = Path(__file__).resolve().parents[4] / "corpora" / "sefaria"

def plain(s):
    s = re.sub(r"<[^>]+>|&[a-z]+;", " ", s)
    s = re.sub("[־׀׃]", " ", s)
    s = re.sub("[֑-ׇ]", "", s)
    return re.sub(r"\s+", " ", s).strip()

def walk(x, path=()):
    if isinstance(x, str):
        yield path, x
    elif isinstance(x, list):
        for i, y in enumerate(x):
            yield from walk(y, path + (i + 1,))
    elif isinstance(x, dict):
        for k, y in x.items():
            yield from walk(y, path + (k,))

def ctx(rel, pat, pre=None, w=160):
    d = json.loads((COR / rel).read_text(encoding="utf-8"))["text"]
    for p, s in walk(d):
        if pre and not ".".join(map(str, p)).startswith(pre):
            continue
        t = plain(s)
        for m in re.finditer(pat, t):
            print(rel, p, "::", t[max(0, m.start() - w): m.end() + w])
            print()

A = "Kabbalah/Avodat HaKodesh (Ibn Gabbai).json"
ctx(A, "רזיאל|יופיאל|קבלת אבות|מקובלת מאבותיו|בעל העקדה|בעל העקידה", None)
ctx(A, "עתיק יומין", None, 120)
ctx("Bavli/Bava Batra.json", "נפיש חיליה")
ctx("Bavli/Arakhin.json", "נפיש קליה")
ctx("Kabbalah/Pardes Rimmonim.json", "מוכרח|מוכרחות|הכרח", "1.1", 100) if False else None
ctx("Midrash Rabbah/Bereshit Rabbah.json", "נתעטף בה", None, 100)
ctx("Jewish Thought/Guide for the Perplexed.json", "עד שלא נברא העולם", None, 250)
