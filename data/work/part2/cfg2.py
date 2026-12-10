"""Add Parts 12-24 (Chapters 11-23) to scripts/config.py and the 'Part Two' block to part-12.en.txt."""
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
R = Path(__file__).resolve().parents[3]
p = R / "scripts" / "config.py"
s = p.read_text(encoding="utf-8")

NEW = '''    12: ("Chapter 11: The secrets of the Torah were never handed down",
         "The opening of Part Two. From Guide 1:71: the tradition of the secrets of the Torah broke off before the "
         "Talmud; Shem Tov ibn Shem Tov and Meir ibn Gabbai join the Oral Law and the secrets into one chain; "
         "Maimonides gave the chain of the Oral Law only, and Elijah del Medigo finds no Kabbalah in the Talmud",
         _pages(65, 67) + ["p068-4"]),
    13: ("Chapter 12: The Geonim, Saadiah and Maimonides did not know the Kabbalah, or rejected it",
         "Saadiah wrote against views like the sefirot and against transmigration, and Maimonides (Guide 1:61–62) "
         "against the working of divine names; the story that Maimonides repented at the end of his life, like "
         "the deathbed conversion made up for Aristotle, refutes itself",
         ["p068+4"] + _pages(69, 72)),
    14: ("Chapter 13: The rabbis after Maimonides did not hold the Kabbalah to be a tradition",
         "Transmigration is basic to the kabbalists, but Saadiah, Rashba, Rivash, R. Peretz ha-Kohen, R. Samson of "
         "Chinon, R. Nissim, Albo, Isserles and Solomon Luria rejected it or the Kabbalah itself; the author's "
         "note on the books of \\"Ezra\\" that Pico della Mirandola saw in Rome",
         _pages(73, 76)),
    15: ("Chapter 14: The kabbalists disagree with each other, so the Kabbalah is no tradition",
         "A received tradition has no disputes, but the kabbalists dispute on their basic points: Cordovero's "
         "Pardes on Ein Sof and Keter, on essence and vessels; Rivash, Iggeret Ḥamudot and Beḥinat ha-Dat; Fano "
         "and Sarug; the new gematriot that Delmedigo mocks",
         _pages(77, 79) + ["p080-1"]),
    16: ("Chapter 15: Not an oral tradition, but Greek philosophy in another dress",
         "Oral teaching may not be written, yet these books are printed and sold to all; their authors are "
         "unknown and new ones appear every day; the answer to Isaac de Lattes; Platonic ideas, taken up in Spain "
         "after Maimonides, were called the tradition of the prophets",
         ["p080+1"] + _pages(81, 82) + ["p083-1"]),
    17: ("Chapter 16: Sefer Yetsirah is not by Abraham or by R. Akiva, and is not kabbalistic",
         "No chief book of the Kabbalah has a certain author; Abraham would not have written secrets down; Judah "
         "Halevi, Moscato and Ibn Ezra read Sefer Yetsirah as natural science",
         ["p083+1", "p084", "p085-4"]),
    18: ("Chapter 17: The Zohar is a recent book",
         "The Zohar is about 350 years old; the author honours R. Simeon bar Yoḥai and the book itself; oral "
         "teaching could not be written, R. Simeon could not write it in the cave, and his sayings in the Talmud "
         "show no trace of the Kabbalah",
         ["p085+4", "p086", "p087-5"]),
    19: ("Chapter 18: The halakhah does not follow R. Simeon bar Yoḥai",
         "Del Medigo's argument in Beḥinat ha-Dat; the answers of the author's son-in-law Jacob Levi and of "
         "Yashar of Candia are rejected; a later author, not at home in the Gemara, put the book under the name of "
         "a famous Tanna",
         ["p087+5", "p088"]),
    20: ("Chapter 19: The Zohar against the halakhah",
         "More answers of the son-in-law; Basola on the intentions of the shofar, Zacuto, and Solomon Luria's "
         "responsum 98, that the Zohar is not followed against the Talmud and custom; the answer that rejected "
         "rulings served to subdue the husks",
         _pages(89, 91)),
    21: ("Chapter 20: The Zohar's errors in law and in astronomy",
         "Against Zacuto and Ibn Yaḥya, the Zohar cannot decide between the decisors; with Del Medigo, its errors: "
         "slaves and the yoke of heaven, the eclipse of the moon, the seven lands inside the earth; those who deny "
         "that R. Simeon wrote it honour him more",
         _pages(92, 92)),
    22: ("Chapter 21: The Zohar was not written by R. Simeon bar Yoḥai or in his days",
         "Against the approbations printed with the Mantua Tikkunei Zohar: the secrets of the Torah would not "
         "have been written, R. Simeon would not praise himself so, and Amoraim and late prayer customs are in "
         "the book",
         ["p093", "p094-3"]),
    23: ("Chapter 22: The Aramaic of the Zohar shows a late author",
         "Ancient sages would have written such secrets in Hebrew; a late writer used Aramaic for weight, and "
         "made the book attractive with easy plain senses, travel stories and miracle tales; the author praises "
         "its style",
         ["p094+3", "p095"]),
    24: ("Chapter 23: Who wrote the Zohar, and when it appeared",
         "Isaac of Acre's inquiry, from Sefer Yuḥasin: Moses de León's oath, his widow's statement, and the test "
         "of the quire; the new Zohar material from Salonika and the forged Sefer ha-Yashar; the end of Part Two",
         _pages(96, 99)),
}
'''
anchor = '''         ["p062+2"] + _pages(63, 64)),
}
'''
assert s.count(anchor) == 1
s = s.replace(anchor, '''         ["p062+2"] + _pages(63, 64)),
''' + NEW)

old_rest = s[s.index("REST = ("):s.index("# Page files are the images")]
s = s.replace(old_rest, '''REST = ("Part Three: Chapters 24–31 and the closing of the letter (pp. 62–80), the notes of the edition "
        "(pp. 81–97), the editor's Hebrew introduction (pp. III–XX) and the summaries of the chapters "
        "(pp. XXIII–XXXII)")

''')
i = s.index('"status_label": ')
j = s.index("\n", i)
print("old:", s[i:j])
s = s[:i] + '"status_label": "In progress · Parts One and Two, Chapters 1–23 of 31",' + s[j:]
p.write_text(s, encoding="utf-8")

e = R / "data" / "en" / "part-12.en.txt"
t = e.read_text(encoding="utf-8")
if not t.startswith("Part Two"):
    e.write_text("Part Two\n\n" + t, encoding="utf-8")
print("ok")
