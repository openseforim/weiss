import sys, json, csv
sys.stdout.reconfigure(encoding="utf-8")
from pathlib import Path
from PIL import Image
import numpy as np
sys.path.insert(0, str(Path(__file__).parent))
from rows import textrows
R = Path(r"C:\Users\ezrab\Ezra Brandt\Claude\judaica\weiss-dor-dor")
OUT = R/"data/work/collate-v4/crops"
def plines(stem):
    L=(R/"data/he"/f"{stem}.txt").read_text(encoding="utf-8").splitlines()
    out=[];fn=False
    for l in L:
        if l.startswith("@") or not l.strip(): continue
        if l.strip()=="---": fn=True; continue
        out.append(fn)
    return out
def printed(stem):
    for l in (R/"data/he"/f"{stem}.txt").read_text(encoding="utf-8").splitlines():
        if l.startswith("@"): return int(l[1:].strip())
def est(img, stem, j, scale_ref=None):
    fl=plines(stem); nb=fl.count(False); nf=fl.count(True)
    rs=textrows(img)
    H=Image.open(img).size[1]
    big=[r for r in rs if r[1]-r[0]>=12]
    # body: rows of height 12..40 at top; header first row is page number
    top=big[1][0] if len(big)>1 else rs[0][0]
    pitch=np.median([b[0]-a[0] for a,b in zip(big[1:6],big[2:7])])
    bottom=rs[-1][1]
    isfn=fl[j]
    if not isfn:
        y=top+(j)*pitch
    else:
        k=j-nb
        pf=pitch*0.78
        y=bottom-(nf-k+0.5)*pf
    return int(y), pitch, isfn
def crop(img, y, pitch, isfn, name, scale):
    im=Image.open(img); W,H=im.size
    half = pitch*(4 if isfn else 3)
    box=(0,max(0,int(y-half)),W,min(H,int(y+half+pitch)))
    c=im.crop(box); c=c.resize((int(c.width*scale),int(c.height*scale)),Image.LANCZOS)
    c.save(OUT/name); return box
if __name__=="__main__":
    i=int(sys.argv[1]); stem=sys.argv[2]; j=int(sys.argv[3])
    p=printed(stem); rsl=R/"data/pages/v4-rsl"/f"rsl_{p+12:03d}.jpg"
    y,pitch,isfn=est(rsl,stem,j); dy=int(sys.argv[4]) if len(sys.argv)>4 else 0
    b=crop(rsl,y+dy,pitch,isfn,f"{i:02d}_rsl.png",2.2)
    print(i, stem, j, "p",p, rsl.name, "y",y, "pitch",pitch, "fn",isfn, b)
    if len(sys.argv)>5:
        daat=R/"data/pages/v4"/f"{stem}.png"
        y2,p2,_=est(daat,stem,j)
        b=crop(daat,y2+int(sys.argv[5]),p2,isfn,f"{i:02d}_daat.png",1.0); print(" daat",y2,p2,b)
