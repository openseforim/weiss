"""Weiss's המשיחיים (and היהודים המשיחיים, המשיחית) is 'Christians' (vol. 3 has it so); vols. 1-2 had 'Messianists',
'Messianic Jews' and others. Every 'Messian…' (capital M) in the English of vols. 1-2 was checked: all 60 refer to
Christians (lower-case 'messianic', for messianic hope, is not touched). Run once with --apply, then w_assemble.py 1
and 2, w_titles.py, seg_align.py apply, seg_refine.py for rows whose extra cuts were dropped, build_site.py."""
import json
import re
import sys
from collections import Counter
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
WORK = Path(__file__).resolve().parents[1] / "data" / "work"
SUBS = [
    (r"The first Messianists \[the earliest Jewish followers of Jesus\]", "The first Christians"),
    (r"\bthe first Messianists \[the earliest Jewish followers of Jesus\]", "the first Christians"),
    (r"\bMessianic Jews\b", "Jewish Christians"),
    (r"\bMessianist Jews\b", "Jewish Christians"),
    (r"\bJewish Messianists\b", "Jewish Christians"),
    (r"\bMessianic (party|community|doctrines|sect|faith|religion|believers)\b", r"Christian \1"),
    (r"\bMessianists\b", "Christians"),
    (r"\bMessianist\b", "Christian"),
]


def main(apply):
    cnt, left = Counter(), []
    for f in sorted(WORK.glob("u[01][0-9][0-9].json")):
        d = json.loads(f.read_text(encoding="utf-8"))
        changed = False
        for kind in ("rows", "footnotes"):
            for r in d.get(kind, []):
                t = r["en"]
                for pat, rep in SUBS:
                    t, n = re.subn(pat, rep, t)
                    if n:
                        cnt[pat] += n
                if t != r["en"]:
                    r["en"], changed = t, True
                left += [(d["unit"], m.group(0)) for m in re.finditer(r"\bMessian\w*", r["en"])]
                for v in r.get("notes", {}).values():
                    left += [(d["unit"], "note: " + m.group(0)) for m in re.finditer(r"\bMessian\w*", v["note"])]
        if changed and apply:
            d.setdefault("edits", []).append("1-Dec-2026: המשיחיים rendered 'Christians' throughout "
                                             "(scripts/fix_meshihim.py)")
            f.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
    for pat, n in cnt.items():
        print(f"{n:3d} {pat}")
    print("total", sum(cnt.values()), "| 'Messian…' left:", left, "|", "written" if apply else "dry run")


if __name__ == "__main__":
    main("--apply" in sys.argv)
