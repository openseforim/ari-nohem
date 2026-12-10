"""Update README.md, BACKGROUND.md and scripts/config.py for the apparatus (run once)."""
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parents[3]


def sub(path, old, new):
    t = path.read_text(encoding="utf-8")
    assert old in t, (path.name, old[:50])
    path.write_text(t.replace(old, new, 1), encoding="utf-8")


r = ROOT / "README.md"
t = r.read_text(encoding="utf-8")
a = t.index("Not translated: the notes of the edition")
b = t.index("\n\n", a)
new = """The apparatus of the 1840 edition is translated too (10-Dec-2026), so the whole book is in the reader:

| Part | Content | Printed pages | Files | Rows |
|---|---|---|---|---|
| 34 | The editor's preface (Fürst; with his Hebrew version of Zunz and 27 printed footnotes) | III–XVI | p009–p022 | 52 |
| 35 | Introduction by an anonymous man | XVII–XX | p023–p026 | 37 |
| 36 | The key: summaries of the chapters | XXIII–XXXII | p029–p038 | 198 |
| 37 | Notes and additions (the keyed notes) | 81–91 | p119–p129 | 136 |
| 38 | Notes and additions: the closing essay | 91–97 | p129–p135 | 80 |

- The parts have the numbers 34–38 so that the addresses of parts 1–33 do not change. The order in the book is:
  34, 35, part 1 (the author's preface), 36, parts 2–33, 37, 38.
- The printed footnotes of the editor's preface start from 1 on each page; the reader numbers them 1–27 through the
  part (`FN_SEQ` in `scripts/config.py`).
- A keyed note starts with the page and the line of the text and the words it is on. `scripts/note_links.py` finds
  the row of the text for each key and writes `data/en/part-37.links.json`; the builder makes the key a link and
  puts "[note of the 1840 edition]" at the row of the text. Two links are set by hand (a misprinted key, and a
  note without words of the text).
- These pages were not compared with another edition: the Jerusalem 1929 edition does not have them.
- Work files of this round: `data/work/part4/` (`merge4.py` joins the ten units; brief: `scripts/BRIEF-APPARATUS.md`)."""
r.write_text(t[:a] + new + t[b:], encoding="utf-8")

sub(ROOT / "BACKGROUND.md", "chapter summaries and from the studies; the chapters after the first are not yet translated here.",
    "chapter summaries and from the studies.")
c = ROOT / "scripts" / "config.py"
sub(c, "<li><b>Rows:</b> one row for each printed sentence.",
    "<li><b>The apparatus of the edition</b> (the last five parts): the editor's preface, the anonymous introduction, "
    "the key and the notes. Each keyed note has a link to the row of the text that it is on, and that row has a "
    "link to the note. The footnotes of the editor's preface are numbered through the part. These pages are not in "
    "the 1929 edition, so they were not compared.</li>\n<li><b>Rows:</b> one row for each printed sentence.")
print("ok")
