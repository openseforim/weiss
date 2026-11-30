"""Read the checked Hebrew pages of a volume (data/he/vV_FF_PP.txt) as one stream of units.

Page file format (see README): '@ N' printed page; '# text' heading; empty line = paragraph break (an empty line right
after '@ N' means the page begins a new paragraph); '---' then the footnotes, each 'N)' or '*)'; unnumbered lines
right after '---' continue the last footnote of the page before.

parse_volume(stems) -> (units, notes, printed)
  units:   list of {"kind": "h"|"p", "he": text, "start": stem}; the text carries '{page:STEM}' where a printed page
           begins and '⟦STEM:N⟧' for a footnote call.
  notes:   {"STEM:N": Hebrew text of the footnote}, in page order.
  printed: {stem: printed page label}"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HE = ROOT / "data" / "he"
CALL = re.compile(r"(?<=\S)\s?(\d{1,2}|\*)\)")  # a call is kept only if the page has that note
NOTE = re.compile(r"^(\d{1,2}|\*)\)\s*(.*)")
# Exceptions to the call rule, checked on the scan. FORCE: a call that stands inside parentheses;
# NOT_CALL: text in which 'N)' is a reference although the page has a note N.
FORCE = {"v2_04_02": {"1"}}
NOT_CALL = {"v2_02_25": ["449, 2)"]}


def stem_key(stem):
    """Sort page stems by number: v2_07_10 < v2_07_11 < v2_07_100 (a text sort puts 100 before 11)."""
    v, f, p = stem.split("_")
    return int(v[1:]), int(f), int(p)


def stems_of(vol):
    """The volume's pages in order. data/work/stems-vV.json, if present, lists the pages to use: in vol. 2 Daat file 07
    is a second scan of the whole volume, and only its pp. 137-157 (v2_07_140..160) are not in the chapter files."""
    canon = ROOT / "data" / "work" / f"stems-v{vol}.json"
    if canon.exists():
        import json
        return json.loads(canon.read_text(encoding="utf-8"))
    return sorted((p.stem for p in HE.glob(f"v{vol}_*.txt")), key=stem_key)


def parse_volume(stems):
    units, notes, printed = [], {}, {}
    para, para_start, last_note = [], None, None

    def flush():
        nonlocal para, para_start
        if para:
            units.append({"kind": "p", "he": " ".join(para), "start": para_start})
        para, para_start = [], None

    for stem in stems:
        lines = (HE / f"{stem}.txt").read_text(encoding="utf-8").splitlines()
        if lines and lines[0].startswith("@"):
            printed[stem] = lines[0][1:].strip()
            lines = lines[1:]
        strip = [l.strip() for l in lines]
        body, fn = (lines[:strip.index("---")], lines[strip.index("---") + 1:]) if "---" in strip else (lines, [])
        first = True
        for l in body:
            s = l.strip()
            if not s:
                flush()
                continue
            have = {m.group(1) for m in (NOTE.match(x.strip()) for x in fn) if m}
            def call(m):
                n, before = m.group(1), m.string[:m.start()]
                if n not in have or any((before + m.group(0)).endswith(t) for t in NOT_CALL.get(stem, [])):
                    return m.group(0)
                if before.count("(") > before.count(")") and n not in FORCE.get(stem, ()):
                    return m.group(0)
                return f"⟦{stem}:{n}⟧"
            s = CALL.sub(call, s)
            tok = f"{{page:{stem}}} " if first else ""
            first = False
            if s.startswith("#+") and units and units[-1]["kind"] == "h" and not para:
                units[-1]["he"] += " " + s[2:].strip()  # '#+ text': a heading that runs over two printed lines
            elif s.startswith("#"):
                flush()
                units.append({"kind": "h", "he": tok + s.lstrip("#").strip(), "start": stem})
            else:
                if not para:
                    para_start = stem
                para.append(tok + s)
        for l in fn:
            s = l.strip()
            if not s:
                continue
            m = NOTE.match(s)
            if m:
                last_note = f"{stem}:{m.group(1)}"
                if last_note in notes:
                    raise ValueError(f"{stem}: footnote {m.group(1)} twice")
                notes[last_note] = m.group(2)
            elif last_note:
                notes[last_note] += " " + s
            else:
                raise ValueError(f"{stem}: footnote line without a note: {s[:40]}")
    flush()
    return units, notes, printed
