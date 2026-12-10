"""Zoom a band of a page in two halves (right half on top, left half below), 3x.
  py -3.13 -I I2_zoom.py OUT.png pNNN y0 y1 [scale]
"""
import sys
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parents[3]
out, stem, y0, y1 = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
s = float(sys.argv[5]) if len(sys.argv) > 5 else 3
im = Image.open(ROOT / "data" / "pages" / f"{stem}.jpg").convert("L")
halves = [im.crop((470, y0, 885, y1)), im.crop((90, y0, 505, y1))]
halves = [h.resize((int(h.width * s), int(h.height * s)), Image.LANCZOS) for h in halves]
W = max(h.width for h in halves)
H = sum(h.height for h in halves) + 20
o = Image.new("L", (W, H), 255)
o.paste(halves[0], (0, 0))
o.paste(halves[1], (0, halves[0].height + 20))
o.save(out)
print(o.size)
