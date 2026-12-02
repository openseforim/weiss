"""Pair count of a part's seg.json (working tree or a git revision): py -3.13 data/work/seg_count.py NN [REV]"""
import json, subprocess, sys
n = int(sys.argv[1]); f = f"data/seg/part-{n:02d}.seg.json"
d = json.loads(subprocess.run(["git", "show", f"{sys.argv[2]}:{f}"], capture_output=True, text=True, encoding="utf-8").stdout
               if len(sys.argv) > 2 else open(f, encoding="utf-8").read())
rows = d.get("rows", d) if isinstance(d, dict) else d
print(sum(len(r.get("he_cuts", [])) + 1 for r in rows.values() if isinstance(r, dict)))
