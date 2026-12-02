import sys
sys.stdout.reconfigure(encoding="utf-8")
from PIL import Image
import numpy as np
def textrows(img, thr=150, minink=4):
    a = np.asarray(Image.open(img).convert("L"), dtype=float)
    h,w=a.shape
    a=a[:, int(w*0.08):int(w*0.92)]
    ink = (a < thr).sum(axis=1)
    on = ink > minink
    rs=[]; s=None
    for y,v in enumerate(on):
        if v and s is None: s=y
        if not v and s is not None:
            if y-s>=3: rs.append((s,y))
            s=None
    return rs
if __name__=="__main__":
    for f in sys.argv[1:]:
        rs=textrows(f); print(f, len(rs), [r for r in rs][:5], rs[-3:])
