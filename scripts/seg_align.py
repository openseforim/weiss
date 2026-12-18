"""Sentence alignment of a part: the reader can show each row as sentence pairs, the Hebrew beside the
English that translates it. The code is in the build kit (openseforim/kit, module oskit.seg: its first lines
describe the commands, the file data/seg/part-NN.align.txt and the settings).

  py -3.13 -I scripts/seg_align.py dump NN | check NN | apply NN | refjobs NN | refapply NN

This reader: a dash cuts nothing. The rows come from the volume files (wtext). The names below the class are
for the older scripts of this reader (seg_llm.py, seg_refine.py, seg_replace.py, seg_stale.py, remap_refine.py).
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(Path(__file__).parent))
import build_site as B  # noqa: E402
from oskit import seg  # noqa: E402
import json  # noqa: E402
import wtext  # noqa: E402

PARTS = {p["num"]: p for p in json.loads((ROOT / "data" / "parts.json").read_text(encoding="utf-8"))}


class Align(seg.Aligner):
    def title(self, num):
        return PARTS[num]["title"]

    def rows_of(self, num):
        """[(row id, Hebrew unit text, English block)] for the paragraph rows of a part (headings are left out)."""
        part = PARTS[num]
        units, _, _ = wtext.parse_volume(wtext.stems_of(part["vol"]))
        units = units[part["start"]:part["end"]]
        en = B.read_blocks(ROOT / "data" / "en" / f"part-{num:02d}.en.txt")
        if len(en) != len(units):
            sys.exit(f"part {num}: {len(units)} Hebrew units, {len(en)} English blocks")
        return [(f"u{i}", u["he"], x) for i, (u, x) in enumerate(zip(units, en), 1) if u["kind"] == "p"]


A = Align(ROOT, B)
SEG, h, merge_short, pieces, readable = A.seg, seg.h, seg.merge_short, seg.pieces, seg.readable
cuts, rows_of, split_row = A.cuts, A.rows_of, A.split_row

if __name__ == "__main__":
    A.cli()
