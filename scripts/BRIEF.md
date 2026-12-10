# Brief: one unit of *Ari Nohem* (check the Hebrew, compare, translate)

Work folder: `C:\Users\ezrab\Ezra Brandt\Claude\judaica\ari-nohem`. Python: `py -3.13` (add `-I` for the scripts that
read images or the PDF). Put `sys.stdout.reconfigure(encoding="utf-8")` in every snippet that prints Hebrew. Write
a Python script to a file with the Write tool before you run it; do not put Windows paths in a bash heredoc.

**Do not** run `scripts/build_site.py`, do not edit `scripts/config.py`, do not use git, do not use the network.
Other agents work on other chapters at the same time: touch only the files of your unit.

Read first, as the model of the finished work: `data/he/p046.txt`, `data/he/p047.txt`, `data/en/part-04.en.txt`,
`data/en/part-04.notes.json`, `data/work/part1/refsA.txt`.

## The book

Leone Modena, *Ari Nohem* (1639), a Hebrew letter against the Kabbalah, to his pupil Joseph Ḥamiz. Base text: ed.
Fürst, Leipzig 1840, in Rashi script. Page files: `pNNN` = printed page NNN − 38 (p043 = p. 5).

- `data/pages/pNNN.jpg`: the scan (about 1000 × 1600 px).
- `data/he_raw/pNNN.txt`: raw OCR, one printed line per line. Typical errors: ז→ו, ח→ק, ר→ד, final ס→ם, ת↔ח,
  raised points read as " . " or "˙", lost letters at line ends. The first line of a page may be the running head
  or the page number: drop it.
- `data/he/pNNN.txt`: the checked text. You make these.

## Step 1: check the Hebrew against the scan, line by line

1. `py -3.13 -I scripts/crops.py data/work/part2/crops pNNN` makes 2× strips (`pNNN_1.png` … `pNNN_5.png`).
   Read **at most 6 pictures in one message**.
2. Compare every line of the raw OCR with the strip. Correct the letters to what is printed. Keep the spelling,
   the abbreviations and the punctuation of the print (full stops and colons; no added commas). Keep the printed
   lines as lines. Never "correct" a word from memory or from sense: if a word looks wrong, enlarge it:
   `py -3.13 -I scripts/zoom.py data/work/part2/z.png pNNN:x0,y0,x1,y1` (page pixels, 4×). A strip `k` starts at
   page y = 64 + 290·(k−1); strip pixels are 2× page pixels. If the print itself is wrong, keep it and give it a ⚠
   note in the English.
3. File format of `data/he/pNNN.txt`:
   - line 1: `@ N` (the printed page number);
   - `# פרק שני` for a chapter heading (as printed), with an empty line before and after;
   - an **empty line = a row break**. The print gives a chapter as one paragraph. **Row rule (the owner's): one
     row = one printed sentence. Put a row break after EVERY printed colon (`:`), and nowhere else.** No exception
     for a short row (a row of one word, `עכ"ל:`, is correct) or a long one. Only two colons are not a row end: a
     colon that stands directly before a closing bracket, and a colon inside a reference (`ד: ה`). So be exact
     about colon against full stop when you read the scan: enlarge when in doubt. A row can run over a page end:
     then the page file simply ends in the middle of the row and the next page file goes on (no empty line at the
     page end); when the page ends with a colon, the file ends with one empty line.
   - The strips `data/work/part2/crops/pNNN_k.png` of all pages p065–p099 are made already: do not make them
     again.
   - a break inside a printed line: end the line at the colon, empty line, then the rest of the printed line as a
     new line (see `דרכם` in `data/he/p039.txt`).
4. **Boundary pages.** A page that your unit shares with another agent's chapter: write only your part of it, to
   `data/work/part2/pNNN.<your letter>.txt`, in the same format (with the `@ N` line only if your part starts the
   page). Your task text names these pages. All other pages of your unit: write `data/he/pNNN.txt`.

## Step 2: compare with the Jerusalem 1929 edition

`py -3.13 -I scripts/lib1929.py data/work/part2/L<your letter> FIRST LAST` renders its pages as half-page pictures
(square type, easy to read); add `sheet` to get a contact sheet and find your chapter. Read your chapters there and
list every place where its words differ from the 1840 print in more than spelling. The Hebrew files stay the 1840
text. The differences go into the notes (Step 3). Do not copy or translate the footnotes of that edition; you may
report a reading that a footnote gives ("its footnote says that the manuscript reads …").

## Step 3: translate

One English block per Hebrew unit, in `data/en/part-NN.en.txt`, blocks divided by one empty line. The chapter
heading is a unit: its block is `Chapter Two` (and so on). The number of blocks must equal the number of units (the
heading + the rows) of the chapter.

- **Style:** close, literal, academic English; keep the order of the clauses where English allows; no rhyme, no
  paraphrase, no smoothing of hard places. Plain modern words ("you", not "thou").
- **Biblical and rabbinic phrases:** Modena writes in a mosaic of verses. Give the reference in square brackets
  after the phrase: `[Isa 17:6]`, `[Sanhedrin 94a]`, `[Mishnah Avot 4:11]`, `[Genesis Rabbah 93:6]`. Abbreviations of
  the Bible books as in `scripts/verses.py`. **Check every reference against the text on disk, never from memory:**
  write `data/work/part2/refs<letter>.txt` (lines `Isa 17:6 <the Hebrew words>`; `B: <phrase>` searches the Bavli)
  and run `py -3.13 scripts/verses.py data/work/part2/refs<letter>.txt`; for other works
  `py -3.13 scripts/find_phrase.py FOLDER "phrase"` (folders of
  `C:\Users\ezrab\Ezra Brandt\Claude\judaica\corpora\sefaria`: Tanakh, Mishnah, Bavli, "Midrash Rabbah",
  "Jewish Thought" (Kuzari, Guide for the Perplexed, Sefer HaIkkarim, Akeidat Yitzchak, Duties of the Heart,
  Ohr Hashem), "Tanakh commentary" (Ramban on Genesis), Yerushalmi, "Midrash Aggadah", "Mishneh Torah", Kabbalah
  (Zohar and Tikkunei Zohar: no leaf numbers, search by phrase; Recanati on the Torah; Pardes Rimmonim,
  Avodat HaKodesh, Ma'arekhet HaElokut), Responsa (Teshuvot HaRosh, Rashba, Rivash)). A reference that you cannot
  check: leave it out, or say in a ⚠ note that it is not checked. Two shared words do not prove a reference.
- **A word play, a changed letter of a verse, a hint at a name:** say it in the bracket, as in the model
  (`[Gen 45:1; Joseph is Ḥamiz]`).
- **The author's own square brackets** become round brackets in English. Words that you add for sense stand in
  square brackets: `he [Aristotle]`.
- **Titles of books** in italics with asterisks: `*Zohar*`, `*Pardes Rimmonim*`, `*Guide*`. Names: Maimonides,
  Naḥmanides, R. Simeon bar Yoḥai, Cordovero; "the Kabbalah", "kabbalists", "sefirot". Honorifics are translated
  ("of blessed memory", "our honoured teacher R. …").
- **Notes:** `⚠n` in the English, numbered 1, 2, 3 … through the part in order, and
  `data/en/part-NN.notes.json`: `{"1": {"he": "<the Hebrew words>", "note": "<the note>"}, …}`. Use a note for: an
  uncertain rendering; a printed word that seems wrong; a reading of the 1929 edition that differs (write "The
  Jerusalem 1929 edition reads X, "…"."). When the 1840 word is plainly an error and the 1929 word is clear, the
  English follows 1929 and the note says so; in every other case the English follows 1840. Notes are short and
  plain, with no hedging words beyond what is needed. Do not write a note only to say that all is well.
- Also make the empty file `data/en/part-NN.fn.en.txt`.

## Step 4: check yourself

- Count: blocks in the English = units in the Hebrew, for each part.
- Every `⚠n` has a note and every note has a call; numbers run 1…n in order.
- Read your English once against the Hebrew, row by row, for dropped clauses.

## Report (your last message)

Plain text, short: (1) for each chapter: its part number, the page files, on which printed line of which page it
starts and ends, the number of rows, the number of notes; (2) for each boundary page: how many row breaks your part
of the page has; (3) a title for each chapter (one line, as "Chapter 2: …") and a one-sentence summary of its
content; (4) the count of references checked, and any that failed; (5) the most important differences of the 1929
edition; (6) anything you could not settle.
