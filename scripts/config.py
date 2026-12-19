"""Settings of the Ari Nohem reader, used by build_site.py and make_scans.py."""

SHORT = "Modena, Ari Nohem"
TITLE_HE = "ארי נוהם"
TITLE_HTML = "Leone Modena, <i>Ari Nohem</i>"
SUBTITLE = "The Roaring Lion (1639): a rabbi's case against the Kabbalah and the antiquity of the Zohar, with an English translation"
EDITION = "ed. J. Fürst, Leipzig 1840"
SCAN_NAME = "the scan of the National Library of Israel"
NOTES_HEAD = ""
REST = None
# parts whose printed footnotes are numbered from 1 on each page: the reader numbers them through the part
FN_SEQ = {34}

# Page files are the images of the National Library of Israel copy, in the order of its viewer (140 images):
# p007 Hebrew title; p009-p038 = pp. III-XXXII (roman page = file number - 6); p039-p135 = pp. 1-97 (page = file - 38).
# Modena's text is pp. 1-80 (p039-p118): Part One chs. 1-10 (to p. 26), Part Two chs. 11-23 (to p. 61), Part Three
# chs. 24-31 and the closing of the letter (pp. 62-80). Pp. 81-97 (p119-p135) are the notes of the edition.
PAGES_DIR = "data/pages"
NLI = "https://www.nli.org.il/en/books/NNL_ALEPH990019885000205171/NLI"


def scan_url(stem):
    """The library's viewer has no address for a single page: the link opens the book."""
    return NLI


def _pages(a, b):
    return [f"p{i:03d}" for i in range(a, b + 1)]


# number: (title, subtitle, page files). 'p043-1' = the page up to its 1st paragraph break; 'p043+1' = from it.
PARTS = {
    1: ("The author's preface: to Joseph Ḥamiz",
        "The dedication to his disciple, the physician Joseph Ḥamiz, who has taken up the Kabbalah; how the two "
        "of them dispute each time the Zohar is named",
        _pages(27, 28)),
    2: ("Chapter 1: What the kabbalists say of those who are not kabbalists",
        "The same dispute with his son-in-law Jacob Levi; Cordovero and Meir ibn Gabbai on one who does not know "
        "the sefirot; the attacks of Shem Tov and of the author of Iggeret Ḥamudot on Maimonides and Abravanel; "
        "why the author now writes his proofs down",
        _pages(39, 42) + ["p043-1"]),
    3: ("Chapter 2: Why the author kept away from the Kabbalah",
        "He is sixty-eight and has searched every science, and the books of the kabbalists never satisfied him; the "
        "answer that not every brain can bear this lore is refuted by reason and by experience: most kabbalists "
        "were no Talmudists, and apostates and Christians learned it",
        ["p043+1"] + _pages(44, 45)),
    4: ("Chapter 3: Joseph Karo could not learn the Kabbalah of the Ari",
        "From the letter of R. Shlomiel: Karo, who had a Maggid, fell asleep when the Ari taught him, so neither a "
        "weak mind nor an impure soul explains it; the books of the kabbalists helped the arguments of apostates",
        ["p046", "p047-5"]),
    5: ("Chapter 4: The names \"wisdom\", \"Kabbalah\" and \"wisdom of truth\" do not fit this lore",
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
        "Cordovero proves the thing from itself; sayings such as \"God puts on tefillin\" can be explained without "
        "the Kabbalah",
        ["p054+2", "p055", "p056-6"]),
    9: ("Chapter 8: The reasons of the commandments",
        "The kabbalists claim that they alone know the true reasons; the sages forbade the search, Maimonides gave "
        "reasons for the common mind and claimed no secret, and Deuteronomy 30:11–14 asks only for what is near",
        ["p056+6", "p057", "p058-5"]),
    10: ("Chapter 9: The intentions of prayer",
         "Against the claim that only prayer directed to the sefirot is heard: the responsum of Rivash (\"I pray with "
         "the mind of this child\"), the Psalms, the differences between the prayer rites, and the parable of the "
         "boat and the rope",
         ["p058+5"] + _pages(59, 61) + ["p062-2"]),
    11: ("Chapter 10: The methods of the kabbalists prove nothing",
         "Appellations for the sefirot, gematria, initial letters and letter combinations can prove any falsehood, "
         "as the author showed in disputes with apostates; the end of Part One",
         ["p062+2"] + _pages(63, 64)),
    12: ("Chapter 11: The secrets of the Torah were never handed down",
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
         "note on the books of \"Ezra\" that Pico della Mirandola saw in Rome",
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
    25: ("Chapter 24: Divine names work no wonders",
         "The opening of Part Three. Maimonides (Guide 1:61) against the writers of amulets; the \"tested and "
         "tried\" books of charms never worked for the author or his friends; Moses, and Hananiah, Mishael and "
         "Azariah, got their miracles by prayer and not by names",
         _pages(100, 101)),
    26: ("Chapter 25: The wonder-tales about the Ari, and the testimony against them",
         "The miracle stories about Luria and Vital that Delmedigo collected; against them, what the author saw "
         "and heard himself: the outcry at a deathbed, Abulafia's denial, Luria's life as a merchant, and what the "
         "disciples of Vital and Sarug said in Venice",
         _pages(102, 104) + ["p105-4"]),
    27: ("Chapter 26: The piety of the kabbalists proves nothing",
         "Simple believers are the most careful in every religion, and many kabbalists are proud: the Zohar's "
         "praise of R. Simeon bar Yoḥai, the claims of the Ari, the attacks on Maimonides and Abravanel, and "
         "Sarug at a circumcision feast",
         ["p105+4"] + _pages(106, 107) + ["p108-5"]),
    28: ("Chapter 27: The ten sefirot against the unity of God",
         "Maimonides, Albo and Ma'arekhet ha-Elohut remove all positive attributes from God, and the kabbalists "
         "put ten in him; Rivash: the Christians believe in the Trinity and the kabbalists in the tenfoldness; "
         "creation from nothing, at once, is the greater glory",
         ["p108+5", "p109", "p110-6"]),
    29: ("Chapter 28: An error in this lore is not forgiven",
         "Against the claim of the Bahir, the Zohar and Cordovero that one who errs in this lore is forgiven or "
         "even rewarded; in faith a hair's breadth of error is fatal; by Maimonides and by the conditions of the "
         "author's son-in-law, almost nobody is fit for it",
         ["p110+6", "p111", "p112-7"]),
    30: ("Chapter 29: Printing spread the Kabbalah",
         "In manuscript few could study it; the printing of the Zohar let any buyer study it, and error grew; "
         "Isserles, the rabbis for and against the printing, and the Messiah who did not come after the Zohar was "
         "printed",
         ["p112+7", "p113", "p114-5"]),
    31: ("Chapter 30: The sefirot, prayer, and the need on high",
         "Whether the sefirot are essence or vessels, each answer makes God many or bodily, or like the Trinity; "
         "against prayer to single sefirot (Del Medigo, Isserles) and the doctrine that worship below is a need "
         "on high",
         ["p114+5", "p115", "p116-9"]),
    32: ("Chapter 31: Pico, Reuchlin and the Christian use of the Kabbalah",
         "The last chapter, which the author nearly left out: Pico della Mirandola's theses and the later "
         "Christian authors who found supports for their faith in the Kabbalah and its terms; the end of Part Three",
         ["p116+9", "p117", "p118-3"]),
    33: ("The closing of the letter",
         "To Ḥamiz: do not answer and do not try to change my mind; the true tradition is that of Avot 1:1; the "
         "author asks pardon of any author he offended; dated Kislev 5399",
         ["p118+3"]),
    34: ("The editor's preface",
         "The apparatus of the 1840 edition starts here. Julius Fürst tells how he got the copy and why he prints "
         "it; then, in Hebrew, Zunz's account of the rise of the Kabbalah and of its forged books, with long notes; "
         "signed in Leipzig, 4 Tishri 5600 (pp. III–XVI)",
         ["p009", "p010", "p011", "p012", "p013", "p014", "p015", "p016", "p017", "p018", "p019", "p020", "p021", "p022"]),
    35: ("Introduction by an anonymous man",
         "The second introduction of the edition, signed only \"an anonymous man\": Modena as the first to write "
         "against the Kabbalah, the late date of its books, and the harm that came from the *Zohar* (pp. XVII–XX)",
         ["p023", "p024", "p025", "p026"]),
    36: ("The key: summaries of the chapters",
         "\"A key to find the intent and the matter of each chapter of this book\": a foreword and a summary of "
         "each of the 31 chapters (pp. XXIII–XXXII)",
         ["p029", "p030", "p031", "p032", "p033", "p034", "p035", "p036", "p037", "p038"]),
    37: ("Notes and additions",
         "The notes of the edition, each on a page and a line of the text: Ḥamiz, Maimonides and his critics, the "
         "likeness to Plato, the tsimtsum, passages of the *Zohar* that Christians used, and the story of the "
         "jeweller and the priest (pp. 81–91)",
         ["p119", "p120", "p121", "p122", "p123", "p124", "p125", "p126", "p127", "p128", "p129-10"]),
    38: ("Notes and additions: the closing essay",
         "The last note, an essay: the Kabbalah since the Ari is an invention, its parables lead to error, its "
         "masters disagree, many of its books are forged, and Shabbetai Tsevi came out of it; signed \"an "
         "anonymous man\" (pp. 91–97)",
         ["p129+10", "p130", "p131", "p132", "p133", "p134", "p135"]),
}

ABOUT = """Judah Aryeh (Leone) Modena (1571–1648), rabbi and preacher in Venice, wrote <i>Ari Nohem</i> ("The Roaring
Lion") in 1639 for his disciple Joseph Ḥamiz, a physician who had turned to the Kabbalah. In thirty-one chapters he
argues that the Kabbalah is neither a science nor an old tradition, and that the <i>Zohar</i> is not the work of
Rabbi Simeon bar Yoḥai. It is the first long attack on the Kabbalah by a rabbi. The book went from hand to hand in
manuscript for two hundred years; Julius Fürst printed it at Leipzig in 1840. No complete English translation is
known."""

# The paragraph "About this text" at the top of each part page ({pages}, {edition}, {scan_name} are filled in).
PART_ABOUT = """Pp. {pages} ({edition}). One row is one heading or one passage. The print sets a whole chapter as
one paragraph; the rows here end at a colon of the print (its strong stop), chosen by the editor. Boxes marked "p. N"
in the Hebrew show where a printed page begins; they link to {scan_name}, and the <b>Scan</b> button at the top shows
the page beside the text. References in <span class="ref">[gray brackets]</span> are the translator's; the author's own
square brackets are given as parentheses in the English. <a class="warn" href="#notes">⚠</a> marks an uncertain
rendering or reading. The Hebrew was checked against the scan line by line; spelling and abbreviations are as printed."""

BACKGROUND_BLURB = ("The author, his pupil Joseph Ḥamiz, the plan of the work, the books cited in Chapter 1, "
                    "and the history of the manuscripts and the editions.")

INDEX_BODY = """<h2>The Hebrew text</h2>
<ul>
<li><b>Base text:</b> the first edition, by Julius Fürst, Leipzig 1840 (XXXII + 97 pp.). Scan: the copy of the
<a href="https://www.nli.org.il/en/books/NNL_ALEPH990019885000205171/NLI">National Library of Israel</a> (public
domain). The author's text is printed in Rashi script.</li>
<li><b>OCR:</b> Kraken, line by line, then checked against the scan by eye. Spelling and abbreviations are as printed.
The print has faults (it was made from a late copy); a reading that looks wrong is kept and has a ⚠ note.</li>
<li><b>Compared:</b> the edition of N. S. Libowitz (Jerusalem 1929), made from a manuscript. Where it differs in
sense from the 1840 print, a ⚠ note gives its reading; the Hebrew column stays the 1840 text. Its own notes are not
reproduced. The manuscripts were not compared.</li>
<li><b>The apparatus of the edition</b> (the last five parts): the editor's preface, the anonymous introduction, the key and the notes. Each keyed note has a link to the row of the text that it is on, and that row has a link to the note. The footnotes of the editor's preface are numbered through the part. These pages are not in the 1929 edition, so they were not compared.</li>
<li><b>Rows:</b> one row for each printed sentence. In this print a sentence ends with a colon (:), and the full stop
works as a comma.</li>
<li><b>Elsewhere online:</b> Hebrew Wikisource has
<a href="https://he.wikisource.org/wiki/ארי_נוהם" lang="he" dir="rtl">chapters 1–4</a>, typed from the Jerusalem
printing.</li>
</ul>

<h2>Method</h2>
<ul>
<li><b>Rows.</b> The print sets a whole chapter as one paragraph. A row here ends at a colon of the print (its strong
stop); the choice of the colons is the editor's.</li>
<li><b>English.</b> Close to the Hebrew and literal. The verses and the passages of the Talmud and the Midrash that the
author's phrases come from are identified in gray brackets, each compared with the text of the verse or passage.
The author's own square brackets are given as parentheses.</li>
<li><b>Uncertain renderings and readings</b> have the mark ⚠ and a note at the end of the page.</li>
<li><b>Translator.</b> The translation is by Claude (Anthropic), directed and reviewed by Ezra Brand.</li>
</ul>

<h2>Studies and translations</h2>
<ul>
<li>Y. Dweck, <i>The Scandal of Kabbalah: Leon Modena, Jewish Mysticism, Early Modern Venice</i> (Princeton 2011):
a study of the book, with passages in English. In copyright; not used here.</li>
</ul>"""

WORK = {"schema": 1, "slug": "ari-nohem", "order": 28, "kind": "translation",
        "title": "Leone Modena, *Ari Nohem*", "short_title": "*Ari Nohem*", "title_he": TITLE_HE,
        "author": "Judah Aryeh (Leone) Modena (1571–1648)",
        "source_lang": "Hebrew",
        "status_label": "Complete · the whole edition of 1840: the text, the introductions, the key and the notes",
        "start": "part-01.html", "start_label": "The author's preface",
        "summary": "A Venetian rabbi's case against the Kabbalah and the antiquity of the Zohar, written in 1639, "
                   "with an English translation.",
        "base_edition": {"label": "ed. J. Fürst, Leipzig 1840; scan of the National Library of Israel",
                         "scan_url": NLI,
                         "scan_rights": {"name": "public domain"}},
        "method": "Hebrew and English in aligned rows; Hebrew from Kraken OCR checked against the scan.",
        "cite": "Leone Modena, *Ari Nohem*, Hebrew text with English translation, ed. Ezra Brand. Open Seforim",
        "url": "https://openseforim.org/ari-nohem/", "repo": "https://github.com/openseforim/ari-nohem", "doi": "10.5281/zenodo.25419335",
        "licence": {"name": "CC BY-SA 4.0", "url": "https://creativecommons.org/licenses/by-sa/4.0/"}}
