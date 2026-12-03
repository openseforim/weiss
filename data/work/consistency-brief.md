# Consistency pass over the English of all five volumes (03-Dec-2026)

The owner's style rules came in volume by volume. This pass makes each volume follow all of them. One agent per
volume works only on that volume's unit files `data/work/uNNN.json` (vol. 1 = u001–u047, vol. 2 = u101–u194,
vol. 3 = u201–u260, vol. 4 = u301–u366, vol. 5 = u401–u460). Other agents do the other volumes in parallel.

REPO = `C:\Users\ezrab\Ezra Brandt\Claude\judaica\weiss-dor-dor`. Use `py -3.13 -I` with
`sys.stdout.reconfigure(encoding="utf-8")` in every script. No git, no network. Do not change the Hebrew page files
(`data/he/`), the `he` fields, or anything outside your volume's unit files and your own output files.

## What may change, and what may not

- Change only the English text (`en` of rows and footnotes) and the ⚠ notes (`notes`).
- Keep every footnote token `{STEM:N}`, every ⚠N mark, and the number and order of sentences: do not add, remove or
  move a sentence end (. ? !) — the sentence pairs depend on them. Replace words inside a sentence only.
- Write the files back with `json.dump(d, f, ensure_ascii=False, indent=1)`. Back up every unit file you change to
  `data/work/consistency-backup/` first.
- Work by script with an explicit list of replacements you have looked at, not by a blind global replace.

## The rules (the owner's, from `data/work/brief-v5-addendum.md` and the reviews of 02–03 Dec 2026)

1. **Edom.** Weiss's אדום / אדומי for Christendom (medieval context) = "the Christians", "the Christian lands",
   "Christian rule"; in the Talmudic and Roman period Weiss's Edom usually means **Rome**: write "Rome [lit. Edom]"
   or "the Romans [lit. Edom]" where the context is Rome. **Biblical Edom stays** (Genesis, Obadiah, the Edomites of
   the Bible), and **Idumea / the Idumeans** (Herod's family, Second Temple history) stay as they are. Decide each case
   from the Hebrew of the row and the sentence; when unsure, leave it and list it.
2. **Ishmael.** Weiss's ישמעאלים = "Muslims" (religion, rule, wine) or "Arabs" (people, army, sciences); "the language
   of Ishmael" / לשון הגר = "Arabic" (first time in a row: "Arabic [lit. the language of Hagar]" for לשון הגר).
   Biblical Ishmael and the Ishmaelites of Genesis stay.
3. **Christians, not "messianic".** המשיחיים / הדת המשיחית = "the Christians" / "the Christian religion" (already done;
   check that no "Messianist" / "messianic" for Christians is left).
4. **Hebrew, not "the holy tongue"**, for לשון הקודש (already done; keep quoted titles).
5. **Codes: "Hilkhot X", not "Laws of X".** A section of the *Mishneh Torah* (or of another code) that the Hebrew cites
   as הלכות X / הל' X is written *Hilkhot* + the transliterated name, in roman, as already used elsewhere in the
   reader: run `grep -oh "Hilkhot [A-Z][A-Za-zḤḥẒẓ'’ -]*" data/en/*.txt | sort | uniq -c` first and use the forms
   found there (e.g. Hilkhot Mamrim, Hilkhot Talmud Torah, Hilkhot Mekhirah, Hilkhot Ishut). Read the Hebrew of the row
   to get the name right; do not translate the name from the English. A "Laws of …" that is not a code section (e.g.
   a chapter of a modern book) stays. The *Mishneh Torah* books are *Sefer ha-Madda*, *Sefer Zemanim* … (italic).
6. **Italics for transliterated words** (vols. 1 and 2 only; vols. 3–5 have it): a transliterated Hebrew, Aramaic,
   Greek or Arabic word that Weiss discusses, a reading, or a term given in brackets is in italics: `the word *mi*`,
   `[*ke-av*]`. Not in italics: names of people and places, tractates, biblical books, and the common terms
   halakhah, aggadah, midrash, baraita, Mishnah, Talmud, Gemara, Torah, Tannaim, Amoraim, Geonim, Rishonim, Rabbi, Rav,
   Nasi, Exilarch, yeshivah, Sanhedrin, Shema, amen, Kabbalah and their plurals. Book titles are already italic. Use
   the vol. 3 units (`u201.json` …) as the model. Add only asterisks: the text with the asterisks removed must stay the
   same character for character.
7. **Name forms fixed in review** (use them wherever the person or place occurs): Cordoba (not Cordova, Córdoba);
   Rivash; Rashbaẓ, *Tashbeẓ*; Canpanton; *Ner Miẓvah*; Solomon Petit; Honaine; ẓ for צ in transliteration (Ẓir,
   Ẓufim, *qaẓar*), not ts or ṣ.

## Output

- `data/work/consistency-vN.tsv` (UTF-8 with BOM): unit, row start or footnote, rule, old text (short), new text,
  or "left" with the reason.
- At the end run `py -3.13 -I scripts/w_assemble.py N check` for your volume: 0 problems.
- Reply in under 150 words: counts per rule, places left for the owner, and anything that looked wrong.
