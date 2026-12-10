# Brief: the apparatus of the 1840 edition (introduction, key of the chapters, notes)

First read `scripts/BRIEF.md` in this folder: the tools, the file formats, the style of the English, the way to
check references and the ⚠ notes are the same. This file says what is **different** for these sections. Where the two
differ, this file wins.

Work folder for these sections: `data/work/part4` (use it wherever `BRIEF.md` says `data/work/part3`). The strips of
all pages are made already: `data/work/part4/crops/pNNN_k.png`. Do not make them again.

## The three sections

| Section | Printed pages | Files | Type |
|---|---|---|---|
| Introduction of the edition | III–XX | p009–p026 (roman page = file − 6) | read the type from the strip |
| Key: the summaries of the 31 chapters (מפתח) | XXIII–XXXII | p029–p038 (roman page = file − 6) | Rashi script |
| Notes and additions (הערות ונוספות) | 81–97 | p119–p135 (page = file − 38) | Rashi script, lemmas in square type |

The print says that the key and the notes are by "an anonymous man" (פלוני אלמוני). Do not name him and do not say
that a section is by Fürst unless the page itself says it.

## What is different from `BRIEF.md`

1. **No Step 2.** The Jerusalem 1929 edition does not have these sections: do not use `lib1929.py`.
2. **`@` line:** for the roman pages write the roman number, `@ XXIV`; for the notes the arabic number, `@ 81`.
3. **Row rule: the same.** A row break after every printed colon (`:`) and nowhere else. Two more cases here:
   - A **heading** printed on its own line (a section title, `פרק גמל` in the key, the signature line at the end)
     is a heading unit: `# פרק גמל`, with an empty line before and after. Its English block is the plain title:
     `Chapter 3` in the key (arabic number); a translated title elsewhere.
   - **The notes** start with a key in arabic numbers and a lemma in square type, for example
     `4, 5. ובא בתוכם אדם להבל דמה:` = page 4, line 5 of the text, then the words of Modena that the note is on. Write
     the key as printed at the start of the line. The lemma ends with a colon, so the key and the lemma are a row of
     their own. Its English block has this exact form: `[p. 4, line 5] "And there came among them a man like vanity":`
     (the key in square brackets, the lemma translated between double quotation marks, then a colon). If a note has
     no lemma or no number, keep what is printed and write the bracket from what is there. A colon inside the key
     (`4, 5:`) is not a row end.
4. **Page ends.** You get whole pages only. A sentence can run from the last page of one agent to the first page of
   the next one. The rule: **the agent who has the start of the sentence translates the whole sentence.**
   - Your last page ends in the middle of a sentence: write your Hebrew page file to its last printed line (no
     empty line at the end), read the rest of the sentence from the next page (raw OCR and strip
     `p<next>_1.png`; do not write that page's Hebrew file), and translate the whole sentence as your last block.
   - Your first page starts in the middle of a sentence: write the Hebrew of the whole page as printed, with the
     first row break after the first colon. Do **not** translate that first fragment. So your English has one
     block fewer than your Hebrew has units. Say this in your report, with the first Hebrew words of your first
     full sentence.
   - If your first page starts with a new sentence (the page before ends with a colon), there is no fragment: say
     so.
5. **Where the English goes.** Not to `data/en/part-NN.*`. Write `data/work/part4/<LETTERS>.en.txt` (blocks divided
   by one empty line) and `data/work/part4/<LETTERS>.notes.json` (⚠ notes numbered 1, 2, 3 … in your file). No
   `.fn.en.txt`. If a page has a printed footnote (a call such as `*)` and a note at the foot under a rule), do
   as `data/he/p075.txt` does (call `1)`, the note under `---`), write its English as an extra block in
   `data/work/part4/<LETTERS>.fn.en.txt`, and report it.
6. **The Hebrew goes to `data/he/pNNN.txt`** for every page of your unit (no boundary files).
7. **Quotations of Modena's text.** The key and the notes quote and discuss the chapters. The finished text and
   English of all 31 chapters are in `data/he/p039.txt`–`p118.txt` and `data/en/part-02.en.txt`–`part-33.en.txt`
   (`scripts/config.py` lists the pages of each part). For a lemma, find the words on that page of `data/he` and use
   the wording of the finished English where it fits. If the lemma is not on that page and line, say so in a ⚠
   note. Use the same forms of names and titles as the finished English.
8. **Latin-letter words and numbers** in the print (names, titles, years) are kept as printed in the Hebrew file.
9. **For the notes only: a key list.** Write `data/work/part4/<LETTERS>.keys.txt`, one line for each note, in order:
   `page<TAB>line<TAB>the Hebrew lemma<TAB>the number of the English block of this key in your file (first block = 1)`.

## Check yourself

- Blocks in your English = units in your Hebrew pages (headings + rows), minus 1 if your first page starts with a
  fragment.
- Every `⚠n` has a note and every note has a call; numbers run 1…n in order.
- Read your English once against the Hebrew, row by row, for dropped clauses.

## Report (your last message)

Plain text, short: (1) your pages, the number of Hebrew units and English blocks, the number of ⚠ notes; (2) whether
your first page starts with a fragment (its first words, and the first words of your first full sentence) and
whether your last page ends in the middle of a sentence (the words where your Hebrew file stops); (3) the headings
in your pages, in order; (4) a summary of the content in three or four sentences; (5) the count of references
checked, and any that failed; (6) printed footnotes, if any; (7) anything you could not settle.
