"""Part Three: join the boundary pages, add Parts 25-33 to scripts/config.py, check for stray letters."""
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
R = Path(__file__).resolve().parents[3]
W = R / "data" / "work" / "part3"
HE = R / "data" / "he"

for stem, a, b in [("p105", "B", "C"), ("p108", "C", "D"), ("p112", "D", "E"), ("p116", "E", "F")]:
    ta = (W / f"{stem}.{a}.txt").read_text(encoding="utf-8").rstrip("\n")
    tb = (W / f"{stem}.{b}.txt").read_text(encoding="utf-8").strip("\n")
    assert ta.startswith("@"), stem
    assert tb.startswith("#"), (stem, tb[:20])
    assert ta.endswith(":"), (stem, ta[-20:])
    (HE / f"{stem}.txt").write_text(ta + "\n\n" + tb + "\n", encoding="utf-8")
    print(stem, len(ta.splitlines()), "+", len(tb.splitlines()), "lines")

cut = {}
for i in range(100, 119):
    stem = f"p{i:03d}"
    txt = (HE / f"{stem}.txt").read_text(encoding="utf-8")
    bad = re.findall(r"[A-Za-z֐-׏]+", "\n".join(l for l in txt.splitlines() if not l.startswith("@")))
    if bad:
        print(stem, "stray letters or points:", bad[:8])
    lines = txt.splitlines()
    if lines and lines[0].startswith("@"):
        lines = lines[1:]
    br = [k for k, l in enumerate(lines) if not l.strip() and any(x.strip() for x in lines[:k])]
    for k, l in enumerate(lines):
        if l.startswith("#"):
            n = sum(1 for x in br if x < k)
            cut[(stem, l[2:])] = n
            print(stem, "heading", l, "| breaks before it:", n, "| total breaks:", len(br))


def c(stem, word):
    n = [v for (s, h), v in cut.items() if s == stem and word in h]
    assert len(n) == 1 and n[0] > 0, (stem, word, n)
    return n[0]


k105, k108, k110, k112 = c("p105", "ששה"), c("p108", "שבעה"), c("p110", "שמנה"), c("p112", "תשעה")
k114, k116, k118 = c("p114", "שלשים"), c("p116", "האחרון"), c("p118", "חתימת")

NEW = f'''    25: ("Chapter 24: Divine names work no wonders",
         "The opening of Part Three. Maimonides (Guide 1:61) against the writers of amulets; the \\"tested and "
         "tried\\" books of charms never worked for the author or his friends; Moses, and Hananiah, Mishael and "
         "Azariah, got their miracles by prayer and not by names",
         _pages(100, 101)),
    26: ("Chapter 25: The wonder-tales about the Ari, and the testimony against them",
         "The miracle stories about Luria and Vital that Delmedigo collected; against them, what the author saw "
         "and heard himself: the outcry at a deathbed, Abulafia's denial, Luria's life as a merchant, and what the "
         "disciples of Vital and Sarug said in Venice",
         _pages(102, 104) + ["p105-{k105}"]),
    27: ("Chapter 26: The piety of the kabbalists proves nothing",
         "Simple believers are the most careful in every religion, and many kabbalists are proud: the Zohar's "
         "praise of R. Simeon bar Yoḥai, the claims of the Ari, the attacks on Maimonides and Abravanel, and "
         "Sarug at a circumcision feast",
         ["p105+{k105}"] + _pages(106, 107) + ["p108-{k108}"]),
    28: ("Chapter 27: The ten sefirot against the unity of God",
         "Maimonides, Albo and Ma'arekhet ha-Elohut remove all positive attributes from God, and the kabbalists "
         "put ten in him; Rivash: the Christians believe in the Trinity and the kabbalists in the tenfoldness; "
         "creation from nothing, at once, is the greater glory",
         ["p108+{k108}", "p109", "p110-{k110}"]),
    29: ("Chapter 28: An error in this lore is not forgiven",
         "Against the claim of the Bahir, the Zohar and Cordovero that one who errs in this lore is forgiven or "
         "even rewarded; in faith a hair's breadth of error is fatal; by Maimonides and by the conditions of the "
         "author's son-in-law, almost nobody is fit for it",
         ["p110+{k110}", "p111", "p112-{k112}"]),
    30: ("Chapter 29: Printing spread the Kabbalah",
         "In manuscript few could study it; the printing of the Zohar let any buyer study it, and error grew; "
         "Isserles, the rabbis for and against the printing, and the Messiah who did not come after the Zohar was "
         "printed",
         ["p112+{k112}", "p113", "p114-{k114}"]),
    31: ("Chapter 30: The sefirot, prayer, and the need on high",
         "Whether the sefirot are essence or vessels, each answer makes God many or bodily, or like the Trinity; "
         "against prayer to single sefirot (Del Medigo, Isserles) and the doctrine that worship below is a need "
         "on high",
         ["p114+{k114}", "p115", "p116-{k116}"]),
    32: ("Chapter 31: Pico, Reuchlin and the Christian use of the Kabbalah",
         "The last chapter, which the author nearly left out: Pico della Mirandola's theses and the later "
         "Christian authors who found supports for their faith in the Kabbalah and its terms; the end of Part Three",
         ["p116+{k116}", "p117", "p118-{k118}"]),
    33: ("The closing of the letter",
         "To Ḥamiz: do not answer and do not try to change my mind; the true tradition is that of Avot 1:1; the "
         "author asks pardon of any author he offended; dated Kislev 5399",
         ["p118+{k118}"]),
}}
'''
p = R / "scripts" / "config.py"
s = p.read_text(encoding="utf-8")
anchor = '''         _pages(96, 99)),
}
'''
assert s.count(anchor) == 1
s = s.replace(anchor, "         _pages(96, 99)),\n" + NEW)
old_rest = s[s.index("REST = ("):s.index("# Page files are the images")]
s = s.replace(old_rest, '''REST = ("The notes of the edition (pp. 81–97), the editor's Hebrew introduction (pp. III–XX) and the summaries of "
        "the chapters (pp. XXIII–XXXII)")

''')
i = s.index('"status_label": ')
j = s.index("\n", i)
s = s[:i] + '"status_label": "Complete · the author\'s text: preface, 31 chapters and the closing",' + s[j:]
p.write_text(s, encoding="utf-8")
print("config ok")
