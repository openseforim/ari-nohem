"""Connect the keyed notes of the edition (part 37) to the rows of the text.

  py -3.13 -I scripts/note_links.py        (after a build; then build again)

Each keyed note starts '[p. N, line M] "lemma"'. This finds, in the built pages of parts 2-33, the row of printed
page N (or the page after it) that holds most words of the Hebrew lemma, and writes data/en/part-37.links.json:
{"u6": {"href": "part-03.html#u12", "part": 3, "row": 12}}. build_site.py makes the key a link, and puts a mark
at the row of the text that leads to the note."""
import html
import json
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parents[1]
NOTES = 37
# set by hand: the print's key "41, 1" is a misprint for 44, 1; the note on p. 79, line 24 has no lemma
MANUAL = {"u57": (16, 14), "u73": (32, 10)}
ROW = re.compile(r'<div class="row[^"]*" id="u(\d+)" data-label="row \d+, pp?\. ([^"]+)">.*?<p class="he"[^>]*>(.*?)</p></div>', re.S)


def plain(t):
    t = html.unescape(re.sub(r"<[^>]+>", " ", t))
    return re.sub(r"[^א-ת ]", "", t.replace("־", " ")).split()


def rows(num):
    t = (ROOT / "docs" / f"part-{num:02d}.html").read_text(encoding="utf-8")
    return [(int(m.group(1)), m.group(2), plain(m.group(3))) for m in ROW.finditer(t)]


text = {n: rows(n) for n in range(2, 34)}
out, miss = {}, []
for u, label, he in rows(NOTES):
    en_key = None
t = (ROOT / "docs" / f"part-{NOTES:02d}.html").read_text(encoding="utf-8")
for m in re.finditer(r'<div class="row[^"]*" id="u(\d+)"[^>]*>.*?<p class="en">(.*?)</p><p class="he"[^>]*>(.*?)</p></div>', t, re.S):
    k = re.search(r"\[p\. (\d+), line (\d+)\]", re.sub(r"<[^>]+>", "", m.group(2)))
    if not k:
        continue
    page = int(k.group(1))
    he = plain(m.group(3))
    lemma = [w for w in he[2:14] if w != "וכו"]  # after the two numbers of the key (removed by plain: digits)
    lemma = [w for w in plain(m.group(3)) if w][:10]
    best = (0, None)
    for n, rs in text.items():
        for i, lab, words in rs:
            pages = [int(x) for x in re.findall(r"\d+", lab)] if re.fullmatch(r"[\d–]+", lab) else []
            if not pages or not (pages[0] - 1 <= page <= pages[-1] + 1):
                continue
            # the longest run of lemma words that stands in the row in order
            s = " ".join(words)
            run = max((j - a for a in range(len(lemma)) for j in range(a + 1, len(lemma) + 1)
                       if " ".join(lemma[a:j]) in s), default=0)
            if run > best[0]:
                best = (run, (n, i))
    if f"u{m.group(1)}" in MANUAL:
        best = (99, MANUAL[f"u{m.group(1)}"])
    if best[0] >= 2:
        n, i = best[1]
        out[f"u{m.group(1)}"] = {"href": f"part-{n:02d}.html#u{i}", "part": n, "row": i}
        print(f"u{m.group(1)}  p. {page}, line {k.group(2)}  ->  part {n} row {i}  ({best[0]} words)")
    else:
        miss.append((m.group(1), page, k.group(2)))
        print(f"u{m.group(1)}  p. {page}, line {k.group(2)}  ->  NOT FOUND ({best})")
(ROOT / "data" / "en" / f"part-{NOTES:02d}.links.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print(len(out), "linked;", len(miss), "not found")
