# I. H. Weiss, *Dor Dor ve-Dorshav*: Hebrew and English

Isaac Hirsch Weiss (1815–1905), teacher of Talmud at the Vienna Bet ha-Midrash, wrote the first full history of the
Oral Law in Hebrew, from the Bible to the end of the sixteenth century, in five volumes (Vienna 1871–91). It has no
English translation. This repository holds a Hebrew text checked against the scan, an English translation paragraph
by paragraph, and the scripts that build the reader.

<!-- top block: made by openseforim-kit/scripts/readme_top_block.py; edit work.json, not these lines -->
**[Read it at openseforim.org/weiss](https://openseforim.org/weiss/)**

- **Status:** Complete · 5 volumes, 146 parts
- **Cite:** Isaac Hirsch Weiss, *Dor Dor ve-Dorshav*, Hebrew text with English translation, ed. Ezra Brand. Open Seforim, <https://openseforim.org/weiss/>. DOI: [10.5281/zenodo.24506038](https://doi.org/10.5281/zenodo.24506038)
- **Found a mistake?** [Open an issue](https://github.com/openseforim/weiss/issues) on this repository.
<!-- end of top block -->

## Status

| Part | Pages | Status |
|---|---|---|
| 0. Title page and contents | vol. 1, pp. [I]–XIV | 26-Nov-2026 |
| 1–25. Books One to Five, chapters 1–25 | vol. 1, pp. 1–227 | Pp. 1–3: pilot, 24-Nov-2026. Pp. 4–227: 26-Nov-2026 |
| 26. Errata | vol. 1, p. 227 | 26-Nov-2026 |
| 27–28. Index of subjects, index of names | vol. 1, pp. [228]–236 | 26-Nov-2026 |
| 29–57. Vol. 2: title page and contents, Books Six to Ten (chapters 1–26), index | vol. 2, pp. [I]–240 | 30-Nov-2026 |
| 58–84. Vol. 3: title page and contents, Books Eleven to Fourteen (chapters 1–25), additions | vol. 3 | 1-Dec-2026 |
| 85–89. Vol. 4: Books Fifteen and Sixteen, chapters 1–5 | vol. 4, pp. 1–54 | 1-Dec-2026 |
| 90–94. Vol. 4: Book Sixteen, chapters 6–10 | vol. 4, pp. 55–94 | 1-Dec-2026 |
| 95–99. Vol. 4: Books Sixteen and Seventeen, chapters 11–15 | vol. 4, pp. 94–137 | 1-Dec-2026 |
| 100–104. Vol. 4: Books Seventeen and Eighteen, chapters 16–20 | vol. 4, pp. 137–184 | 1-Dec-2026 |
| 105–109. Vol. 4: Books Eighteen and Nineteen, chapters 21–25 | vol. 4, pp. 184–244 | 1-Dec-2026 |
| 110–115. Vol. 4: Book Nineteen, chapters 26–31 | vol. 4, pp. 244–314 | 2-Dec-2026 |
| 116–117. Vol. 4: note on *Halakhot Gedolot* and *Halakhot Pesukot*; index | vol. 4, pp. 315–323 | 2-Dec-2026 |
| 118–123. Vol. 5: title page; Book Twenty, chapters 1–6 | vol. 5, pp. 1–70 | 2-Dec-2026 |
| 124–127. Vol. 5: Book Twenty-One, chapters 7–10 | vol. 5, pp. 70–106 | 2-Dec-2026 |
| – | vol. 5, pp. 106–294 | OCR only, not checked or translated |

Vol. 2 has 358 rows and 396 notes by Weiss. Its units 102–193 were proofread and translated by Claude Opus 5.5
through the Anthropic API (`scripts/api_units.py`, Message Batches, the same brief), and units 140–143 by Claude Code
subagents. In Daat's set for vol. 2, file 07 is a second scan of the whole volume; only its pp. 137–157 are used
(`data/work/stems-v2.json`), because no chapter file has them.

Vol. 4, chapters 1–5 (pp. 1–54: 61 rows, 86 notes by Weiss, 77 uncertain renderings) were done by 11 Claude Code
subagents of about five pages each (units 302–312), with `scripts/BRIEF.md` and `data/work/brief-v4-addendum.md`.
Chapters 6–10 (pp. 55–94: 47 rows, 35 notes by Weiss, 77 uncertain renderings) were done the same way by 8 subagents
(units 313–320). Chapters 11–15 (pp. 94–137: 55 rows, 67 notes by Weiss, 55 uncertain renderings) were done by
9 subagents (units 321–329); the rows of chapter 11 on p. 94 were moved into unit 320, which owns that page.
Chapters 16–20 (pp. 137–184: 54 rows, 77 notes by Weiss, 59 uncertain renderings) were done by 8 subagents of six
pages each (units 330–337); the rows of chapter 16 on p. 137 were moved into unit 329. Unit 337 stops at the end of
chapter 20 on p. 184 (`v4_09_08`, line 8): `data/he/v4_09_08.txt` holds body lines 1–8 and an empty note block (note 1
of that page belongs to chapter 21). The unit that begins chapter 21 must insert the rest of the body before the `---`
line, add note 1, and move its rows on that page into `u337.json`; this was done for chapter 21. Chapters 21–25
(pp. 184–244: 67 rows, 93 notes by Weiss, 92 uncertain renderings) were done by 12 subagents of five pages each
(units 338–349). Unit 349 stops at the end of chapter 25 on p. 244 (`v4_11_12`, OCR line 18; the OCR lost the first
printed line of that page, which the Hebrew file has): `data/he/v4_11_12.txt` holds the body to that line and note 20.
The unit that begins chapter 26 must insert the rest of the body before the `---` line and move its rows on that page
into `u349.json` (note in `data/work/units-v4.json`); unit 350 starts at `v4_11_13`.

Italics: transliterated words (a word Weiss discusses, a reading in brackets, technical terms such as *ḥalitzah*) are
in italics in vol. 4 (524 marks added on 1-Dec-2026 by one subagent; only asterisks were added, checked by script);
names, tractates and the common terms (halakhah, aggadah, Mishnah, Geonim ...) stay roman. Weiss's "sixth century" and
"seventh century" of the fifth millennium have the brackets [c. late 8th–early 9th century CE] and [c. late
9th–early 10th century CE].

From p. 94 on, many Daat pages have heavy show-through from the other side of the leaf (on about 18 of pp. 94–137
the OCR is useless). Those pages were read from a second scan, the copy of the Russian State Library
([rsl01006639457](https://viewer.rsl.ru/ru/rsl01006639457), 867×1343 JPEG, RSL page = printed page + 12), kept in
`data/pages/v4-rsl/` (not in git) with `MAP.tsv`. Its title page says Vilna (Romm) 1904, "fourth edition, corrected
with many additions"; on pp. 1–323 its pages and lines are the same as those of the Daat scan (a few figures and words differ; Daat is followed). Weiss's ח"ג with a bare section number is *Ḥemdah Genuzah*;
with a gate (ש"צ ח"ג ש"א) it is part 3 of *Sha'arei Ẓedek*.
Chapters 26–31 and the appendix note (pp. 244–316: 83 rows, 126 notes by Weiss, 92 uncertain renderings) were done
by 14 subagents (units 350–363), the index (pp. 317–323, 23 rows) by 2 (units 364–365), and the title page (unit
301; Daat has no contents page for vol. 4) by one more; the title page stands at the head of part 85, so that the
part numbers already published do not change. Vol. 4 is complete: 31 chapters in Books Fifteen to Nineteen.
The OCR missed the headings of chapters 30 and 31 (pp. 296, 312); the agents found them in the scans.

On 2-Dec-2026 the 58 uncertain readings about legibility in chapters 1–10 (units 302–320, done before the RSL scan
was found) were collated with RSL by one subagent: 44 settled (13 Hebrew and 9 English corrections, 32 ⚠ marks
removed), 13 still unclear, 1 where RSL (1904) differs and Daat is kept (`data/work/collate-v4/result.tsv`).

Vol. 5 (Vienna 1891), Books Twenty and Twenty-One (chapters 1–10, pp. 1–106) were done on 2-Dec-2026 by 22 Claude
Code subagents (units 401–422, `data/work/units-v5.json`, `scripts/BRIEF.md` + `data/work/brief-v5-addendum.md`):
139 rows, 131 notes by Weiss. The Daat set for vol. 5 has 308 page files, 296 unique pages (no second scan of the
volume); v5_01_01 is a blank leaf, v5_01_02 the title page (no contents page), the index is file 15 (pp. 290–294).
The OCR is clean (4–17% unknown words per page, no show-through). The print numbers two chapters "16" and goes from
chapter 22 to 25; the numbers are kept as printed. Unit 415 stops at the end of Book Twenty (`v5_04_30`, OCR line 6)
and unit 422 at the end of Book Twenty-One (`v5_06_22`, OCR line 16): the unit that begins Book Twenty-Two (unit 423,
from `v5_07_02`) must complete `data/he/v5_06_22.txt` and move its rows on that page into `u422.json`.

Vol. 1 has 415 rows, 238 notes by Weiss, and 406 uncertain renderings, each marked with ⚠ and a note. Pp. 4–236
were done by 46 Claude subagents, each with about five pages. Each agent checked the Hebrew against the scan and
translated its pages, following `scripts/BRIEF.md`. `scripts/w_assemble.py` checks the joins: each row has one Hebrew
unit, and each footnote call has one note.

## Sources

- **Base text:** the Daat virtual library scan. Its title page has no imprint (Daat's stamp stands in its place). It is a later printing, not the first edition of 1871: vol. 1 cites vols. 4 and 5 of the work and a journal of 1889. From the Daat virtual library
  ([vol. 1](https://www.daat.ac.il/daat/vl/tohen.asp?id=349)), one PDF per chapter, about 300 dpi. Page files are named
  `vV_FF_PP` (volume, Daat file, page in that file). The hidden text layer of the PDFs (an older OCR) is not used: its
  words are reversed and out of order.
- **Vol. 4, second scan:** the Russian State Library copy of the Vilna 1904 printing ([rsl01006639457](https://viewer.rsl.ru/ru/rsl01006639457)), with the same pages and lines. The scan panel shows it for 41 pages where the Daat scan has heavy show-through (`data/work/scan-rsl-v4.json`), and it is the only source of Weiss's preface (pp. V–VI, dated Vienna, 22 Sivan 5647 [1887]) and the dedication, which the Daat scan lacks (unit 366, at the head of part 85).
- **Other scans:** HathiTrust has the first edition (Columbia and California copies) and the Vilna 1904 and Berlin 1923
  printings.
- **Translations that exist:** none in English is known. Yiddish: *Di grinder un boyer fun Yudentum* (New York, 1920–22).

## Method

- **OCR:** [Kraken](https://kraken.re/) with the PP-OCRv6 medium model, line by line. Lines are found from the row ink
  profile (`scripts/split_lines.py`), not by Kraken's segmenter, then read with `ocr --no-segmentation --base-dir R`
  (`scripts/ocr_images.py`). The line pitch is the first strong peak of the profile's autocorrelation; an earlier
  version took the highest peak, which on about a third of the pages was the two-line repeat, and merged lines in pairs.
- **Checking:** every line compared with the scan by eye; doubtful words enlarged from the line image, never corrected
  from memory. Spelling, abbreviations and punctuation are as printed; the catchword at the foot of each page is dropped.
  Typical OCR errors in this type: ג read as נ, ר as ד, ח as ת, ז as ו.
- **Notes:** the print numbers Weiss's notes page by page; the reader numbers them through the part.
- **English:** close to the Hebrew; Weiss's references are kept as he gives them, with verse references added in
  [gray brackets]. The translation is by Claude (Anthropic), directed and reviewed by Ezra Brand.

## Files

- `data/he/vV_FF_PP.txt`: checked Hebrew, one file per printed page (`@ N` printed page number; `#` heading; blank line
  = paragraph break; `---` then the page's notes).
- `data/en/part-NN.en.txt`, `part-NN.fn.en.txt`, `part-NN.notes.json`: English rows, English notes, uncertain renderings.
- `data/he/*.txt`: '#+ text' continues a heading that is printed on two lines. A footnote call is `N)` after a word.
  In the English it is the token `{STEM:N}`. The reader numbers the notes through each part.
- `data/work/uNNN.json`: the subagent units (Hebrew pages, English rows and notes). `data/parts.json`: the parts (the
  volume is cut before each chapter heading).
- `scripts/w_units.py`, `scripts/BRIEF.md`, `scripts/w_assemble.py`, `scripts/w_titles.py`: unit inputs, the agents'
  brief, the joining and checking of the units, and the part titles. `scripts/wtext.py` reads the Hebrew pages.
- `scripts/build_site.py`: builds `docs/`. `scripts/make_scans.py`: page images for the scan panel.

## Licence

Text and translation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The Hebrew original is in the
public domain.

## For developers

The pages are built by GitHub Actions on every push and once a day (`.github/workflows/build.yml`, with the shared
build kit [openseforim/kit](https://github.com/openseforim/kit)); `docs/*.html` and `docs/work.json` are not
committed. To preview locally: `py -3.13 scripts/build_site.py` (needs the kit:
`py -3.13 -m pip install -e ../openseforim-kit`).
