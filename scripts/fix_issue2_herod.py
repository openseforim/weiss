"""GitHub openseforim/weiss#2 (30-Nov-2026): Herod's name was read הירודום (final mem) by the OCR; the scans print
הירודוס with a samekh (checked on pp. 10_02 and 12_22, vol. 1). Fixes all 11 places in vol. 1, and in part 25
(ch. 25, the destruction of the Temple) the land of the Herodian and Roman period is 'Judea', not 'Judah'.
Run once, then w_assemble.py 1, seg_align.py dump 25 + apply 25, build_site.py."""
import json
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parents[1]

n = 0
for stem in ["v1_09_19", "v1_09_20", "v1_10_02", "v1_12_22"]:
    p = ROOT / "data" / "he" / f"{stem}.txt"
    t = p.read_text(encoding="utf-8")
    k = t.count("הירודום")
    n += k
    p.write_text(t.replace("הירודום", "הירודוס"), encoding="utf-8")
    print(stem, k)
print("Hebrew fixes:", n)

EN = [
    ("the destruction of the land of Judah and its people", "the destruction of the land of Judea and its people"),
    ("the days of Herod, Judah was still a respected", "the days of Herod, Judea was still a respected"),
    ("fortified cities in Judah and made", "fortified cities in Judea and made"),
]
p = ROOT / "data" / "work" / "u046.json"
t = p.read_text(encoding="utf-8")
for old, new in EN:
    old_j, new_j = json.dumps(old, ensure_ascii=False)[1:-1], json.dumps(new, ensure_ascii=False)[1:-1]
    if t.count(old_j) != 1:
        sys.exit(f"u046: {old!r} found {t.count(old_j)} times")
    t = t.replace(old_j, new_j)
json.loads(t)
p.write_text(t, encoding="utf-8")
print("English fixes:", len(EN))
