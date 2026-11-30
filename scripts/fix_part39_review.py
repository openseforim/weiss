"""Corrections and notes to vol. 2, part 39 (ch. 10, pp. 85-91), from an outside review (Claude, 30-Nov-2026, on
REVIEW_REQUEST.md; findings in data/work/review/part-39.md), checked against the sources in corpora/sefaria. Edits the
units; run once, then w_assemble.py 2, w_titles.py, build_site.py, make_questions.py.
Entry: (unit, kind, index, old English, new English, {note key or "+": (he, note)})."""
import json
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
WORK = Path(__file__).resolve().parents[1] / "data" / "work"

EDITS = [
    # row 3 (u118 rows[6])
    (118, "rows", 6, "outweighed Torah and wisdom.", "outweighed Torah and wisdom⚠+.",
     {"+": ("כי לא מחכמה בחרו", "Berakhot 27b gives three reasons for choosing R. Eleazar ben Azariah, and wisdom is "
            "the first: 'he is wise, he is rich, and he is tenth in descent from Ezra'; 'he is wise' is explained as "
            "'if [Rabban Gamaliel] raises an objection, he can answer it'. The same passage says that R. Joshua was "
            "passed over as 'a party to the affair', and R. Akiva because he had no ancestral merit.")}),
    (118, "rows", 6, "(Yerushalmi Ta'anit 4:1)", "(Yerushalmi Ta'anit 4:1⚠+)",
     {"+": ("היה רצוי בעיני רוב החכמים היה מצטער על הדבר", "In Yerushalmi Ta'anit 4:1 (and Berakhot 4:1) R. Akiva sits "
            "grieving and says: 'not that he is greater in Torah than I, but that he is of greater family than I'. The "
            "passage gives lineage as the cause; it does not say that the sages rejected R. Akiva or that he sought "
            "the office.")}),
    (118, "rows", 6, "(Ḥagigah ibid., Bavli and Yerushalmi)", "(Ḥagigah ibid., Bavli and Yerushalmi⚠+)",
     {"+": ("תלמידיך אנו ומימיך אנו שותים", "In Ḥagigah 3a the speakers are R. Yoḥanan ben Beroka and R. Eleazar Ḥisma, "
            "on one visit to R. Joshua at Peki'in; R. Joshua answers 'even so, a house of study cannot be without a "
            "new thing'. In the Mekhilta (Pisḥa 16) the visitors report the derashah with enthusiasm, and R. Joshua "
            "says: 'I am about seventy years old and have not merited this until today.' The line 'Happy are you, "
            "Abraham our father…' is in the Mekhilta only; Ḥagigah 14b has it of R. Eleazar ben Arakh.")}),
    (118, "rows", 6, "that R. Dosa did not know of his existence;", "that R. Dosa did not know of his existence⚠+;",
     {"+": ("ויש בן לעזריה חברנו", "In Yevamot 16a the sages, not Rabban Gamaliel, choose the three who go to R. Dosa "
            "(R. Joshua, then R. Eleazar ben Azariah, then R. Akiva). The same passage says that R. Dosa's eyes had "
            "dimmed so that he no longer came to the house of study. He greets R. Eleazar with Psalm 37:25, and he "
            "knows R. Akiva by fame.")}),
    (118, "rows", 6, "(Sifra Tzav ch. 11; Niddah 72a)", "(Sifra Tzav ch. 11; Niddah 72a⚠+)",
     {"+": ("איני שומע לך (ת\"כ צו פי\"א, נדה ע\"ב.)", "The passage is at Niddah 72b, given there as an alternative "
            "attribution. In Sifra Tzav 11 and Niddah 72b the ground of the objection is that three measures (half a "
            "log of oil for the thanksgiving offering, a quarter-log for the nazirite, the eleven days between "
            "menstrual periods) are a law given to Moses at Sinai; it concerns these laws, not R. Akiva's method of "
            "including and excluding in general.")}),
    (118, "rows", 6, "and in M\"S,⚠1 letter 4;", "and in M. S. [*Middot Soferim*],⚠1 letter 4;",
     {"1": ("ובמ\"ס אות ד'", "במ\"ס = במדות סופרים, Weiss's own commentary printed with his edition of the Mekhilta "
            "(written in full in vol. 1: ובחבורנו מדות סופרים). The derashah of R. Eleazar ben Azariah meant is "
            "Mekhilta Nezikin 1: gentile courts that judge by Israel's laws have no standing over Israel.")}),
    # row 4 (u119 rows[0])
    (119, "rows", 0, "which he preached when he took up his office,", "which he preached when he took up his office⚠+,",
     {"+": ("אשר דרש בעמדו על פקידתו", "No source dates this derashah to his first day in office. Ḥagigah 3a and the "
            "Mekhilta (Pisḥa 16) say only that it was R. Eleazar's Sabbath; Berakhot 28a explains 'whose Sabbath was "
            "it? R. Eleazar ben Azariah's' by the rotation set up after Rabban Gamaliel was restored (Rabban Gamaliel "
            "three Sabbaths, R. Eleazar one).")}),
    (119, "rows", 0, "(Tosefta Sotah ch. 7;", "(Tosefta Sotah ch. 7⚠+;",
     {"+": ("(תוספתא סוטה פ\"ז, חגיגה ג: ובמדרש בכ\"מ)", "The quotation joins two versions. 'These declare unclean "
            "and those declare clean, these disqualify and those declare fit' is in Bavli Ḥagigah 3b. Tosefta Sotah 7:7 "
            "(Lieberman 7:10-11) reads instead that they 'say of the unclean \"unclean\" and of the clean \"clean\"'; "
            "'make your heart chambers within chambers' is from the Tosefta (the Bavli has 'make your ears like a "
            "funnel').")}),
    # row 5 (u119 rows[1])
    (119, "rows", 1, "who had received his traditions from Beit Shammai", "who had received his traditions from Beit Shammai⚠+",
     {"+": ("אשר קבל שמועותיו מב\"ש", "In Mishnah Eduyot 5:7 Akavia says: 'I heard from the many, and they heard from "
            "the many'; the Mishnah does not connect him with Beit Shammai. In 5:6 the ban is for his remark on "
            "Shemaiah and Avtalyon ('they made her drink a likeness'), and R. Judah there denies that Akavia was "
            "banned: the man banned was Eleazar ben Ḥanokh.")}),
    (119, "rows", 1, "(Eduyot 3:10)", "(Eduyot 3:10⚠+)",
     {"+": ("(עדיות פ\"ג מ\"י)", "In Eduyot 3:10 (= Beitzah 2:6) Rabban Gamaliel himself is stringent like Beit "
            "Shammai, and the sages answer him from his family's lenient public ruling (thick loaves on a festival). "
            "In 3:11 the sages forbid three of his leniencies. The passage shows the sages opposing a Beit Shammai "
            "position held by Rabban Gamaliel.")}),
    # row 6 (u119 rows[2])
    (119, "rows", 2, "(Yerushalmi Shabbat 1:4, and Bavli ibid.)", "(Yerushalmi Shabbat 1:4, and Bavli ibid.⚠+)",
     {"+": ("לא יכלו להכריע מהיות החולקים שוים במנין", "Yerushalmi Shabbat 1:4 reads: 'eighteen things they decreed, "
            "on eighteen they prevailed, and on eighteen they disagreed (נחלקו)'. The Mishnah (Shabbat 1:4; Bavli "
            "13b) says that they voted and Beit Shammai outnumbered Beit Hillel. Neither text says that the votes "
            "were equal.")}),
    (119, "rows", 2, "in the great assembly in the house of Ḥananiah ben Hezekiah,",
     "in the great assembly in the house of Ḥananiah ben Hezekiah⚠+,",
     {"+": ("בועד הגדול בבית חנניה", "Mishnah Yadayim 3:5 and Eduyot 5:3 say only that Ecclesiastes is 'among the "
            "leniencies of Beit Shammai and the stringencies of Beit Hillel' (Eduyot 5:3: Beit Shammai, it does not "
            "render the hands unclean; Beit Hillel, it does). Neither connects the dispute with the assembly in the "
            "upper chamber of Ḥananiah ben Hezekiah, or with a tied vote.")}),
    (119, "rows", 2, "(Shabbat 13b; ibid. 30b)", "(Shabbat 13b; ibid. 30b⚠+)",
     {"+": ("(שבת י\"ג: שם ל:)", "The reasons in these sources are internal contradictions: Ezekiel, 'because his "
            "words contradicted the words of the Torah', saved by Ḥananiah ben Hezekiah's own exegesis (Shabbat 13b); "
            "Ecclesiastes, 'because its words contradict one another' (Shabbat 30b, which concerns Ecclesiastes, not "
            "Ezekiel). Avot de-Rabbi Natan 1 gives 'they are parables'. None gives a lack of Mosaic or Jewish "
            "character.")}),
    (119, "rows", 2, "who was in the house of study on that very day", "who was in the house of study on that very day⚠+",
     {"+": ("אשר היה בו ביום", "In Yadayim 3:5 Ben Azzai says 'I have received (מקבל אני) from the mouth of "
            "seventy-two elders, on the day they seated R. Eleazar ben Azariah'; the Mishnah does not say that he was "
            "present.")}),
    (119, "rows", 2, "in vain they made books, the false pen of the scribes",
     "surely they made books for falsehood, the lying pen of the scribes⚠+",
     {"+": ("כי אך לשקר עשו ספרים עט שקר סופרים", "Weiss quotes freely. Jeremiah 8:8 reads אכן הנה לשקר עשה עט שקר "
            "ספרים, 'surely, behold, the lying pen of the scribes has made it into falsehood'; there ספרים are "
            "scribes, not books.")}),
    (119, "rows", 2, None, None,
     {"1": ("לא חדלה אמונתם", "The print has הדלה, a misprint for חדלה, 'did not cease'.")}),
    # row 7 (u119 rows[3])
    (119, "rows", 3, None, None,
     {"1": ("לשים פקודתו שלום", "From Isaiah 60:17, ושמתי פקדתך שלום, 'I will make your office "
            "peace': he kept his tenure peaceful.")}),
    (119, "rows", 3, "(Shabbat 130a)", "(Shabbat 130a⚠+)",
     {"+": ("(שבת ק\"ל.)", "Shabbat 130a (and Ḥullin 116a) names the places of R. Eliezer and R. Yose the Galilean "
            "only. The place of R. Judah ben Betera is in a separate story at Ḥullin 116a, where Levi did not object "
            "to fowl in milk there, thinking they followed R. Yose the Galilean.")}),
    (119, "rows", 3, "(Yevamot 99a)", "(Yevamot 99a⚠+)",
     {"+": ("(יבמות צ\"ט.)", "The passage is at Yevamot 99b.")}),
    (119, "rows", 3, "(Bava Metzia 49)", "(Bava Metzia 49⚠+)",
     {"+": ("שר' טרפון הורה לתגרי לוד", "Mishnah Bava Metzia 4:3 (Bavli 49b): when R. Tarfon told them that one may "
            "retract all day, the merchants of Lod asked him to leave them as they were, 'and they returned to the "
            "words of the sages'. The local ruling did not last.")}),
    (119, "rows", 3, "(Bava Batra 91a)", "(Bava Batra 91a⚠+)",
     {"+": ("משתכר ביין ושמן בארץ ישראל", "Bava Batra 91a explains R. Eleazar's trade within the law: in wine he "
            "followed R. Judah, and in oil, 'in the place of R. Eleazar ben Azariah oil is plentiful'.")}),
    (119, "rows", 3, "(Ḥullin 6a)", "(Ḥullin 6a⚠+)",
     {"+": ("(חולין ו.)", "R. Meir's eating a leaf of vegetables in Beit She'an is at Ḥullin 6b; on his testimony "
            "Rabbi permitted the whole of Beit She'an.")}),
    (119, "rows", 3, "(Yerushalmi Berakhot 1:2)", "(Yerushalmi Berakhot 1:2⚠+)",
     {"+": ("כשעשה ר\"מ מעשה", "In Sefaria's numbering the passage is Yerushalmi Berakhot 1:1. The same discussion "
            "opens: 'Rabban Gamaliel disputes the sages and acted according to his own view', and then R. Meir "
            "'disputes the sages and did not act according to his own view'.")}),
    # row 8 (u119 rows[4])
    (119, "rows", 4, None, None,
     {"1": ("היה הוא לשדה נעבד", "From Ecclesiastes 5:8, מלך לשדה נעבד: he became like a tilled field, worked by "
            "others.")}),
    (119, "rows", 4, "For there was none to hear him.", "For there was none to hear him⚠+.",
     {"+": ("לא לכבודי ולא לכבוד בית אבי", "The words are Rabban Gamaliel's prayer at sea after the ban on R. Eliezer "
            "(Bava Metzia 59b); there 'the sea rested from its rage'.")}),
    # Weiss's note, p. 87 (u119 footnotes[0])
    (119, "footnotes", 0, "Sifrei on Va-etḥanan, piska 34.", "Sifrei on Va-etḥanan, piska 34⚠+.",
     {"+": ("ראב\"ע פעם אחת כב\"ש בדיני ק\"ש", "In Berakhot 11a and Sifrei Devarim 34 R. Ishmael objects: 'I acted "
            "according to Beit Hillel and you according to Beit Shammai', and in the Bavli he adds 'lest the disciples "
            "see and fix the halakhah so for generations'.")}),
    # Weiss's note, p. 88 (u119 footnotes[1])
    (119, "footnotes", 1, None, None,
     {"1": ("ובחולין (נ\"ב:) מיתיבי דרוסת חתול נץ ונמיה עד שתנקב לחלל אבל דרוסה לית להו", "In each example the words "
            "after 'but' are the Gemara's inference from the baraita: Ḥullin 52b; Ketubot 49a (Tosefta Ketubot 4:8 "
            "has only 'it is a duty to feed the daughters'); Megillah 7a, an objection to R. Judah in the name of "
            "Samuel (Mishnah Yadayim 3:5 and Tosefta Yadayim 2 lack 'but Ruth, the Song of Songs and Esther').")}),
    # Weiss's note, p. 89 (u119 footnotes[2])
    (119, "footnotes", 2, "and in his opinion, from the hiding away too,⚠1 the hiding was",
     "and in his view it also follows from the 'hiding away'⚠1 that the hiding was",
     {"1": ("ולפי דעתו מהגניזה ג\"כ", "As printed (scan v2_04_25): the author of Avot de-Rabbi Natan also draws a "
            "date from the hiding, early hiding and coming to light under the Men of the Great Assembly.")}),
    (119, "footnotes", 2, "the meaning being that besides the preceding proverbs which the men of Hezekiah copied out,⚠2 "
     "also these that follow; that is, that they removed them",
     "the meaning being that, besides the preceding proverbs, the men of Hezekiah 'removed' (he'etiku) these that "
     "follow as well;⚠2 that is, that they removed them",
     {"2": ("שמלבד המשלים הקודמים שהעתיקו אנשי חזקיה", "Proverbs 25:1, אשר העתיקו אנשי חזקיה: Weiss reads העתיקו "
            "as 'removed', from the place where these proverbs had been hidden.")}),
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
    d.setdefault("edits", []).append("30-Nov-2026: corrections and notes from an outside review of part 39 "
                                     "(scripts/fix_part39_review.py)")
    (WORK / f"u{n}.json").write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(EDITS), "edits in", len(units), "units")

# Hebrew reading proposed from the scan (data/he not edited here):
# - v2_04_25 (p. 89), main text line 15: the print reads "לא הדלה אמונתם" (ה, not ח); our text has "לא חדלה אמונתם".
#   Per the rule "print what the scan shows", change data/he/v2_04_25.txt to "לא הדלה אמונתם" and change the note
#   label (u119 rows[2], note 1) to the same string at that time. The note text above already says it is a misprint.
# Checked and confirmed as printed (no change): "ובמ"ס אות ד'" (v2_04_22, line 19); "ולפי דעתו מהגניזה ג"כ"
#   (v2_04_25, note, line 4).
