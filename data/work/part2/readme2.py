import sys
from pathlib import Path

p = Path(__file__).resolve().parents[3] / "README.md"
s = p.read_text(encoding="utf-8")


def rep(old, new):
    global s
    assert s.count(old) == 1, old[:50]
    s = s.replace(old, new)


rep("Site (not published yet): <https://openseforim.org/ari-nohem/>", "Site: <https://openseforim.org/ari-nohem/>")
rep("| 11. Chapter 10 (end of Part One) | pp. 24–26 | 09-Dec-2026. 25 rows; 22 notes. |\n",
    """| 11. Chapter 10 (end of Part One) | pp. 24–26 | 09-Dec-2026. 25 rows; 22 notes. |
| 12. Chapter 11 (start of Part Two) | pp. 27–30 | 10-Dec-2026. 22 rows; 17 notes. |
| 13. Chapter 12 | pp. 30–34 | 10-Dec-2026. 36 rows; 23 notes. |
| 14. Chapter 13 | pp. 35–38 | 10-Dec-2026. 35 rows; 22 notes; 1 note of the author. |
| 15. Chapter 14 | pp. 39–42 | 10-Dec-2026. 29 rows; 18 notes. |
| 16. Chapter 15 | pp. 42–45 | 10-Dec-2026. 20 rows; 12 notes. |
| 17. Chapter 16 | pp. 45–47 | 10-Dec-2026. 17 rows; 8 notes. |
| 18. Chapter 17 | pp. 47–49 | 10-Dec-2026. 18 rows; 13 notes. |
| 19. Chapter 18 | pp. 49–50 | 10-Dec-2026. 13 rows; 11 notes. |
| 20. Chapter 19 | pp. 51–53 | 10-Dec-2026. 30 rows; 13 notes. |
| 21. Chapter 20 | p. 54 | 10-Dec-2026. 7 rows; 1 note. |
| 22. Chapter 21 | pp. 55–56 | 10-Dec-2026. 12 rows; 12 notes. |
| 23. Chapter 22 | pp. 56–57 | 10-Dec-2026. 7 rows; 6 notes. |
| 24. Chapter 23 (end of Part Two) | pp. 58–61 | 10-Dec-2026. 39 rows; 17 notes. |
""")
rep("""with the Sefaria text on disk (lists: `data/work/pilot/refs.txt`, `data/work/part1/refs*.txt`). A source that is not
on disk (the *Zohar*, *Sefer ha-Emunot*, *Ḥovot ha-Levavot*, *Akedat Yitsḥak*, *Tola'at Ya'akov*, Delmedigo) is
given as the author gives it, and the note says that it is not checked. Chapters 2–10 were done by five agents, each
with the brief `scripts/BRIEF.md`.

Not translated yet: Parts Two and Three, Chapters 11–31, and the closing of the letter (pp. 27–80, files
p065–p118);""",
    """with the Sefaria text on disk (lists: `data/work/pilot/refs.txt`, `data/work/part1/refs*.txt`,
`data/work/part2/refs*.txt`). A source that is not on disk (*Sefer ha-Emunot*, *Beḥinat ha-Dat*, *Matsref
la-Ḥokhmah*, *Sefer Yuḥasin*, *Iggeret Ḥamudot*, the responsa of Solomon Luria, *Tola'at Ya'akov*) is given as the
author gives it, and the note says that it is not checked. The *Zohar* on disk has no leaf numbers: a passage of it
was found by its words, and a leaf number is the author's. Chapters 2–10 were done by five agents and Chapters 11–23
by nine, each with the brief `scripts/BRIEF.md`.

Chapter 13 has the one footnote of the author in these parts (p. 37, on the books that Pico della Mirandola saw in
Rome). The print marks it with `*)`; the reader gives it the number 1.

Not translated yet: Part Three, Chapters 24–31, and the closing of the letter (pp. 62–80, files
p100–p118);""")
rep("""The preface and
  Chapters 1–10 were compared with it (its pp. 1–32);""", """The preface and
  Chapters 1–23 were compared with it (its pp. 1–74);""")
p.write_text(s, encoding="utf-8")
print("ok")
