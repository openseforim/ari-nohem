import sys
from pathlib import Path
p = Path(sys.argv[1]) / "README.md"
L = p.read_text(encoding="utf-8").split("\n")
a = next(i for i, l in enumerate(L) if l.startswith("| 1. The author"))
b = next(i for i, l in enumerate(L) if l.startswith("Structure of the text"))
new = """| 1. The author's preface: to Joseph Ḥamiz | pp. XXI–XXII (files p027–p028) | 09-Dec-2026. 11 rows; 3 notes. |
| 2. Chapter 1 | pp. 1–5 | 09-Dec-2026. 33 rows; 21 notes. |
| 3. Chapter 2 | pp. 5–7 | 09-Dec-2026. 27 rows; 18 notes. |
| 4. Chapter 3 | pp. 8–9 | 09-Dec-2026. 14 rows; 8 notes. |
| 5. Chapter 4 | pp. 9–11 | 09-Dec-2026. 20 rows; 13 notes. |
| 6. Chapter 5 | pp. 11–13 | 09-Dec-2026. 14 rows; 14 notes. |
| 7. Chapter 6 | pp. 13–16 | 09-Dec-2026. 12 rows; 17 notes. |
| 8. Chapter 7 | pp. 16–18 | 09-Dec-2026. 18 rows; 20 notes. |
| 9. Chapter 8 | pp. 18–20 | 09-Dec-2026. 14 rows; 13 notes. |
| 10. Chapter 9 | pp. 20–24 | 09-Dec-2026. 36 rows; 21 notes. |
| 11. Chapter 10 (end of Part One) | pp. 24–26 | 09-Dec-2026. 25 rows; 22 notes. |

In all parts the Hebrew was checked against the scan line by line, and each reference in the English was compared
with the Sefaria text on disk (lists: `data/work/pilot/refs.txt`, `data/work/part1/refs*.txt`). A source that is not
on disk (the *Zohar*, *Sefer ha-Emunot*, *Ḥovot ha-Levavot*, *Akedat Yitsḥak*, *Tola'at Ya'akov*, Delmedigo) is
given as the author gives it, and the note says that it is not checked. Chapters 2–10 were done by five agents, each
with the brief `scripts/BRIEF.md`.

Not translated yet: Parts Two and Three, Chapters 11–31, and the closing of the letter (pp. 27–80, files
p065–p118); the notes of the edition, "by an anonymous man" (pp. 81–97, files p119–p135; they are keyed to page and
line); the editor's Hebrew introduction (pp. III–XX, files p009–p026); the summaries of the chapters (pp. XXIII–XXXII,
files p029–p038).
""".split("\n")
L[a:b] = new
s = "\n".join(L)
old = s[s.index("- **Compared edition:**"):s.index("- **Outside review:**")]
s = s.replace(old, """- **Compared edition:** N. S. Libowitz, Jerusalem 1929 (HebrewBooks 31447), made from a manuscript. The preface and
  Chapters 1–10 were compared with it (its pp. 1–32); its readings are in the notes. It has a summary line under
  each chapter heading, which the 1840 print lacks. The Hebrew column stays the 1840 text. Where the 1840 word is an
  error and the 1929 word is clear, the English follows 1929 and the note says so.
""")
old = s[s.index("- **Rows:**"):s.index("- **English:**")]
s = s.replace(old, """- **Rows:** one row for each printed sentence. In this print a sentence ends with a colon, and the full stop works
  as a comma; so a row ends at every colon, with no other break and no exception (`scripts/split_colons.py`). A
  printed line can be cut in two there. Some rows are therefore very short (the one word עכ"ל) and one has 209 words.
""")
p.write_text(s, encoding="utf-8")
