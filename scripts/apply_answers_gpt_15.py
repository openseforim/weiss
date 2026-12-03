"""Apply GPT's fifteenth answers (03-Dec-2026, data/work/gpt15-answers.md: the 33 questions of
QUESTIONS_FOR_MODELS_V5_FROM_PART_142.md, vol. 5, parts 142-145), after checking each one on the Daat scan (crops in
data/work/gpt15-crops/), Weiss's own text on other pages (pp. 161, 207, 245, 259, 267, 269, 275-278, 283; vol. 4,
pp. 215 etc.) and the Sefaria texts on disk (1 Samuel 18:9; Teshuvot HaRivash §§16, 101; Teshuvot Maharil (the
question signed יצחק אורווייל"א); Teshuvot Maharik §§93-94, 101; HaAgur). Read on the web (03-Dec-2026, no sign-in):
Maharam Mintz §§30, 63 on or-breslev.co.il; Google Books search snippets for "Jacob Baruch Landau" (the Brill PDF
that GPT cites answered 403).

One Hebrew page line changes, where the scan shows the page file is wrong:
  v5_13_06 (p. 245): מהר"ר דוד ודנק -> מהר"ר דוד ורנק (the second letter is a round ר, no corner, at 6x)
Kept as the page file has it (noted): (צד 12) on p. 277 (the scan shows 2 first and a broken stroke after it; the
second digit cannot be read), צ"ר on p. 278 (clear), ס"ג on p. 259 (the last letter looks like ג at 4x).

Reads the unit files and page files from data/work/gpt15-backup/ (copied there on the first run) and writes
data/work/uNNN.json, data/he/v5_13_06.txt and data/work/gpt15-result.tsv, so a second run gives the same result.

  py -3.13 -I scripts/apply_answers_gpt_15.py     (then w_assemble 5 check)"""
import csv
import json
import re
import shutil
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parents[1]
W = ROOT / "data" / "work"
HE = ROOT / "data" / "he"
B = W / "gpt15-backup"
UNITS = [450, 453, 454, 455, 456, 457, 459, 460]
PAGES = ["v5_13_06"]
(B / "he").mkdir(parents=True, exist_ok=True)
for n in UNITS:
    if not (B / f"u{n}.json").exists():
        shutil.copy2(W / f"u{n}.json", B / f"u{n}.json")
for s in PAGES:
    if not (B / "he" / f"{s}.txt").exists():
        shutil.copy2(HE / f"{s}.txt", B / "he" / f"{s}.txt")
D = {n: json.loads((B / f"u{n}.json").read_text(encoding="utf-8")) for n in UNITS}


def item(d, text):
    hits = [r for r in d["rows"] + d["footnotes"] if text in r["en"]]
    assert len(hits) == 1, (text, len(hits))
    return hits[0]


def edit(n, find, repl=None, key=None, he=None, note=None, sethe=None):
    """In unit n: replace `find` by `repl` in the one item that contains it; assert note `key` has Hebrew `he`;
    set its note text (and its Hebrew, where the page line changes). Marks and numbers stay as they are."""
    r = item(D[n], find)
    assert r["en"].count(find) == 1, find
    assert he in r["notes"][key]["he"], (r["notes"][key]["he"], he)
    if repl is not None:
        r["en"] = r["en"].replace(find, repl)
    assert f"⚠{key}" in r["en"], (key, find)
    r["notes"][key]["note"] = note
    if sethe:
        r["notes"][key]["he"] = sethe
    print(f"u{n}: {(repl or find)[:90]}")


DISK = "(Sefaria text on disk)"
MINTZ = "(Responsa of Maharam Mintz, or-breslev.co.il, read 03-Dec-2026)"

# ---- Part 142
edit(453, "R. Knolt⚠1 (§§18, 39)", key="1", he="קנולט",
     note="Name as printed (spaced type). Maharam Mintz §30 " + MINTZ + " also has him: 'ומהר' קנולט ומהר\"ר הלל "
          "ש\"י היו דרים בהלברשטט', and addresses him 'אתם אהו' מהר\"ר קנולט והר\"ר הלל'. So R. Knolt of "
          "Halberstadt, as Weiss says; his full name is not known.")
edit(453, "Mahari Ollenburg⚠2 (§30)", key="2", he="אולנבורג",
     note="Printed אולנבורג (spaced type). Maharam Mintz §30 " + MINTZ + " has 'מהרר\"י אולבורג היה דר "
          "באשקרזלערן' (Aschersleben, as Weiss says): the text of Mintz has Olburg. His forename is not known. "
          "The English keeps Weiss's form.")
edit(453, "R. Zalman Kitzing of Coburg (§63)⚠3", key="3", he='ס"ג',
     note="The last letter is damaged; in the scan (4x) it looks like ג: ס\"ג, §63. Maharam Mintz §63 " + MINTZ +
          " is about the enactments of Bingen and names 'רבותי' שבאולם' (Ulm), but the part read does not name "
          "Zalman Kitzing. Kept as §63.")
edit(454, "(Zunz, *G. u. L.*⚠1, p. 105)", "(Zunz, *G. u. L.* [*Zur Geschichte und Literatur*]⚠1, p. 105)",
     key="1", he="ג. א. ל.",
     note="Printed ג. א. ל.: Zunz, Zur Geschichte und Literatur (Berlin 1845); the footnote on this page has the "
          "same work as גא\"ל. Page 105 not checked.")
edit(454, "(Zunz, *G. P.*⚠2, p. 401)", "(Zunz, *G. V.* [*Gottesdienstliche Vorträge*]⚠2, p. 401)",
     key="2", he="ג. פ.",
     note="Printed ג. פ.: Zunz, Die gottesdienstlichen Vorträge der Juden (Berlin 1832). Weiss uses ג. פ. so in "
          "vol. 4 (pp. 'צונץ ג. פ. צד 167', 'ג. פ. 176'; also 'ג. ד. פ.'), where the English has G. V.; פ stands "
          "for the German V. Page 401 not checked.")
edit(454, "see Zunz, *G. u. L.*⚠1, p. 374", key="1", he='גא"ל',
     note="Printed גא\"ל: Zunz, Zur Geschichte und Literatur (Berlin 1845), as ג. א. ל. in the body of this page. "
          "Page 374 not checked.")

# ---- Part 143
edit(455, "and therefore we shall not hide⚠2 that", "and therefore we have no doubt⚠2 that", key="2",
     he="לא נפונה",
     note="Printed so (clear). A phrase Weiss uses elsewhere: vol. 4, 'לא נפונה כי קשתה עליהם המלאכה מאד לבעלי "
          "המסורה' (v4_10_06) and 'ולא נפונה כי גם קים רצונו' (v4_08_14): 'we have no doubt that' (lit. 'we "
          "shall not turn [from it]'). Not a misprint.")
edit(455, "a hint at the son of מאם⚠1 who was destined to entice",
     "a hint at a son born of a mother⚠1 who was destined to entice", key="1", he="מאם",
     note="Printed מאם, read מֵאֵם, 'from a mother': the 'son of your mother' of the verse taken as a son of a "
          "mother only. Weiss names no one; an allusion to Jesus is possible but not stated.")
edit(455, "eighteen rules on aggadah from Jedidiah⚠1.", "eighteen rules of his own⚠1 on aggadah.", key="1",
     he="מדידיה",
     note="Printed מדידיה (clear): Aramaic, 'of his own' (Jellinek's own eighteen rules); not a name. "
          "Earlier rendered 'from Jedidiah'.")
edit(456, "(Sh. H.)⚠1", key="1", he='(ש"ה)',
     note="Printed so (clear), after a full notice of the death in Pavia in (5)240. Not explained; perhaps a "
          "source abbreviation, but Weiss elsewhere writes Shem ha-Gedolim as שה\"ג (e.g. p. 'בס' שה\"ג', "
          "v5_03_17), so 'Shem ha-Gedolim' is not sure. Kept as printed.")
edit(456, "the responsum that Maharik wrote to R.⚠1 Elijah", key="1", he="לרבו אליה",
     note="Printed לרבו ('to his master', clear). Weiss himself in note 13 on this page has 'בתשובות מהרי\"ק "
          "הכתובה לרבי אליה', and the next lines 'והיה רבי אליה': so לרבי, 'to R.'; rendered so.")
edit(456, "not for the adherent of religion at large⚠3", "not for the adherent of religion as such⚠3", key="3",
     he="בשלוח",
     note="Printed בשלוח (clear): 'absolutely, as such' (the term of the Hebrew philosophers), set against 'the "
          "adherent of religion who is a sage'. Weiss's source: Beḥinat ha-Dat, Vienna 1833, pp. 5-7 (not "
          "checked).")
edit(457, "(p. 12⚠1)", "(p. 2[?]⚠1)", key="1", he="צד 12",
     note="Page file (צד 12). The scan (6x) shows the digit 2 first and, after it, a broken slanting stroke: the "
          "second digit cannot be read (perhaps 21). It is not 12. On the page before Weiss places Delmedigo's "
          "words against the author of the Ikkarim at pp. 22-28 and 28-29 of Beḥinat ha-Dat. The Hebrew page "
          "line is kept.")
edit(457, "(§290⚠1)", key="1", he='צ"ר',
     note="Printed צ\"ר (clear in the scan); Maharik's responsa do not reach §290. GPT reads צ\"ד, §94: in the "
          "Sefaria Maharik " + DISK + " §93 (the numbering may differ by one) is to 'האלוף מהר\"ר אברהם זכ\"ש' "
          "with the titles 'אוצר בלום בור סיד', and §94 goes on to the same man; §101 is to 'מהר\"ר אברהם' with "
          "no surname and begins 'כי רוב ענותך הביאותך עד הלום כי כל רז לא אנס לך'. But Weiss's argument (the "
          "Abraham praised so much is not called Zaks) points to §101 (ק\"א). Kept as printed; the intended "
          "number is not certain.")
edit(457, "R. Jacob Barukh⚠1 Landau", key="1", he="יעקב ברוך לנדאו",
     note="Printed so, in spaced type (clear). The Agur itself " + DISK + " calls the author's father 'אדוני אבי "
          "מהר\"ר יהודה לנדא' (§§43, 704, 1111 and more): Jacob was the son of R. Judah Landau. Bibliographies "
          "also give the form 'Jacob Baruch Landau' (Google Books snippets: British Library incunabula catalogue "
          "BMC XIII, Hebraica, 2021, 'Jacob Baruch Landau, Divrê Agur'; J. Bloch, Hebrew Printing in Naples, 1942; "
          "'JACOB (Baruch) LANDAU ben JUDAH'). So Weiss's form is kept, and the earlier guess (ברוך for ב\"ר) is "
          "withdrawn.")
edit(457, "who are hostile⚠1 to the books of Maimonides", "who look askance⚠1 at the books of Maimonides",
     key="1", he="מעוינים",
     note="Printed מעוינים (clear): 'who eye with hostility', from עוין, 1 Samuel 18:9 'ויהי שאול עון [qere: "
          "עוין] את דוד' " + DISK + ". Not for מעיינים.")

# ---- Part 145 (index)
edit(459, "Abṭalyosi⚠1 38, 59", "Abṭalyosi [al-Baṭalyawsī]⚠1 38, 59", key="1", he="אבטליוסי",
     note="Name as printed. Weiss on p. 59 (v5_03_19) names 'החכם הערבי אבטליוסי', whose book [Iggulot "
          "ha-Ra'yonot] R. Moses ibn Tibbon translated: the Arab author Ibn al-Sīd al-Baṭalyawsī (al-Baṭalyawsī "
          "in the English there).")
edit(459, "Abraham ben Naḥmias⚠2 267", key="2", he="נחמיאש",
     note="Small type in the index. The body on p. 267 has 'רבי אברהם בן נחמיאש בן רבי יוסף בן נחמיאש' "
          "(v5_14_02): Naḥmias.")
edit(459, "Abraham ben R. Isaac of Ramon, Spain⚠3 207", "Abraham ben R. Isaac of Rimmon [Granada], Spain⚠3 207",
     key="3", he="מרמון",
     note="The body on p. 207 (v5_11_10) has 'בן יצחק מרמון ספרד' and the English there 'of Rimmon [Granada] in "
          "Spain' (רמון 'pomegranate', Spanish granada); the index now has the same form. The Granada gloss is "
          "from the body translation; not checked against a source here.")
edit(460, "David Werne⚠2 245, 260", "David Werne [probably David Frank of Nuremberg]⚠2 245, 260", key="2",
     he="דוד ורנה",
     note="Printed ורנה (clear). On p. 245 the body has 'מהר\"ר דוד ורנק בנירנבערג' (scan 6x: ורנק; the page "
          "file had ודנק, corrected) with R. David Sprintz; on p. 259 n. 4 'ר' דוד שפרינץ ור' דוד פרנק ור' "
          "זלמן ס\"ל רבני נירנבערג'. So ורנה / ורנק = Frank (German F/V).")
edit(460, "Judah ben Asher⚠1 142, 161", "Judah ben Asher the Second⚠1 142, 161", key="1", he="יהודה בן אשר ב",
     note="Printed 'יהודה בן אשר ב' (the ב clear, without geresh). Read ב' = 'the Second', as 'יצחק הישראלי ב'' "
          "(Isaac Israeli the Second) in this index; the index lists Judah son of Rosh separately, and p. 161 "
          "has 'רבי יהודה בן אשר מצאצאי הרא\"ש'.")
edit(460, "Judah ha-Kohen, *av*⚠2 183", key="2", he="אב יהודה הכהן",
     note="Printed so. Rivash " + DISK + " writes to him 'לאב יהודה כהן' (§16) and 'לאב יהודה כהן ששאלני ... "
          "מתלמסאן' (§101): Av is part of his name (perhaps Arabic Abū; not certain), not av beit din.")
edit(460, "Isaac Oraila⚠6 242", key="6", he="יצחק אוראיילא",
     note="Name transliterated as printed in the index. The body (p. 242 note) has 'ר' יצחק אורווילא עי' סי' "
          "ק\"ח' (rendered there 'of Oberweil'), and the question in Maharil's responsa " + DISK + " is signed "
          "'נאום הצעיר יצחק אורווייל\"א' (Sefaria numbering §§106-107; Weiss: §108). Not identified further.")
edit(460, "Meir, a faithful envoy, the cantor⚠1", "Meir Tsir Ne'eman [Faithful Envoy], the cantor⚠1", key="1",
     he="ציר נאמן",
     note="Printed 'מאיר ציר נאמן ש\"צ'. In the body (p. 137 n. 7, v5_06_13) Weiss reports Kaufmann's "
          "identification: 'ר' מאיר ציר נאמן הוא הפייטן ר\"מ ש\"ץ בן יצחק ... המכונה נהוראי', with Zunz 'על "
          "הכנוי: ציר נאמן': so Tsir Ne'eman is an epithet, ש\"צ the cantor; as R. Meir Tsir Ne'eman in the "
          "body.")
edit(460, "Man⚠2 at the assembly of Bingen 251", key="2", he="מאן",
     note="Printed so. A personal name: the body has 'ומהם מהר\"ר מאן' (p. 251) and 'בעיר בינגא נתועדו מהר\"ר "
          "זעליקמאן ומהר\"ר מאן' (p. 283).")
edit(460, "Maimonides' *Sefer ha-Miẓvot*⚠3 190", key="3", he="ספר המצות",
     note="Printed ספר המצות (first letter faint). Filed under Mem by its key word מצות, between the other "
          "מ entries.")
edit(460, "230, 232⚠1; Poland", key="1", he="פהילוסופיא",
     note="The entry ends at 232 at the foot of p. 293; the catchword there is פולין, and p. 294 begins 'פולין "
          "282, 283' (scan): no figure is lost.")
edit(460, "the enactments of Toledo, [and] of Algiers⚠2 283",
     "the enactments of Toledo, ShUM [Speyer, Worms and Mainz], [and] Algiers⚠2 283", key="2", he='שו"ם',
     note="Printed 'תקנות טולטילה, שו\"ם אלגיר'. P. 283 names 'תקנות טולטילה ותקנות הריב\"ש והתשב\"ץ ... "
          "באלגיר' and 'תקנות שו\"ם שהם תקנות קהלות שפירא וירמייזא מגנצה' (v5_14_18): the enactments of "
          "Toledo, of ShUM and of Algiers.")
# P145-8, the body on p. 245 (part 140): the page line is corrected from the scan
edit(450, "R. David Wardeck⚠2 in Nuremberg", "R. David Vrank⚠2 in Nuremberg", key="2", he="דוד ודנק",
     sethe='מהר"ר דוד ורנק',
     note="Name printed letter-spaced; the scan (6x) has ורנק (page file had ודנק; corrected). Probably R. David "
          "Frank of Nuremberg: p. 259 n. 4 has 'ר' דוד שפרינץ ור' דוד פרנק ור' זלמן ס\"ל רבני נירנבערג'; the "
          "index has 'דוד ורנה 245, 260'.")

for n in UNITS:
    (W / f"u{n}.json").write_text(json.dumps(D[n], ensure_ascii=False, indent=1), encoding="utf-8")
print(f"saved {len(UNITS)} units")

# ---- Hebrew page lines (scan)
FIX = {"v5_13_06": ('מהר"ר דוד ודנק בנירנבערג', 'מהר"ר דוד ורנק בנירנבערג')}
for s, (a, b) in FIX.items():
    t = (B / "he" / f"{s}.txt").read_text(encoding="utf-8")
    assert t.count(a) == 1, (s, a)
    (HE / f"{s}.txt").write_text(t.replace(a, b), encoding="utf-8")
    print(f"{s}: {a} -> {b}")

# ---- result table
A, P, N = "applied", "in part", "not applied"
RES = {
    "P142-1": (N, "no change", "GPT agrees with the print and the note (Heidingsfeld a conjecture); nothing new to check"),
    "P142-5": (A, "u454: '*G. u. L.* [*Zur Geschichte und Literatur*]'; note", "same page n. 5 גא\"ל; vol. 5 English "
               "uses *Zur Geschichte*; p. 105 not checked"),
    "P142-6": (A, "u454: '*G. V.* [*Gottesdienstliche Vorträge*]' (was *G. P.*); note",
               "Weiss vol. 4: צונץ ג. פ. צד 167 (v4_03_08), ג. פ. 176 (v4_09_09), ג. ד. פ. (v4_09_07); vol. 4 "
               "English *G. V.*; p. 401 not checked"),
    "P142-10": (A, "u453: note only (Mintz §30: Knolt in Halberstadt)",
                "Mintz §30 (or-breslev): ומהר' קנולט ומהר\"ר הלל ש\"י היו דרים בהלברשטט"),
    "P142-11": (P, "u453: note only (Mintz has אולבורג, in Aschersleben); English keeps 'Ollenburg'",
                "Mintz §30 (or-breslev): מהרר\"י אולבורג היה דר באשקרזלערן"),
    "P142-12": (A, "u453: note (scan ג; §63 = Bingen, Ulm; Kitzing not named)",
                "scan 4x: ס\"ג; Mintz §63 (or-breslev): התקנות ... רבותי' שבאולם ... בבינגא"),
    "P142-13": (A, "u454: note only", "same page body ג. א. ל.; p. 374 not checked"),
    "P142-14": (N, "no change", "scan 3x: second word still unclear (ט or מ); GPT low confidence"),
    "P143-3": (A, "u455: 'we have no doubt' (was 'we shall not hide'); note",
               "Weiss vol. 4 v4_10_06 לא נפונה כי קשתה עליהם המלאכה; v4_08_14 ולא נפונה כי"),
    "P143-4": (A, "u455: 'a son born of a mother' (was 'the son of מאם'); note", "letters as printed; sense from "
               "the verse (Deut 13:7); no person named"),
    "P143-6": (P, "u456: note only (שה\"ג is Weiss's form elsewhere)", "v5_03_17: בשה\"ג, בס' שה\"ג; ש\"ה unexplained"),
    "P143-7": (A, "u456: note only (English already 'to R.')", "Weiss n. 13 same page: בתשובות מהרי\"ק הכתובה לרבי אליה"),
    "P143-9": (A, "u456: 'as such' (was 'at large'); note", "page v5_14_11: הכרחי רק לבעל דת החכם לא לבעל דת בשלוח"),
    "P143-11": (P, "u457: 'p. 2[?]' (was 'p. 12'); note; Hebrew page kept",
                "scan 6x: 2 first, then a broken slanting stroke (second digit), not 12; v5_14_11: (צד 22—28) "
                "against the author of the Ikkarim; GPT's 'p. [12?]' not followed"),
    "P143-13": (N, "u457: note rewritten; English keeps §290", "scan: צ\"ר clear; Maharik on disk §93-94 to אברהם "
                "זכ\"ש, §101 to אברהם (no surname, praises); Weiss's argument points to §101, not §94"),
    "P143-14": (A, "u457: note: father Judah Landau (Agur) + 'Jacob Baruch Landau' in bibliographies; ב\"ר "
                "conjecture withdrawn; English kept", "Agur on disk §§43, 704, 1111 מהר\"ר יהודה לנדא; Google Books "
                "snippets: BMC XIII Hebraica 2021, Bloch 1942, Karslake 'JACOB (Baruch) LANDAU ben JUDAH'; Brill PDF 403"),
    "P143-17": (A, "u455: 'eighteen rules of his own on aggadah' (was 'from Jedidiah'); note",
                "v5_14_02 n. 2: וצרף לו בסופו מדידיה י\"ח כללים באגדה (Aramaic מדידיה)"),
    "P143-21": (N, "no change", "GPT low confidence; current note and English already 'Even more'"),
    "P143-23": (A, "u457: 'who look askance at' (was 'who are hostile to'); note", "1 Samuel 18:9 on disk: ויהי "
                "שאול (עון) [עוין] את דוד"),
    "P145-1": (A, "u459: 'Abṭalyosi [al-Baṭalyawsī]'; note", "v5_03_19: החכם הערבי אבטליוסי ... העתקת רבי משה אבן תבון"),
    "P145-2": (A, "u459: note only", "v5_14_02: רבי אברהם בן נחמיאש בן רבי יוסף בן נחמיאש"),
    "P145-3": (P, "u459: 'of Rimmon [Granada], Spain' (was 'of Ramon, Spain'), as the body; note",
               "v5_11_10: בן יצחק מרמון ספרד; body English 'of Rimmon [Granada] in Spain'; GPT's 'unknown' not followed"),
    "P145-8": (A, "u460: 'David Werne [probably David Frank of Nuremberg]'; u450: 'R. David Vrank' (was Wardeck); "
               "v5_13_06 Hebrew ודנק -> ורנק", "scan 6x p. 245: ורנק; v5_13_21: ר' דוד פרנק ... רבני נירנבערג"),
    "P145-13": (A, "u460: 'Judah ben Asher the Second'; note", "scan: ב after the name; index יצחק הישראלי ב' = "
                "'the Second'; v5_09_12: רבי יהודה בן אשר מצאצאי הרא\"ש"),
    "P145-14": (A, "u460: note only (Av is part of the name)", "Rivash on disk §16 לאב יהודה כהן; §101 לאב יהודה "
                "כהן ששאלני ... מתלמסאן"),
    "P145-18": (A, "u460: note only", "v5_13_05: ור' יצחק אורווילא עי' סי' ק\"ח; Maharil on disk: נאום הצעיר יצחק "
                "אורווייל\"א (Sefaria §§106-107)"),
    "P145-20": (A, "u460: 'Meir Tsir Ne'eman [Faithful Envoy], the cantor'; note", "v5_06_13: ר' מאיר ציר נאמן "
                "הוא הפייטן ר\"מ ש\"ץ ... על הכנוי: ציר נאמן"),
    "P145-21": (A, "u460: note only", "v5_13_13: ומהם מהר\"ר מאן; v5_14_18: נתועדו מהר\"ר זעליקמאן ומהר\"ר מאן"),
    "P145-22": (A, "u460: note only", "index order: filed by the key word מצות"),
    "P145-23": (N, "no change", "GPT agrees with the current reading"),
    "P145-26": (A, "u460: note (no figure lost)", "scan: catchword פולין at the foot of p. 293; p. 294 begins "
                "פולין 282, 283"),
    "P145-27": (N, "no change", "GPT agrees with the current reading"),
    "P145-31": (A, "u460: 'the enactments of Toledo, ShUM [Speyer, Worms and Mainz], [and] Algiers'; note",
                "v5_14_18: תקנות טולטילה ותקנות הריב\"ש והתשב\"ץ ... באלגיר; תקנות שו\"ם שהם תקנות קהלות שפירא "
                "וירמייזא מגנצה"),
}
q = (ROOT / "QUESTIONS_FOR_MODELS_V5_FROM_PART_142.md").read_text(encoding="utf-8")
heb = dict(re.findall(r"\n#### (P\d+-\d+)[^\n]*\n\n- \*\*Hebrew:\*\* ([^\n]*)", q))
ans = re.findall(r"\*\*(P14\d-\d+)\*\*", (W / "gpt15-answers.md").read_text(encoding="utf-8"))
assert set(RES) == set(ans), (set(ans) ^ set(RES))
with open(W / "gpt15-result.tsv", "w", encoding="utf-8-sig", newline="") as f:
    w = csv.writer(f, delimiter="\t", lineterminator="\n")
    w.writerow(["id", "hebrew", "status", "evidence", "what_changed"])
    for i in ans:
        w.writerow([i, heb[i], RES[i][0], RES[i][2], RES[i][1]])
c = {s: sum(1 for v in RES.values() if v[0] == s) for s in (A, P, N)}
print("result:", c, "of", len(RES))
