"""Compare the test runs in data/work/test/*/ with the reference unit (data/he + data/work/uNNN.json).

  py -3.13 scripts/compare_tests.py 102           -> table + data/work/test/diff_102.txt (Hebrew lines that differ)"""
import difflib
import json
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parents[1]
WORK = ROOT / "data" / "work"
n = int(sys.argv[1])
ref = json.loads((WORK / f"u{n:03d}.json").read_text(encoding="utf-8"))
ref_resp = json.loads((WORK / f"u{n:03d}" / "response.json").read_text(encoding="utf-8"))


def lines(d, s):
    p = d / f"{s}.txt"
    return p.read_text(encoding="utf-8").splitlines() if p.exists() else []


def words(rows):
    return sum(len(r["en"].split()) for r in rows)


out = []
print(f"{'run':16} {'cost':>6} {'sec':>5} {'rows':>4} {'fn':>3} {'en words':>8} {'warn':>4} {'he lines diff':>13} {'he chars diff':>13}")
ref_w = words(ref["rows"])
print(f"{'opus-high (ref)':16} {ref_resp['cost']:6.2f} {'':>5} {len(ref['rows']):4} {len(ref['footnotes']):3} {ref_w:8} "
      f"{sum(len(r['notes']) for r in ref['rows']):4}")
for d in sorted((WORK / "test").iterdir()):
    if not d.is_dir():
        continue
    p = d / f"u{n:03d}.json"
    if not p.exists():
        print(f"{d.name:16} no output")
        continue
    t = json.loads(p.read_text(encoding="utf-8"))
    nl = nc = 0
    out.append(f"##### {d.name}")
    for s in ref["pages"]:
        a, b = lines(ROOT / "data" / "he", s), lines(d / "he", s)
        sm = difflib.SequenceMatcher(None, a, b)
        for op, i1, i2, j1, j2 in sm.get_opcodes():
            if op == "equal":
                continue
            nl += max(i2 - i1, j2 - j1)
            for x, y in zip(a[i1:i2] + [""] * (j2 - j1 - (i2 - i1)), b[j1:j2] + [""] * (i2 - i1 - (j2 - j1))):
                cs = difflib.SequenceMatcher(None, x, y)
                nc += sum(max(i2_ - i1_, j2_ - j1_) for o, i1_, i2_, j1_, j2_ in cs.get_opcodes() if o != "equal")
                out.append(f"{s}\n  ref: {x}\n  {d.name}: {y}")
    print(f"{d.name:16} {t.get('cost', 0):6.2f} {t.get('seconds', 0):5} {len(t['rows']):4} {len(t['footnotes']):3} "
          f"{words(t['rows']):8} {sum(len(r['notes']) for r in t['rows']):4} {nl:13} {nc:13}")
(WORK / "test" / f"diff_{n}.txt").write_text("\n".join(out) + "\n", encoding="utf-8")
print(f"Hebrew differences: {WORK / 'test' / f'diff_{n}.txt'}")
