"""Apply GPT's sixteenth answers (03-Dec-2026, data/work/gpt16-answers.md: 20 ids of
QUESTIONS_FOR_MODELS_V5_FROM_PART_128.md / _FROM_PART_142.md, vol. 5, parts 131-145), after checking each one on the
Daat scan (crops in data/work/gpt16-crops/), Weiss's own text on other pages and the Sefaria texts on disk
(Teshuvot HaRivash §§16, 20, 275, 377, 394, 399, 400, 416, 424, 427, 436; Sefer HaTashbetz I §§25, 28, 92, 160,
162-164, 171-172, 174; Teshuvot Maharik §§93, 94, 101; Teshuvot Maharil §§106-108; Pirkei Avot 2:15; Berakhot 57a).
Read on the web (03-Dec-2026, no sign-in): Jewish Encyclopedia, 'Abraham ben Isaac of Granada'. Not checked:
Barzen on academia.edu (403), the Sotheby's catalogue, Maharam Mintz §1 (or-breslev has no §1 page).

Numbering of the Sefaria files: Rivash, Maharik and Tashbeẓ I have the printed numbers (the Tashbeẓ text says
'ענין כה', 'ענין כח'); but in Tashbeẓ the heading of a responsum (e.g. 'מיורק"א זה שלחתי אל אנבלשום אפרים') is
stored at the end of the section before it, so Sefaria §162 holds the heading of §163 (Weiss's number).

One Hebrew page line changes, where the scan shows the page file is wrong:
  v5_11_10 (p. 207): ישיבתו באוקליש -> ישיבתו באיקליש (scan 4x: י after the א, not ו)

Reads the unit files and page files from data/work/gpt16-backup/ (copied there on the first run) and writes
data/work/uNNN.json, data/he/v5_11_10.txt and data/work/gpt16-result.tsv, so a second run gives the same result.

  py -3.13 -I scripts/apply_answers_gpt_16.py     (then w_assemble 5 check)"""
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
B = W / "gpt16-backup"
UNITS = [431, 432, 434, 437, 438, 440, 442, 443, 450, 452, 457, 459, 460]
PAGES = ["v5_11_10"]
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


def edit(n, find, repl=None, key=None, he=None, note=None, sethe=None, new=False):
    """In unit n: replace `find` by `repl` in the one item that contains it; assert note `key` has Hebrew `he`
    (or, with new=True, add note `key` with Hebrew `he`); set its note text. Marks stay as they are."""
    r = item(D[n], find)
    assert r["en"].count(find) == 1, find
    if new:
        assert key not in r["notes"], key
        r["notes"][key] = {"he": he, "note": note}
    else:
        assert he in r["notes"][key]["he"], (r["notes"][key]["he"], he)
        r["notes"][key]["note"] = note
        if sethe:
            r["notes"][key]["he"] = sethe
    if repl is not None:
        r["en"] = r["en"].replace(find, repl)
    assert f"⚠{key}" in r["en"], (key, find)
    print(f"u{n}: {(repl or find)[:90]}")


DISK = "(Sefaria text on disk)"

# ---- Part 131
edit(431, "full of commandments like a pomegranate (57, ibid.)⚠1", key="1", he="כרמון",
     note="""Printed 'ומלאים מצות כרמון (נ"ז שם)' (clear). Weiss gives here the argument of R. Ḥayyim ben Galipapa: Rivash """
          """§394 """ + DISK + """, headed 'פנפלונא לה"ר חיים נ"ר בן גליפפה', quotes him: 'עוד ראיתיך אומר ... ובקיאים """
          """בדקדוקי מצות ומלאים מצות כרמון'. The phrase itself is from Berakhot 57a """ + DISK + """ ('מלאים מצות """
          """כרמון'): so נ"ז is the leaf 57; what 'ibid.' refers to is not clear (no tractate before it on this page).""")

# ---- Part 132
edit(432, "and when he plans a wall of iron to fortify⚠1 with the honor of its students",
     "and when he plans a wall of iron to fortify⚠1 with the honor of its [the Torah's] students", key="1",
     he="חומת ברזל",
     note="""Printed 'וכי יחשוב חומת ברזל לבצר בכבוד לומדיה' (scan: ברזל clear). Rivash §377 """ + DISK + """ reads """
          """'וכי אחשוב חומת התורה לבצר בכבוד לומדיה' ('when I think to fortify the wall of the Torah by honoring its """
          """students'): Weiss's paraphrase has ברזל for התורה; kept as printed. 'Its students' are the Torah's.""")
edit(431, "R. Moses Meshabran⚠1 in Huesca", key="1", he="משה משבראן",
     note="""Letter-spaced in the print (scan: משבראן באושקא). Rivash §400 """ + DISK + """ is headed 'אושקה. לרבי משה """
          """משבראן': the same name, in Huesca. The name could also be read 'of Shabran' (מ־שבראן); transliterated """
          """as printed.""")
edit(431, "R. Judah Asquira in Balshit⚠2", "R. Judah Asquira in Balshit [Belchite?]⚠2", key="2", he="אסקירה",
     note="""Letter-spaced in the print (scan: אסקירה בבלשיט). Rivash §§416, 424, 427, 436 """ + DISK + """ are headed """
          """'בלשיט. לרבי יהודה אסקירה': name and place as Weiss prints them. בלשיט is probably Belchite in Aragon """
          """(GPT's reading; not checked against a source here).""")
edit(434, "R. Moses ben Musa in Uclés⚠4", key="4", he="באוקליש",
     note="""Printed באוקליש (clear). Rivash §275 """ + DISK + """ is headed 'אוקליש לחכם ה"ר משה בן מוסי' (and """
          """§§276-278 go on to him): the spelling is the source's. Read as Uclés; the identification is not certain.""")

# ---- Part 134
edit(437, "which is called *kloda*⚠1", key="1", he='קלוד"ה',
     note="""Printed 'תשב"ץ סי' כ"ה ... בנתר שקורין קלוד"ה' (scan clear). Tashbeẓ I §25 """ + DISK + """ is about a """
          """bill of divorce; the ruling on washing the head with natron is §28 ('ענין כח', to R. Amram Efrati), """
          """which reads 'בנתר הנקרא קליד"א בלע"ז טפ"ל בערבי והוא הבא ממלכות ולינסיאה' (kaliḍa in the vernacular, """
          """ṭafl in Arabic, from the kingdom of Valencia). Weiss's כ"ה (perhaps for כ"ח) and קלוד"ה are kept as """
          """printed.""")
edit(438, "R. Moses of Mortesha⚠1", "R. Moses of Mortesha [Tortosa]⚠1", key="1", he="במרטישה",
     note="""Printed במרטישה (scan clear). The responsum Weiss cites, Rivash §399 """ + DISK + """, is headed """
          """'טורטשה' and names 'החכם והזקן שבעיר הרב רבי משה'; Weiss in the body (p. 181) has R. Moses Ḥalawi 'who """
          """sat in Tortosa' (בטרטושה): so Tortosa. Printed form kept.""")
edit(438, "the reading of *ḥiyum*⚠1 as short.",
     "the reading of *qaẓar* in “the day is short” [*ha-yom qaẓar*]⚠1.", key="1", he="חיום",
     note="""Printed 'חיום ק צ ר' (scan: ח, with קצר letter-spaced): read היום קצר, 'the day is short' (Avot 2:15 """
          + DISK + """). Tashbeẓ I §92 """ + DISK + """: 'בקריאתך היום קצר על משקל כי קצר המצע', whether the צ of """
          """קצר has a long or a short qameẓ. Earlier rendered 'the reading of ḥiyum as short'.""")
edit(438, "R. Abraham Shaprut⚠1;", "R. Abraham Sasportas⚠1;", key="1", he="שפרוט",
     note="""Printed שפרוט, letter-spaced (scan: the last letter ט or ם); Weiss's index has משפרוט. Rivash §20 """
          + DISK + """, the responsum Weiss cites, is headed 'הניין לנכבד לאנברהם ששפורטש': Sasportas, of Honaine. """
          """Rendered from the source; earlier 'Shaprut'.""")
edit(438, "Av⚠2 Judah ha-Kohen", key="2", he="יהודה הכהן",
     note="""Printed 'א ב יהודה הכהן', letter-spaced (clear). Rivash §16 """ + DISK + """ is headed 'חוניין לאב יהודה """
          """כהן י"א לשלחם לקהל תואת' (in Honaine, to Av Judah Kohen, to send them [the answers] to the community of """
          """Touat); §101 also 'לאב יהודה כהן'. So Av is part of his name (perhaps Arabic Abū), not a misprint for """
          """רבי and not av beit din.""")

# ---- Part 135
edit(438, "he abandoned his piety and his humility⚠1", key="1", he="שבק לחסידותי",
     note="""Printed 'שבק לחסידותי ועניתנותי' (scan clear). Tashbeẓ I §160 """ + DISK + """ reads 'דשבקה לחסידותיה """
          """ולענותנותיה באמרו על עצמו מומח' אנא': he had laid aside his piety and humility when he said of himself 'I """
          """am an expert'. Weiss's forms kept as printed.""")
edit(438, "in the perfect Torah of a judge who toils to derive his ruling from the force of the halakhah⚠1",
     "against the complete teaching of a judge who toils to derive his ruling from the force of the halakhah⚠1",
     key="1", he="בתורה שלמה",
     note="""Printed so (clear); a quotation of Tashbeẓ I §174 """ + DISK + """, word for word: 'עושין בשיחתם הבטלה """
          """הוי' ופירכא. בתורה שלמה של דיין טורח להוציא דינו מכח ההלכה': they raise 'statement and refutation' """
          """against the complete (fully worked-out) teaching of a judge. Earlier 'in the perfect Torah of a judge'.""")
edit(440, "En Bellshom⚠1 Ephraim", "En Belshom⚠1 Ephraim", key="1", he="אנבלשום",
     note="""Printed אנבלשום (clear). Tashbeẓ I """ + DISK + """: the heading of §163 (stored at the end of Sefaria """
          """§162) 'זה שלחתי אל אנבלשום אפרים לפי שהיה בקי בחכמת התשבורת', §164 'החכם אנבלשום אפרים ירונדי', the """
          """heading of §172 'אל אנבלשום אפרים': En Belshom. On p. 206 Weiss prints אנבשלום for the same man; his """
          """index has 'אפרים אנבלשום 194, 206'.""")

# ---- Part 136
edit(442, "R. Anbashlom Ephraim⚠3", "R. En Belshom Ephraim⚠3", key="3", he="אנבשלום",
     note="""Printed אנבשלום, letter-spaced (scan clear). The same man as on p. 195 (אנבלשום, the geometer of """
          """Majorca): Weiss's index lists both pages under 'אפרים אנבלשום 194, 206', and Tashbeẓ I §§163-164 """
          + DISK + """ has אנבלשום. One form, En Belshom; Weiss's spelling here is a variant.""")
edit(443, "his place was Uclés⚠1, perhaps in Rivash's days his seat was in Uclés.",
     "his place was Uclés⚠1, perhaps in Rivash's days his seat was in Iklish.", key="1", he="מקומו אוקליש",
     sethe="מקומו אוקליש ... באיקליש",
     note="""Printed 'מקומו אוקליש' and then 'באיקליש' (scan 4x: the second has י after the א; the page file had """
          """באוקליש, corrected). Rivash §275 """ + DISK + """ is headed 'אוקליש לחכם ה"ר משה בן מוסי'. Weiss seems to """
          """set two places apart; אוקליש read as Uclés (not certain), איקליש not identified.""")

# ---- Part 140
edit(450, "R. Isaac of Oberweil⚠4", "R. Isaac Orvila⚠4", key="4", he="אורווילא",
     note="""Printed 'ר' יצחק אורווילא' (scan clear; no מ, so a surname, not 'of'). In Maharil's responsa """ + DISK +
          """ the question is signed 'נאום הצעיר יצחק אורווייל"א' (Sefaria §106); §108 ('ועל הבליטה שלפני ביתך') """
          """goes on with the answer and names no one. Weiss's index has אוראיילא. Place unknown; earlier rendered """
          """'of Oberweil'.""")

# ---- Part 142
edit(452, "Heidelsberg⚠1", key="1", he="בהיידלסבערג",
     note="""Printed so (clear). Perhaps Heidingsfeld near Würzburg: GPT cites R. J. Barzen ('Ländliche jüdische """
          """Siedlungen und Niederlassungen', pp. 27-28, n. 96), who names Heidingsfeld and Mergentheim as the """
          """communities that refused, and Mintz's responsa I §1 (both not checked: academia.edu refused). Kept as """
          """printed.""")

# ---- Part 143
edit(457, "(§290⚠1)", "(§290 [§101?]⚠1)", key="1", he='צ"ר',
     note="""Printed צ"ר (clear in the scan); Maharik's responsa do not reach §290. Maharik """ + DISK + """ (the """
          """numbers as Weiss's): §93 is to 'האלוף מהר"ר אברהם זכ"ש'; §94 begins 'אגב גררא אמרתי לכתוב אליך השר'; """
          """§101 is to 'האלוף ראש ישיבה מהר"ר אברהם' with no surname and has the words Weiss quotes, 'כי רוב ענותך """
          """הביאותך עד הלום כי כל רז לא אנס לך'. Weiss's argument (the much-praised Abraham is not called Zaks) """
          """points to §101; the printed number is kept.""")

# ---- Part 145 (index)
edit(459, "Abraham ben R. Isaac of Rimmon [Granada], Spain⚠3", key="3", he="מרמון",
     note="""The body on p. 207 (v5_11_10) has 'בן יצחק מרמון ספרד (מובא בפי' ס"י להר"ם בוטריל בהקדמה) שחבר ספר """
          """הברית המכונה גם ברית מנוחה'. The Jewish Encyclopedia ('Abraham ben Isaac of Granada', read """
          """03-Dec-2026) gives the same man: Sefer ha-Berit, Berit Menuḥah, cited by Moses Botarel in the """
          """introduction to his Sefer Yeẓirah commentary. So רמון = Granada (Spanish granada, 'pomegranate').""")
edit(459, "Abraham Shaprut 183", "Abraham Sasportas⚠7 183", key="7", he="אברהם משפרוט", new=True,
     note="""Printed 'אברהם משפרוט 183' (scan); the body on p. 183 has שפרוט. Rivash §20 """ + DISK + """, cited """
          """there, has 'ששפורטש': Sasportas, as in the body translation.""")
edit(459, "Ephraim Anbalshom⚠6", "Ephraim En Belshom⚠6", key="6", he="אנבלשום",
     note="""Printed 'אפרים אנבלשום 194, 206' (on v5_15_02). En Belshom, as in Tashbeẓ I §§163-164 """ + DISK +
          """; on p. 206 the body prints אנבשלום for the same man.""")
edit(460, "Isaac Oraila⚠6", "Isaac Orvila⚠6", key="6", he="יצחק אוראיילא",
     note="""Printed 'יצחק אוראיילא 242'. The body (p. 242 note) has 'ר' יצחק אורווילא עי' סי' ק"ח', and the """
          """question in Maharil's responsa """ + DISK + """ is signed 'נאום הצעיר יצחק אורווייל"א' (Sefaria §106; """
          """§108 goes on with the answer). One form, Orvila; place unknown.""")

for n in UNITS:
    (W / f"u{n}.json").write_text(json.dumps(D[n], ensure_ascii=False, indent=1), encoding="utf-8")
print(f"saved {len(UNITS)} units")

# ---- Hebrew page lines (scan)
FIX = {"v5_11_10": ("ישיבתו באוקליש", "ישיבתו באיקליש")}
for s, (a, b) in FIX.items():
    t = (B / "he" / f"{s}.txt").read_text(encoding="utf-8")
    assert t.count(a) == 1, (s, a)
    (HE / f"{s}.txt").write_text(t.replace(a, b), encoding="utf-8")
    print(f"{s}: {a} -> {b}")

# ---- result table
A, P, N = "applied", "in part", "not applied"
RES = [
    ("P142-1", "בהיידלסבערג", P, "Barzen (academia.edu 403) and Mintz I §1 not checked; scan: בהיידלסבערג",
     "u452: note only (Heidingsfeld still a conjecture, Barzen cited as not checked); English keeps Heidelsberg"),
    ("P143-13", 'סי\' צ"ר', P, 'Maharik on disk §93 אברהם זכ"ש; §94 opens אגב גררא; §101 ראש ישיבה מהר"ר אברהם + '
     'כי רוב ענותך ... כי כל רז לא אנס לך', "u457: '(§290 [§101?])'; note; Hebrew kept"),
    ("P145-3", 'אברהם ב"ר יצחק מרמון ספרד', A, "JE 'Abraham ben Isaac of Granada': Sefer ha-Berit, Berit Menuḥah, "
     "Botarel; v5_11_10 same works and Botarel; Sotheby's not checked", "u459: note only (English already Rimmon [Granada])"),
    ("P140-21 / P145-18", "אורווילא / יצחק אוראיילא", A, 'scan p. 242: ר\' יצחק אורווילא (no מ); Maharil on disk '
     '§106 נאום הצעיר יצחק אורווייל"א, §108 ועל הבליטה (no name)', "u450: 'R. Isaac Orvila' (was 'of Oberweil'); "
     "u460: 'Isaac Orvila' (was Oraila); notes"),
    ("P143-11", "צד 12", N, "GPT agrees with the current 'p. 2[?]'", "no change"),
    ("P131-8", 'ומלאים מצות כרמון (נ"ז שם)', A, "Rivash §394 (to Ḥayyim ben Galipapa, Pamplona): עוד ראיתיך אומר ... "
     "ומלאים מצות כרמון; Berakhot 57a on disk מלאים מצות כרמון; scan: Weiss gives Galipapa's view", "u431: note only"),
    ("P132-11", "וכי יחשוב חומת ברזל לבצר בכבוד לומדיה", A, "scan: ברזל; Rivash §377: וכי אחשוב חומת התורה לבצר "
     "בכבוד לומדיה", "u432: 'its [the Torah's] students'; note (source wording)"),
    ("P132-27", "משה משבראן", A, 'Rivash §400 heading: אושקה. לרבי משה משבראן', "u431: note only"),
    ("P132-28", "יהודה אסקירה בבלשיט", P, "Rivash §§416, 424, 427, 436 headings: בלשיט. לרבי יהודה אסקירה; "
     "Belchite not checked in a source", "u431: 'Balshit [Belchite?]'; note"),
    ("P132-33 / P136-18", "באוקליש / מקומו אוקליש", A, 'Rivash §275 heading: אוקליש לחכם ה"ר משה בן מוסי; scan '
     "p. 207: second form באיקליש", "u434: note; u443: 'in Iklish' (second place), note; v5_11_10 Hebrew "
     "באוקליש -> באיקליש"),
    ("P134-11", 'קלוד"ה', A, 'scan: כ"ה, קלוד"ה clear; Tashbeẓ I §25 = bill of divorce; §28 (ענין כח): בנתר הנקרא '
     'קליד"א בלע"ז טפ"ל בערבי ... ולינסיאה', "u437: note only (printed §25 and kloda kept)"),
    ("P134-12", "ר' משה במרטישה", A, "scan: במרטישה; Rivash §399 heading טורטשה, החכם והזקן שבעיר הרב רבי משה; "
     "body p. 181 (u434) Moses Ha-Lawi in Tortosa", "u438: 'Mortesha [Tortosa]'; note"),
    ("P134-14", "חיום קצר", A, "scan: חיום ק צ ר; Avot 2:15 היום קצר; Tashbeẓ I §92 בקריאתך היום קצר ... קמץ קטן "
     "הצד\"י", "u438: 'the reading of *qaẓar* in “the day is short” [*ha-yom qaẓar*]' (was *ḥiyum*); note"),
    ("P134-17", "רבי אברהם שפרוט", A, "scan: שפרוט; index scan: משפרוט; Rivash §20 heading: הניין לנכבד לאנברהם "
     "ששפורטש", "u438: 'R. Abraham Sasportas' (was Shaprut); u459 index: 'Abraham Sasportas' + new note"),
    ("P134-18 / P145-14", "אב יהודה הכהן", A, 'Rivash §16 heading: חוניין לאב יהודה כהן י"א לשלחם לקהל תואת; §101 '
     "לאב יהודה כהן", "u438: note (the רבי conjecture removed); u460 note already right"),
    ("P135-1", "שבק לחסידותי ועניתנותי", A, "Tashbeẓ I §160: דשבקה לחסידותיה ולענותנותיה באמרו על עצמו מומח' אנא",
     "u438: note only"),
    ("P135-2", "בתורה שלמה של דיין טורח להוציא דינו מכח ההלכה", A, "Tashbeẓ I §174 word for word: עושין בשיחתם "
     "הבטלה הוי' ופירכא. בתורה שלמה של דיין טורח", "u438: 'against the complete teaching of a judge' (was 'in the "
     "perfect Torah of a judge'); note"),
    ("P135-10 / P136-10", "אנבלשום אפרים / אנבשלום אפרים", A, 'scan p. 195 אנבלשום, p. 206 אנבשלום; Tashbeẓ I '
     '§163 heading (end of Sefaria §162), §164, §172 heading: אנבלשום; index: אפרים אנבלשום 194, 206',
     "u440: 'En Belshom' (was Bellshom); u442: 'R. En Belshom Ephraim' (was Anbashlom); u459 index 'Ephraim En "
     "Belshom'; notes; GPT's 'keep אנבשלום in English' not followed (one form per name)"),
]
ans = re.findall(r"\*\*(P\d+-\d+)", (W / "gpt16-answers.md").read_text(encoding="utf-8"))
ids = {x for r in RES for x in r[0].split(" / ")}
assert set(ans) <= ids, set(ans) - ids
with open(W / "gpt16-result.tsv", "w", encoding="utf-8-sig", newline="") as f:
    w = csv.writer(f, delimiter="\t", lineterminator="\n")
    w.writerow(["id", "hebrew", "status", "evidence", "what_changed"])
    for r in RES:
        w.writerow(r)
c = {s: sum(len(r[0].split(" / ")) for r in RES if r[2] == s) for s in (A, P, N)}
print("result:", c, "of", len(ids), "ids")
