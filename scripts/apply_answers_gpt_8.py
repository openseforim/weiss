"""Apply GPT's eighth answers (02-Dec-2026, on QUESTIONS_FOR_MODELS_V4.md: E1, E8 and sections B, C, D), after
checking each one on Weiss's text (data/he), the two scans and the Sefaria texts on disk (Rosh on Mo'ed Katan,
Hadar Zekenim, Kol Bo, Rambam on Mishnah Sotah downloaded for this). Claims on books we do not have (Ḥida,
Bikkurei ha-Ittim, catalogues) are left out. Answers that add nothing checkable are not applied (gpt8-result.tsv).

Reads the unit files from data/work/gpt8-backup/ (copied there on the first run) and writes data/work/uNNN.json,
so a second run gives the same result.

  py -3.13 -I scripts/apply_answers_gpt_8.py     (then w_assemble 4 check)"""
import json
import re
import shutil
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
W = Path(__file__).resolve().parents[1] / "data" / "work"
B = W / "gpt8-backup"
UNITS = [304, 306, 308, 320, 332, 335, 336, 345, 346, 347, 353, 354, 355, 359, 360, 361, 362, 364, 365]
B.mkdir(exist_ok=True)
for n in UNITS:
    if not (B / f"u{n}.json").exists():
        shutil.copy2(W / f"u{n}.json", B / f"u{n}.json")
D = {n: json.loads((B / f"u{n}.json").read_text(encoding="utf-8")) for n in UNITS}


def item(d, text):
    hits = [r for r in d["rows"] + d["footnotes"] if text in r["en"]]
    assert len(hits) == 1, (text, len(hits))
    return hits[0]


def renumber(r):
    old, new, i = r.get("notes", {}), {}, 0

    def sub(m):
        nonlocal i
        i += 1
        new[str(i)] = old[m.group(1)]
        return f"⚠{i}"
    r["en"] = re.sub(r"⚠(\d+)", sub, r["en"])
    assert len(new) == len(old), ("note without mark", old.keys(), new.keys())
    r["notes"] = new


def edit(n, find, repl=None, note=None, drop=(), he=None):
    """In unit n: replace `find` by `repl` in the one item that contains it; set the text of note k (note=(k, text));
    drop notes (their ⚠ must be gone from repl); renumber. `he` asserts the Hebrew of the note touched."""
    r = item(D[n], find)
    assert r["en"].count(find) == 1, find
    if note and he:
        assert he in r["notes"][note[0]]["he"], (r["notes"][note[0]]["he"], he)
    for k in drop:
        assert f"⚠{k}" in find, (k, find)
    if repl is not None:
        r["en"] = r["en"].replace(find, repl)
    if note:
        r["notes"][note[0]]["note"] = note[1]
    for k in drop:
        r["notes"].pop(k)
    renumber(r)
    print(f"u{n}: {(repl or find)[:80]}")


# E8: the passage of the Rosh is Mo'ed Katan 2:7 (p. 294)
edit(359, "(Mo'ed Katan ch. 5⚠2, § 8)", he='מ"ק פ"ה ה"ח',
     note=("2", "Printed פ\"ה ה\"ח (ch. 5, § 8); Mo'ed Katan has only three chapters, and the pair is repeated by "
                "mistake from the reference three lines below (*Hagahot Maimuniyyot*, Hilkhot Evel 5:8). The passage "
                "meant is the Rosh on Mo'ed Katan 2:7 (Vilna numbering), on contractors who took on a mourner's work: "
                "\"Rashi explained it in another version\" (רש\"י פי' בלשון אחר; checked on the Sefaria text). The only "
                "other such place in the Rosh on this tractate (1:8) gives the second explanation that is in Rashi's "
                "own commentary."))
# P103-1: Ha-Ittur, letter mem, the entry "oral loan" (p. 172)
edit(335, "*Ha-Ittur*, letter mem, *Milveh*, fol. 80a⚠1)", "*Ha-Ittur*, letter mem, *Milveh al peh* [an oral loan])",
     drop=("1",))
# P112-3: Sifre Deuteronomy §80 (p. 269, note 2)
edit(354, "(Sifre, Re'eh, §159⚠2)", he="ספרי ראה",
     note=("2", "Printed פ' קנ\"ט (§159). The story of R. Mattia ben Ḥeresh setting out abroad, with R. Judah ben "
                "Bathyra and others, is in Sifre Deuteronomy §80 (Re'eh, on Deuteronomy 12:29; checked on the Sefaria "
                "text). The saying \"after R. Mattia to Rome\" is in Sanhedrin 32b."))
# P117-11: Saporta (p. 267 and the index)
edit(354, "R. Solomon Sporta⚠1", "R. Solomon Saporta⚠1", he="ספורטה",
     note=("1", "Printed ספורטה (both scans); Saporta is the usual form of this family name. The person is not "
                "identified further here."))
# P113-5, P113-18: Oẓar Neḥmad; Maharam of Rothenburg (p. 296)
edit(360, "(a responsum of Rashi in *Oẓar Neḥmad*⚠1;", "(a responsum of Rashi in *Oẓar Neḥmad*;", drop=("1",))
edit(360, "See the Responsa of Maharam, ...⚠1 §§853, 854", "See the Responsa of Maharam [of Rothenburg]⚠1 §§853, 854",
     he='פר"ב',
     note=("1", "Our file reads מהר\"ם פר\"ב; the letter before ר\"ב is blurred in both scans (in RSL it looks like ט or "
                "מ). Weiss writes מהר\"ם מר\"ב, Maharam of Rothenburg, elsewhere in this volume (pp. 279, 283, 308, "
                "309)."))
# P88-11: R. M. b. K. (p. 35, note 15)
edit(308, "cited by R. M. b. K.,⚠3", he='ר"מ ב"ק',
     note=("3", "Kept as initials. Weiss distinguishes R. M. b. K., who cites the responsum, from Rav Moses Gaon, "
                "whose responsum is quoted in it, and in the next lines speaks of \"all the responsa of רמב\"ק\" in the "
                "same collection. R. Meshullam ben Kalonymus of Lucca, whose responsa are part of *Teshuvot Ge'onim "
                "Kadmonim*, fits; not checked on that edition."))
# P108-10: vol. 3 of this work, the first supplement (p. 224, note 2)
edit(345, "in part 3,⚠1 essay 1, at the end of the book.",
     "in part 3 [of this work], essay 1, at the end of the book [vol. 3, p. 285].", drop=("1",))
# E1 = P114-14: the year of Ha-Asif (p. 300, note 9)
edit(361, "of the year (5)646⚠1 [1885/86 CE]", he='תרמ"ו',
     note=("1", "Printed תרמ\"ו, clearly, in the RSL copy (Vilna 1904). In the Daat scan the inner strokes of the "
                "letter have filled in and it looks like ס (תרס\"ו, 1906). The year is 5646 [1885/86]: Weiss refers to "
                "the annual *Ha-Asif* of that year, in a volume first printed in Vienna in 1887 (the preface is dated "
                "22 Sivan 5647)."))
# P114-17: ס"י = Sefer ha-Yashar, named as סה"י at the start of the note (p. 303, note 16)
edit(361, "later than the author of S. Y.⚠1", "later than the author of S. Y. [*Sefer ha-Yashar*]", drop=("1",))
# P117-13, P117-11: index p. 322
edit(365, "Solomon Sporta⚠1 267", "Solomon Saporta 267", drop=("1",))
edit(365, "Samuel *mi-Prim*⚠2 308, 310", "Samuel of Paris 308, 310", drop=("2",))
# P86-6: the ox chews the cud (Kol Bo §91; Hadar Zekenim on Deut. 22:10) (p. 14, note 7)
edit(304, "Because the ox ruminates⚠1 and the ass does not ruminate,",
     "Because the ox chews the cud and the ass does not chew the cud,", drop=("1",))
# P87-11: "our R. Ḥananiah" = Ḥananiah bar Mesharsheya, the subject of the note (p. 24, note 11)
edit(306, "and it may be that he is our R. Ḥananiah.⚠1",
     "and it may be that he is our R. Ḥananiah [bar Mesharsheya, the subject of this note].", drop=("1",))
# P94-11: חנוך (p. 91, note 3)
edit(320, "*Tanokh*⚠3: *nihul le-at*.", "*Ḥinnukh* [training]⚠3: *nihul le-at*.", he="נהול",
     note=("3", "Our file reads תנוך; the first letter of the letter-spaced word can be ת or ח in both scans. Read "
                "חנוך, \"training\", which the gloss נהול לאט, \"leading gently\", fits (cf. Genesis 33:14, אתנהלה "
                "לאטי)."))
# P102-1: the "lodging" of the Torah, Bava Metzia 85a (p. 155)
edit(332, "and the lodging⚠1 neither bore nor returned", he="אכסניא",
     note=("1", "אכסניא, \"lodging\", alludes to Bava Metzia 85a: when a man, his son and his grandson are scholars, "
                "\"from then on the Torah returns to its lodging\" (תורה מחזרת על אכסניא שלה). Hai had no son, so the "
                "lodging \"neither bore nor returned\". The lines are a fragment of the lament as Weiss quotes it, with "
                "omissions."))
# P104-3: "nor in any of its branches" (p. 178)
edit(336, "the study of Torah did not stop in the land, though not in all its aspects.⚠3",
     "the study of Torah did not stop in the land, nor [did it stop] in any of its branches.⚠3", he="אנפיה",
     note=("3", "גם לא בכל אנפיה, literally \"also not in all its aspects\", read with the preceding \"did not stop\": "
                "the paragraph stresses that learning went on in spite of all these evils."))
# P108-9: the scholars' work won the Geonim's favor (p. 233)
edit(347, "and their work won their favor⚠1;",
     "and their [the scholars'] work won their [the Geonim's] favor [cf. Proverbs 18:22];", drop=("1",))
# P108-18: p. 56 (p. 229, note 9)
edit(346, "at the end of the book, p. 56⚠2,", "at the end of the book, p. 56,", drop=("2",))
# P111-15: the source in Maimonides' Commentary on the Mishnah (p. 260, note 5)
edit(353, "the writers of amulets who drive people mad⚠1", he="המשגיעים",
     note=("1", "Weiss paraphrases Maimonides' Commentary on the Mishnah, Sotah 7:5 (7:6 on Sefaria), on the "
                "Tetragrammaton: the Hebrew text there reads כותבי הקמיעות והמשוגעים מבני אדם, \"the writers of amulets "
                "and the madmen among men\" (checked on the Sefaria text). Weiss's המשגיעים בבני אדם is rendered \"who "
                "drive people mad\"."))
# P112-4: Rapoport's own Toledot ha-Kalir (p. 270, note 3)
edit(355, "what seems right to my humble opinion.⚠1", "what seems right to my humble opinion.", drop=("1",))
# P114-22, P114-23: ממש; מודה (p. 307, note 23)
edit(362, "and whoever has⚠1 . . . ask your master", "and if there is substance [in your words],⚠1 ask your master",
     he='ממ"ש',
     note=("1", "Printed with gershayim, ממ\"ש; read as the word ממש, \"substance\" (ויש ממש, \"and if there is "
                "substance\"), which fits the rhymed sentence."))
edit(362, "I have not heard you admit⚠2", "I have not heard you concede [a point]", drop=("2",))
# P117-6, P117-8: index p. 320
edit(364, "236, 89⚠2;", "236, [2]89⚠2;", he="236",
     note=("2", "Printed 89 after a gap: a digit has dropped out (a trace in RSL, nothing in Daat). Read 289: p. 289 is "
                "on the rules (כללים) in Rashi's commentary (note 19 there: כל מיני הכללים)."))
edit(364, "Mari bar Rav Dimi Surgu⚠2 5", "Mari bar Rav Dimi Surgo⚠2 5", he="סורגו",
     note=("2", "So in the text, pp. 5–6: \"Mar Rav Mari, the son of Rav Dimi Surgo\" (מארי בנו של רב דימי סורגו); "
                "Weiss does not explain the epithet. Transliterated."))

for n in UNITS:
    (W / f"u{n}.json").write_text(json.dumps(D[n], ensure_ascii=False, indent=1), encoding="utf-8")
print(f"saved {len(UNITS)} units")
