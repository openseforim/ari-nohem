import sys
from PIL import Image
im = Image.open(sys.argv[1]); x0,y0,x1,y1 = map(int, sys.argv[3].split(","))
c = im.crop((x0,y0,x1,y1)); c = c.resize((c.width*2, c.height*2)); c.save(sys.argv[2])
