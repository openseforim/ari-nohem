"""Join the ten units of the apparatus (I1-I4, S1-S2, N1-N4) into parts 34-38.

  py -3.13 -I data/work/part4/merge4.py

Part 34: the editor's preface (p009-p022); 35: the anonymous introduction (p023-p026); 36: the key (p029-p038);
37: the notes and additions (p119 to the double rule on p129); 38: the closing essay (p129 from the rule, to p135).
English blocks are taken in order; a unit whose first page starts with a fragment has no block for it (the unit
before translated the whole sentence), so the joined English has one block per Hebrew unit.
The ⚠ calls are renumbered through each part (text first, then footnotes); the footnote calls {n} of part 34 too."""
import json
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parents[3]
W = ROOT / "data" / "work" / "part4"
EN = ROOT / "data" / "en"


def blocks(p):
    if not p.exists():
        return []
    return [b.strip() for b in re.split(r"\n\s*\n", p.read_text(encoding="utf-8").replace("\r\n", "\n")) if b.strip()]


def body(stem):
    lines = (ROOT / "data" / "he" / f"{stem}.txt").read_text(encoding="utf-8").splitlines()[1:]
    s = [l.strip() for l in lines]
    return s[:s.index("---")] if "---" in s else s


def units(stems, start_after=None, stop_before=None):
    """Number of units (headings and paragraphs) in a run of pages; a paragraph runs on over a page end."""
    n, para = 0, False
    for l in [x for st in stems for x in body(st)]:
        if not l:
            n += para; para = False
        elif l.startswith("#+"):
            pass
        elif l.startswith("#"):
            n += para + 1; para = False
        else:
            para = True
    return n + para


def kth_break(stem, needle):
    """The number of the paragraph break in front of the line that starts with `needle` (for a spec pNNN-k / +k)."""
    b = body(stem)
    i = next(k for k, l in enumerate(b) if l.startswith(needle))
    return sum(1 for k in range(i) if not b[k] and any(x for x in b[:k]))


def load(group):
    """All blocks of a section in order: (unit letters, text), with the notes of each unit; and the footnotes."""
    en, fn, notes = [], [], {}
    for u in group:
        en += [(u, b) for b in blocks(W / f"{u}.en.txt")]
        fn += [(u, b) for b in blocks(W / f"{u}.fn.en.txt")]
        notes[u] = json.loads((W / f"{u}.notes.json").read_text(encoding="utf-8"))
    return en, fn, notes


def write(num, en, fn, notes, fn_seq=False):
    new, seq = {}, {}

    def ren(u):
        def f(m):
            key = (u, m.group(1))
            if key not in seq:
                seq[key] = str(len(seq) + 1)
                new[seq[key]] = notes[u][m.group(1)]
            return "⚠" + seq[key]
        return f
    out_en = [re.sub(r"⚠(\d+)", ren(u), b) for u, b in en]
    out_fn = [re.sub(r"⚠(\d+)", ren(u), b) for u, b in fn]
    if fn_seq:
        c = [0]

        def call(m):
            c[0] += 1
            return "{%d}" % c[0]
        out_en = [re.sub(r"\{\d{1,3}\}", call, b) for b in out_en]
        if c[0] != len(out_fn):
            sys.exit(f"part {num}: {c[0]} footnote calls in the English, {len(out_fn)} footnote blocks")
        out_fn = [re.sub(r"^\d+\)", f"{k})", b) for k, b in enumerate(out_fn, 1)]
    unused = {(u, k) for u in notes for k in notes[u] if any(u == x for x, _ in en + fn)} - set(seq)
    (EN / f"part-{num:02d}.en.txt").write_text("\n\n".join(out_en) + "\n", encoding="utf-8")
    (EN / f"part-{num:02d}.fn.en.txt").write_text("\n\n".join(out_fn) + ("\n" if out_fn else ""), encoding="utf-8")
    (EN / f"part-{num:02d}.notes.json").write_text(json.dumps(new, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"part {num}: {len(out_en)} blocks, {len(out_fn)} footnotes, {len(new)} notes; notes with no call: {sorted(unused)}")


P = lambda a, b: [f"p{k:03d}" for k in range(a, b + 1)]
# the introductions
en, fn, notes = load(["I1", "I2", "I3", "I4"])
n34 = units(P(9, 22))
n35 = units(P(23, 26))
print("Hebrew units 34/35:", n34, n35, "English:", len(en))
write(34, en[:n34], fn, notes, fn_seq=True)
write(35, en[n34:], [], notes)
# the key
en, fn, notes = load(["S1", "S2"])
print("Hebrew units 36:", units(P(29, 38)), "English:", len(en))
write(36, en, fn, notes)
# the notes
en, fn, notes = load(["N1", "N2", "N3", "N4"])
k = kth_break("p129", "מצאתי את עצמי")
b = body("p129")
i = next(j for j, l in enumerate(b) if l.startswith("מצאתי את עצמי"))
# units up to the rule: the pages before, and p129 as far as the break
n37 = units(P(119, 128)) - 0
head = 0
para = False
for l in b[:i]:
    if not l:
        head += para; para = False
    else:
        para = True
# the first paragraph of p129 may be the end of a row that starts on p128
last128 = [l for l in body("p128")]
runs_on = bool(last128 and last128[-1])
n37 = units(P(119, 128)) + head - (1 if runs_on else 0)
total = units(P(119, 135))
print(f"p129 break number {k}; Hebrew units 37/38: {n37} {total - n37}; English: {len(en)}")
write(37, en[:n37], [], notes)
write(38, en[n37:], [], notes)
print("first block of 38:", en[n37][1][:90])
print("last block of 37:", en[n37 - 1][1][-90:])
