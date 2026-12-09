import re, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parents[3]

# Hebrew: remove the full-stop row break in p052
p = ROOT / "data" / "he" / "p052.txt"
t = p.read_text(encoding="utf-8")
a = "אלקים אחרים. אבל הוא החל וכו'.\n\nאמנם החכם בעיניו הגבאי בעבודתו"
assert t.count(a) == 1
p.write_text(t.replace(a, "אלקים אחרים. אבל הוא החל וכו'. אמנם החכם בעיניו הגבאי בעבודתו"), encoding="utf-8")

JOIN = {"07": ["but he began etc.\n\nBut he who is wise"]}
BREAKS = {
    "07": ["and not the dreams of Gabbai.",
           "[Midrash Tehillim 16:6; compare Genesis Rabbah 61:1]. Thus far.",
           "like this author."],
    "08": ["it is not fit to be called wisdom.",
           "in the Gate of Unity.",
           "this one is obliged to believe.",
           "channels and lights?",
           "in Part 3, chapter 10.",
           "his greatness and his glory.",
           "he watches over kinds and species?",
           "as they wrote:",
           "before the men of the Torah."],
}
for part in ("07", "08"):
    f = ROOT / "data" / "en" / f"part-{part}.en.txt"
    en = f.read_text(encoding="utf-8")
    for j in JOIN.get(part, []):
        assert en.count(j) == 1, j
        en = en.replace(j, j.replace("\n\n", " "))
    for b in BREAKS[part]:
        assert en.count(b + " ") == 1, b
        en = en.replace(b + " ", b + "\n\n")
    f.write_text(en, encoding="utf-8")
    blocks = [x for x in re.split(r"\n\s*\n", en.strip()) if x.strip()]
    calls = [int(x) for x in re.findall(r"⚠(\d+)", en)]
    print(part, "blocks", len(blocks), "calls in order", calls == list(range(1, len(calls) + 1)), len(calls))
    for i, x in enumerate(blocks, 1):
        print("  ", i, "…", x[-70:].replace("\n", " "))
