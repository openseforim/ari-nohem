"""Settings of the Ari Nohem reader, used by build_site.py and make_scans.py."""

SHORT = "Modena, Ari Nohem"
TITLE_HE = "ארי נוהם"
TITLE_HTML = "Leone Modena, <i>Ari Nohem</i>"
SUBTITLE = "The Roaring Lion (1639): a rabbi's case against the Kabbalah and the antiquity of the Zohar, with an English translation"
EDITION = "ed. J. Fürst, Leipzig 1840"
SCAN_NAME = "the scan of the National Library of Israel"
NOTES_HEAD = ""
REST = ("Chapters 2–31 and the closing of the letter (pp. 5–80), the notes of the edition (pp. 81–97), the "
        "editor's Hebrew introduction (pp. III–XX) and the summaries of the chapters (pp. XXIII–XXXII)")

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
}

ABOUT = """Judah Aryeh (Leone) Modena (1571–1648), rabbi and preacher in Venice, wrote <i>Ari Nohem</i> ("The Roaring
Lion") in 1639 for his disciple Joseph Ḥamiz, a physician who had turned to the Kabbalah. In thirty-one chapters he
argues that the Kabbalah is neither a science nor an old tradition, and that the <i>Zohar</i> is not the work of
Rabbi Simeon bar Yoḥai. It is the first long attack on the Kabbalah by a rabbi. The book went from hand to hand in
manuscript for two hundred years; Julius Fürst printed it at Leipzig in 1840. No complete English translation is
known."""

BACKGROUND_BLURB = ("The author, his pupil Joseph Ḥamiz, the plan of the work, the books cited in Chapter 1, "
                    "and the history of the manuscripts and the editions.")

INDEX_BODY = """<h2>The Hebrew text</h2>
<ul>
<li><b>Base text:</b> the first edition, by Julius Fürst, Leipzig 1840 (XXXII + 97 pp.). Scan: the copy of the
<a href="https://www.nli.org.il/en/books/NNL_ALEPH990019885000205171/NLI">National Library of Israel</a> (public
domain). The author's text is printed in Rashi script.</li>
<li><b>OCR:</b> Kraken, line by line, then checked against the scan by eye. Spelling and abbreviations are as printed.
The print has faults (it was made from a late copy); a reading that looks wrong is kept and has a ⚠ note.</li>
<li><b>Not used as a source:</b> the edition of N. S. Libowitz (Jerusalem 1929), which has notes that may be in
copyright. The manuscripts were not compared.</li>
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
        "status_label": "In progress · the preface and Chapter 1 of 31",
        "start": "part-01.html", "start_label": "The author's preface",
        "summary": "A Venetian rabbi's case against the Kabbalah and the antiquity of the Zohar, written in 1639, "
                   "with an English translation.",
        "base_edition": {"label": "ed. J. Fürst, Leipzig 1840; scan of the National Library of Israel",
                         "scan_url": NLI,
                         "scan_rights": {"name": "public domain"}},
        "method": "Hebrew and English in aligned rows; Hebrew from Kraken OCR checked against the scan.",
        "cite": "Leone Modena, *Ari Nohem*, Hebrew text with English translation, ed. Ezra Brand. Open Seforim",
        "url": "https://openseforim.org/ari-nohem/", "repo": "https://github.com/openseforim/ari-nohem",
        "licence": {"name": "CC BY-SA 4.0", "url": "https://creativecommons.org/licenses/by-sa/4.0/"}}
