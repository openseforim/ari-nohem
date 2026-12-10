"""Crop and enlarge parts of the 1929 half-page pictures: H_crop.py OUT.png L096b:x0,y0,x1,y1 ..."""
import sys
from pathlib import Path
from PIL import Image

D = Path(__file__).resolve().parent / "LH"
parts = []
for a in sys.argv[2:]:
    stem, box = a.split(":")
    im = Image.open(D / f"{stem}.png").convert("L")
    c = im.crop(tuple(int(v) for v in box.split(",")))
    parts.append(c.resize((c.width * 2, c.height * 2), Image.LANCZOS))
W = max(p.width for p in parts)
H = sum(p.height + 10 for p in parts)
out = Image.new("L", (W, H), 255)
y = 0
for p in parts:
    out.paste(p, (0, y))
    y += p.height + 10
out.save(sys.argv[1])
print(out.size)
