import sys
from pathlib import Path

R = Path(__file__).resolve().parents[3]
p = R / "README.md"
s = p.read_text(encoding="utf-8")


def rep(old, new):
    global s
    assert s.count(old) == 1, old[:50]
    s = s.replace(old, new)


rep("| 24. Chapter 23 (end of Part Two) | pp. 58–61 | 10-Dec-2026. 39 rows; 17 notes. |\n",
    """| 24. Chapter 23 (end of Part Two) | pp. 58–61 | 10-Dec-2026. 39 rows; 17 notes. |
| 25. Chapter 24 (start of Part Three) | pp. 62–63 | 10-Dec-2026. 14 rows; 12 notes. |
| 26. Chapter 25 | pp. 64–67 | 10-Dec-2026. 33 rows; 23 notes. |
| 27. Chapter 26 | pp. 67–70 | 10-Dec-2026. 34 rows; 18 notes. |
| 28. Chapter 27 | pp. 70–72 | 10-Dec-2026. 20 rows; 10 notes. |
| 29. Chapter 28 | pp. 72–74 | 10-Dec-2026. 20 rows; 8 notes. |
| 30. Chapter 29 | pp. 74–76 | 10-Dec-2026. 19 rows; 10 notes. |
| 31. Chapter 30 | pp. 76–78 | 10-Dec-2026. 22 rows; 11 notes. |
| 32. Chapter 31, "the last chapter" (end of Part Three) | pp. 78–80 | 10-Dec-2026. 14 rows; 13 notes. |
| 33. The closing of the letter | p. 80 | 10-Dec-2026. 8 rows; 7 notes. |
""")
rep("`data/work/part2/refs*.txt`)", "`data/work/part2/refs*.txt`, `data/work/part3/refs*.txt`)")
rep("Chapters 2–10 were done by five agents and Chapters 11–23\nby nine,",
    "Chapters 2–10 were done by five agents, Chapters 11–23\nby nine and Chapters 24–31 with the closing by six,")
a = s.index("Not translated yet: Part Three")
b = s.index("the notes of the edition, \"by an anonymous man\"")
s = s[:a] + ("The author's text is complete: the preface, the 31 chapters and the closing of the letter. The print dates "
             "the\ncompletion to Kislev 5399 (November–December 1638) and has no signature.\n\nNot translated: ") + s[b:]
rep("Chapters 1–23 were compared with it (its pp. 1–74);", "all 31 chapters and the closing were compared with it (its pp. 1–98);")
p.write_text(s, encoding="utf-8")

c = R.parent / "openseforim-candidates" / "candidates" / "modena-ari-nohem.md"
t = c.read_text(encoding="utf-8")
old = "**Part Two, 10-Dec-2026.**"
assert t.count(old) == 1
t = t.replace(old, "**Part Three, 10-Dec-2026.** Chapters 24–31 and the closing of the letter (pp. 62–80) are published: 9 parts, "
              "184 rows. The author's text is complete (33 parts: the preface, 31 chapters, the closing). Not translated: "
              "the notes of the edition (pp. 81–97), Fürst's Hebrew introduction (pp. III–XX) and the chapter summaries "
              "(pp. XXIII–XXXII).\n\n" + old)
t = t.replace(" Parts One and Two (the preface and Chapters 1–23) are complete. Next: Part Three, Chapters 24–31 and the "
              "closing of the letter (pp. 62–80).", "")
c.write_text(t, encoding="utf-8")
print("ok", "status:", [l for l in t.splitlines() if l.startswith("status:")])
