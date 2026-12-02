"""Move the extra cuts of data/seg/part-NN.refine.json (English character offsets from seg_refine.py) to the current
English of each row, after a text change that does not touch the sentence structure (a name or a term replaced).

  py -3.13 -I scripts/remap_refine.py REV NN [NN ...]   REV = the git revision with the old English (e.g. HEAD)

The old English of a row comes from REV's data/en/part-NN.en.txt; each offset is moved through a character diff old -> new.
Rows whose Hebrew changed are left alone. Then run seg_align.py apply NN."""
import difflib, json, subprocess, sys, tempfile
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, str(Path(__file__).parent))
import seg_align as sa
from build_site import read_blocks

rev = sys.argv[1]
for num in map(int, sys.argv[2:]):
    rf = sa.SEG / f"part-{num:02d}.refine.json"
    if not rf.exists():
        print(f"part {num}: no refine.json"); continue
    old_txt = subprocess.run(["git", "show", f"{rev}:data/en/part-{num:02d}.en.txt"], capture_output=True, text=True,
                             encoding="utf-8", cwd=sa.ROOT).stdout
    with tempfile.NamedTemporaryFile("w", suffix=".txt", delete=False, encoding="utf-8") as t:
        t.write(old_txt)
    old_blocks = read_blocks(Path(t.name))
    cur = {rid: (he, en) for rid, he, en in sa.rows_of(num)}
    idx = {f"u{i}": i - 1 for i in range(1, len(old_blocks) + 1)}
    ref = json.loads(rf.read_text(encoding="utf-8"))
    moved = 0
    for rid, x in ref.items():
        he, en = cur[rid]
        if x["en"] == sa.h(en) or x["he"] != sa.h(he):
            continue
        old = old_blocks[idx[rid]]
        if sa.h(old) != x["en"]:
            print(f"part {num} {rid}: old English does not match the refine hash; left"); continue
        sm = difflib.SequenceMatcher(None, old, en, autojunk=False)
        def mv(p):
            for tag, i1, i2, j1, j2 in sm.get_opcodes():
                if i1 <= p < i2 or (p == i2 and tag == "equal"):
                    return j1 + (p - i1) if tag == "equal" else j1
            return len(en)
        x["extra"] = [[a, mv(b)] for a, b in x["extra"]]
        x["en"] = sa.h(en)
        moved += 1
    rf.write_text(json.dumps(ref, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"part {num}: {moved} rows remapped")
