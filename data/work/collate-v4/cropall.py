import sys, json
sys.stdout.reconfigure(encoding="utf-8")
from pathlib import Path
from PIL import Image
sys.path.insert(0,str(Path(__file__).parent))
from rowtest import rows
R = Path(r"C:\Users\ezrab\Ezra Brandt\Claude\judaica\weiss-dor-dor")
loc=json.load(open(R/"data/work/collate-v4/locate.json",encoding="utf-8"))
over={48:("v4_05_18",None)}
def plines(stem):
    out=[]
    for l in (R/"data/he"/f"{stem}.txt").read_text(encoding="utf-8").splitlines():
        if l.startswith("@") or not l.strip() or l.strip()=="---": continue
        out.append(l)
    return out
def printed(stem):
    for l in (R/"data/he"/f"{stem}.txt").read_text(encoding="utf-8").splitlines():
        if l.startswith("@"): return int(l[1:].strip())
which = [int(a) for a in sys.argv[1:]] if len(sys.argv)>1 else range(len(loc))
res={}
for e in loc:
    i=e["i"]
    if i not in which: continue
    if i==48:
        stem="v4_05_18"; pl=plines(stem); j=[k for k,l in enumerate(pl) if "סלסול" in l][0]
    else:
        stem,j=e["hits"][0][0],e["hits"][0][1]
    p=printed(stem); f=R/"data/pages/v4-rsl"/f"rsl_{p+12:03d}.jpg"
    rs=rows(f,0.12); k=min(max(j+1,0),len(rs)-1)
    a=rs[max(0,k-4)][0]-4; b=rs[min(len(rs)-1,k+4)][1]+4
    im=Image.open(f); c=im.crop((0,a,im.width,b)); c=c.resize((int(c.width*2.2),int(c.height*2.2)),Image.LANCZOS)
    c.save(R/"data/work/collate-v4/crops"/f"{i:02d}_rsl.png")
    res[i]=(stem,j,p,f.name,a,b)
    print(i,stem,j,p,f.name,a,b, len(rs), len(pl:=plines(stem)))
