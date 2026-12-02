import sys
sys.stdout.reconfigure(encoding="utf-8")
from pathlib import Path
from PIL import Image
R = Path(r"C:\Users\ezrab\Ezra Brandt\Claude\judaica\weiss-dor-dor")
# usage: zoom.py name src y0 y1 [scale] [x0 x1]   src = rsl_NNN or v4_xx_yy
name, src, y0, y1 = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
sc = float(sys.argv[5]) if len(sys.argv)>5 else 2.2
p = R/"data/pages/v4-rsl"/f"{src}.jpg" if src.startswith("rsl") else R/"data/pages/v4"/f"{src}.png"
im = Image.open(p); W,H = im.size
x0,x1 = (int(sys.argv[6]),int(sys.argv[7])) if len(sys.argv)>7 else (0,W)
c = im.crop((x0,y0,x1,y1)); c = c.resize((int(c.width*sc),int(c.height*sc)), Image.LANCZOS)
c.save(R/"data/work/collate-v4/crops"/f"{name}.png"); print(name, p.name, (W,H))
