import sys, json
sys.stdout.reconfigure(encoding="utf-8")
W = r"C:\Users\ezrab\Ezra Brandt\Claude\judaica\weiss-dor-dor\data\work"
bad = 0
for u in range(302, 338):
    d = json.load(open(f"{W}\\u{u}.json", encoding="utf-8"))
    b = json.load(open(f"{W}\\italics-backup\\u{u}.json", encoding="utf-8"))
    for k in ("rows", "footnotes"):
        assert len(d[k]) == len(b[k])
        for i, (x, y) in enumerate(zip(d[k], b[k])):
            assert set(x) == set(y) and all(x[f] == y[f] for f in x if f != "en"), (u, k, i)
            ex, ey = x.get("en") or "", y.get("en") or ""
            if ex.replace("*", "") != ey.replace("*", ""):
                print("TEXT DIFF", u, k, i); bad += 1
            if ex.count("*") % 2:
                print("ODD *", u, k, i); bad += 1
    for f in d:
        if f not in ("rows", "footnotes"):
            assert d[f] == b[f], (u, f)
print("OK" if not bad else f"{bad} problems")
