import sys
from pathlib import Path
from PIL import Image, ImageOps
ROOT = Path(r"C:/Users/ezrab/Ezra Brandt/Claude/judaica/ari-nohem")
parts=[]
for a in sys.argv[2:]:
    stem, box = a.split(":")
    im = Image.open(ROOT/"data"/"pages"/f"{stem}.jpg").convert("L")
    c = ImageOps.autocontrast(im.crop(tuple(int(v) for v in box.split(","))))
    parts.append(c.resize((c.width*8,c.height*8), Image.LANCZOS))
W=max(p.width for p in parts); H=sum(p.height+12 for p in parts)
out=Image.new("L",(W,H),255); y=0
for p in parts: out.paste(p,(0,y)); y+=p.height+12
out.save(sys.argv[1]); print(out.size)
