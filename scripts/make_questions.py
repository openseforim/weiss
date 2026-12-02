"""QUESTIONS_FOR_MODELS.md: the open notes of the reader (unclear readings, references that do not fit, uncertain
identifications and history), as questions for outside models, in the form of maagal-tov/QUESTIONS_FOR_MODELS*.md.

  py -3.13 -I scripts/make_questions.py      -> QUESTIONS_FOR_MODELS.md (rewritten from the current notes)
  py -3.13 -I scripts/make_questions.py --vol 5 --from 128  -> QUESTIONS_FOR_MODELS_V5_FROM_PART_128.md

A note is "open" if its text says that something is unclear, uncertain, probable or not identified (OPEN below).
Each question has an id P<part>-<note>, e.g. P38-4 = part 38, ⚠4, so an answer can be matched to the note."""
import json
import re
import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import wtext  # noqa: E402

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parents[1]
EN = ROOT / "data" / "en"
SITE = "https://openseforim.org/weiss"
DAAT = "https://www.daat.ac.il/daat/vl/dorvolume{v}/dorvolume{v}{f}.pdf#page={p}"
# vol. 4 only: the Russian State Library copy (Vilna 1904, same pages and lines), clean where Daat has show-through
RSL = "https://viewer.rsl.ru/ru/rsl01006639457?page={p}"
OPEN = re.compile(r"unclear|uncertain|not certain|perhaps|probably|presumably|possibly|may be |might|not identified|"
                  r"unidentified|check|\?|not clear|could also|guess|not readable|faint|worn|either|not found|unknown|"
                  r"cannot", re.I)
KINDS = [
    ("A", "Readings: letters, words and figures that are unclear in the print",
     re.compile(r"scan|print|OCR|letter|faint|worn|readable|reads |read as|misprint|type", re.I)),
    ("B", "References: Weiss's citation does not fit the source as we find it",
     re.compile(r"folio|verse|chapter|mishnah|halakhah|reference|cited|\bch\.|\d+[ab]\b|Yerushalmi|Tosefta|Sifr|Mekhilta", re.I)),
    ("C", "Identifications and history: people, books, places, events, and Weiss's historical claims",
     re.compile(r"identif|author|book|journal|edition|vol\.|probably [A-Z]|presumably [A-Z]|Weiss's|history|histor", re.I)),
    ("D", "Sense: phrases whose meaning or construction is uncertain", re.compile(r".")),
]


def blocks(p):
    return [b.replace("\n", " ").strip() for b in p.read_text(encoding="utf-8").split("\n\n") if b.strip()]


def around(text, k, width=260):
    i = text.find(f"⚠{k}")
    s = text[max(0, i - width):i + 3 + len(k) + 60]
    s = re.sub(r"\{v\d_\d\d_\d{2,3}:(\d+|\*)\}", "", s)
    return ("…" if i > width else "") + s.strip() + "…"


def main():
    parts = json.loads((ROOT / "data" / "parts.json").read_text(encoding="utf-8"))
    vols = {v: wtext.parse_volume(wtext.stems_of(v)) for v in sorted({p["vol"] for p in parts})}
    printed = {k: x for v in vols.values() for k, x in v[2].items()}
    last = max(vols)
    span = f"vols. 1–{last}" if last > 1 else "vol. 1"
    about = {1: "vol. 1 (from the Bible to the destruction of the Second Temple)",
             2: "vol. 2 (from the destruction to the close of the Mishnah and the Tannaitic midrashim)",
             3: "vol. 3 (the Amoraim and the Talmud)",
             4: "vol. 4 (the Saboraim, the Geonim and the Karaites, to the end of the fifth millennium)",
             5: "vol. 5 (the Rishonim, from 1240 CE to the expulsion from Spain and after)"}
    done = ", ".join(about[v] for v in sorted(vols) if v in about)
    qs = {k: [] for k, _, _ in KINDS}
    only = int(sys.argv[sys.argv.index("--vol") + 1]) if "--vol" in sys.argv else None
    # --from N: only parts N on (a new batch, when the earlier parts' questions were already answered)
    first = int(sys.argv[sys.argv.index("--from") + 1]) if "--from" in sys.argv else 0
    for part in parts:
        num, v = part["num"], part["vol"]
        if (only and v != only) or num < first:
            continue
        notes = json.loads((EN / f"part-{num:02d}.notes.json").read_text(encoding="utf-8"))
        rows = blocks(EN / f"part-{num:02d}.en.txt")
        fns = blocks(EN / f"part-{num:02d}.fn.en.txt")
        units = vols[v][0][part["start"]:part["end"]]
        for k, val in notes.items():
            if not OPEN.search(val["note"]):
                continue
            where, ctx = None, ""
            for i, r in enumerate(rows):
                if re.search(rf"⚠{k}(?!\d)", r):
                    where, ctx = f"row {i + 1}", around(r, k)
                    # the page: the last page mark in the Hebrew unit before the uncertain word, else the unit's start
                    stem = units[i]["start"] if i < len(units) else part["pages"][0]
                    if i < len(units):  # the page on which the noted Hebrew stands: the last page mark before it
                        h = units[i]["he"]
                        pos = h.find(val["he"].strip()) if val["he"].strip() else -1
                        if pos < 0:
                            pos = h.find(val["he"].split()[0]) if val["he"].split() else -1
                        if pos > 0:
                            marks = re.findall(r"\{page:([^}]+)\}", h[:pos])
                            stem = marks[-1] if marks else stem
                    break
            else:
                for f in fns:
                    if re.search(rf"⚠{k}(?!\d)", f):
                        m = re.match(r"(v\d_\d\d_\d{2,3}):(\S+)\)", f)
                        stem = m.group(1) if m else part["pages"][0]
                        where, ctx = f"Weiss's note {m.group(2) if m else '?'}", around(f, k)
                        break
            if where is None:
                continue
            kind = next(kk for kk, _, rx in KINDS if rx.search(val["note"]))
            f, p = stem.split("_")[1], int(stem.split("_")[2])
            qs[kind].append({
                "id": f"P{num}-{k}", "part": num, "title": part["title"].replace("*", ""), "vol": v,
                "page": printed.get(stem, "?"), "where": where, "he": val["he"], "note": val["note"], "ctx": ctx,
                "scan": f"{SITE}/scans/{stem}.png", "daat": DAAT.format(v=v[0] if isinstance(v, str) else v, f=f, p=p),
                "url": f"{SITE}/part-{num:02d}.html#n{k}"})
    out = [f"""# Hard questions on I. H. Weiss, *Dor Dor ve-Dorshav*, {span}: a request for help

**For:** frontier models (GPT, Gemini, Codex). **From:** Ezra Brand, Open Seforim (openseforim.org/weiss/),
{date.today():%d-%b-%Y}.

## The text

Isaac Hirsch Weiss (1815–1905), *Dor Dor ve-Dorshav*, the first full history of the Oral Law in Hebrew (Vienna
1871–91, five volumes). Our base text is the Daat virtual library scan of a later printing (vol. 1 cites vols. 4–5,
so after 1891). We OCR'd it with Kraken, proofread every line against the scan, and translated it paragraph by
paragraph. Done: {done}; {len(parts)} parts.

**The type.** A small, worn square type, smaller still in Weiss's footnotes. The letters most easily confused are
**ג/נ**, **ר/ד**, **ח/ה/ת**, **ז/ו**, **ט/מ**, **ס/ם**, **ב/כ**. Talmud folios are printed in Hebrew numerals with
a dot (a) or colon (b): (ברכות לא:) = Berakhot 31b. Weiss cites chapter and mishnah as פ"א מ"ב, Yerushalmi as
פ"א ה"ב. Many of his references are short, from memory, or to older editions; some are misprints.

**What we did with each note.** Where the print is clear and the source says something else, we kept the print and
wrote a note. The questions below are the notes we could **not** settle: the reading is uncertain, the reference
does not fit, or an identification is a guess. Each gives our current note, the Hebrew word(s), our English around
the ⚠ mark, and links to the page image.

## How to answer

For each question you take up (you need not take up all of them):

1. **Your reading or identification**, in Hebrew where relevant, and in English.
2. **Confidence:** high / medium / low.
3. **Reasoning:** the letters you see, the context, the parallel or the source.
4. **Sources** we can check: author, title, edition, page or section; for rabbinic texts the standard reference
   (Bavli folio, Mishnah chapter:mishnah, Yerushalmi chapter:halakhah in the Vilna/Venice numbering — say which).
   **Never invent a source, a page number or a quotation.** If you are not sure that a book says something, say
   "I believe … but cannot confirm".
5. If you do not know, write **"unknown"** and stop. A short honest "unknown" is more useful to us than a plausible
   guess. If two readings are possible, give both and say which you prefer.

For a reading question, look at the page image (the **scan** link). For vol. 4 there is also a second scan (**RSL**,
the Russian State Library copy of the Vilna 1904 printing, with the same pages and lines): it is clean where the Daat
scan has show-through, but its resolution is lower, and where the two differ we follow Daat. Please quote the Hebrew of the question when you
refer to it, and keep the question id (e.g. **P38-4**).

## Contents
"""]
    for kk, title, _ in KINDS:
        out.append(f"- **{kk}. {title}** ({len(qs[kk])} questions)")
    for kk, title, _ in KINDS:
        out.append(f"\n\n## {kk}. {title}\n")
        last = None
        for q in qs[kk]:
            if q["part"] != last:
                out.append(f"\n### Part {q['part']}: {q['title']} (vol. {q['vol']})\n")
                last = q["part"]
            out.append(f"#### {q['id']} (vol. {q['vol']}, p. {q['page']}; {q['where']})\n\n"
                       f"- **Hebrew:** {q['he']}\n"
                       f"- **Our English:** {q['ctx']}\n"
                       f"- **Our note now:** {q['note']}\n"
                       f"- **Page:** [scan]({q['scan']}) · [Daat PDF]({q['daat']}) · [reader]({q['url']})"
                       + (f" · [RSL second scan]({RSL.format(p=int(q['page']) + 12)})" if q["vol"] == 4 and str(q["page"]).isdigit() else "")
                       + "\n")
    name = f"QUESTIONS_FOR_MODELS_V{only}.md" if only else "QUESTIONS_FOR_MODELS.md"
    if first:
        name = name.replace(".md", f"_FROM_PART_{first}.md")
    pre = ROOT / "data" / "work" / f"questions-v{only}-preface.md"
    if only and pre.exists():  # the editor's own questions, put before the contents
        out[0] = out[0].rstrip().removesuffix("## Contents").rstrip() + "\n"
        i = next(j for j, x in enumerate(out) if x.startswith("- **A."))
        out.insert(i, pre.read_text(encoding="utf-8").strip() + "\n\n## Contents of the questions from the notes\n")
    (ROOT / name).write_text("\n".join(out) + "\n", encoding="utf-8")
    print({k: len(v) for k, v in qs.items()}, "->", ROOT / name)


if __name__ == "__main__":
    main()
