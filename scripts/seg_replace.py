"""Put new alignment lines for some rows into data/seg/part-NN.align.txt, leaving the other rows as they are.

  py -3.13 -I scripts/seg_replace.py --rows data/seg/runs/stale.txt --from data/seg/runs/r2/merged

--rows: 'part:row' lines (from seg_stale.py); --from: a folder of part-NN.align.txt (from seg_llm.py merge)."""
import argparse
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, str(Path(__file__).parent))
import seg_align as sa  # noqa: E402
import seg_llm as sl  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--rows", required=True)
    ap.add_argument("--from", dest="src", required=True)
    a = ap.parse_args()
    want = {}
    for ln in Path(a.rows).read_text(encoding="utf-8").split():
        p, r = ln.split(":")
        want.setdefault(int(p), set()).add(r)
    done = missing = 0
    for num, rows in sorted(want.items()):
        new = sl.read_align(Path(a.src) / f"part-{num:02d}.align.txt")
        f = sa.SEG / f"part-{num:02d}.align.txt"
        cur = sl.read_align(f)
        for r in rows:
            if r in new:
                cur[r] = new[r]
                done += 1
            else:
                cur.pop(r, None)  # no new line: the row is shown as one paragraph until it is aligned
                missing += 1
        f.write_text("".join(f"{r}: {cur[r]}\n" for r in sorted(cur, key=lambda x: int(x[1:]))), encoding="utf-8")
    print(f"{done} rows replaced, {missing} without a new line (left as one paragraph)")


if __name__ == "__main__":
    main()
