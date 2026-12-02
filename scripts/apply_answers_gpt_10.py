"""Apply GPT's tenth answers (02-Dec-2026, gpt10-answers.md and gpt10-recheck.md: section A of
QUESTIONS_FOR_MODELS_V4.md, parts 105-117), after checking each one on Weiss's text (data/he), the two scans (Daat and
RSL, cropped and enlarged) and the Sefaria texts on disk (Esther, Isaiah, Psalms, Jeremiah, 1 Samuel, Ruth, 2 Kings;
Mishnah Eduyot; Zevahim, Shevu'ot, Shabbat, Bekhorot). Claims on books we do not have (Graetz, Zunz, Tosafot outside
the Talmud text, the Arukh) are not used. Answers that add nothing checkable, or that the scans do not bear out, are not
applied (gpt10-result.tsv).

Reads the unit files and the two Hebrew page files from data/work/gpt10-backup/ (copied there on the first run) and
writes data/work/uNNN.json and data/he/STEM.txt, so a second run gives the same result.

  py -3.13 -I scripts/apply_answers_gpt_10.py     (then w_assemble 4 check)"""
import json
import re
import shutil
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parents[1]
W = ROOT / "data" / "work"
HE = ROOT / "data" / "he"
B = W / "gpt10-backup"
UNITS = [337, 341, 342, 345, 347, 349, 350, 353, 354, 356, 357, 362, 364]
STEMS = ["v4_13_03", "v4_13_07"]
B.mkdir(exist_ok=True)
for n in UNITS:
    if not (B / f"u{n}.json").exists():
        shutil.copy2(W / f"u{n}.json", B / f"u{n}.json")
for s in STEMS:
    if not (B / f"{s}.txt").exists():
        shutil.copy2(HE / f"{s}.txt", B / f"{s}.txt")
D = {n: json.loads((B / f"u{n}.json").read_text(encoding="utf-8")) for n in UNITS}
H = {s: (B / f"{s}.txt").read_text(encoding="utf-8") for s in STEMS}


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


def edit(n, find, repl=None, notes=(), drop=(), he=None, newhe=None):
    """In unit n: replace `find` by `repl` in the one item that contains it; set note texts (notes=((k, text), ...));
    drop notes (their ⚠ must be in `find` and gone from `repl`); renumber. `he` asserts the Hebrew of the first note
    touched; `newhe` sets the Hebrew of the first note set (or is ignored when it is dropped)."""
    r = item(D[n], find)
    assert r["en"].count(find) == 1, find
    keys = [k for k, _ in notes] + list(drop)
    if he:
        assert he in r["notes"][keys[0]]["he"], (r["notes"][keys[0]]["he"], he)
    for d in drop:
        assert f"⚠{d}" in find and f"⚠{d}" not in (repl or ""), (d, find)
    for k, _ in notes:
        assert f"⚠{k}" in (repl if repl is not None else find), (k, find)
    if repl is not None:
        r["en"] = r["en"].replace(find, repl)
    for i, (k, text) in enumerate(notes):
        r["notes"][k]["note"] = text
        if newhe and i == 0:
            r["notes"][k]["he"] = newhe
    for d in drop:
        r["notes"].pop(d)
    renumber(r)
    print(f"u{n}: {(repl or find)[:90]}")


def hebrew(stem, old, new):
    assert H[stem].count(old) == 1, (stem, old, H[stem].count(old))
    H[stem] = H[stem].replace(old, new)
    print(f"{stem}: {old} -> {new}")


CHK = "(checked on the Sefaria text)"

# ---- Hebrew: two letters the scans show
# P113-6 (p. 279, note *): ט, not מ, in both scans (RSL ר׳ט״ע); Weiss's ריט"ע on p. 282
hebrew("v4_13_03", 'שכתב ר\' מ"ע', 'שכתב ר\' ט"ע')
# P113-2 (p. 283): RSL reads והם clearly; in Daat the ו has lost its stem
hebrew("v4_13_07", "הם המחזיקים יהם", "הם המחזיקים והם")

# ---- Part 105
# P105-1: RSL prints 283 clearly; in Daat the last figure is a 3 with its left side worn
edit(337, "(above, vol. 3, p. 283⚠1)", "(above, vol. 3, p. 283)", drop=("1",), he="צד 283")

# ---- Part 106
# P106-15: ג. פ. is Weiss's abbreviation for Zunz's *Gottesdienstliche Vorträge* (pp. 167, 169; G. V. in u337-u340)
edit(341, "See Zunz, *G. P.*,⚠1 p. 379", "See Zunz, *G. V.*, p. 379", drop=("1",), he="צונץ")
# P106-9: the next words of the sentence give Weiss's alternative formulation
edit(341, "between the midrash and the fact⚠3", "between the midrash and practice⚠3", he="בין המדרש והמעשה",
     notes=(("3", "Printed so in Daat and RSL (Weiss gives it in the name of Shadal). Rendered \"practice\" "
                  "(*ma'aseh*); Weiss's alternative in the next words is that he was the first to think \"the plain "
                  "sense is one thing and the homily another\" (הפשט לבד והדרוש לבד)."),))
# P106-11: Psalm 35:20
edit(342, "the great and the mighty⚠1 of the earth", he="רגעי",
     notes=(("1", "Printed so in both scans. רגעי ארץ is the phrase of Psalm 35:20 (ועל רגעי ארץ, \"the quiet in the "
                  f"land\"; {CHK}), here set beside גדולים, \"the great\", against \"the humble of the earth\" before "
                  "it; rendered by the sense."),))

# ---- Part 107
# P107-6: סבל הירושה is the Karaite term for tradition (Weiss's list, p. 89; index, p. 69)
edit(345, "from the burden of the inheritance,⚠1", "from the *sevel ha-yerushah* [the inherited tradition],",
     drop=("1",), he="שמסבל")
# P107-11: שעיות = ש + עִוֵּת (defective spelling), "who distorted"
edit(345, "or else the translator is at fault.⚠1", "or else it is the translator who distorted [it].",
     drop=("1",), he="שעיות")

# ---- Part 108
# P108-9: Jeremiah 6:6
edit(345, "First, Jeremiah:⚠1", "First, Jeremiah [6:6]:⚠1", he="ירמיה",
     notes=(("1", f"Jeremiah 6:6, כרתו עצה ({CHK}); the difference is whether the ה of עצה has a *mappik*, as the "
                  "*Madinḥai* read. Daat seems to print כרתי for the *Ma'arbai* (the last letter short); read כרתו, "
                  "as the verse has."),))
# P108-16: מ"י, probably מלא יו"ד
edit(347, "Ben Naftali too has the yod⚠1", he='מ"י',
     notes=(("1", "The initials מ\"י are printed so in both scans; probably מלא יו\"ד, \"[written] with a full yod\", "
                  "which fits the words that follow, \"except that it is quiescent\" (אלא שהיא נחה). Rendered \"has "
                  "the yod\"."),))

# ---- Part 109
# P109-15: Shabbat ends at 157b, so קנח (158) is impossible
edit(349, "In Shabbat (155b)⚠1,", "In Shabbat (155b),", drop=("1",), he="קנה")
# P109-16: Samuel's saying in Zevahim 6b and Shevu'ot 12b
edit(349, "on their saying “a knife, משכתו למה שתון”⚠1", "on their saying “the knife draws them to what they are”⚠1",
     he="סכין",
     notes=(("1", "Printed סכין משכתו למה שתון (both scans). The saying is Samuel's in Zevaḥim 6b and Shevu'ot 12b "
                  "(ch. 1, as Weiss says): קרבנות צבור – סכין מושכתן למה שהן, \"public offerings: the knife draws them "
                  "to what they are\", that is, the slaughter fixes which offering each animal is "
                  f"{CHK}; translated so."),))
# P109-18: RSL reads תר"י clearly (the last letter a short yod), Daat alike
edit(349, "§610⚠1:", "§610:", drop=("1",), he='תר"י')

# ---- Part 110
# P110-1: ותחיימו = ותְּחַיֵּמוֹ, "and it animated them", subject רוח אחד
edit(349, "and the two together⚠1 had but one spirit: to crush", "and but one spirit animated the two together: to crush",
     drop=("1",), he="ותחיימו")
# P110-4: Parhon (named on p. 153)
edit(350, "(introduction to *ha-Peraḥin*⚠1)", "(introduction of [Ibn] Parḥon⚠1)", he="הפרחין",
     notes=(("1", "Printed הפרחין (both scans; the letter before ן is short, a yod or a worn vav). Weiss names "
                  "מחברת הערוך מרבי שלמה הפרחון on p. 153, so the introduction of Solomon ibn Parḥon (to his "
                  "*Maḥberet he-Arukh*) is meant."),))

# ---- Part 111
# P111-3: Esther 8:3, להעביר את רעת המן
edit(353, "to remove the evil⚠1 of the Sadducees", "to remove the evil of the Sadducees [cf. Esther 8:3]",
     drop=("1",), he="רעת")
# P111-5: 2 Kings 4:38
edit(353, "to bring healing⚠1 to the sick", he="לשפות",
     notes=(("1", "RSL prints לשפית רפאית (the vav short, like a yod); read לשפות רפאות, \"to set on remedies\", with "
                  f"שפת as in 2 Kings 4:38, שפת הסיר, \"set on the pot\" ({CHK}). Rendered \"to bring healing\"."),))
# P111-7: Isaiah 41:23
edit(353, "would come to nothing⚠1, and this confidence", "would come to nothing in time to come⚠1, and this confidence",
     he="באותיות",
     notes=(("1", "Printed so in Daat and RSL. באותיות read as \"in the things to come\", after האתיות of Isaiah 41:23 "
                  f"({CHK}); תעלנה בתהו, \"would go up into chaos\", that is, come to nothing. The quotation that "
                  "follows (\"that in times to come ...\") fits this sense."),))
# P111-18: Halberstam, as in the same units (p. 204: H[alberstam]; p. 267: ed. S. Z. H. [Halberstam])
edit(353, "published by R. S. Z. Ḥ. H.⚠1,", "published by R. S. Z. Ḥ. H[alberstam],", drop=("1",), he="שזח")

# ---- Part 112
# P112-2: ש + פמיים, Paneas
edit(354, "He conjectures that Shefamayim⚠1 or Caesarea", "He conjectures that Pamias⚠1 or Caesarea", he="שפמיים",
     notes=(("1", "Printed שפמיים (both scans, with a final mem). Read ש + פמיים, \"that Pamias\", the relative "
                  "particle before the place name, as the sentence requires: probably Paneas (Banias), spelled פמייס in "
                  f"the Talmud (Bekhorot 55a; {CHK}); in this type ס and ם are much alike."),))

# ---- Part 113
# P113-6: ט"ע, R. Joseph Tov Elem; on p. 282, note 9, Weiss quotes the same Tosafot (Menahot 34b) with ריט"ע
edit(356, "“the responsa of the Geonim that R. M. E.⚠1 wrote”", "“the responsa of the Geonim that R. [Joseph] T[ov] E[lem] wrote”",
     drop=("1",), he='מ"ע')
# P113-2: והם (RSL)
edit(357, "they are the ones who hold fast⚠1 and maintain", "they are the ones who hold fast and they are the ones who maintain",
     drop=("1",), he="יהם")
# P113-8: Weiss spells the initials out himself (p. 283: יזו"י יראה זרע ויאריך ימים)
edit(357, "*yzv\"y*,⚠1 may he see", "*yzv\"y*, may he see", drop=("1",), he="יזו")

# ---- Part 114
# P114-23 / P114-24: Mishnah Eduyot 5:6; Ruth 2:20
edit(362, "says of him that there is none⚠1 in Israel to equal him in humility and fear of Heaven; and R. Tam said: "
          "\"and our ...⚠2 is the one who establishes, may he live long\"",
     "says of him that the [Temple] court is not closed in Israel upon any man like him⚠1 in humility and fear of "
     "Heaven; and R. Tam said: \"and he is one of our kinsmen [cf. Ruth 2:20]; may *ha-mekim*⚠2 prolong his days\"",
     he="נגעלת",
     notes=(("1", "Printed ע.רה נגעלת (RSL; the second letter worn; Daat unreadable under the show-through). The words "
                  "adapt Mishnah Eduyot 5:6, שאין עזרה ננעלת בפני כל אדם מישראל בחכמה וביראת חטא כעקביא בן מהללאל "
                  f"({CHK}): read עזרה ננעלת, \"the Temple court is not closed\", that is, no one in Israel equals "
                  "him."),
            ("2", "ומגואלנו in RSL (its מ is shaped like the מ of ומזכירו in the line above; Daat unreadable): \"and "
                  f"he is of our kinsmen\", after Ruth 2:20, מגאלנו הוא ({CHK}). המקים is printed so; perhaps for "
                  "המקום, \"may the Omnipresent prolong his days\"; not resolved.")))
# P114-20: חבל as in חבל נביאים, 1 Samuel 10:5
edit(362, "to fol. 75, col. c: a chain⚠1 of responsa", "to fol. 75, col. c: a series [lit. band] of responsa",
     drop=("1",), he="חבל")

# ---- Part 117 (index; entries kept as printed)
edit(364, "Judah ha-Pasi⚠1, Karaite 57", he="הפסי",
     notes=(("1", "Printed הפסי, Karaite, 57. Judah the Persian (יהודה הפרסי), whom Weiss says the Karaites wrongly "
                  "counted among their early sages, is discussed on p. 59; p. 57 names only Judah Hadassi. Read "
                  "הפרסי, and probably 59."),))
edit(364, "Yakar, father of Rashi's teacher 378⚠2", he="יקר",
     notes=(("2", "Printed 378 (both scans); the text of the volume ends before p. 317. P. 278 has the passage: רבנו "
                  "יקר אבי רבנו יעקב רבו הזקן של רש\"י; read 278."),))
edit(364, "*Megillat Setarim* of Rav Sherira Gaon⚠1 153", "*Megillat Setarim* of Rav Sherira Gaon 153", drop=("1",),
     he="רש\"ג")

for n in UNITS:
    (W / f"u{n}.json").write_text(json.dumps(D[n], ensure_ascii=False, indent=1), encoding="utf-8")
for s in STEMS:
    (HE / f"{s}.txt").write_text(H[s], encoding="utf-8")
print(f"saved {len(UNITS)} units, {len(STEMS)} Hebrew pages")
