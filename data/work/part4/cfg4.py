"""Add parts 34-38 to scripts/config.py and the footnote option to scripts/build_site.py (run once)."""
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parents[3]
cfg = ROOT / "scripts" / "config.py"
s = cfg.read_text(encoding="utf-8")
old_rest = s[s.index("REST = ("):s.index("\n", s.index("the chapters (pp. XXIII–XXXII)\")")) + 1]
s = s.replace(old_rest, "REST = None\n"
              "# parts whose printed footnotes are numbered from 1 on each page: the reader numbers them through the part\n"
              "FN_SEQ = {34}\n")
anchor = '         ["p118+3"]),\n}'
assert anchor in s
P = lambda a, b: ", ".join(f'"p{k:03d}"' for k in range(a, b + 1))
new = f'''         ["p118+3"]),
    34: ("The editor's preface",
         "The apparatus of the 1840 edition starts here. Julius Fürst tells how he got the copy and why he prints "
         "it; then, in Hebrew, Zunz's account of the rise of the Kabbalah and of its forged books, with long notes; "
         "signed in Leipzig, 4 Tishri 5600 (pp. III–XVI)",
         [{P(9, 22)}]),
    35: ("Introduction by an anonymous man",
         "The second introduction of the edition, signed only \\"an anonymous man\\": Modena as the first to write "
         "against the Kabbalah, the late date of its books, and the harm that came from the *Zohar* (pp. XVII–XX)",
         [{P(23, 26)}]),
    36: ("The key: summaries of the chapters",
         "\\"A key to find the intent and the matter of each chapter of this book\\": a foreword and a summary of "
         "each of the 31 chapters (pp. XXIII–XXXII)",
         [{P(29, 38)}]),
    37: ("Notes and additions",
         "The notes of the edition, each on a page and a line of the text: Ḥamiz, Maimonides and his critics, the "
         "likeness to Plato, the tsimtsum, passages of the *Zohar* that Christians used, and the story of the "
         "jeweller and the priest (pp. 81–91)",
         [{P(119, 128)}, "p129-10"]),
    38: ("Notes and additions: the closing essay",
         "The last note, an essay: the Kabbalah since the Ari is an invention, its parables lead to error, its "
         "masters disagree, many of its books are forged, and Shabbetai Tsevi came out of it; signed \\"an "
         "anonymous man\\" (pp. 91–97)",
         ["p129+10", {P(130, 135)}]),
}}'''
s = s.replace(anchor, new)
s = s.replace('"status_label": "Complete · the preface, 31 chapters and the closing of the letter"',
              '"status_label": "Complete · the whole edition of 1840: the text, the introductions, the key and the notes"')
cfg.write_text(s, encoding="utf-8")

b = ROOT / "scripts" / "build_site.py"
t = b.read_text(encoding="utf-8")
t = t.replace("def parse_pages(stems):", "def parse_pages(stems, seq=False):")
old = "                nonlocal_seq[0] = int(m.group(1)); local"
assert old in t
t = t.replace(old, "                # seq: the print numbers the notes from 1 on each page; number them through the part\n"
                   "                nonlocal_seq[0] = nonlocal_seq[0] + 1 if seq else int(m.group(1)); local")
t = t.replace("    units, notes = parse_pages(stems)\n    en = read_blocks",
              "    units, notes = parse_pages(stems, num in getattr(C, \"FN_SEQ\", ()))\n    en = read_blocks")
b.write_text(t, encoding="utf-8")
gi = ROOT / ".gitignore"
gi.write_text(gi.read_text(encoding="utf-8") + "data/work/part4/**/*.png\ndata/work/part4/*.png\n", encoding="utf-8")
print("ok")
