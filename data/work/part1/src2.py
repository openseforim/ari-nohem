"""Second round of source searches for the notes that said 'not checked'.  py -3.13 data/work/part1/src2.py"""
import json
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
C = Path(__file__).resolve().parents[4] / "corpora" / "sefaria"


def plain(s):
    s = re.sub(r"<[^>]+>|&[a-z]+;", " ", s)
    s = re.sub("[־׀׃]", " ", s)
    s = re.sub("[֑-ׇ]", "", s)
    return re.sub(r"\s+", " ", s).strip()


def walk(x, p):
    if isinstance(x, str):
        yield p, x
    elif isinstance(x, list):
        for i, y in enumerate(x):
            yield from walk(y, p + [i + 1])
    else:
        for k, y in x.items():
            yield from walk(y, p + [k])


def find(f, pats, n=300, maxhits=3):
    d = json.load(open(C / f, encoding="utf-8"))["text"]
    for pat in pats:
        h = 0
        for p, s in walk(d, []):
            t = plain(s)
            m = re.search(pat, t)
            if m:
                print("##", f.split("/")[-1], pat, p, "\n", t[max(0, m.start() - 100):m.start() + n], "\n")
                h += 1
                if h >= maxhits:
                    break
        if not h:
            print("## NO HIT", f, pat, "\n")


A = "Kabbalah/Avodat HaKodesh (Ibn Gabbai).json"
d = json.load(open(C / A, encoding="utf-8"))["text"]
print("Avodat ha-Kodesh keys:", list(d.keys()) if isinstance(d, dict) else len(d))
find(A, ["קבלת אבות|מקובל מאבותיו|קבל מאבותיו|קבלה מאבותיו", "אפי?לו רגע", "רזיאל|יופיאל|רבו של שם|רבו של אדם"], 380, 3)
H = "Jewish Thought/Duties of the Heart.json"
find(H, ["השו?ואת הלב|שישתוה|שוים בי?יחוד|הלב והלשון", "אחד המנוי|אחד המספר|האחד העובר", "גדר הי?יחוד"], 380, 2)
