import sys, json, re
sys.stdout.reconfigure(encoding="utf-8")
from pathlib import Path
R = Path(r"C:\Users\ezrab\Ezra Brandt\Claude\judaica\weiss-dor-dor")
W = R / "data" / "work"; B = W / "collate-v4" / "backup"; HE = R / "data" / "he"
bad = 0
for b in sorted(B.glob("u*.json")):
    new = json.loads((W / b.name).read_text(encoding="utf-8"))
    old = json.loads(b.read_text(encoding="utf-8"))
    for key in ("rows", "footnotes"):
        if len(new[key]) != len(old[key]):
            print("COUNT", b.name, key); bad += 1
        for i, (o, n) in enumerate(zip(old[key], new[key])):
            marks = sorted(set(re.findall(r"⚠(\d+)", n["en"])), key=int)
            if marks != sorted(n["notes"], key=int) or marks != [str(k) for k in range(1, len(marks)+1)]:
                print("MARKS", b.name, key, i, marks, list(n["notes"])); bad += 1
            if len(re.findall(r"⚠\d+", n["en"])) != len(marks):
                print("DUPMARK", b.name, key, i); bad += 1
            if re.findall(r"\{[^}]+\}", o["en"]) != re.findall(r"\{[^}]+\}", n["en"]):
                print("TOKENS", b.name, key, i); bad += 1
            if o["en"].count("\n") != n["en"].count("\n"):
                print("BREAKS", b.name, key, i); bad += 1
for b in sorted(B.glob("v4_*.txt")):
    o = b.read_text(encoding="utf-8").split("\n"); n = (HE / b.name).read_text(encoding="utf-8").split("\n")
    if len(o) != len(n):
        print("LINES", b.name); bad += 1
    if re.findall(r"(?:\d+|\*)\)", "\n".join(o)) != re.findall(r"(?:\d+|\*)\)", "\n".join(n)):
        print("CALLS", b.name, [x for x in re.findall(r"(?:\d+|\*)\)", "\n".join(n)) if x not in re.findall(r"(?:\d+|\*)\)", "\n".join(o))]); bad += 1
    for a, c in zip(o, n):
        if (a.strip() == "") != (c.strip() == ""):
            print("PARA", b.name); bad += 1
print("problems:", bad)
