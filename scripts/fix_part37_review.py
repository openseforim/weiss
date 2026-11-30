"""Corrections and notes to vol. 2, part 37 (ch. 8, Rabban Gamaliel II), from an outside review (Claude, 30-Nov-2026,
on REVIEW_REQUEST.md; data/work/review/part-37.md), checked against the Sefaria texts in corpora/sefaria and the scans.
Edits the units; run once, then w_assemble.py 2, w_titles.py, build_site.py, make_questions.py.
Entry: (unit, kind, index, old English, new English, {note key or "+": (he, note)})."""
import json
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
WORK = Path(__file__).resolve().parents[1] / "data" / "work"

EDITS = [
    # §2: book heading (P37-1)
    (114, "rows", 5, None, None,
     {"1": ("חברי ר\"י ור\"ע", "R. Ishmael: the same heading names 'R. Ishmael and R. Akiva' just before, and chapter 11 "
            "is 'R. Ishmael and R. Akiva'.")}),
    # §6
    (114, "rows", 9, None, None,
     {"1": ("(ברכות ט\"ו:)", "The scan reads ט\"ו: clearly. The story of Tabi is Mishnah Berakhot 2:7, on Berakhot 16b. "
            "Kept as printed."),
      "2": ("(ברכות ט\"ו:)", "The scan reads ט\"ו: clearly. Rabban Gamaliel's 'I am delicate' (אסטניס) is Mishnah "
            "Berakhot 2:6, on Berakhot 16b. Kept as printed.")}),
    (114, "rows", 9, "(Bava Kamma 83a; Yerushalmi Ta'anit 4:5)", "(Bava Kamma 83a; Yerushalmi Ta'anit 4:5⚠+)",
     {"+": ("להפיץ חכמות התבל בקרב בני עמו", "In Bava Kamma 83a Rabban Simeon ben Gamaliel says that five hundred "
            "children in his father's house learned Greek wisdom; the Gemara explains this as an exception for the house "
            "of Rabban Gamaliel 'because they were close to the government'. The same passage (82b) curses one who "
            "teaches his son Greek wisdom.")}),
    (114, "rows", 9, "section “She weeps”)?", "section “She weeps”⚠+)?",
     {"+": ("איכה רבתי פ' בכה", "In Lamentations Rabbah 1:2 the neighbour's weeping reminds Rabban Gamaliel of the "
            "destruction of the Temple, and he weeps with her. Sanhedrin 104b has the story without this reason.")}),
    # §7
    (115, "rows", 0, None, None,
     {"1": ("בכל אבותיו", "The scan reads ככל אבותיו, 'like all his forefathers'."),
      "2": ("(תמיד פ\"ד מ\"א)", "So printed. The prayers at the morning sacrifice are in Tamid 5:1, where the priests "
            "recite a blessing, the Ten Commandments, the Shema and three blessings, and bless the people; prayer by the "
            "people is not mentioned."),
      "3": ("למנות החסרון", "Phrase of Ecclesiastes 1:15, וחסרון לא יוכל להמנות, 'a lack that cannot be numbered', "
            "used for making up a lack.")}),
    (115, "rows", 0, "(ibid. 4:2). But concerning", "(ibid. 4:2⚠+). But concerning",
     {"+": ("זולתי ר' נחוניא בן הקנה", "Mishnah Berakhot 4:2 says that R. Neḥunya prayed a short prayer on entering "
            "and on leaving the house of study, in addition to his prayers; it does not say that he prayed only this. "
            "The evening prayer was itself disputed in Rabban Gamaliel's time: Rabban Gamaliel held it obligatory, "
            "R. Joshua optional (Berakhot 27b; Yerushalmi Berakhot 4:1).")}),
    (115, "rows", 0, "Yerushalmi ibid. and Ta'anit ch. 2)", "Yerushalmi ibid. and Ta'anit ch. 2⚠+)",
     {"+": ("לפי המקורות הישנים", "Tosefta Berakhot 3:25 reads 'the minim in the blessing of the separatists "
            "(פרושין), proselytes in that of the elders'. The wording 'arrogant', 'transgressors', 'support of the "
            "righteous' is the Yerushalmi's (Berakhot 2:4, 4:3; Ta'anit 2:2), where R. Ḥuna also says that the "
            "blessing of the minim was fixed at Yavneh. Simeon ha-Paqoli and Samuel ha-Qatan are named in Berakhot 28b.")}),
    (115, "rows", 0, "(ibid. 4:4). And indeed", "(ibid. 4:4⚠+). And indeed",
     {"+": ("ר' אליעזר המתנגד לכל דבר חדש", "Mishnah Berakhot 4:4 says only: 'whoever makes his prayer fixed (קבע), "
            "his prayer is not supplication'. Berakhot 29b explains קבע as a burden, as lacking the language of "
            "supplication, or as being unable to add anything new to it. The time of prayer is not mentioned.")}),
    (115, "rows", 0, "“the body follows the head” (Eruvin 41a).", "“the body follows the head” (Eruvin 41a⚠+).",
     {"+": ("בתר רישא גופא אזיל", "In Eruvin 41a the words are R. Yoḥanan ben Nuri's, after Rabban Gamaliel's death, "
            "when R. Joshua came to annul his rulings: 'I see that the body follows the head. All the days of Rabban "
            "Gamaliel we fixed the halakhah like him; now you seek to annul his words?'")}),
    (115, "rows", 0, "and the Bavli ibid. 38a).", "and the Bavli ibid. 38a⚠+).",
     {"+": ("גזל הגוי שיהיה אסור", "The decree is reported only in Yerushalmi Bava Kamma 4:3. In Bava Kamma 38a the "
            "two officers come to 'the sages of Israel' and object only to the law of the goring ox; Bava Kamma "
            "113a–b derives the prohibition of robbing a gentile from verses.")}),
    # §8
    (115, "rows", 1, "in the Grace after Meals became three.", "in the Grace after Meals became three⚠+.",
     {"+": ("נתקנה ברכת בונה ירושלים", "No source is given. Berakhot 48b ascribes the blessing 'who builds "
            "Jerusalem' to David and Solomon, and says that the blessing instituted at Yavneh was 'who is good and does "
            "good', for the slain of Betar.")}),
    (115, "rows", 1, "(Pesaḥim 116a)", "(Pesaḥim 116a⚠+)",
     {"+": ("(פסחים קט\"ז.)", "The texts of R. Tarfon and R. Akiva (Mishnah Pesaḥim 10:6) are on Pesaḥim 116b. The "
            "Mishnah adds that R. Tarfon 'did not conclude' (ולא היה חותם) with a blessing.")}),
    (115, "rows", 1, "(see Shevi'it 8:10)", "(see Shevi'it 8:10⚠+)",
     {"+": ("הקל ר' אליעזר בפת כותים", "Mishnah Shevi'it 8:10 records only the stringent saying in R. Eliezer's "
            "name, and R. Akiva's answer: 'Be silent; I will not tell you what R. Eliezer says about it.' That "
            "R. Eliezer was lenient is Weiss's inference.")}),
    (115, "rows", 1, "(Tosefta Demai ch. 5)", "(Tosefta Demai ch. 5⚠+)",
     {"+": ("תוספתא דמאי פ\"ה", "In Lieberman's text of Tosefta Demai 5:24 the second visit, and the ruling that "
            "all their produce is certainly untithed, belong to Rabban Simeon ben Gamaliel; the Zuckermandel text "
            "reads 'R. Gamaliel'. At the first visit only grain and pulse were made demai, and the rest of their "
            "produce certainly untithed.")}),
    (115, "rows", 1, "(Yerushalmi Shevi'it end of ch. 9)", "(Yerushalmi Shevi'it end of ch. 9⚠+)",
     {"+": ("שהוא מדרבן גמליאל וחבריו", "In the Yerushalmi (Shevi'it 9, end) the words are the reply of a man "
            "'suspect about the Seventh Year' to his wife: 'ḥallah is from the Torah, the Seventh Year is from Rabban "
            "Gamaliel and his colleagues.' A decree of Rabban Gamaliel and his court on the sixth year is in Tosefta "
            "Shevi'it 1:1.")}),
    # §9
    (115, "rows", 2, "he showed regard for the craftsmen,", "he showed regard for working people⚠+,",
     {"+": ("נשא פנים לבעלי המלאכה", "Both sources concern tenant farmers (אריסין): Ḥallah 4:7, Jewish tenants of "
            "gentiles in Syria, whom Rabban Gamaliel exempts; Bava Metzia 74b, Rabban Gamaliel lending wheat to his "
            "tenants and taking repayment at the lower price.")}),
    (115, "rows", 2, "(Ketubot 8b; Tosefta Niddah ch. 9)", "(Ketubot 8b; Tosefta Niddah ch. 9⚠+)",
     {"+": ("וצוה לבניו", "Ketubot 8b and Mo'ed Katan 27b say that Rabban Gamaliel 'treated himself lightly' and was "
            "carried out in linen, and all the people followed him; a command to his sons is not mentioned there.")}),
    # §10
    (115, "rows", 3, None, None,
     {"1": ("וכי כל ישעו", "Phrase of 2 Samuel 23:5, כי כל ישעי וכל חפץ, 'all my salvation and all my desire'. 'To "
            "cast fear upon the disciples' (לזרוק מרה בתלמידים) is Rabbi's charge to his son on the patriarchate, "
            "Ketubot 103b.")}),
    (115, "rows", 3, "(see Bekhorot 36a)", "(see Bekhorot 36a⚠+)",
     {"+": ("עי' בכורות ל\"ו.", "In Bekhorot 36a R. Zadok brings the question to Rabban Gamaliel himself. When it is "
            "asked again in the house of study, R. Joshua answers 'no', and is made to stand because his earlier 'yes' "
            "is reported in his name.")}),
    (115, "rows", 3, "went out clear in his judgment.", "went out clear in his judgment⚠+.",
     {"+": ("יצא נקי בדינו", "In Mishnah Rosh Hashanah 2:9 R. Dosa ben Harkinas himself tells R. Joshua to submit to "
            "the court of Rabban Gamaliel; Rabban Gamaliel then kisses R. Joshua on the head and calls him 'my master "
            "and my disciple'.")}),
    (115, "rows", 3, "It is true that later writers softened", "It is true that later [sages]⚠+ softened",
     {"+": ("האחרונים החלישו את הדבר", "Both 'softenings' are tannaitic: R. Judah in a baraita (Rosh Hashanah 22a) "
            "and R. Judah the Baker (Yerushalmi Rosh Hashanah 1:5). In the Yerushalmi the ban is stated as a general "
            "rule, 'needs a ban' (צריך נידוי). The Mishnah is on Rosh Hashanah 21b.")}),
    (115, "rows", 3, "(Yerushalmi Berakhot end of ch. 2)", "(Yerushalmi Berakhot end of ch. 2⚠+)",
     {"+": ("על פפוס בן יהודה", "Yerushalmi Berakhot 2:9 names him R. Judah ben Papos. Rabban Gamaliel supports his "
            "remark with a baraita (in a matter of praise only an appointed leader may set himself apart), and "
            "R. Joshua answers with another (in a matter of affliction anyone may).")}),
    (115, "rows", 3, "passed continually?” [Nahum 3:19]", "passed continually?” [Nahum 3:19]⚠+",
     {"+": ("על מי לא עברה רעתך", "In Yerushalmi Berakhot 4:1 'all the people' stand up and say the verse to "
            "Rabban Gamaliel. In Berakhot 27b–28a the people murmur, and the sages decide to remove him.")}),
    # Weiss's notes, pp. 67-69
    (115, "footnotes", 4, "which does not read “and these are they.”", "which does not read “and these are they.”⚠+",
     {"+": ("ועיקר הגי' במשנה שבירושלמי", "In the Yerushalmi's Mishnah (Pesaḥim 10:4 in Sefaria's numbering) 'and "
            "these are they' is absent, but 'Passover, matzah and maror' follows at once, each with its reason.")}),
    (115, "footnotes", 9, None, None,
     {"1": ("ברכות (מ\"ו.)", "The print reads ט\"ו. Rabban Gamaliel's customs (Shema on his wedding night, bathing "
            "after his wife's death, condolences for Tabi) are Mishnah Berakhot 2:5–7, on Berakhot 16a–b. Berakhot 46a "
            "has no Rabban Gamaliel.")}),
    (115, "footnotes", 10, None, None,
     {"1": ("גטין (כ.)", "The figure is small and unclear (כ. or ב.): Rabban Gamaliel's halakhah 'also one who brings [a bill of divorce] "
            "from Reqem and from Ḥeger' is Mishnah Gittin 1:1, on Gittin 2a. Gittin 20a has no Rabban Gamaliel.")}),
    (115, "footnotes", 10, "Kelim 9:[?],⚠2", "Kelim 9:9,⚠2",
     {"2": ("כלים פ\"ט מ\"ש", "The print reads פ\"ט מ\"ט. Kelim 9:9 has no Rabban Gamaliel; his ruling 'if it has a "
            "rim' is Kelim 8:9.")}),
    (115, "footnotes", 10, None, None,
     {"3": ("פרה פ\"ט מ\"ג", "Read פ\"ט; Parah 9:3: 'Rabban Gamaliel says: also the snake'.")}),
    # §11
    (116, "rows", 0, "(Yevamot 9b; Yerushalmi Berakhot ch.", "(Yevamot 9b⚠+; Yerushalmi Berakhot ch.",
     {"+": ("כדברי ב\"ש עושה וכדברי ב\"ה עושה", "The baraita 'the halakhah is always like the House of Hillel, and "
            "whoever wishes to act like the House of Shammai may do so' is in Eruvin 6b, Rosh Hashanah 14b and Ḥullin "
            "43b; compare Yevamot 14a. The Yerushalmi is Berakhot 1:4, where this is limited to the time before the "
            "heavenly voice.")}),
    # §12
    (116, "rows", 1, "even afterwards disciples of the disciples of the House of Shammai",
     "even afterwards some of the disciples of the House of Shammai⚠+",
     {"+": ("עוד תלמידים מתלמידי", "Ḥagigah 22b tells of one disciple of the House of Shammai (תלמיד אחד מתלמידי "
            "בית שמאי) who gives R. Joshua the reason of the House of Shammai.")}),
    (116, "rows", 1, "(Yerushalmi Yoma, ibid.)", "(Yerushalmi Yoma, ibid.⚠+)",
     {"+": ("אביהם של ישראל", "In Yerushalmi Yoma 1:1 the title 'father of all Israel' is used by the amora R. Yona, "
            "in a passage on R. Tarfon's mistake about the trumpets.")}),
    (116, "rows", 1, "(Yevamot 15). From", "(Yevamot 15⚠+). From",
     {"+": ("תאב אני מתי תבא", "Yevamot 15a emends 'and marry her' (ואשאנה) to 'and marry her off' (ואשיאנה), the "
            "view of the House of Hillel. Yerushalmi Yevamot 1:6 reads 'that I might marry her off to a priest' "
            "(שאשיאה לכהונה).")}),
    (116, "rows", 1, "(Berakhot 10b; Yerushalmi Shevi'it 4:2)", "(Berakhot 10b; Yerushalmi Shevi'it 4:2⚠+)",
     {"+": ("בשני דברים עשה בפועל", "Yerushalmi Shevi'it 4:2: 'in these two matters R. Tarfon acted like the House of "
            "Shammai and came into danger'. In Mishnah Berakhot 1:3 the sages tell him: 'you deserved to be liable for "
            "your life, for you transgressed the words of the House of Hillel'.")}),
    (116, "rows", 1, None, None,
     {"1": ("ידים פ\"ה מ\"ג", "So printed; Yadayim has four chapters. Read 4:3, where his colleagues call him 'Tarfon "
            "my brother' and the vote follows his view; Weiss cites 4:3 in his note 2 on p. 72.")}),
    (116, "rows", 1, "And R. Tarfon put him off with straw,", "And R. Tarfon brushed him off with a flimsy answer⚠+,",
     {"+": ("ודחהו ר\"ט בקש", "Pesaḥim 72b–73a cites R. Tarfon's answer, from Numbers 18:7, 'a service of gift I give "
            "your priesthood', as the proof that eating terumah outside the Temple counts as Temple service.")}),
    (116, "rows", 1, "which his putting-off with straw could not quiet.", "which his flimsy answer could not quiet.", {}),
    (116, "rows", 1, "Against him too Rabban Gamaliel complained⚠2,", "Against him too Rabban Gamaliel protested⚠2,",
     {"2": ("גם נגדו התרים ר\"ג", "Printed התרים; probably for התריס, 'protested' (ס and final ם are alike in this "
            "type).")}),
    (116, "rows", 1, "(see Yevamot 16a, and the Yerushalmi there)", "(see Yevamot 16a, and the Yerushalmi there⚠+)",
     {"+": ("עי' יבמות ט\"ז.", "In Yevamot 16a 'the sages' decide to send to R. Dosa, and R. Joshua, R. Eleazar ben "
            "Azariah and R. Akiva go; Yerushalmi Yevamot 1:6 has 'elders'. Rabban Gamaliel is not mentioned. The Bavli "
            "itself says that R. Dosa's eyes were too dim for him to come to the house of study.")}),
    # §13
    (116, "rows", 2, None, None,
     {"1": ("תוספתא ע\"ז פ\"ב", "So printed; the story is in Tosefta Avodah Zarah ch. 3 (Sefaria 3:3): 'Rabban "
            "Gamaliel the Elder married his daughter's daughter to Simeon ben Nethanel the priest'."),
      "2": ("ועדות אחת ביוחסין (חגיגה י\"ד.)", "The scan reads חגיגה י\"ד. clearly. R. Yose the Priest's testimony "
            "on lineage is Mishnah Eduyot 8:2. Kept as printed.")}),
    (116, "rows", 2, "from his loins\" (Ḥagigah 14a).", "from his loins\" (Ḥagigah 14a⚠+).",
     {"+": ("שיצא אלעזר בן ערך מחלציו", "Ḥagigah 14b.")}),
    (116, "rows", 2, "[Ecclesiastes 7:7]).", "[Ecclesiastes 7:7]⚠+).",
     {"+": ("בעצת אשתו", "In Ecclesiastes Rabbah 7:7 his wife does not let him go to the others: 'who needs whom? does "
            "the leather bag go to the mice, or the mice to the bag?' The story of his misreading (החרש היה לבם for "
            "החדש הזה לכם) is Shabbat 147b, which adds that the sages prayed for him and his learning returned.")}),
    (116, "rows", 2, "Ḥullin 106b)", "Ḥullin 106b⚠+)",
     {"+": ("חולין ק\"ו:", "Ḥullin 106a.")}),
    # Weiss's note 1, p. 73
    (116, "footnotes", 2, None, None,
     {"1": ("נגעים פ\"ט מ\"ד", "The scan reads פ\"ט. Nega'im ch. 9 has no R. Dosa; R. Dosa ben Harkinas appears at "
            "Nega'im 1:4.")}),
    (116, "footnotes", 2, "(Yevamot 16b)", "(Yevamot 16b⚠+)",
     {"+": ("עזריה חברנו", "Yevamot 16a.")}),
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
    d.setdefault("edits", []).append("30-Nov-2026: corrections and notes from an outside review of part 37 "
                                     "(scripts/fix_part37_review.py)")
    (WORK / f"u{n}.json").write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(EDITS), "edits in", len(units), "units")

# Hebrew readings that the scans change (data/he not edited here; for the owner to apply):
# - data/he/v2_04_02.txt, line 22 (p. 66, "כאשר עשו אבותיו אף על כן בכל אבותיו"): בכל אבותיו -> ככל אבותיו
# - data/he/v2_04_05.txt, line 39 (p. 69, Weiss's note 2): ברכות (מ"ו.) -> ברכות (ט"ו.)
# - data/he/v2_04_05.txt, line 43 (p. 69, Weiss's note 3): גטין (כ.) -> גטין (ב.)
# - data/he/v2_04_05.txt, line 44 (p. 69, Weiss's note 3): כלים פ"ט מ"ש -> כלים פ"ט מ"ט
# After these, the "he" labels of the notes above (בכל אבותיו, ברכות (מ"ו.), גטין (כ.), כלים פ"ט מ"ש) must change with them.
