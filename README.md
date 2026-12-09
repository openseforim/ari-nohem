# Leone Modena, *Ari Nohem*: Hebrew and English

Site (not published yet): <https://openseforim.org/ari-nohem/>

Judah Aryeh (Leone) Modena (1571–1648), rabbi and preacher in Venice, wrote *Ari Nohem* ("The Roaring Lion") in 1639
for his disciple Joseph Ḥamiz: thirty-one chapters that argue that the Kabbalah is neither a science nor an old
tradition, and that the *Zohar* is not the work of Rabbi Simeon bar Yoḥai. This repository holds a Hebrew text checked
against the scan, an English translation, and the scripts that build the reader.

## Status

| Part | Pages | Status |
|---|---|---|
| 1. The author's preface: to Joseph Ḥamiz | pp. XXI–XXII (files p027–p028) | 09-Dec-2026. 11 rows; 3 notes. |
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

Structure of the text (from the raw OCR): Part One, chs. 1–10 (pp. 1–26); Part Two, chs. 11–23 (pp. 27–61); Part
Three, chs. 24–31 (pp. 62–80), then the closing of the letter with the date (p. 80).

## Sources

- **Base text:** the first edition, by Julius Fürst, Leipzig 1840 (XXXII + 97 pp.). Scan: the copy of the
  [National Library of Israel](https://www.nli.org.il/en/books/NNL_ALEPH990019885000205171/NLI) (public domain),
  140 images of about 1000 × 1600 px. Page files `pNNN` follow the order of the library's viewer: p009–p038 are
  pp. III–XXXII (file number − 6), p039–p135 are pp. 1–97 (file number − 38).
- **Compared edition:** N. S. Libowitz, Jerusalem 1929 (HebrewBooks 31447), made from a manuscript. The preface and
  Chapters 1–10 were compared with it (its pp. 1–32); its readings are in the notes. It has a summary line under
  each chapter heading, which the 1840 print lacks. The Hebrew column stays the 1840 text. Where the 1840 word is an
  error and the 1929 word is clear, the English follows 1929 and the note says so.
- **Outside review:** `QUESTIONS_FOR_MODELS.md` (the questions) and `data/review/gpt-answers-2026-12-09.md` (the
  answers of GPT, as received). What we checked ourselves is in `data/review/REVIEW.md`.
- **Studies:** Y. Dweck, *The Scandal of Kabbalah* (Princeton 2011), in copyright, not used.

## Method

- **OCR:** [Kraken](https://kraken.re/), line by line (Kaggle, 05-Dec-2026): 132 pages with text, 3,991 lines. Raw
  output for the whole book: `data/he_raw/` (not checked). The author's text is in Rashi script. Typical errors: ז
  read as ו (וה for זה, ו"ל for ז"ל), ח read as ק, ר read as ד, a final ס read as ם; the raised points of the print
  come out as full stops with spaces.
- **Checking:** every line compared with the scan in enlarged strips (`scripts/crops.py`); a doubtful word enlarged
  again (`scripts/zoom.py`). Spelling and abbreviations as printed. A reading that looks like a fault of the print is
  kept and has a ⚠ note.
- **Rows:** one row for each printed sentence. In this print a sentence ends with a colon, and the full stop works
  as a comma; so a row ends at every colon, with no other break and no exception (`scripts/split_colons.py`). A
  printed line can be cut in two there. Some rows are therefore very short (the one word עכ"ל) and one has 209 words.
- **English:** close and literal. Sources in [gray brackets], each checked (`scripts/verses.py`,
  `scripts/find_phrase.py`). The author's own square brackets are parentheses in the English. The translation is by
  Claude (Anthropic), directed and reviewed by Ezra Brand.

## Pipeline

1. Raw OCR is in `data/he_raw/`; page images go to `data/pages/pNNN.jpg` (not in git; copied from
   `..\openseforim-scans\scans\modena-ari-nohem\nli_full\`).
2. For each part: `data/he/pNNN.txt` (checked Hebrew), `data/en/part-NN.en.txt`, `part-NN.notes.json`, an empty
   `part-NN.fn.en.txt`; add the part to `PARTS` in `scripts/config.py`.
3. `py -3.13 -I scripts/make_scans.py pNNN ...`, `py -3.13 scripts/build_site.py`. Preview:
   `py -3.13 scripts/serve_preview.py` (http://localhost:8770/ari-nohem/).

## Licence

Texts and translation: CC BY-SA 4.0 (see `LICENSE`).
