"""Corrections and notes to vol. 2, part 40 (ch. 11, R. Ishmael and R. Akiva), from an outside review (30-Nov-2026,
data/work/review/part-40.md), checked against the Sefaria texts in corpora/sefaria. Edits the units; run once, then
w_assemble.py 2, w_titles.py, build_site.py, make_questions.py. Entry: (unit, kind, index, old English, new English,
{note key or "+": (he, note)}). Units: u120 rows 0-6 = rows 1-7, u121 rows 0-4 = rows 8-12, u122 rows 0-3 = rows 13-16."""
import json
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
WORK = Path(__file__).resolve().parents[1] / "data" / "work"

EDITS = [
    # row 3
    (120, "rows", 2, None, None,
     {"1": ("ופרץ בארץ", "The scan reads ופרו ('and multiplied'; cf. Genesis 9:7): the last letter has no descender, "
            "unlike the final tsadi of the next word, בארץ. 'Spread' renders the reading ופרץ.")}),
    (120, "rows", 2, "ransomed him from his captors (Gittin 58a; Tosefta Horayot ch. 1)",
     "ransomed him from his captors (Gittin 58a; Tosefta Horayot ch. 1⚠+)",
     {"+": ("תוספתא הוריות פ\"א", "The story is in Tosefta Horayot 2:5–6, where the child is not named; the name "
            "R. Ishmael ben Elisha is given in Gittin 58a.")}),
    (120, "rows", 2, "(Berakhot 11b; Avodah Zarah 29b)", "(Berakhot 11b; Avodah Zarah 29b⚠+)",
     {"+": ("ברכות י\"א: ע\"ז כ\"ט:", "R. Eleazar ben Azariah's 'Ishmael my brother' is on Berakhot 11a. In the "
            "Mishnah at Avodah Zarah 29b R. Joshua says only 'Ishmael'; 'Ishmael my brother' is in the Gemara at 35a.")}),
    (120, "rows", 2, "(Sifre Deuteronomy, piska 16; Bava Kamma 113a)", "(Sifre Deuteronomy, piska 16; Bava Kamma 113a⚠+)",
     {"+": ("ספרי דברים פי' ט\"ז", "Sifre Deuteronomy 16 tells it as R. Ishmael's practice, and R. Simeon ben "
            "Gamaliel there says the judge judges by the law the parties chose. Bava Kamma 113a is a baraita of law in "
            "R. Ishmael's name; it also permits circumvention (באין עליו בעקיפין), and R. Akiva rejects that 'because of "
            "the sanctification of the Name'.")}),
    # row 4
    (120, "rows", 3, "(Shabbat 128a)", "(Shabbat 128a⚠+)",
     {"+": ("(שבת קכ\"ח.)", "Shabbat 128a has no saying of R. Ishmael: Abaye infers from their rulings that R. Simeon "
            "ben Gamaliel, R. Simeon, R. Ishmael and R. Akiva all hold 'all Israel are sons of kings'.")}),
    (120, "rows", 3, "poor daughters of Israel (Nedarim 66a)", "poor daughters of Israel (Nedarim 66a⚠+)",
     {"+": ("ירושלמי קידושין פ\"א ה\"ז", "In Yerushalmi Kiddushin 1:7 only 'choose life — this is a craft' is "
            "R. Ishmael's; the duty to marry off a son is in the anonymous list. Kiddushin 29b is a teaching of the "
            "school of R. Ishmael (תנא דבי רבי ישמעאל). Nedarim 66a–b tells of one girl whom R. Ishmael made beautiful, "
            "with a gold tooth from his own money (66b), so that her uncle's vow not to marry her could be annulled.")}),
    (120, "rows", 3, "(Tosefta end of Sotah; and see Bava Batra 60b)", "(Tosefta end of Sotah; and see Bava Batra 60b⚠+)",
     {"+": ("תוספתא סוף סוטה", "In both sources R. Ishmael says such a decree would be 'by right' (דין הוא) and at once "
            "declines it: 'let Israel be; better that they sin in error than on purpose' (Bava Batra 60b; Tosefta "
            "Sotah 15).")}),
    (120, "rows", 3, "expert in aggadah (Mo'ed Katan 28b)", "expert in aggadah (Mo'ed Katan 28b⚠+)",
     {"+": ("ובקי באגדה", "In Mo'ed Katan 28b it is R. Tarfon who tells the other comforters: 'know that he is a great "
            "sage and expert in aggadot'.")}),
    # row 7
    (120, "rows", 6, "(Sotah 3a)", "(Sotah 3a⚠+)",
     {"+": ("(סוטה ג.)", "Sotah 3a–b gives this rule as a teaching of the school of R. Ishmael (תנא דבי רבי ישמעאל); "
            "so also the rules in Ḥullin 66b and Kiddushin 29b.")}),
    # row 8
    (121, "rows", 0, "only in three places does the halakhah uproot Scripture, and in one place midrash does "
     "(Sotah 16a; Yerushalmi Kiddushin 1:2)",
     "only in three places does the halakhah override [lit. bypass] Scripture, and in one place midrash does "
     "(Sotah 16a; Yerushalmi Kiddushin 1:2⚠+)",
     {"+": ("בשלשה מקומות ההלכה עוקבת מקרא", "Sotah 16a: 'R. Yoḥanan said in the name of R. Ishmael: in three places "
            "the halakhah bypasses Scripture', without 'only'. The Gemara asks why a fourth case is not counted and "
            "answers 'the tanna listed some and left some out' (תנא ושייר). 'And in one place midrash' is the form of "
            "Yerushalmi Kiddushin 1:2.")}),
    (121, "rows", 0, "most of which uproot Scripture. And if he records only three that uproot Scripture, is this not a "
     "sign to us that he did not acknowledge or agree to the whole mass of halakhot that uproot Scripture?",
     "most of which override Scripture. And if he records only three that override Scripture, is this not a sign to us "
     "that he did not acknowledge or agree to the whole mass of halakhot that override Scripture?", {}),
    (121, "rows", 0, "(Sifre Re'eh, piska 135)", "(Sifre Re'eh, piska 135⚠+)",
     {"+": ("(ספרי ראה פי' קל\"ה)", "In Sifre Deuteronomy 135 R. Ishmael derives from Deuteronomy 16:8 that work is "
            "forbidden on the intermediate days of the festival; 'Scripture handed it over only to the sages' concerns "
            "which days and which kinds of work, not conflicting verses in general.")}),
    (121, "rows", 0, "(Ḥullin 66b)", "(Ḥullin 66b⚠+)",
     {"+": ("(חולין ס\"ו:)", "Ḥullin 66b: 'R. Abbahu said, and so the school of R. Ishmael taught: to magnify the Torah "
            "and make it glorious'.")}),
    # row 9
    (121, "rows", 1, None, None,
     {"2": ("לתכליתם", "The scan reads להכליתם, a misprint for לתכליתם, 'for their purpose'.")}),
    (121, "rows", 1, "praises him before His angels (Ḥagigah 14a)", "praises him before His angels (Ḥagigah 14a⚠+)",
     {"+": ("(חגיגה י\"ד.)", "The passage is Ḥagigah 15b: the ministering angels wish to push R. Akiva away, and God "
            "says: 'Leave this elder, for he is worthy to make use of My glory'.")}),
    (121, "rows", 1, "revealed to R. Akiva (Numbers Rabbah)", "revealed to R. Akiva (Numbers Rabbah⚠+)",
     {"+": ("(במדבר רבה)", "Numbers Rabbah 19:6: 'revealed to R. Akiva and his colleagues'.")}),
    # row 10
    (121, "rows", 2, "(Eruvin 13a)", "(Eruvin 13a⚠+)",
     {"+": ("(ערובין י\"ג.)", "Eruvin 13b: 'there was a distinguished disciple (תלמיד ותיק) in Yavneh' who declared "
            "the creeping thing clean with 150 reasons; the one who declared the unclean clean is R. Meir.")}),
    (121, "rows", 2, None, None,
     {"1": ("יהודה בן נחמני", "So printed; Menaḥot 68b has R. Judah ben Neḥemiah, Sifre Numbers 148 has R. Judah ben "
            "Naḥman. In both, R. Akiva rebukes him for rejoicing at refuting an elder ('I wonder if you will live "
            "long'), and he died soon after.")}),
    (121, "rows", 2, "who in his dialectic expounds and agrees to the halakhah;",
     "who in his dialectic expounds and arrives at the halakhah;", {}),
    (121, "rows", 2, "who like a ram pushes northward and westward to strike",
     "who like a ram⚠+ pushes northward and westward to strike",
     {"+": ("כאיל מנגח צפונה וימה להכות", "In Sifre Numbers 124 the ram (R. Akiva) is beaten: the he-goat "
            "(R. Yose the Galilean) breaks its horns, as Weiss reports earlier in this paragraph.")}),
    # row 11
    (121, "rows", 3, "drew the distinction and agreed to the halakhah", "drew the distinction and arrived at the halakhah", {}),
    (121, "rows", 3, "and he led his colleagues astray by his sharpness", "and he outwitted his colleagues by his sharpness",
     {}),
    (121, "rows", 3, "(Berakhot 37a; Tosefta Beitzah 2)", "(Berakhot 37a; Tosefta Beitzah 2⚠+)",
     {"+": ("(ברכות ל\"ז. תוספתא ביצה פ\"ב)", "In both cases R. Akiva follows the majority of the sages against "
            "Rabban Gamaliel: 'you taught us: where one and many [disagree], the halakhah follows the many' (Berakhot "
            "37a; Tosefta Beitzah 2:12, ed. Lieberman).")}),
    (121, "rows", 3, "(Tosefta Demai 4)", "(Tosefta Demai 4⚠+)",
     {"+": ("(תוספתא דמאי פ\"ד)", "Tosefta Demai 5:24 (ed. Lieberman). Rabban Gamaliel's charge is that R. Akiva went "
            "against 'your colleagues' (חביריך); his answer is only 'know that you have fixed halakhah in Israel, in "
            "that you tithed your own vegetables'. The words 'that I fixed and your colleagues fixed' are Weiss's "
            "paraphrase.")}),
    # row 12
    (121, "rows", 4, "(Yerushalmi Shekalim 5:1)", "(Yerushalmi Shekalim 5:1⚠+)",
     {"+": ("שר\"ע תקן מדרש והלכות ואגדה", "Yerushalmi Shekalim 5:1 adds: 'and some say: these are the Men of the "
            "Great Assembly'.")}),
    # Weiss's note v2_05_09:6
    (121, "footnotes", 10, None, None,
     {"1": ("ב' פעמים ביום", "So in the second version of the baraita in Berakhot 8b, of R. Simeon ben Yoḥai in the name "
            "of R. Akiva: 'twice in the day, once before sunrise and once after'. The first version reads 'twice at "
            "night'.")}),
    # row 13
    (122, "rows", 0, "R. Akiva said of it: it is not needed. And does", "R. Akiva said of it: it is not needed⚠+. And does",
     {"+": ("אמר עליה ר\"ע אינו צריך", "Pesaḥim 5a: R. Ishmael's verse shows that leaven is removed on the 14th; the "
            "baraita says nothing of the sixth hour. R. Akiva's other proof is that burning is a principal kind of work, "
            "forbidden on the festival; R. Yose also says 'it is not needed'.")}),
    (122, "rows", 0, "(in the reading of the Gemara, R. Eliezer)", "(in the reading of the Gemara, R. Eleazar⚠+)",
     {"+": ("(לגי' הגמ' ר\"א)", "Yevamot 70a: 'R. Eleazar (רבי אלעזר) said'. Sifra Emor 4:18 has R. Ishmael, with "
            "R. Akiva's 'it is not needed'.")}),
    (122, "rows", 0, "forbade divorce like the School of Shammai;", "forbade divorce like the School of Shammai⚠+;",
     {"+": ("אשר המשיחיים אסרו הגירושין", "No rabbinic source gives this motive; Mishnah Gittin 9:10 bases R. Akiva's "
            "view on Deuteronomy 24:1 alone.")}),
    # row 14
    (122, "rows", 1, "(Berakhot 22a)", "(Berakhot 22a⚠+)",
     {"+": ("(ברכות כב.)", "Berakhot 22a: R. Yoḥanan ha-Sandlar in the name of R. Akiva rules that a man after a seminal "
            "emission 'shall not enter into midrash at all'; some read 'shall not enter the house of study'. The "
            "equal value of midrash and Scripture is Weiss's inference.")}),
    (122, "rows", 1, "(Sifra Shemini ch. 5; Sifre Re'eh 103)", "(Sifra Shemini ch. 5; Sifre Re'eh 103⚠+)",
     {"+": ("(ת\"כ שמיני פ\"ה ספרי ראה פי' ק\"ג)", "Sifra Shemini 5:2 gives this gezerah shavah in the name of "
            "R. Ishmael; Sifre Deuteronomy 103 gives it in the name of R. Akiva.")}),
    (122, "rows", 1, "(Sifra Tazria, parashah 1)", "(Sifra Tazria, parashah 1⚠+)",
     {"+": ("תזריע פרשה א'", "In Sifra Tazria 1:1 the exposition of 'and in the day' is anonymous. R. Akiva's answer "
            "(1:2) is: 'You dived into mighty waters and brought up a potsherd in your hand'.")}),
    (122, "rows", 1, None, None,
     {"1": ("(עז.)", "Reference printed (עז .) without a folio. The passage is Avodah Zarah 46a: R. Akiva derives from "
            "Deuteronomy 12:3 that an idol is given a name of disgrace (Beit Galya — Beit Karya). The source says "
            "nothing of a popular custom before the exposition.")}),
    # row 15
    (122, "rows", 2, "(Sifra Vayikra, parashah 4; Sifre Beha'alotkha 75)",
     "(Sifra Vayikra, parashah 4; Sifre Beha'alotkha 75⚠+)",
     {"+": ("(ת\"כ ויקרא פרשה ד', ספרי בהעלתך פי' ע\"ה)", "In both passages R. Akiva's reasoning then confirms the "
            "tradition R. Tarfon had heard, and R. Tarfon praises him: 'whoever separates from you is like one who "
            "separates from life'.")}),
    (122, "rows", 2, "(Menaḥot 89b;", "(Menaḥot 89b⚠+;",
     {"+": ("(מנחות פ\"ט: ת\"כ צו פ\"ט)", "Menaḥot 89a.")}),
    (122, "rows", 2, None, None,
     {"1": ("(כתובות כ\"ט.)", "Ketubot 29b (so also Kiddushin 64a, 68a); the side is b. R. Yeshevav protests "
            "R. Akiva's ruling that the child of any forbidden union is a mamzer.")}),
]

units = {}
for n, kind, ri, old, new, notes in EDITS:
    d = units.setdefault(n, json.loads((WORK / f"u{n}.json").read_text(encoding="utf-8")))
    r = d[kind][ri]
    if old is not None:
        assert r["en"].count(old) == 1, (n, kind, ri, old[:50], r["en"].count(old))
        if "+" in notes:
            k = str(max([int(x) for x in r["notes"]] + [0]) + 1)
            new = new.replace("⚠+", f"⚠{k}")
            notes = {k: notes["+"]}
        r["en"] = r["en"].replace(old, new)
    for k, (he, note) in notes.items():
        if old is None:
            assert k in r["notes"], (n, ri, k)
        r["notes"][k] = {"he": he, "note": note}
for n, d in units.items():
    d.setdefault("edits", []).append("30-Nov-2026: corrections and notes from an outside review of part 40 "
                                     "(scripts/fix_part40_review.py)")
    (WORK / f"u{n}.json").write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(EDITS), "edits in", len(units), "units")

# Hebrew changes proposed from the scan (not made by this script; data/he is not edited here):
# 1. data/he/v2_04_27.txt, line 39: "ופרץ בארץ" -> "ופרו בארץ" (scan: the last letter is a vav, no descender).
#    Then change the label of note 1 of u120 rows[2] to "ופרו בארץ", and the English "spread" to "multiplied".
# 2. data/he/v2_05_07.txt, line 24: "משען ומשענה לתכליתם" -> "משען ומשענה להכליתם" (scan: clearly להכליתם;
#    project rule: print what the scan shows). Then change the label of note 2 of u121 rows[1] to "להכליתם".
