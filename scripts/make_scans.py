"""Page images for the scan panel: docs/scans/<stem>.png (900 px wide, 16 grey levels) from the Daat page images
data/pages/vV/<stem>.png.

  py -3.13 -I scripts/make_scans.py v1_02_01 v1_02_02 ...   (existing files are kept)
  py -3.13 -I scripts/make_scans.py --all                   every page that has a scan in docs/scans (.png or old .jpg)
  py -3.13 -I scripts/make_scans.py --force ...             make the files again

Paper to white and ink to black first (levels 40-200), then 16 grey levels in a PNG: the paper grain is gone, the type
stays as sharp as before, and the file is about half the size of the old JPEG (quality 70). Checked on 30-Nov-2026 on
the footnote type of v2_06_14. An old docs/scans/<stem>.jpg is deleted when its .png is written.
"""
import sys
from pathlib import Path

from PIL import Image

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "docs" / "scans"
OUT.mkdir(parents=True, exist_ok=True)
LO, HI = 40, 200
LUT = [0 if v <= LO else 255 if v >= HI else round((v - LO) * 255 / (HI - LO)) for v in range(256)]


def make(stem, force=False):
    out = OUT / f"{stem}.png"
    if out.exists() and not force:
        return
    im = Image.open(ROOT / "data" / "pages" / stem.split("_")[0] / f"{stem}.png").convert("L")
    im = im.resize((900, round(im.height * 900 / im.width)), Image.LANCZOS).point(LUT)
    im.quantize(16, dither=Image.Dither.NONE).save(out, optimize=True)
    old = OUT / f"{stem}.jpg"
    if old.exists():
        old.unlink()
    print(out.name, im.size, f"{out.stat().st_size // 1024} KB", flush=True)


if __name__ == "__main__":
    args = sys.argv[1:]
    force = "--force" in args
    stems = [a for a in args if not a.startswith("--")]
    if "--all" in args:
        stems = sorted({p.stem for p in OUT.iterdir() if p.suffix in (".png", ".jpg")})
    for i, s in enumerate(stems, 1):
        make(s, force)
        if i % 50 == 0:
            print(f"{i}/{len(stems)}", flush=True)
