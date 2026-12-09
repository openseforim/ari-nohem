import sys
from pathlib import Path
p = Path(sys.argv[1]) / "scripts/config.py"
s = p.read_text(encoding="utf-8")
old_tail = '        _pages(39, 42) + ["p043-1"]),\n}'
assert s.count(old_tail) == 1
new = '''        _pages(39, 42) + ["p043-1"]),
    3: ("Chapter 2: Why the author kept away from the Kabbalah",
        "He is sixty-eight and has searched every science, and the books of the kabbalists never satisfied him; the "
        "answer that not every brain can bear this lore is refuted by reason and by experience: most kabbalists "
        "were no Talmudists, and apostates and Christians learned it",
        ["p043+1"] + _pages(44, 45)),
    4: ("Chapter 3: Joseph Karo could not learn the Kabbalah of the Ari",
        "From the letter of R. Shlomiel: Karo, who had a Maggid, fell asleep when the Ari taught him, so neither a "
        "weak mind nor an impure soul explains it; the books of the kabbalists helped the arguments of apostates",
        ["p046", "p047-5"]),
    5: ("Chapter 4: The names \\"wisdom\\", \\"Kabbalah\\" and \\"wisdom of truth\\" do not fit this lore",
        "Wisdom is knowledge from causes by inquiry, and Kabbalah is a tradition that is only believed, so the two "
        "names are opposites; the kabbalists themselves forbid reasoning in it",
        ["p047+5", "p048", "p049-5"]),
    6: ("Chapter 5: The lore has no definition, and the secrets of the Torah are not reached by the mind",
        "The claim that only kabbalists understand the Torah; all Israel holds that the Torah has more than the "
        "plain sense, but the fourth sense, the secret, can come only by prophecy",
        ["p049+5", "p050", "p051-4"]),
    7: ("Chapter 6: Knowledge of God comes only by inquiry, from the works to the cause",
        "Abraham came to know his Creator by inquiry (Maimonides, Arama), against Gabbai's claim of a tradition and "
        "angelic teachers; Deuteronomy 4:39, David's charge to Solomon, and the reproof of Job",
        ["p051+4"] + _pages(52, 53) + ["p054-2"]),
    8: ("Chapter 7: The unity of God is known by reason, and the sefirot multiply him",
        "The true unity is the rational one of Ḥovot ha-Levavot; the ten sefirot are an unproved multiplicity, and "
        "Cordovero proves the thing from itself; sayings such as \\"God puts on tefillin\\" can be explained without "
        "the Kabbalah",
        ["p054+2", "p055", "p056-6"]),
    9: ("Chapter 8: The reasons of the commandments",
        "The kabbalists claim that they alone know the true reasons; the sages forbade the search, Maimonides gave "
        "reasons for the common mind and claimed no secret, and Deuteronomy 30:11–14 asks only for what is near",
        ["p056+6", "p057", "p058-5"]),
    10: ("Chapter 9: The intentions of prayer",
         "Against the claim that only prayer directed to the sefirot is heard: the responsum of Rivash (\\"I pray with "
         "the mind of this child\\"), the Psalms, the differences between the prayer rites, and the parable of the "
         "boat and the rope",
         ["p058+5"] + _pages(59, 61) + ["p062-2"]),
    11: ("Chapter 10: The methods of the kabbalists prove nothing",
         "Appellations for the sefirot, gematria, initial letters and letter combinations can prove any falsehood, "
         "as the author showed in disputes with apostates; the end of Part One",
         ["p062+2"] + _pages(63, 64)),
}'''
s = s.replace(old_tail, new)
a = s.index("REST = ("); b = s.index("\n\n", a)
s = s[:a] + '''REST = ("Parts Two and Three: Chapters 11–31 and the closing of the letter (pp. 27–80), the notes of the edition "
        "(pp. 81–97), the editor's Hebrew introduction (pp. III–XX) and the summaries of the chapters "
        "(pp. XXIII–XXXII)")''' + s[b:]
old = '''<li><b>Not used as a source:</b> the edition of N. S. Libowitz (Jerusalem 1929), which has notes that may be in
copyright. The manuscripts were not compared.</li>'''
assert old in s
s = s.replace(old, '''<li><b>Compared:</b> the edition of N. S. Libowitz (Jerusalem 1929), made from a manuscript. Where it differs in
sense from the 1840 print, a ⚠ note gives its reading; the Hebrew column stays the 1840 text. Its own notes are not
reproduced. The manuscripts were not compared.</li>
<li><b>Rows:</b> one row for each printed sentence. In this print a sentence ends with a colon (:), and the full stop
works as a comma.</li>''')
p.write_text(s, encoding="utf-8")
