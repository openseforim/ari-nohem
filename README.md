# Leone Modena, *Ari Nohem*: Hebrew and English

Site (not published yet): <https://openseforim.org/ari-nohem/>

Judah Aryeh (Leone) Modena (1571–1648), rabbi and preacher in Venice, wrote *Ari Nohem* ("The Roaring Lion") in 1639
for his disciple Joseph Ḥamiz: thirty-one chapters that argue that the Kabbalah is neither a science nor an old
tradition, and that the *Zohar* is not the work of Rabbi Simeon bar Yoḥai. This repository holds a Hebrew text checked
against the scan, an English translation, and the scripts that build the reader.

## Status

| Part | Pages | Status |
|---|---|---|
| 1. The author's preface: to Joseph Ḥamiz | pp. XXI–XXII (files p027–p028) | 09-Dec-2026 (pilot). Hebrew checked against the scan line by line; 5 rows; 3 notes. |
| 2. Chapter 1 | pp. 1–5 (files p039–p042, and p043 to its first paragraph break) | 09-Dec-2026 (pilot). Hebrew checked against the scan line by line; 11 rows; 21 notes. |

In the two parts: 83 Bible references and 19 other references (Mishnah, Talmud, Midrash, *Kuzari*, *Mishneh Torah*, *Pardes Rimmonim*, *Avodat ha-Kodesh*, the letter of Naḥmanides), each compared with the
Sefaria text on disk (`data/work/pilot/refs.txt`).

Not translated yet: Chapters 2–31 and the closing of the letter (pp. 5–80, files p043–p118); the notes of the
edition, "by an anonymous man" (pp. 81–97, files p119–p135; they are keyed to page and line, and some belong to the
preface and to Chapter 1); the editor's Hebrew introduction (pp. III–XX, files p009–p026); the summaries of the
chapters (pp. XXIII–XXXII, files p029–p038). The lines of Chapter 2 on file p043 were read once against the scan and
are not final.

Structure of the text (from the raw OCR): Part One, chs. 1–10 (pp. 1–26); Part Two, chs. 11–23 (pp. 27–61); Part
Three, chs. 24–31 (pp. 62–80), then the closing of the letter with the date (p. 80).

## Sources

- **Base text:** the first edition, by Julius Fürst, Leipzig 1840 (XXXII + 97 pp.). Scan: the copy of the
  [National Library of Israel](https://www.nli.org.il/en/books/NNL_ALEPH990019885000205171/NLI) (public domain),
  140 images of about 1000 × 1600 px. Page files `pNNN` follow the order of the library's viewer: p009–p038 are
  pp. III–XXXII (file number − 6), p039–p135 are pp. 1–97 (file number − 38).
- **Compared edition:** N. S. Libowitz, Jerusalem 1929 (HebrewBooks 31447). The preface and Chapter 1 were compared
  with it word by word on 09-Dec-2026 (its pp. 1–6); its readings are in the notes. The Hebrew column stays the 1840
  text. Where the 1840 word is an error and the 1929 word is clear, the English follows 1929 and the note says so.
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
- **Rows:** the print sets a whole chapter as one paragraph. A row ends at a colon of the print, chosen by the
  editor (an empty line in `data/he/pNNN.txt`; a printed line can be cut in two there).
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
