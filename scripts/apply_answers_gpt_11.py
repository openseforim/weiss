"""Apply GPT's eleventh answers (02-Dec-2026, data/work/gpt11-answers.md: all 76 questions of
QUESTIONS_FOR_MODELS_V5.md, vol. 5, parts 118-127), after checking each one on Weiss's text (data/he), the Daat scan
(crops in data/work/gpt11-crops/), Weiss's own other pages (vol. 4 index and p. 274; vol. 5 pp. 15, 21, 49, 94, 103),
the Sefaria texts on disk (Job, Psalms, Proverbs, 1 Samuel, Exodus, Deuteronomy; Rashi on Genesis; Shabbat, Ḥagigah;
Teshuvot ha-Rosh; Iggerot Kena'ot in Iggerot HaRambam) and the web pages GPT cites that were opened and say what GPT
claims (Persée for REJ 15; Wikisource for Baḥya on Gen. 2:18 and Shem ha-Gedolim; Or Breslev for Melekhet Shelomo on
Kelim 10:1 and Recanati on Mishpatim; the Yad Ben-Zvi source book for Hillel's letter, London Beth Din MS 28).
Answers that add nothing checkable, or that leave the question open, are not applied (gpt11-result.tsv).

The name: Weiss prints שליט (pp. 22, 105 שלי"ט) as the Leipzig 1859 edition of Hillel's letter has it (Sefaria,
Iggeret Kanaut §69, שלמה שליט); the manuscript has שלמה פטיט, so "Solomon Shalit" becomes "Solomon Petit" in every
unit (u406 three times, u422 once), with a note at the first mention.

Reads the unit files from data/work/gpt11-backup/ (copied there on the first run) and writes data/work/uNNN.json and
data/work/gpt11-result.tsv, so a second run gives the same result. No Hebrew page file is changed (every disputed
letter was checked in the scan and the print reads as our text has it).

  py -3.13 -I scripts/apply_answers_gpt_11.py     (then w_assemble 5 check)"""
import csv
import json
import re
import shutil
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parents[1]
W = ROOT / "data" / "work"
B = W / "gpt11-backup"
UNITS = [402, 403, 404, 405, 406, 408, 411, 412, 414, 415, 417, 418, 420, 421, 422]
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


def edit(n, find, repl=None, notes=(), drop=(), he=None, newhe=None):
    """In unit n: replace `find` by `repl` in the one item that contains it; set note texts (notes=((k, text), ...);
    a key not yet in the item adds a note, with Hebrew `newhe`); drop notes; renumber. `he` asserts the Hebrew of the
    first existing note touched."""
    r = item(D[n], find)
    assert r["en"].count(find) == 1, find
    keys = [k for k, _ in notes if k in r["notes"]] + list(drop)
    if he:
        assert he in r["notes"][keys[0]]["he"], (r["notes"][keys[0]]["he"], he)
    for d in drop:
        assert f"⚠{d}" in find and f"⚠{d}" not in (repl or ""), (d, find)
    for k, _ in notes:
        assert f"⚠{k}" in (repl if repl is not None else find), (k, find)
    if repl is not None:
        r["en"] = r["en"].replace(find, repl)
    for k, text in notes:
        if k not in r["notes"]:
            r["notes"][k] = {"he": newhe, "note": text}
        else:
            r["notes"][k]["note"] = text
    for d in drop:
        r["notes"].pop(d)
    renumber(r)
    print(f"u{n}: {(repl or find)[:90]}")


CHK = "(checked on the Sefaria text)"

# ---- Part 118
# P118-3: Job 21:34, ותשובתיכם נשאר מעל
edit(402, "his answer would remain a trespass⚠1 in the eyes", "his answer would remain falsehood [cf. Job 21:34] in the eyes",
     drop=("1",), he="מעל")
# P118-15 (done before; the English now follows the note: המורה)
edit(402, "“*ḥamurah*⚠2 in Scripture and Gemara”", "“the teacher⚠2 of Scripture and Gemara”", he="חמורה",
     notes=(("2", "Printed חמורה; read המורה, 'the teacher of Gemara and Scripture': Rashi on Pesaḥim 111a (s.v. "
                  "חיק קבל) says of a reading 'מפי המורה הגמ' ומקרא אשר שמע מפי רבו'. Checked on Sefaria's Rashi on "
                  "Pesachim. Rashi does not name the teacher there; that he is R. Jacob ben Yakar is Weiss's view."),))
# P118-21: במחברותיו על הקבלה מ"ב (scan: מ"ב clear) = booklet 2, as "booklet 1" and "booklet 2" in u404
edit(403, "his booklets on the Kabbalah, part 2⚠1,", "his booklets on the Kabbalah, booklet 2,", drop=("1",), he='מ"ב')
# P118-26: the line ends with מקובץ and the next line is note 18 (scan); nothing is lost
edit(404, "the *Zohar* was not collected⚠1.", "the *Zohar* was not [yet] collected.", drop=("1",), he="מקובץ")
# P118-36: note 27 opens with ר' יהודה אריה די מודינא; Beḥinat ha-Kabbalah מרי"א הנ"ל
edit(405, "it is what the Riam⚠1 mentions", "it is what the Riam [R. Judah Aryeh of Modena] mentions", drop=("1",),
     he='הריא"ם')
# P118-38: Loeb's article is in REJ vol. 15
edit(405, "ibid., vol. 66⚠2, p. 1.", he='ס"ו',
     notes=(("2", "Printed ס\"ו (66). Isidore Loeb, 'La controverse de 1263 à Barcelone entre Paulus Christiani et "
                  "Moïse ben Naḥman', is in *Revue des études juives* vol. 15 (1887), pp. 1–18 "
                  "(persee.fr/doc/rjuiv_0484-8616_1887_num_15_29_3516): read ט\"ו, vol. 15."),))

# ---- Part 119
# P119-1: Hillel's letter (Leipzig ed., Sefaria §69): Solomon came to Ferrara (בפררא); Hillel lives in Forlì
edit(405, "(R. Hillel of Ferrara⚠1,", he="מפיררה",
     notes=(("1", "Printed מפיררה. The letter is 'אגרת ר' הלל החסיד אל ר' יצחק הרופא' in Iggerot Kena'ot in "
                  "Sefaria's Iggerot HaRambam (from Kovetz Teshuvot ha-Rambam, Leipzig 1859) (§65–71); §71 has 'וכל "
                  "מי שפער פיו נגדו קיבל דין שמים עליו'. Its author is known as R. Hillel ben Samuel of Verona; the "
                  "heading names no town. In §69 Hillel writes that he lives in Forlì (הנני גר בעיר פורלין) and "
                  "that Solomon of Ashkenaz came to Ferrara (בפררא). Weiss places Hillel in Ferrara also on p. 103 "
                  "(ומצאנוהו גם בפיררה). Given as printed."),))
# P127-12 (first mention): Solomon Petit
edit(406, "the zealot Solomon Shalit, to make", "the zealot Solomon Petit⚠9, to make", newhe="את הקנאי שלמה שליט",
     notes=(("9", "Printed שליט here and in n. 3 (p. 105: שלי\"ט), as in the Leipzig 1859 edition of R. Hillel's "
                  "letter to R. Isaac the physician (Sefaria, Iggerot Kena'ot §69: 'אחד מאשכנז שמו שלמה שליט'). The "
                  "manuscript of the letter, London Beth Din MS 28, fol. 102b, reads 'אחד מאשכנז שמו שלמה פטיט' "
                  "(Yad Ben-Zvi, Sefer ha-Yishuv III, Acre no. 49: ybz.org.il/wp-content/uploads/2021/11/עכו-41-50.pdf): "
                  "Solomon Petit, the zealot against Maimonides who went to Acre. Given as Solomon Petit."),))
edit(406, "hasty zealot Solomon Shalit, an envoy", "hasty zealot Solomon Petit, an envoy")
edit(406, "that man Solomon Shalit I have drawn", "that man Solomon Petit I have drawn")
# P119-15: Shem ha-Gedolim has קנה חכמה (§73), not קנת
edit(408, "s.v. *Kenat Ḥokhmah*⚠1.", "s.v. *Keneh Ḥokhmah*⚠1.", he="קנת חכמה",
     notes=(("1", "Print unclear: קנת or קנה חכמה. *Shem ha-Gedolim* (Books, letter ק) has no entry קנת חכמה: §71 "
                  "קנה (the *Sefer ha-Kanah*), §72 קנה בינה (ascribed to Kanah ben Avigdor), §73 קנה חכמה (sermons "
                  "of R. Leib Pukhovitser; he.wikisource.org, שם הגדולים (קרענגיל)/חלק ב/ק). Read קנה חכמה; that "
                  "entry is not on the *Kanah*, so §72 קנה בינה may be meant."),))

# ---- Part 121
# P121-5: ואולי kept: 'and perhaps'
edit(411, "And if⚠1 from the beginning it had been so in their heart as at the end they said with their mouths, when "
          "they excused themselves that in their ban they did not aim at Maimonides and his books, should they not",
     "And perhaps from the beginning it was so in their heart, as at the end they said with their mouths, when they "
     "excused themselves that in their ban they did not aim at Maimonides and his books; [but then] should they not",
     drop=("1",), he="ואולי")
# P121-10 / P127-1: מעריה = מ + עָרֶיהָ, 'of its adversaries' (ער as in 1 Samuel 28:16); the same word on pp. 49 and 94
edit(411, "the opposite of Maimonides, who laid it bare⚠1.", "the opposite of Maimonides, who was among its adversaries "
     "[cf. 1 Samuel 28:16].", drop=("1",), he="מעריה")
edit(420, "from hearing words of wisdom and its exponents⚠1.", "from hearing words of wisdom, or was among its "
     "adversaries [cf. 1 Samuel 28:16].", drop=("1",), he="מעריה")

# ---- Part 122
# P122-14: Baḥya on Gen. 2:18 quotes זכר ונקבה בראם (R. Abbahu) and cites his teacher R. Solomon
edit(412, "On Genesis 2:18⚠1,", he="בראשית",
     notes=(("1", "Printed so, and right: Baḥya's comment on Genesis 2:18 quotes R. Abbahu, 'כתיב זכר ונקבה בראם "
                  "וכתיב ברא אותו' (the words of Genesis 5:2), and then 'וכתב החכם מורי ר' שלמה נ\"ע' "
                  "(he.wikisource.org, רבינו בחיי על בראשית ב יח). 2:18 is the place of the comment."),))

# ---- Part 123
# P123-1: the Rosh's own text has מחזירין
edit(414, "\"We are not obliged⚠1 to accept", he="מחזירין",
     notes=(("1", "Printed מחזירין (clear in the image), as in Teshuvot ha-Rosh 100:2: 'ואין אנו מחזירין לקבל הלכה "
                  f"למשה מסיני שכתב המחבר' {CHK}; Weiss quotes his source exactly. Rendered by the sense, 'we are not "
                  "obliged', as the next words there show: 'היינו צריכים לקבלם'."),))
# P123-4: Teshuvot ha-Rosh 20:20 has התורה
edit(414, "the law of the Lord⚠1 was an inheritance", he="דת ה'",
     notes=(("1", "The print is unclear (looks like דת רה); read דת ה', 'the law of the Lord'. Teshuvot ha-Rosh "
                  f"20:20 has 'שהיתה התורה ירושה להם מאבותיהם מימות החרבן' {CHK}: Weiss gives the sense, not the "
                  "words."),))
# P123-12: Kelim 10:1 holds
edit(414, "his commentary on Kelim, chapter 10⚠1,", he='לכלים פ"י',
     notes=(("1", "Kelim 10:1 is right: Melekhet Shelomo there says the mishnah was taught 'לאחר חזרה שחזרו ב\"ה "
                  "להורות כדברי ב\"ש' and has 'וזה מוסר גדול שמן הראוי לכל אדם להחמיר', and cites the Rosh "
                  "(or-breslev.co.il, מלאכת שלמה על משנה כלים, פרק י, משנה א). The retraction itself is in Mishnah "
                  "9:2."),))
# P123-13: the Rosh's words
edit(414, "where the House of Shammai⚠1 forbid", he='שב"ש',
     notes=(("1", "Teshuvot ha-Rosh 2:8 (checked on Sefaria): 'אבל בנדון זה אין כאן תקנה אלא ב\"ש אוסרין משום "
                  "גזירה וכיון דהשתא לא שייכא הך גזירה שרי ממילא'; ב\"ש = Beit Shammai."),))
# P123-6: Teshuvot ha-Rosh 55:9: כי בא האות והמופת
edit(415, "that it is⚠1 the sign and the proof that leads a man astray", "that the sign and the wonder came⚠1 to "
     "lead a man astray", he="מא",
     notes=(("1", "Printed מא (clear in the scan); read בא: Teshuvot ha-Rosh 55:9 has 'כי בא האות והמופת להדיח "
                  f"האדם מיראת השם ותורתו' {CHK}, after Deuteronomy 13:3, ובא האות והמופת."),))

# ---- Part 124
# P124-9: Psalm 129:3
edit(417, "who spoke at length for their purposes⚠2 on the laws", "who drew out their furrows long [cf. Psalms "
     "129:3] on the laws", drop=("2",), he="למעניתם")

# ---- Part 125
# P125-6: ר"ד קויפמאנן, Weiss's friend, on pp. 68, 85 and elsewhere
edit(417, "But my friend Dr. D. K.⚠1 showed me", "But my friend Dr. D. K[aufmann] showed me", drop=("1",), he='ק"מ')
# P125-2: Proverbs 6:21
edit(418, "bound⚠1 in pleasant parables", he="ענגדים",
     notes=(("1", "So the print (clear in the image); probably for ענודים, 'bound, adorned', as in Proverbs 6:21, "
                  f"ענדם על גרגרתך {CHK}."),))
# P125-13: אלא מחוורתא כדאמרן
edit(418, "the one of §169 is not there, but only in a recension⚠1, as we said.", "the one of §169 is not there; "
     "rather, it is clear, as we said⚠1.", he="מהורתא",
     notes=(("1", "Printed מהורתא (so in the scan); read מחוורתא, the Talmudic formula ליתא ... אלא מחוורתא "
                  "כדאמרן, 'it is not there; rather, it is clear, as we said' (ח and ה are alike in this type): the two "
                  "authors are not one person."),))

# ---- Part 127
edit(420, "vol. 4, p. 109⚠1,", he="צד 109",
     notes=(("1", "The first digit is damaged in the print (?09). Weiss's R. Isaiah the Elder is in vol. 4, pp. "
                  "274–276 (index to vol. 4: ישעיה מטרני הזקן 276—274; p. 274: רבנו ישעיה ב\"ר מלי מטרני המכונה "
                  "הזקן); the printed figure does not fit these pages."),))
edit(420, "the cakes that the Land of Israel is destined to bring forth.", "the cakes that the Land of Israel is "
     "destined to bring forth [Shabbat 30b].")
# P127-17: Rashi on Genesis 1:26
edit(421, "to give the heretics room to hold sway⚠1,", "to give the heretics room to attack⚠1,", he="לרדות",
     notes=(("1", "Printed לרדות. The phrase is Rashi's on Genesis 1:26: 'ויש מקום למינים לרדות' "
                  f"{CHK}: a wording that gives the heretics a hold for their objections."),))
# P127-18: Exodus 23:20
edit(421, "his commentary on “My angel I will send”⚠1,", "his commentary on “My angel I will send” [cf. Exodus "
     "23:20]⚠1,", he="מלאכי",
     notes=(("1", "Quoted so; no verse reads exactly so. The verse meant is probably Exodus 23:20, הנה אנכי שלח "
                  f"מלאך לפניך {CHK}; Recanati on this verse (Mishpatim) says 'והמלאך הזה הוא מלאך הגואל' "
                  "(or-breslev.co.il, רקנאטי על התורה, משפטים), the interpretation Weiss names."),))
edit(422, "and we find him also in Ferrara⚠1 and", "and we find him also in Ferrara and", drop=("1",), he="בפיררה")
edit(422, "that man Solomon Shalit⚠2 from Ashkenaz", "that man Solomon Petit⚠2 from Ashkenaz", he='שלי"ט',
     notes=(("2", "Printed שלי\"ט; Weiss's שליט of p. 22 (from the Leipzig edition of this letter); the manuscript "
                  "reads שלמה פטיט, Solomon Petit (see the note on p. 22)."),))

for n in UNITS:
    for r in D[n]["rows"] + D[n]["footnotes"]:
        assert "Shalit" not in r["en"], n
    (W / f"u{n}.json").write_text(json.dumps(D[n], ensure_ascii=False, indent=1), encoding="utf-8")
print(f"saved {len(UNITS)} units")

# ---- result table
A, P, N = "applied", "in part", "not"
RES = {
    "P118-3": (A, "u402: 'falsehood [cf. Job 21:34]'; note removed", "Job 21:34 ותשובתיכם נשאר מעל (Sefaria); scan: מעל clear"),
    "P118-4": (N, "", "GPT: last word unknown"),
    "P118-5": (N, "", "Agrees with our note (כ/ב, 'with partiality' either way)"),
    "P118-9": (N, "", "Agrees with our rendering"),
    "P118-15": (P, "u402: English 'the teacher of Scripture and Gemara' to agree with the note (המורה, done 02-Dec)", "Rashi on Pesaḥim 111a (Sefaria); GPT agrees; identification with R. Jacob b. Yakar is Weiss's, now said in the note"),
    "P118-19": (N, "", "Scan: ש clear; GPT's 9b rests on Yahalom's article, not checked"),
    "P118-21": (A, "u403: 'booklet 2'; note removed", "Scan: מ\"ב clear after במחברותיו; u404 has booklet 1 / booklet 2"),
    "P118-25": (N, "", "Agrees with our reading; Jellinek not checked"),
    "P118-26": (A, "u404: 'not [yet] collected'; note removed", "Scan: the line ends with מקובץ and the next line is note 18; body p. 15 has הספר מקובץ כלו"),
    "P118-27": (N, "", "Agrees (פ'); designation of VIII unknown"),
    "P118-30": (N, "", "GPT: unknown"),
    "P118-31": (N, "", "Agrees with our reading"),
    "P118-36": (A, "u405: 'the Riam [R. Judah Aryeh of Modena]'; note removed", "v5_02_20 n. 27 opens ר' יהודה אריה די מודינא ... מנחת קנאות של אבנר; בחינת הקבלה מרי\"א הנ\"ל"),
    "P118-38": (A, "u405: note: REJ vol. 15, pp. 1-18 (reference kept as printed)", "persee.fr/doc/rjuiv_0484-8616_1887_num_15_29_3516 (opened): Loeb, REJ tome 15 (1887), pp. 1-18"),
    "P119-1": (P, "u405: note adds §69 (Hillel in Forlì, Solomon came to Ferrara) and Weiss p. 103", "Iggerot Kena'ot §69 on Sefaria: הנני גר בעיר פורלין; שבא בפררא; v5_06_19: ומצאנוהו גם בפיררה"),
    "P119-2": (N, "", "GPT: whether a 5621 issue exists is unknown; our note already says 1859"),
    "P119-6": (N, "", "GPT: technical sense unknown"),
    "P119-7": (N, "", "Agrees with our note"),
    "P119-13": (N, "", "Agrees with our note"),
    "P119-14": (N, "", "Agrees with our reading"),
    "P119-15": (P, "u408: *Keneh Ḥokhmah*; note: Shem ha-Gedolim §§71-73", "he.wikisource Shem ha-Gedolim (Krengel), ק (opened): §73 קנה חכמה = sermons of R. Leib; no קנת חכמה; §72 קנה בינה"),
    "P119-16": (N, "", "Agrees with our reading"),
    "P120-1": (N, "", "Agrees with our reading (Weiss p. 15 n. 17 החייט); fol. 33 not checked"),
    "P120-2": (N, "", "Agrees with our note"),
    "P120-3": (N, "", "GPT could not confirm §949; Rashba I on disk lacks it"),
    "P120-6": (N, "", "Agrees with our reading"),
    "P120-7": (N, "", "Agrees with our reading"),
    "P120-8": (N, "", "GPT unverified; Rashba I on disk lacks §67"),
    "P121-4": (N, "", "GPT: no exact sense"),
    "P121-5": (A, "u411: 'And perhaps ... ; [but then] should they not'; note removed", "Print ואולי; the sentence reads as printed (concession, then question)"),
    "P121-8": (N, "", "GPT: repair unknown"),
    "P121-10": (A, "u411: 'who was among its adversaries [cf. 1 Samuel 28:16]'; note removed", "מעריה = מ + עריה (ער, 1 Sam 28:16 ויהי ערך, Sefaria); same word p. 94 (P127-1)"),
    "P121-11": (N, "", "Construction still a judgment; rendering kept"),
    "P121-13": (N, "", "Agrees with our note"),
    "P121-14": (N, "", "Agrees with our note"),
    "P122-3": (N, "", "Agrees with our note (Isaiah 30:33)"),
    "P122-5": (N, "", "GPT: spelling unknown"),
    "P122-8": (N, "", "Agrees; paragraph not checked"),
    "P122-9": (N, "", "GPT: unknown"),
    "P122-10": (N, "", "GPT: unknown"),
    "P122-12": (N, "", "Agrees with our reading"),
    "P122-14": (A, "u412: note: Baḥya's comment on 2:18 quotes זכר ונקבה בראם and his teacher R. Solomon; 2:18 kept", "he.wikisource רבינו בחיי על בראשית ב יח (opened)"),
    "P122-15": (N, "", "Agrees with our note"),
    "P123-1": (A, "u414: note: Rosh 100:2 has מחזירין too", "Teshuvot ha-Rosh 100:2 on Sefaria: ואין אנו מחזירין לקבל"),
    "P123-4": (P, "u414: note adds Rosh 20:20 wording (התורה)", "Teshuvot ha-Rosh 20:20 on Sefaria; scan looks like דת רה"),
    "P123-6": (A, "u415: 'the sign and the wonder came to lead ... astray'; note: read בא", "Teshuvot ha-Rosh 55:9 on Sefaria: כי בא האות והמופת; Deut 13:3; scan: מא (Hebrew kept)"),
    "P123-9": (N, "", "GPT: unknown"),
    "P123-10": (N, "", "Agrees with our reading"),
    "P123-12": (A, "u414: note: Kelim 10:1 is right ('perhaps פ\"ט' removed)", "or-breslev Melekhet Shelomo on Kelim 10:1 (opened): לאחר חזרה שחזרו ב\"ה; וזה מוסר גדול שמן הראוי לכל אדם להחמיר"),
    "P123-13": (P, "u414: note quotes the Rosh's words", "Teshuvot ha-Rosh 2:8 on Sefaria: אין כאן תקנה אלא ב\"ש אוסרין משום גזירה"),
    "P123-16": (N, "", "Agrees: kept as printed"),
    "P124-5": (N, "", "Agrees with our reading"),
    "P124-9": (A, "u417: 'who drew out their furrows long [cf. Psalms 129:3]'; note removed", "Psalms 129:3 האריכו למעניתם (Sefaria)"),
    "P124-16": (N, "", "Agrees with our reading"),
    "P125-1": (N, "", "Agrees with our note"),
    "P125-2": (P, "u418: note adds Proverbs 6:21", "Proverbs 6:21 ענדם על גרגרתך (Sefaria)"),
    "P125-6": (A, "u417: 'Dr. D. K[aufmann]'; note removed", "Weiss: ידידי הר\"ד קויפמאנן (v5_03_17), ר\"ד קויפמאנן העירני (v5_04_29) and elsewhere"),
    "P125-9": (N, "", "Agrees; not checked"),
    "P125-10": (N, "", "Agrees; not checked"),
    "P125-11": (N, "", "Agrees with our note"),
    "P125-12": (N, "", "GPT low; agrees in sense"),
    "P125-13": (A, "u418: 'it is not there; rather, it is clear, as we said'; note: מחוורתא", "Scan: מהורתא (ה kept); the Talmudic formula ליתא ... אלא מחוורתא כדאמרן fits the argument"),
    "P126-1": (N, "", "Agrees with our note"),
    "P126-8": (N, "", "GPT: unknown"),
    "P126-9": (N, "", "GPT: approximate; not settled"),
    "P126-11": (N, "", "Agrees: which figure is wrong is unknown"),
    "P127-1": (A, "u420: 'or was among its adversaries [cf. 1 Samuel 28:16]'; note removed", "As P121-10: the same word מעריה (p. 49); 1 Sam 28:16"),
    "P127-2": (N, "", "Agrees: kept as printed"),
    "P127-5": (N, "", "Agrees with our note"),
    "P127-8": (N, "", "Agrees with our reading"),
    "P127-10": (A, "u422: note removed", "Scan: בפיררה clear; Ferrara as on p. 21"),
    "P127-12": (A, "Solomon Shalit -> Solomon Petit in u406 (3) and u422 (1); new note at u406 first mention; u422 note", "Sefaria Iggerot Kena'ot §69 (Leipzig 1859): שלמה שליט; London Beth Din MS 28 fol. 102b: שלמה פטיט (ybz.org.il pdf, Acre no. 49, opened)"),
    "P127-13": (A, "u420: note: vol. 4 pp. 274-276 (figure kept as printed)", "v4_15_03 index: ישעיה מטרני הזקן 276—274; v4_12_18 (p. 274): רבנו ישעיה ב\"ר מלי מטרני המכונה הזקן"),
    "P127-15": (P, "u420: [Shabbat 30b] added; connector still open", "Shabbat 30b גלוסקאות וכלי מילת (Sefaria)"),
    "P127-17": (A, "u421: 'room to attack'; note: Rashi on Gen 1:26", "Rashi on Genesis 1:26 on Sefaria: ויש מקום למינים לרדות"),
    "P127-18": (A, "u421: [cf. Exodus 23:20]; note: Recanati", "Exodus 23:20 (Sefaria); or-breslev Recanati Mishpatim (opened): והמלאך הזה הוא מלאך הגואל"),
}
q = (ROOT / "QUESTIONS_FOR_MODELS_V5.md").read_text(encoding="utf-8")
ids = re.findall(r"\n#### (P\d+-\d+)", q)
heb = dict(re.findall(r"\n#### (P\d+-\d+)[^\n]*\n\n- \*\*Hebrew:\*\* ([^\n]*)", q))
assert len(ids) == 76 and set(ids) == set(RES), (len(ids), set(ids) ^ set(RES))
with open(W / "gpt11-result.tsv", "w", encoding="utf-8-sig", newline="") as f:
    w = csv.writer(f, delimiter="\t", lineterminator="\n")
    w.writerow(["id", "hebrew", "status", "what_changed", "why"])
    for i in ids:
        w.writerow([i, heb[i], *RES[i]])
c = {s: sum(1 for v in RES.values() if v[0] == s) for s in (A, P, N)}
print("result:", c)
