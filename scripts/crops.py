"""Cut page images into enlarged horizontal strips for proofreading.

  py -3.13 -I scripts/crops.py OUTDIR p027 p028 ...   (strips OUTDIR/<stem>_<k>.png, 2x, about 9 printed lines each)
"""
import sys
from pathlib import Path

from PIL import Image

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parents[1]
out = Path(sys.argv[1])
out.mkdir(parents=True, exist_ok=True)
STRIP, OVER = 330, 40  # px of the page image per strip, and the overlap
for stem in sys.argv[2:]:
    im = Image.open(ROOT / "data" / "pages" / f"{stem}.jpg").convert("L")
    w, h = im.size
    top, bottom = int(h * 0.04), int(h * 0.96)
    k, y = 1, top
    while y < bottom - OVER:
        box = (int(w * 0.01), y, int(w * 0.99), min(y + STRIP, bottom))
        c = im.crop(box)
        c = c.resize((c.width * 2, c.height * 2), Image.LANCZOS)
        c.save(out / f"{stem}_{k}.png")
        k += 1
        y += STRIP - OVER
    print(stem, im.size, k - 1, "strips", flush=True)
