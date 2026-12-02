"""Build the Weiss reader, Dor Dor ve-Dorshav: docs/part-NN.html per translated part, docs/index.html, docs/work.json.

  py -3.13 -I scripts/build_site.py

Hebrew: checked pages data/he/vV_FF_PP.txt (Daat page files), line for line as printed, with marks:
  '# text'   a heading (book, chapter, chapter summary), one unit each
  blank line a paragraph break (paragraphs run on across pages)
  '---'      the footnote rule: the lines after it are the page's footnotes, each starting 'N)'
English: data/en/part-NN.en.txt, one block per Hebrew unit (headings and paragraphs, in order), blank lines between;
data/en/part-NN.fn.en.txt, one block per footnote ('N) ...'), in order; ⚠n uncertain, explained in part-NN.notes.json.
Page starts are kept as {page:FILESTEM} in the text and shown as 'p. N' boxes that link to the Daat PDF page and carry
a page image for the shared scan panel (docs/scans/<stem>.png, made by scripts/make_scans.py)."""
import hashlib
import html
import json
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
e = html.escape
DAAT = "https://www.daat.ac.il/daat/vl/dorvolume{v}/dorvolume{v}{f}.pdf#page={p}"
TOK = re.compile(r"\{page:(v(\d)_(\d\d)_(\d{2,3}))\}")
# vol. 4: pages whose Daat scan has heavy show-through, and the preface that Daat lacks, are shown from the Russian
# State Library copy (Vilna 1904, same pages and lines): data/work/scan-rsl-v4.json {stem: rsl_NNN.jpg}
RSL_PAGES = json.loads((ROOT / "data" / "work" / "scan-rsl-v4.json").read_text(encoding="utf-8"))
RSL = "https://viewer.rsl.ru/ru/rsl01006639457?page={p}"
TOKEN = re.compile(r"\{(v\d_\d\d_\d{2,3}):(\d{1,2}|\*)\}")  # footnote token in the English: {STEM:N}

sys.path.insert(0, str(Path(__file__).parent))
import wtext  # noqa: E402
import cite  # noqa: E402

PARTS = json.loads((ROOT / "data" / "parts.json").read_text(encoding="utf-8"))  # written by scripts/w_assemble.py
PRINTED = {}  # page file -> printed page number (from the checked pages' first line '@ N')
VOLS = {}     # volume -> (units, notes) of the whole volume (wtext.parse_volume)


def volume(v):
    if v not in VOLS:
        units, notes, printed = wtext.parse_volume(wtext.stems_of(v))
        PRINTED.update(printed)
        VOLS[v] = (units, notes)
    return VOLS[v]


HEAD = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Noto+Serif:ital,wght@0,400;0,600;1,400&family=Noto+Serif+Hebrew:wght@400;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="style.css">
<link rel="stylesheet" href="/assets/os.css">
<script src="/assets/os.js" defer></script>
</head>
<body>
"""


def read_blocks(path):
    blocks, cur = [], []
    for raw in path.read_text(encoding="utf-8").split("\n"):
        line = raw.strip()
        if line:
            cur.append(line)
        elif cur:
            blocks.append(" ".join(cur)); cur = []
    if cur:
        blocks.append(" ".join(cur))
    return blocks


def seg_hash(s):
    return hashlib.sha1(s.encode("utf-8")).hexdigest()[:12]


def seg_rows(num):
    """Sentence alignment of a part (data/seg/part-NN.seg.json, made by scripts/seg_align.py); {} if none."""
    f = ROOT / "data" / "seg" / f"part-{num:02d}.seg.json"
    return json.loads(f.read_text(encoding="utf-8"))["rows"] if f.exists() else {}


def seg_split(text, cs):
    b = [0] + cs + [len(text)]
    return [text[b[k]:b[k + 1]].strip() for k in range(len(b) - 1)]


def page_label(stem):
    return PRINTED.get(stem) or str(int(stem.split("_")[2]))


def fmt_he(text, stem_for_calls):
    out = e(text, quote=False)
    def box(m):
        stem, v, f, p = m.group(1), m.group(2), m.group(3), int(m.group(4))
        if stem in RSL_PAGES:
            href, src = RSL.format(p=int(RSL_PAGES[stem][4:7])), "RSL scan, Vilna 1904"
        else:
            href, src = DAAT.format(v=v, f=f, p=p), "Daat scan"
        return (f'<a class="scanlink" href="{href}" data-scan-img="scans/{stem}.png" '
                f'data-scan-label="p. {page_label(stem)}" title="Page {page_label(stem)} ({src})">p. {page_label(stem)}</a>')
    out = TOK.sub(box, out)
    # footnote calls, renumbered through the part by parse_pages as ⟦n⟧
    return re.sub(r"⟦(\d+)⟧", lambda m: f'<sup class="fn"><a href="#fn-{m.group(1)}">{m.group(1)}</a></sup>', out)


def italics(text):
    return re.sub(r"\*([^*\s][^*]*?)\*", r"<i>\1</i>", text)


def fmt_en(text):
    text = cite.link(italics(e(text, quote=False)))  # citations -> Sefaria links (popup by /assets/os-verses.js)
    text = re.sub(r"\[([^\]]+)\]", r'<span class="ref">[\1]</span>', text)
    text = re.sub(r"\{(\d{1,2})\}", r'<sup class="fn" id="fnref-\1"><a href="#fn-\1">\1</a></sup>', text)
    return re.sub(r"\s*⚠(\d+)", r' <a class="warn" href="#n\1" id="r\1" title="note or uncertain rendering">⚠\1</a>', text)


def part_page(part):
    num = part["num"]
    title, subtitle = part["title"], part["subtitle"]
    vunits, vnotes = volume(part["vol"])
    units = [(u["kind"], u["he"]) for u in vunits[part["start"]:part["end"]]]
    # footnote calls ⟦STEM:N⟧ are numbered through the part in the order of the calls
    order = {}
    for _, h in units:
        for c in re.findall(r"⟦([^⟧]+)⟧", h):
            order.setdefault(c, len(order) + 1)
    raw_units = units
    renum = lambda s: re.sub(r"⟦([^⟧]+)⟧", lambda m: f"⟦{order[m.group(1)]}⟧", s)
    units = [(k, renum(h)) for k, h in units]
    notes = [(c.split(":")[0], str(n), vnotes[c]) for c, n in order.items()]
    en_tok = lambda x: TOKEN.sub(lambda m: "{" + str(order[m.group(1) + ":" + m.group(2)]) + "}", x)
    raw_en = read_blocks(ROOT / "data" / "en" / f"part-{num:02d}.en.txt")
    en = [en_tok(x) for x in raw_en]
    segs = seg_rows(num)
    fn_en = [TOKEN.sub(lambda m: "{" + str(order[m.group(1) + ":" + m.group(2)]) + "}", x)
             for x in read_blocks(ROOT / "data" / "en" / f"part-{num:02d}.fn.en.txt")]
    warn = json.loads((ROOT / "data" / "en" / f"part-{num:02d}.notes.json").read_text(encoding="utf-8"))
    if len(units) != len(en) or len(notes) != len(fn_en):
        sys.exit(f"part {num}: Hebrew {len(units)} units / {len(notes)} footnotes, English {len(en)} / {len(fn_en)}")
    stems = part["pages"]
    for stem in stems:
        if not (DOCS / "scans" / f"{stem}.png").exists():
            sys.exit(f"part {num}: no page image docs/scans/{stem}.png; run scripts/make_scans.py")
    rows, cur = [], vunits[part["start"]]["start"]
    for i, ((kind, h), x) in enumerate(zip(units, en), 1):
        cls = "row head" if kind == "h" else "row"
        starts = [m.group(1) for m in TOK.finditer(h)]
        pg = ([cur] if cur and not h.startswith("{page:") else []) + starts
        cur = starts[-1] if starts else cur
        nums = [page_label(x) for x in pg]
        lab = f"row {i}, " + (f"p. {nums[0]}" if len(nums) == 1 else f"pp. {nums[0]}–{nums[-1]}")
        if i == 1 and not h.startswith("{page:"):
            # the part begins in the middle of a printed page: a box for that page too, so that the scan panel
            # opens on the page where the part begins (not on the next page)
            h = f"{{page:{pg[0]}}} " + h
        pre = f"{{page:{pg[0]}}} " if h.startswith("{page:") and not raw_units[i - 1][1].startswith("{page:") else ""
        sg = segs.get(f"u{i}")
        if sg and (sg["he"] != seg_hash(raw_units[i - 1][1]) or sg["en"] != seg_hash(raw_en[i - 1])):
            print(f"part {num}: row u{i} changed since it was aligned; shown as one paragraph (run scripts/seg_align.py)")
            sg = None
        if sg:
            hp = [pre + renum(s) if k == 0 else renum(s) for k, s in enumerate(seg_split(raw_units[i - 1][1], sg["he_cuts"]))]
            ep = [en_tok(s) for s in seg_split(raw_en[i - 1], sg["en_cuts"])]
            he_html = " ".join(f'<span class="s" data-s="{k}">{fmt_he(s, None)}</span>' for k, s in enumerate(hp, 1))
            en_html = " ".join(f'<span class="s" data-s="{k}">{fmt_en(s)}</span>' for k, s in enumerate(ep, 1))
            cls += " segd"
        else:
            he_html, en_html = fmt_he(h, None), fmt_en(x)
        rows.append(f'<div class="{cls}" id="u{i}" data-label="{lab}"><a class="ln" href="#u{i}">{i}</a>'
                    f'<p class="en">{en_html}</p><p class="he" lang="he" dir="rtl">{he_html}</p></div>')
    fnrows = []
    for (stem, n, h), x in zip(notes, fn_en):
        x = re.sub(r"^(v\d_\d\d_\d{2,3}:)?(\d+|\*)\)\s*", "", x)
        fnrows.append(f'<div class="row fnrow" id="fn-{n}" data-label="note {n} (p. {page_label(stem)})"><a class="ln back" href="#fnref-{n}" title="Back to the text">{n}<span aria-hidden="true"> ↩</span></a>'
                      f'<p class="en">{fmt_en(x)} <a class="fnback" href="#fnref-{n}">↩ back to the text</a></p><p class="he" lang="he" dir="rtl">{e(h, quote=False)}'
                      f' <span class="fnpage">(p. {page_label(stem)})</span></p></div>')
    marks = set(re.findall(r"⚠(\d+)", " ".join(en + fn_en)))
    if marks - set(warn):
        sys.exit(f"part {num}: notes missing for ⚠{sorted(marks - set(warn))}")
    warn_rows = "\n".join(f'<li id="n{k}"><a href="#r{k}">⚠{k}</a> <span lang="he" dir="rtl" class="he-inline">{e(v["he"])}</span>'
                          f' — {e(v["note"], quote=False)}</li>' for k, v in warn.items())
    labs = [page_label(s) for s in stems]
    # the Hebrew chapter title above the English one: the chapter heading and the summary line after it (as in the
    # Taḥkemoni reader); parts without a chapter heading take their first heading
    lead = []
    for kind, h in units:
        if kind != "h":
            break
        lead.append(re.sub(r"\{page:[^}]+\}\s*|⟦[^⟧]+⟧", "", h).strip())
    ch = next((j for j, t in enumerate(lead) if t.startswith("פרק")), None)
    he_title = lead[ch] if ch is not None else (lead[0] if lead else "דור דור ודורשיו")
    he_sub = lead[ch + 1] if ch is not None and ch + 1 < len(lead) else ""
    he_head = (f'<p class="title-he" lang="he" dir="rtl">{e(he_title)}</p>'
               + (f'\n<p class="sub-he" lang="he" dir="rtl">{e(he_sub)}</p>' if he_sub else ""))
    pages = labs[0] if len(labs) == 1 else f"{labs[0]}–{labs[-1]}"
    nums = [q["num"] for q in PARTS]
    i = nums.index(num)
    def short(q):
        t = q["title"].replace("*", "")
        t = t.split(":")[0] if t.startswith("Chapter ") else t
        return t if q["vol"] == part["vol"] or t.startswith("Vol. ") else f"Vol. {q['vol']}: {t}"
    prev = (f'<a href="part-{nums[i - 1]:02d}.html" rel="prev" title="{e(PARTS[i - 1]["title"].replace("*", ""))}">'
            f'← {e(short(PARTS[i - 1]))}</a>') if i > 0 else ""
    nxt = (f'<a href="part-{nums[i + 1]:02d}.html" rel="next" title="{e(PARTS[i + 1]["title"].replace("*", ""))}">'
           f'{e(short(PARTS[i + 1]))} →</a>') if i + 1 < len(nums) else ""
    pn = f'<span class="pn">{prev}{nxt}</span>' if prev or nxt else ""
    page_t = title.replace('*', '')
    if sum(1 for q in PARTS if q["title"] == part["title"]) > 1:  # e.g. two "Index of the Contents": add the volume
        page_t += f", vol. {part['vol']}"
    page = HEAD.format(title=f"{e(page_t)} — Weiss, Dor Dor ve-Dorshav") + f"""<header class="chapter">
<nav class="crumb" aria-label="Parts"><span><a href="index.html">All parts</a> · Vol. {part["vol"]}, part {num}</span>{pn}</nav>
{he_head}
<h1>{italics(e(title))}</h1>
<p class="sub">{italics(e(subtitle))}</p>
<details class="about"><summary>About this text</summary>
<p class="meta">Vol. {part["vol"]}, pp. {pages} (Daat scan of a printing after 1891). One row is one heading or one paragraph of the print; Weiss's own
footnotes follow the text, numbered through the part (the print numbers them page by page). Boxes marked "p. N" in the Hebrew show where a printed page begins; they link to the page in
the Daat scan, and the <b>Scan</b> button at the top shows it beside the text. References in
<span class="ref">[gray brackets]</span> are the translator's. <a class="warn" href="#notes">⚠</a> marks a note: an uncertain
rendering, or where Weiss's history goes beyond his sources. The Hebrew was checked against the scan line by line; spelling and abbreviations are as printed.</p>
</details>
</header>
<main class="prose">
{chr(10).join(rows)}
{'<h2 class="fnhead">Weiss' + "'" + 's notes</h2>' if fnrows else ''}
{chr(10).join(fnrows)}
</main>
<footer id="notes">
<h2>Notes and uncertain renderings</h2>
<ul class="notes">
{warn_rows}
</ul>
<nav class="crumb foot" aria-label="Parts"><span><a href="index.html">All parts</a></span>{pn}</nav>
</footer>
</body>
</html>
"""
    (DOCS / f"part-{num:02d}.html").write_text(page, encoding="utf-8")
    print(f"wrote docs/part-{num:02d}.html: {len(units)} units, {len(notes)} footnotes")
    return len(units)


VOL_DESC = {1: "From the beginnings of the Oral Law to the destruction of the Second Temple",
            2: "The tannaim, from Yavneh to the Mishnah and the halakhic midrashim",
            3: "The amoraim, the two Talmuds and the aggadic midrashim",
            4: "The Saboraim, the Geonim and the Karaites, to the end of the fifth millennium",
            5: "The Rishonim, from the sixth millennium (1240 CE) to the last expulsion from Spain"}


def toc_html():
    """The contents, in the shared layout (openseforim-site/tools/toc.py): a group per volume, Books as labels."""
    sys.path.insert(0, str(ROOT.parent / "openseforim-site" / "tools"))
    import toc
    groups, extras = [], []
    for v in sorted({p["vol"] for p in PARTS}):
        sections, n = [], 0
        for p in [p for p in PARTS if p["vol"] == v]:
            if not p["title"].startswith("Chapter"):
                extras.append((f'part-{p["num"]:02d}.html', f'{italics(e(re.sub(r"^Vol. [0-9]: ", "", p["title"])))} (vol. {v})'))
                continue
            if p["subtitle"].startswith("Book") or not sections:
                sections.append({"label": p["subtitle"].partition(":")[0] if p["subtitle"].startswith("Book") else "", "items": []})
            n += 1
            sections[-1]["items"].append({"href": f'part-{p["num"]:02d}.html', "n": n,
                                          "title": italics(e(re.sub(r"^Chapter [A-Za-z-]+: ", "", p["title"])))})
        groups.append({"title": f"Volume {v}", "desc": VOL_DESC.get(v, ""), "open": v == 1, "sections": sections})
    return toc.render(groups, note="Volume 5: Books Twenty and Twenty-One (chapters 1–10) so far; the rest is not yet translated.",
                      extras=("Title pages, Weiss's tables of contents, corrections and indexes", extras))


def index_page(counts):
    page = HEAD.format(title="Weiss, Dor Dor ve-Dorshav: Hebrew and English") + f"""<header class="home">
<h1>I. H. Weiss, <i>Dor Dor ve-Dorshav</i></h1>
<p class="sub">The history of the Oral Law, in Hebrew with an English translation · <span lang="he" dir="rtl">דור דור ודורשיו</span></p>
</header>
<article>
<p class="about-link"><a href="introduction.html">About the book →</a></p>
{toc_html()}

<details class="os-edition"><summary>About this edition: the Hebrew text, the method, other translations</summary>
<h2>The Hebrew text</h2>
<ul>
<li><b>Base text:</b> the Daat virtual library
(<a href="https://www.daat.ac.il/daat/vl/tohen.asp?id=349">vol. 1</a>), one PDF per chapter, about 300 dpi. For vol. 2, Daat also has a PDF of the whole volume; pp. 137–157 are taken from it, because no chapter PDF has them. Its title page has no imprint (Daat's stamp stands in its place). It is a later printing, not the first edition of 1871: vol. 1 cites vols. 4 and 5 of the work (1887–91) and a journal of 1889. The hidden text layer of the Daat
PDFs (an older OCR) is not used: its words are reversed and out of order.</li>
<li><b>OCR:</b> Kraken with the PP-OCRv6 model, line by line, then checked against the scan by eye (vol. 3: by Gemini 4 Argon, from the page images, line by line).</li>
<li><b>Vol. 4, second scan:</b> the Russian State Library copy of the Vilna 1904 printing (<a href="https://viewer.rsl.ru/ru/rsl01006639457">rsl01006639457</a>), with the same pages and lines. The scan panel shows it for 41 pages where the Daat scan has heavy show-through, and it is the only source of Weiss's preface to vol. 4 (dated Vienna, 22 Sivan 5647 [1887]) and the dedication, which the Daat scan lacks.</li>
<li><b>Other scans:</b> HathiTrust has the first edition (Columbia and California copies) and the Vilna 1904 and Berlin 1923 printings.</li>
</ul>

<h2>Method</h2>
<ul>
<li><b>Rows.</b> One row is one heading or one paragraph of the print. Weiss's footnotes follow the text of each part.</li>
<li><b>English.</b> Close to the Hebrew; Weiss's references to sources are kept as he gives them. Weiss's term for the Christians, <span lang="he" dir="rtl">המשיחיים</span> ('the Messianists'), is rendered 'Christians', and <span lang="he" dir="rtl">היהודים המשיחיים</span> 'Jewish Christians'.</li>
<li><b>Notes</b> have the mark ⚠ and stand at the end of the page: uncertain renderings, and, where it matters, what a source cited by Weiss says and where his history goes beyond it.</li>
<li><b>Translator.</b> The translation is by Claude (Anthropic) for vols. 1–2 and vols. 4–5 (Claude Code subagents, about five pages each), and by Gemini 4 Argon (Google) for vol. 3, directed by Ezra Brand, who reviewed vols. 1–2.</li>
</ul>

<h2>Translations that exist</h2>
<ul><li>None in English is known. Yiddish: <i>Di grinder un boyer fun Yudentum</i> (New York, 1920–22).</li></ul>
</details>
</article>
</body>
</html>
"""
    (DOCS / "index.html").write_text(page, encoding="utf-8")
    print("wrote docs/index.html")


def introduction_page():
    """docs/introduction.html from INTRODUCTION.md (an introduction to Weiss and the book for general readers)."""
    import markdown
    md = (ROOT / "INTRODUCTION.md").read_text(encoding="utf-8")
    title = re.match(r"# (.*)\n", md).group(1)
    md = re.sub(r"^# .*\n", "", md, count=1)
    body = markdown.markdown(md, extensions=["extra"])
    page = HEAD.format(title="Introduction — Weiss, Dor Dor ve-Dorshav") + f"""<header>
<nav class="crumb" aria-label="Parts"><span><a href="index.html">All parts</a> · Introduction</span></nav>
<h1>{italics(e(title))}</h1>
<p class="sub"><span lang="he" dir="rtl">דור דור ודורשיו</span></p>
</header>
<article class="intro-text">
{body}
<p><a href="index.html">All parts</a> · <a href="part-01.html">Begin with Book One, chapter 1 →</a></p>
</article>
</body>
</html>
"""
    (DOCS / "introduction.html").write_text(page, encoding="utf-8")
    print("wrote docs/introduction.html")


def work_json():
    w = {"schema": 1, "slug": "weiss", "order": 35, "kind": "translation",
         "title": "I. H. Weiss, *Dor Dor ve-Dorshav*", "short_title": "*Dor Dor ve-Dorshav*", "title_he": "דור דור ודורשיו",
         "author": "Isaac Hirsch Weiss (1815–1905)",
         "status_label": "In progress · vols. 1–4 of 5 complete, vol. 5 begun",
         "start": "part-01.html", "start_label": "Book One, chapter 1",
         "summary": "The classic history of the Oral Law, from the Bible to the sixteenth century, with an English translation paragraph by paragraph.",
         "base_edition": {"label": "Daat scan of a printing after 1891 (first edition Vienna 1871–91)", "scan_url": "https://www.daat.ac.il/daat/vl/tohen.asp?id=349"},
         "method": "Paragraph-aligned Hebrew and English; Hebrew from Kraken OCR checked against the scan.",
         "cite": "Isaac Hirsch Weiss, *Dor Dor ve-Dorshav*, Hebrew text with English translation, ed. Ezra Brand. Open Seforim",
         "url": "https://openseforim.org/weiss/", "repo": "https://github.com/openseforim/weiss", "doi": "10.5281/zenodo.24506038",
         "licence": {"name": "CC BY-SA 4.0", "url": "https://creativecommons.org/licenses/by-sa/4.0/"}}
    (DOCS / "work.json").write_text(json.dumps(w, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def main():
    DOCS.mkdir(exist_ok=True)
    counts = {p["num"]: part_page(p) for p in PARTS}
    index_page(counts)
    introduction_page()
    work_json()


if __name__ == "__main__":
    main()
    import subprocess
    tool = ROOT.parent / "openseforim-site" / "tools" / "postbuild.py"
    if not tool.exists():
        sys.exit(f"Open Seforim postbuild not found: {tool} (clone openseforim-site beside this repo)")
    subprocess.run([sys.executable, str(tool), "weiss", str(DOCS)], check=True)
