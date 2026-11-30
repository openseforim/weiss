"""Rows whose sentence alignment no longer fits their pieces (after a change to the text or to the cutter).

  py -3.13 -I scripts/seg_stale.py 0-83 [--out FILE]   -> 'part:row' lines of the rows to align again; a summary

A row fails when its line in data/seg/part-NN.align.txt does not cover its current pieces (seg_llm.check), or when
the row now has more than one piece and has no line."""
import argparse
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, str(Path(__file__).parent))
import seg_align as sa  # noqa: E402
import seg_llm as sl  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("parts")
    ap.add_argument("--out")
    a = ap.parse_args()
    stale, total = [], 0
    for num in sl.parse_parts(a.parts):
        f = sa.SEG / f"part-{num:02d}.align.txt"
        if num not in sa.PARTS or not f.exists():
            continue
        lines = sl.read_align(f)
        for rid, he, en in sa.rows_of(num):
            hc, ec = sa.split_row(he, en)
            nh, ne = len(hc) + 1, len(ec) + 1
            if nh == 1 and ne == 1:
                continue
            total += 1
            line = lines.get(rid)
            if line is None or sl.check(line, nh, ne):
                stale.append(f"{num}:{rid}")
    print(f"{len(stale)} of {total} aligned rows need a new alignment")
    if a.out:
        Path(a.out).write_text("\n".join(stale) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
