import json, sys
sys.path.insert(0, "scripts")
import w_units as W
us = json.loads((W.WORK / "units-v5.json").read_text(encoding="utf-8"))["units"]
for u in us:
    d = W.WORK / f"u{u['unit']:03d}"
    if (d / "input.txt").exists():
        continue
    d.mkdir(parents=True, exist_ok=True)
    lines = []
    for s in u["pages"] + ([u["next"]] if u["next"] else []):
        tag = "  [next unit's page: read only to finish your last paragraph or note]" if s == u["next"] else ""
        lines.append(f"=== page {s} (image {W.image(s)}){tag}")
        raw = (W.OCR / "weiss-v5" / f"{s}.txt").read_text(encoding="utf-8").splitlines()
        lines += [f"[{s}:{i}] {t}" for i, t in enumerate(raw, 1)]
    (d / "input.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("wrote", d.name, len(lines))
