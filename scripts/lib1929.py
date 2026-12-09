"""Render pages of the Jerusalem 1929 edition (Libowitz; HebrewBooks 31447, on disk) as half-page pictures, to
compare its readings with the 1840 text.

  py -3.13 -I scripts/lib1929.py OUTDIR FIRST LAST        (PDF page numbers; writes OUTDIR/L<nnn>a.png and ...b.png)
  py -3.13 -I scripts/lib1929.py OUTDIR FIRST LAST sheet  (one small contact sheet OUTDIR/sheet_FIRST_LAST.png, to find a chapter)

The letter to Hamiz and Chapter 1 are PDF pages 31-36; Chapter 2 starts on PDF page 36, Chapter 3 on 38,
Chapter 4 on 41, Chapter 5 on 44. Printed page = PDF page - 30.
"""
import sys
from pathlib import Path

import pymupdf
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
PDF = ROOT.parent / "openseforim-scans" / "scans" / "modena-ari-nohem" / "hebrewbooks_31447_jerusalem1929.pdf"
out = Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
a, b = int(sys.argv[2]), int(sys.argv[3])
d = pymupdf.open(PDF)
if len(sys.argv) > 4:
    ims = []
    for i in range(a, b + 1):
        pm = d[i - 1].get_pixmap(dpi=60, colorspace=pymupdf.csGRAY)
        ims.append(Image.frombytes("L", (pm.width, pm.height), pm.samples))
    w = max(i.width for i in ims); h = max(i.height for i in ims); n = 6
    sh = Image.new("L", (w * n, h * ((len(ims) + n - 1) // n)), 255)
    for k, im in enumerate(ims):
        sh.paste(im, ((k % n) * w, (k // n) * h))
    sh.save(out / f"sheet_{a}_{b}.png"); print(sh.size)
else:
    for i in range(a, b + 1):
        pm = d[i - 1].get_pixmap(dpi=230, colorspace=pymupdf.csGRAY)
        im = Image.frombytes("L", (pm.width, pm.height), pm.samples)
        h = im.height
        im.crop((0, 0, im.width, h // 2 + 40)).save(out / f"L{i:03d}a.png")
        im.crop((0, h // 2 - 40, im.width, h)).save(out / f"L{i:03d}b.png")
        print(i, im.size, flush=True)
