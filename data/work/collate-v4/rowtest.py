import sys
sys.stdout.reconfigure(encoding="utf-8")
from PIL import Image
import numpy as np
from pathlib import Path
R = Path(r"C:\Users\ezrab\Ezra Brandt\Claude\judaica\weiss-dor-dor")
def rows(img, frac):
    a=np.asarray(Image.open(img).convert("L"),dtype=float)
    h,w=a.shape; a=a[:,int(w*.1):int(w*.9)]
    ink=(a<140).sum(axis=1); m=ink.max()
    on=ink>frac*m
    rs=[];s=None
    for y,v in enumerate(on):
        if v and s is None:s=y
        if not v and s is not None:
            if y-s>=3: rs.append((s,y))
            s=None
    return rs
for f,stem in [("rsl_015","v4_02_03"),("rsl_017","v4_02_05"),("rsl_036","v4_03_05")]:
    L=[l for l in (R/"data/he"/f"{stem}.txt").read_text(encoding="utf-8").splitlines() if l.strip() and not l.startswith("@") and l.strip()!="---"]
    for fr in (0.08,0.12,0.18):
        print(f, len(L), fr, len(rows(R/"data/pages/v4-rsl"/f"{f}.jpg",fr)))
