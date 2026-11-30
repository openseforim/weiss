"""Corrections and notes to vol. 2, part 38 (ch. 9: R. Eliezer ben Hyrcanus; R. Joshua ben Ḥananiah), from an outside
review (data/work/review/part-38.md, 30-Nov-2026), checked against the Sefaria texts in corpora/sefaria and the page
images. Edits the units; run once, then w_assemble.py 2, w_titles.py, build_site.py, make_questions.py.
Entry: (unit, kind, index, old English, new English, {note key or "+": (he, note)})."""
import json
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
WORK = Path(__file__).resolve().parents[1] / "data" / "work"

EDITS = [
    # row 3 (u116 rows 5): R. Eliezer's traits
    (116, "rows", 5, "(Nega'im 9:3; Sifra, ibid., ch. 6).", "(Nega'im 9:3⚠+; Sifra, ibid., ch. 6).",
     {"+": ("נגעים פ\"ט מ\"ג ת\"כ שם פ\"ו", "In Mishnah Nega'im 9:3 (and 11:7) R. Eliezer answers 'I have not heard' "
            "(לא שמעתי), not 'So I have heard'. He then accepts the reason of R. Judah ben Bathyra and praises him: "
            "'You are a great sage, for you have upheld the words of the sages.'")}),
    (116, "rows", 5, None, None,
     {"1": ("סנהדרין ס\"ג.", "The story is in Eruvin 63a; kept as printed. There R. Eliezer does not curse the disciple "
            "but says, 'I wonder if this one will live out his year.' In Yerushalmi Shevi'it 6:1 his disciples ask if he "
            "is a prophet, and he answers that he has a tradition that one who rules a halakhah before his teacher is "
            "liable to death.")}),
    (116, "rows", 5, None, None,
     {"2": ("מגלה כ\"ה.", "The passage is on Megillah 25b; kept as printed. There the reader is 'a man' reading above "
            "R. Eliezer, and the baraita ends: 'they examined his descent and found a flaw in it.' The Gemara cites the "
            "story because the halakhah lets the chapter be read, against R. Eliezer.")}),
    (116, "rows", 5, "(Ḥagigah 3a, and see Rashi).", "(Ḥagigah 3a, and see Rashi⚠+).",
     {"+": ("(חגיגה ג. ועי' פרש\"י)", "The baraita is on Ḥagigah 3b. There R. Eliezer's curse follows R. Yose's report "
            "of the vote on Ammon and Moab; the baraita does not speak of praise of other expounders. The praise of "
            "R. Eleazar ben Azariah's homilies (3a–3b) is told to R. Joshua.")}),
    (116, "rows", 5, "(Song of Songs Rabbah ch. 1).", "(Song of Songs Rabbah ch. 1⚠+).",
     {"+": ("שה\"ש רבה פ\"א", "In Song of Songs Rabbah 1:3 R. Joshua says the same words, and R. Eliezer's saying ends: "
            "'and I took from it no more than one who dips a painting-stick in the sea.' The midrash sets it as a "
            "statement of the Torah's vastness, said by three sages.")}),
    (116, "rows", 5, "(Sifra Tazria ch. 2; Niddah 38b).", "(Sifra Tazria ch. 2; Niddah 38b⚠+).",
     {"+": ("אינני זז מדברי", "In Niddah 38b the words are: 'Even if you answer all day long, it is enough for what is "
            "derived to be like its source' — R. Eliezer stands on the dayo rule of the kal va-ḥomer.")}),
    (116, "rows", 5, "(ibid. 101a).", "(ibid. 101a⚠+).",
     {"+": ("(שם ק\"א.)", "In Sanhedrin 101a the question is asked on his sickbed, in reply to R. Akiva's explanation of "
            "his suffering; Akiva answers with Ecclesiastes 7:20, 'there is no righteous man on earth who does good "
            "and does not sin.'")}),
    # row 4 (u116 rows 6)
    (116, "rows", 6, "disputes multiplied⚠1 as in the days", "disputes grew strong⚠1 as in the days",
     {"1": ("גברו המחלוקות", "The scan reads גברו, 'grew strong'.")}),
    # row 5 (u117 rows 0): Ammon and Moab
    (117, "rows", 0, None, None,
     {"1": ("ידים פ\"ד מ\"ד", "The passage is Mishnah Yadayim 4:3; kept as printed. The Mishnah gives the reasoned "
            "debate before the vote (R. Tarfon, R. Eleazar ben Azariah, R. Joshua) and R. Eliezer's weeping, with no "
            "curse; so too Tosefta Yadayim 2:7 (Sefaria; Zuckermandel 2:16). The curse is only in the baraita of "
            "Ḥagigah 3b.")}),
    (117, "rows", 0, "R. Eliezer wept and said", "R. Eliezer wept⚠+ and said",
     {"+": ("בכה ר' אלעזר", "Printed ר' אלעזר, as in the printed Bavli, Ḥagigah 3b; Mishnah Yadayim 4:3 has R. Eliezer, "
            "who is meant. דורמסקים in the same line is printed so (elsewhere דורמסקית).")}),
    (117, "rows", 0, "I have received from Rabban Yoḥanan ben Zakkai,", "I have received from Rabban Yoḥanan ben Zakkai⚠+,",
     {"+": ("מקובל אני מריב\"ז", "R. Joshua uses the same chain in Mishnah Eduyot 8:7: 'I have received from Rabban "
            "Yoḥanan ben Zakkai, who heard from his teacher, and his teacher from his teacher, a halakhah to Moses "
            "from Sinai, that Elijah does not come to declare impure or pure.'")}),
    (117, "rows", 0, "Tears of joy, because his view agreed with what they had accepted⚠2, they were not!",
     "Were they tears of joy, because what they had adopted agreed with his view⚠2? They were not!",
     {"2": ("הסכימה דעתו לקבלתם", "קבלתם: what the sages adopted by their vote.")}),
    (117, "rows", 0, "and that the people's custom had not followed it;", "and that the people's custom had not followed it⚠+;",
     {"+": ("אמר בפירוש ראה", "In Mishnah Yadayim 4:3 'What was new?' is R. Eliezer's question; R. Yose only reports "
            "the vote, and the Mishnah says nothing of the people's custom.")}),
    # row 6 (u117 rows 1): the oven of Akhnai
    (117, "rows", 1, "(Shabbat 130b),", "(Shabbat 130b⚠+),",
     {"+": ("(שבת קל:)", "Bava Metzia 59b reports that on that day they burned his pure things and banned him. Shabbat "
            "130b is a later passage that gives two reasons not to follow R. Eliezer ('R. Eliezer is shammuti'; the "
            "halakhah follows the majority); it does not report a ruling of that day.")}),
    # row 7 (u117 rows 2)
    (117, "rows", 2, "(Niddah 7b)?", "(Niddah 7b⚠+)?",
     {"+": ("וצוה לעשות כר\"א (נדה ז:)", "Niddah 7b gives the reason: 'R. Eliezer is shammuti', and R. Joshua feared "
            "that if they followed him in one matter they would follow him in others; out of respect for R. Eliezer "
            "they could not protest in his lifetime. The term 'shammuti' (p. 76, note 1) comes from here and from "
            "Shabbat 130b.")}),
    (117, "rows", 2, None, None,
     {"1": ("ע\"ז ט\"ו:", "The figure is unclear in the print (ט\"ו or ט\"ז); the story is on Avodah Zarah 16b.")}),
    (117, "rows", 2, "And although he cleared himself of this suspicion,", "And although he cleared himself of this suspicion⚠+,",
     {"+": ("ואף כי נקה", "In Avodah Zarah 16b–17a and Tosefta Ḥullin 2:24 R. Eliezer is acquitted by the governor, but "
            "to R. Akiva, who first asks leave to speak, he agrees that a heretic's saying once pleased him, and takes "
            "his arrest as the punishment for it.")}),
    (117, "rows", 2, None, None,
     {"2": ("המתפרצים לטובת הכלל", "לטובת הכלל goes with לתת משמר: a guard, for the good of the community, against "
            "the sages who broke loose.")}),
    # row 8 (u117 rows 3): R. Joshua
    (117, "rows", 3, "(Arakhin 16b)?", "(Arakhin 16b⚠+)?",
     {"+": ("(ערכין ט\"ז:)", "The printed Bavli, Arakhin 16b, has 'before Rabban Simeon son of Rabbi'; 'before Rabban "
            "Gamaliel' is in Sifra Kedoshim 4:9. Both tell the story to praise Akiva, who accepted rebuke and loved "
            "R. Yoḥanan ben Nuri the more for it.")}),
    (117, "rows", 3, "(Berakhot 27b; Horayot 10a)", "(Berakhot 27b; Horayot 10a⚠+)",
     {"+": ("(ברכות כ\"ז: הוריות י.)", "The visit to R. Joshua's blackened house is in Berakhot 28a. Horayot 10a "
            "concerns his knowledge of a star that rises every seventy years.")}),
    (117, "rows", 3, None, None,
     {"2": ("ויקרא רבה פ\"ח", "The Hadrian–R. Joshua exchange (on the luz bone of the spine) is in Leviticus Rabbah 18:1; "
            "kept as printed.")}),
    (117, "rows", 3, "(Ta'anit 7a).", "(Ta'anit 7a⚠+).",
     {"+": ("(תענית ז.)", "In Ta'anit 7a the emperor's daughter says: 'Such glorious wisdom in an ugly vessel!' — a "
            "jibe at his appearance, which he answers with the parable of wine kept in earthenware.")}),
    (117, "rows", 3, "(Ḥagigah 5b).", "(Ḥagigah 5a⚠+).",
     {"+": ("(חגיגה ה'.)", "The passage is Ḥagigah 5b. There the sages ask the question of R. Joshua as he is dying, and "
            "he answers with Jeremiah 49:7; the printed Bavli reads ממינאי, 'because of the minim'.")}),
    (117, "rows", 3, "is aimed somewhat against those who said:", "is aimed somewhat⚠+ against those who said:",
     {"+": ("אין אליה בא לטהר", "R. Joshua's saying is in Mishnah Eduyot 8:7, on disputed family descent. The Aramaic "
            "words are spoken in Shabbat 116b by a judge in a story about Imma Shalom and Rabban Gamaliel, who cites "
            "the Gospel (עוון גליון); R. Joshua is not in the story.")}),
    (117, "rows", 3, "(Yerushalmi Ta'anit 1:1; Sanhedrin 97b);", "(Yerushalmi Ta'anit 1:1; Sanhedrin 97b⚠+);",
     {"+": ("(ירוש' תענית", "The sources are divided. In the first baraita of Sanhedrin 97b R. Joshua says that God will "
            "set up a king as harsh as Haman and Israel will repent; only the second baraita has 'not by repentance and "
            "good deeds'. In Yerushalmi Ta'anit 1:1 the Haman view is R. Eliezer's, and the Yerushalmi notes that the "
            "two views appear reversed.")}),
    # row 9 (u118 rows 0)
    (118, "rows", 0, "he did not do so of his own will,⚠2 to decree decrees",
     "it was not out of a wish⚠2 to decree decrees",
     {"2": ("מרצונו", "The scan reads מרצותו, 'from his wishing' (as מרצותם on p. 79).")}),
    # row 10 (u118 rows 1)
    (118, "rows", 1, "(Sotah 22a),", "(Sotah 22a⚠+),",
     {"+": ("התנאים מבלי עולם הם המורים הלכה מתוך משנתם", "In Sotah 22a 'The Tannaim are destroyers of the world' is an "
            "anonymous baraita. R. Joshua asks: 'Are they destroyers of the world? They are settlers of the world!' "
            "and explains it of those who rule halakhah from their mishnah.")}),
    (118, "rows", 1, "(Yerushalmi ibid.).", "(Yerushalmi ibid.⚠+).",
     {"+": ("(ירושלמי שם)", "Yerushalmi Sotah 5:2 records two views: one learns from R. Joshua's praise that the "
            "halakhah follows R. Akiva; the Rabbis of Caesarea say he praised the midrash, but in practice the "
            "halakhah is not so.")}),
    # row 11 (u118 rows 2)
    (118, "rows", 2, "had denied it to his face; and then", "had denied it to his face⚠+; and then",
     {"+": ("ועמד בכפירתו עד כי עמדו עדים נגדו", "In Berakhot 27b and Bekhorot 36a no witnesses testify: when Rabban "
            "Gamaliel says 'let them testify against you', R. Joshua stands and concedes ('What can I do? If I were "
            "alive and he dead…', Bekhorot 36a).")}),
    # row 12 (u118 rows 3)
    (118, "rows", 3, "about three hundred benches were added there,", "about three hundred benches⚠+ were added there,",
     {"+": ("כשלש מאות ספסלים", "The Bavli (Berakhot 28a) says that 400 or 700 benches were added once the gatekeeper "
            "was removed. 'Three hundred' (or eighty) is in Yerushalmi Berakhot 4:1, which counts the benches present "
            "that day and does not speak of excluded disciples; the cry 'Upon whom has your evil not passed "
            "continually' is also from the Yerushalmi.")}),
    # Weiss's notes
    (116, "footnotes", 3, None, None,
     {"1": ("שקלים פ\"ח מ\"ז", "ה/ח unclear on the scan (OCR פ\"ה); read פ\"ח. Shekalim 8:7 has R. Eliezer's rule on "
            "burning impure flesh inside or outside.")}),
    (117, "footnotes", 6, None, None,
     {"1": ("כלים פ\"ח מ\"י", "The oven of Akhnai is Kelim 5:10; kept as read. The old halakhah cited as 'ibid. mishnah "
            "8' is Kelim 5:8: 'he removed the plaster from it and put sand or gravel between… it is pure.'")}),
    (118, "footnotes", 0, "have a share in the world to come,”", "have a share in the world to come⚠+,”",
     {"+": ("חסידי או\"ה יש להם חלק לעוה\"ב", "Tosefta Sanhedrin 13:1 (Sefaria): R. Joshua, against R. Eliezer, reads "
            "Psalms 9:18 to show that 'there are righteous among the gentiles who have a share in the world to come'.")}),
    (118, "footnotes", 12, None, None,
     {"1": ("ריב\"נ", "R. Yoḥanan ben Nuri: in Mishnah Rosh Hashanah 2:8 he calls witnesses whom Rabban Gamaliel "
            "accepted 'false witnesses'.")}),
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
    d.setdefault("edits", []).append("30-Nov-2026: corrections and notes from an outside review of part 38 "
                                     "(scripts/fix_part38_review.py)")
    (WORK / f"u{n}.json").write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(EDITS), "edits in", len(units), "units")

# Hebrew readings from the scans; data/he is not edited by this script:
# - data/he/v2_04_18.txt, line 2 (the first text line of p. 82): מרצונו -> מרצותו (scan: "לא עשה כן מרצותו לגזור גזרות").
#   The note key of u118 rows 0 keeps the label מרצונו until the Hebrew is corrected; then change the label to מרצותו.
# - data/he/v2_04_15.txt, line 35 (p. 79): (ע"ז ט"ו: -> (ע"ז ט"ז: (scan reads ט"ז, = 16b). Then change the label of
#   note 1 of u117 rows 2 to ע"ז ט"ז:.
# - data/he/v2_04_13.txt, line 3: already reads גברו המחלוקות, as the scan; no change. Only the stale note is replaced.
