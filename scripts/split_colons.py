"""Row rule of the reader: one row = one printed sentence, which in the 1840 print ends with a colon (:).

  py -3.13 scripts/split_colons.py show p039 p040 ...    print the rows of these page files and their colon segments
  py -3.13 scripts/split_colons.py he p039 p040 ...      rewrite the page files: an empty line after every colon
                                                         (a colon inside a printed line splits that line)
  py -3.13 scripts/split_colons.py en NN BREAKS.txt      split the rows of data/en/part-NN.en.txt: BREAKS.txt has one
                                                         line per break, the English words that END a new row
                                                         (each must occur exactly once in the part)
A page spec can be 'p043-1' or 'p043+1' for show (as in config.PARTS); 'he' takes whole page files only.
A colon is not a row end when the next mark is a closing bracket, or inside a reference such as 'ד: ה'.
"""
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parents[1]
HE = ROOT / "data" / "he"
COLON = re.compile(r":(?!\s*[\]\)])")


def split_line(line):
    """Pieces of one printed line, cut after each colon that ends a sentence."""
    out, last = [], 0
    for m in COLON.finditer(line):
        out.append(line[last:m.end()].strip()); last = m.end()
    rest = line[last:].strip()
    if rest:
        out.append(rest)
    return out


def he(stems):
    for stem in stems:
        p = HE / f"{stem}.txt"
        res = []
        for l in p.read_text(encoding="utf-8").splitlines():
            s = l.strip()
            if not s or s.startswith(("@", "#", "---")):
                res.append(s); continue
            pieces = split_line(s)
            for i, piece in enumerate(pieces):
                res.append(piece)
                if piece.endswith(":"):
                    res.append("")
        # collapse double empty lines, no empty line at the very end unless the page ends with a colon
        txt = re.sub(r"\n{3,}", "\n\n", "\n".join(res)).rstrip("\n") + "\n"
        if res and txt.rstrip("\n").endswith(":"):
            txt += "\n"      # the row ends with the page: the next page starts a new row
        p.write_text(txt, encoding="utf-8")
        print(stem, txt.count("\n\n"), "breaks")


def body(spec):
    m = re.match(r"(p\d+)([-+])?(\d+)?", spec)
    lines = (HE / f"{m.group(1)}.txt").read_text(encoding="utf-8").splitlines()
    if lines and lines[0].startswith("@"):
        lines = lines[1:]
    if m.group(2):
        br = [i for i, l in enumerate(lines) if not l.strip() and any(x.strip() for x in lines[:i])]
        cut = br[int(m.group(3)) - 1]
        lines = lines[:cut] if m.group(2) == "-" else lines[cut:]
    return lines


def show(specs):
    rows, cur = [], []
    for spec in specs:
        for l in body(spec):
            s = l.strip()
            if not s or s.startswith("#"):
                if cur:
                    rows.append(" ".join(cur)); cur = []
                if s.startswith("#"):
                    rows.append(s)
            else:
                cur.append(s)
    if cur:
        rows.append(" ".join(cur))
    for i, r in enumerate(rows, 1):
        segs = split_line(r)
        print(f"--- row {i}: {len(segs)} segment(s), {len(r.split())} words")
        for sg in segs:
            w = sg.split()
            print("    ", " ".join(w[:4]), "…", " ".join(w[-5:]), f"({len(w)})")


def en(nn, breaks):
    p = ROOT / "data" / "en" / f"part-{nn}.en.txt"
    s = p.read_text(encoding="utf-8")
    for b in Path(breaks).read_text(encoding="utf-8").splitlines():
        b = b.strip()
        if not b:
            continue
        if s.count(b) != 1:
            sys.exit(f"part {nn}: break text occurs {s.count(b)} times: {b!r}")
        i = s.index(b) + len(b)
        if s[i:i + 2] == "\n\n":
            continue                     # already a row end
        s = s[:i].rstrip() + "\n\n" + s[i:].lstrip()
    p.write_text(s, encoding="utf-8")
    print("part", nn, len([x for x in s.split("\n\n") if x.strip()]), "blocks")


if __name__ == "__main__":
    {"he": lambda: he(sys.argv[2:]), "show": lambda: show(sys.argv[2:]),
     "en": lambda: en(sys.argv[2], sys.argv[3])}[sys.argv[1]]()
