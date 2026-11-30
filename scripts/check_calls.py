"""Every footnote call in the Hebrew of a volume has an English token in some unit, and every footnote is translated.
  py -3.13 scripts/check_calls.py 2"""
import json, re, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parents[1]
WORK, HE = ROOT / "data" / "work", ROOT / "data" / "he"
v = int(sys.argv[1])
units = json.loads((WORK / f"units-v{v}.json").read_text(encoding="utf-8"))["units"]
tokens, notes, done = {}, set(), []
for u in units:
    p = WORK / f"u{u['unit']:03d}.json"
    if not p.exists():
        continue
    done.append(u)
    d = json.loads(p.read_text(encoding="utf-8"))
    for r in d["rows"]:
        for s, n in re.findall(r"\{(v\d+_\d+_\d+):(\d+|\*)\}", r["en"]):
            tokens.setdefault(s, set()).add(n)
    notes |= {(f["page"], f["n"]) for f in d["footnotes"]}
bad = 0
for u in done:
    for s in u["pages"]:
        body, _, fn = (HE / f"{s}.txt").read_text(encoding="utf-8").partition("\n---\n")
        fns = set(re.findall(r"^(\d+|\*)\)", fn, re.M))
        calls = set(re.findall(r"(\d+|\*)\)", body)) & fns
        nxt = {u2["unit"] for u2 in done}
        miss = calls - tokens.get(s, set())
        untr = {n for n in fns if (s, n) not in notes}
        if miss or untr:
            bad += 1
            print(f"u{u['unit']} {s}: calls without token {sorted(miss)}; notes not translated {sorted(untr)}")
print(f"{len(done)} units checked, {bad} pages with problems")
