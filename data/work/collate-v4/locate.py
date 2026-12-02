import sys, csv, re, json
sys.stdout.reconfigure(encoding="utf-8")
from pathlib import Path
from PIL import Image
import numpy as np
R = Path(r"C:\Users\ezrab\Ezra Brandt\Claude\judaica\weiss-dor-dor")
rows = list(csv.DictReader(open(R/"data/work/collate-v4/list.tsv", encoding="utf-8"), delimiter="\t"))
def printed_lines(stem):
    L = (R/"data/he"/f"{stem}.txt").read_text(encoding="utf-8").splitlines()
    out=[]; fn=False
    for l in L:
        if l.startswith("@") or not l.strip(): continue
        if l.strip()=="---": fn=True; continue
        out.append((l, fn))
    return out
def textrows(img):
    a = np.asarray(Image.open(img).convert("L"), dtype=float)
    ink = (a < 128).sum(axis=1)
    on = ink > 3
    rs=[]; s=None
    for y,v in enumerate(on):
        if v and s is None: s=y
        if not v and s is not None:
            if y-s>=4: rs.append((s,y))
            s=None
    return rs
res=[]
for i,r in enumerate(rows):
    words = r["he"].replace("/", " ").split()
    hits=[]
    for stem in r["pages"].split(","):
        pl = printed_lines(stem)
        for j,(l,fn) in enumerate(pl):
            score = sum(1 for w in words if w in l)
            if score: hits.append((score, stem, j, len(pl), fn, l))
    hits.sort(key=lambda h:-h[0])
    best = hits[:3]
    print(i, r["unit"], r["item"], r["he"])
    for h in best: print("   ", h[:5], h[5][:90])
    res.append(dict(i=i, hits=[h[1:5] for h in best]))
json.dump(res, open(R/"data/work/collate-v4/locate.json","w",encoding="utf-8"), ensure_ascii=False)
