import sys
from PIL import Image
# usage: page x0 x1 y0 y1 ; print row-wise min brightness
pg, x0, x1, y0, y1 = sys.argv[1], *map(int, sys.argv[2:6])
im = Image.open(f"data/pages/{pg}.jpg").convert("L")
for y in range(y0, y1):
    row = [im.getpixel((x, y)) for x in range(x0, x1)]
    m = min(row)
    print(y, m, "#" * max(0, (200 - m) // 8))
