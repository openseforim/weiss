"""Corrections and notes to vol. 2, parts 41-44 (chs. 12-15), and answers to open questions, from an outside review
by Codex (30-Nov-2026, REVIEW_REQUEST.md and QUESTIONS_FOR_MODELS.md). Each point was checked against the Sefaria
texts in corpora/sefaria (Bavli, Mishnah, Sifra, Yerushalmi), Tractate Soferim on sefaria.org, and the scan where a
reading changes. Points not applied: 43 row 4 (Aquila: Weiss marks his own inference, 'without doubt'), and the
answers to P30-11, P33-12, P34-4, P37-12, P37-39, P37-44, P38-13, P38-31, P38-33, P39-2, P39-7, P39-11, P39-12,
P43-5, which agree with our notes.
One Hebrew reading changes: data/he/v2_05_20.txt line 22, ובש"ס -> ובמ"ס (the scan reads ובמ"ס).

Run once with --apply, then: w_assemble.py 2, w_titles.py, seg_align.py apply (changed parts), build_site.py,
make_questions.py. Entry: (unit, kind, index, old English, new English, {note key or "+": (he, note)})."""
import json
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parents[1]
WORK = ROOT / "data" / "work"

EDITS = [
    # ---- part 41, row 3 (u123 rows[2])
    (123, "rows", 2, "he showed him deference and kept silent before him (Rosh Hashanah 25a).",
     "he showed him deference and kept silent before him (Rosh Hashanah 25a⚠+).",
     {"+": ("נשא לו פנים והחריש לו", "Mishnah Rosh Hashanah 2:8 (Bavli 25a): R. Yoḥanan ben Nuri said of the two "
            "witnesses 'they are false witnesses'; then 'when they came to Yavneh, Rabban Gamaliel accepted them'. "
            "The Mishnah does not say that R. Yoḥanan was at Yavneh or kept silent: that is Weiss's reading.")}),
    (123, "rows", 2, "many times Akiva was flogged on his account before R. Gamaliel.",
     "many times Akiva was punished on his account before R. Gamaliel⚠+.",
     {"+": ("פעמים רבות לקה עקיבא על ידו לפני ר\"ג", "Sifra Kedoshim 4:9: R. Yoḥanan ben Nuri says 'more than four "
            "or five times Akiva was punished (לקה) through me before Rabban Gamaliel, for I complained of him to him, "
            "and all the more he added love for me' — said on the duty of rebuke. In Arakhin 16b the complaints are "
            "'before Rabban Simeon be-Ribbi'. No text speaks of a court sentence.")}),
    # ---- part 41, row 6 (u124 rows[0])
    (124, "rows", 0, "(Mekhilta Bo ch. 9; Beitzah 20b).", "(Mekhilta Bo ch. 9; Beitzah 20b⚠+).",
     {"+": ("בהתירו ביום טוב שחיטה ובשול לצורך אנשי חיל", "The story is a baraita in Beitzah 21a: Simeon of Teman "
            "tells R. Judah ben Bava, 'a troop came to our town and sought to plunder the whole town, and we "
            "slaughtered a calf for them, fed them and sent them away in peace'; R. Judah ben Bava objects, "
            "'\"for you\" — and not for gentiles'. The baraita does not give it as a ruling of Simeon's.")}),
    # ---- part 41, Weiss's text and footnotes: answers to questions
    (123, "rows", 3, "Shev. 90a⚠1", "ibid. [Bava Kamma] 90a⚠1",
     {"1": ("שב. צ.", "Printed שב. צ.; read שם צ., 'ibid. 90a', after Bava Kamma 58b: Bava Kamma 90a, where 'R. Judah "
            "says in the name of R. Yose the Galilean: a maneh' (Mishnah Bava Kamma 8:6), a fixed measure. Shevu'ot "
            "has no folio 90.")}),
    (123, "rows", 4, None, None,
     {"2": ("חולין ס\"ז:", "Ḥullin 67b: 'R. Yose ben Dormaskit says: Leviathan is a clean fish', with his exposition "
            "of Job 41. The figure is hard to read on the scan; the passage settles 67b.")}),
    (123, "rows", 4, "and in the Talmud⚠4 there", "and in *Middot Soferim*⚠4 there",
     {"4": ("ובמ\"ס שם", "The scan reads ובמ\"ס: *Middot Soferim*, Weiss's commentary in his edition of the Mekhilta "
            "(Vienna 1865), which he names in full elsewhere in this volume (part 40).")}),
    (124, "rows", 1, None, None,
     {"3": ("(ספרי י' פי\"ד)", "Printed פי\"ד, ch. 14. The character of the Sifra is the subject of ch. 24 (Mekhilta, "
            "Sifra, Sifre; part 53), which is in Book Ten; ch. 14 is in Book Nine. פי\"ד stands for פכ\"ד, ch. 24.")}),
    (123, "footnotes", 1, None, None,
     {"1": ("סנהדרין (פד.)", "Sanhedrin 84a: R. Akiva (stoning) and R. Yoḥanan ben Nuri (strangling) dispute the "
            "death of a non-priest who served in the Temple. The second letter is hard to read on the scan; the passage "
            "settles פד.")}),
    (124, "footnotes", 2, None, None,
     {"1": ("פסחים (עט:)", "Pesaḥim 79b: 'R. Eleazar ben Mattiah says: an individual does not tip the balance of the "
            "community toward impurity'. The figure is hard to read on the scan; the passage settles 79b.")}),
    (124, "footnotes", 3, None, None,
     {"1": ("הוריות (ג:)", "Horayot 3b: Ben Azzai asks R. Akiva how this one differs from one who sits at home. "
            "The figure is hard to read on the scan; the passage settles 3b."),
      "2": ("שם (סג:)", "Yevamot 63b: Ben Azzai answers those who reproach him for not marrying, 'my soul longs for "
            "the Torah'. The figure is hard to read on the scan; the passage settles 63b."),
      "3": ("נדה (מו.)", "OCR מי.; read מו. as printed. Ben Azzai's sign of maturity ('when the nipple darkens'), "
            "after R. Akiva's, is in the Mishnah on Niddah 47a.")}),
    # ---- part 42, row 3 (u125 rows[2])
    (125, "rows", 2, "Simeon b. ʿA.⚠2", "Simeon b. ʿA[zzai]⚠2",
     {"2": ("ושמעון ב\"ע", "ב\"ע is Weiss's abbreviation for ben Azzai: in ch. 12 (part 41, row 6), in his section on "
            "Simeon ben Azzai, he writes 'and Simeon b. A. died for his righteousness' with the same Mekhilta "
            "reference. The Mekhilta itself names only 'R. Simeon', whom other sources identify as Rabban Simeon ben "
            "Gamaliel.")}),
    (125, "rows", 2, "and his soul went out at “One” (Berakhot 61b).",
     "and his soul went out at “One” (Berakhot 61b⚠+).",
     {"+": ("אמר לנפשו שחי ואקיימה מצות אלהי", "In Berakhot 61b R. Akiva answers his disciples ('Our master, even to "
            "this point!'): 'All my days I was troubled by this verse, \"with all your soul\" … and now that it has "
            "come to me, I shall fulfil it.' In Yerushalmi Berakhot 9:5 he answers Tineius Rufus. No text has words "
            "addressed to his soul: 'bow down' is Weiss's retelling.")}),
    # ---- part 42, row 4 (u125 rows[3])
    (125, "rows", 3, "who could ordain the remaining disciples;", "who could ordain the remaining disciples⚠+;",
     {"+": ("אין אחד זקן מוסמך בארץ ישראל אשר יכול להסמיך", "Sanhedrin 14a: 'R. Judah ben Bava — others were with "
            "him; that they are not counted is out of respect for R. Judah ben Bava.' The Talmud does not say that no "
            "other ordained elder was left.")}),
    (125, "rows", 3, "R. Eleazar ben Shammua and R. Nehemiah.", "R. Eleazar ben Shammua and R. Nehemiah⚠+.",
     {"+": ("ור' נחמיה", "Sanhedrin 14a and Avodah Zarah 8b name five elders: R. Meir, R. Judah, R. Simeon, R. Yose "
            "and R. Eleazar ben Shammua; 'Rav Avya adds: also R. Nehemiah'.")}),
    # ---- part 43 (u126)
    (126, "rows", 3, None, None,
     {"1": ("מ\"ע פ\"ט", "מ\"ע is *Me'or Einayim* of Azariah de' Rossi, which the footnote on this page names in full "
            "(בס' מאור עינים) on the same subject, Aquila and the Greek translation. The chapter, פ\"ט, was not "
            "looked up.")}),
    (126, "rows", 5, "of all the books of Targum in his days (vol. 1, p. 93).",
     "of all the books of Targum in his days (vol. 1, p. 93⚠+).",
     {"+": ("גנז ספר תרגום אחד", "Shabbat 115a: the book that Rabban Gamaliel the Elder had sunk under the masonry "
            "on the Temple Mount was a Targum of Job (ספר איוב תרגום); his grandson was later found reading one in "
            "Tiberias. That all books of Targum were so treated is Weiss's inference.")}),
    (126, "rows", 5, "(Megillah 2:1), because", "(Megillah 2:1⚠+), because",
     {"+": ("קראה תרגום לא יצא", "The Mishnah goes on: 'but one may read it to speakers of a foreign language in "
            "their language, and a speaker of a foreign language who heard it in Assyrian script has fulfilled his "
            "obligation.'")}),
    (126, "rows", 5, "they are revilers and blasphemers.", "they are revilers and blasphemers⚠+.",
     {"+": ("או שהם בדאים או שהם מחרפים ומגדפים", "In Kiddushin 49a R. Judah's saying is general: 'one who "
            "translates a verse literally is a liar, and one who adds to it is a reviler and blasphemer'; the Gemara "
            "concludes that 'our Targum' is the standard. It names no group of translators.")}),
    # ---- part 44 (u127, u128)
    (127, "footnotes", 4, None, None,
     {"1": ("ובדברי ר\"נ שם", "Read ר\"נ: R. Naḥman, who in Berakhot 48b lists who instituted each blessing of the "
            "Grace, ending '\"Who is good and does good\" they instituted at Yavneh'; Rav Mattena's saying about the "
            "dead of Betar follows.")}),
    (128, "footnotes", 0, "R. Yose added doubtful contact⚠1 in the public domain",
     "R. Yose added doubtful contact⚠1 in the private domain",
     {"1": ("ספק מגעו ברה\"י", "ברה\"י = ברשות היחיד, 'in the private domain' (the last letter of מגעו is hard to read: "
            "מגעו or מגען). Mishnah Tahorot 4:5: 'R. Yose says: also doubtful contact in the private domain; the "
            "Sages say: in the private domain it is held in suspense, in the public domain it is clean.'")}),
    (128, "footnotes", 3, "And see Shabbat (37a), ‘ikkar,’ s.v. “He shall not return.”⚠2",
     "And see Shabbat (37a): “If he removed it, all agree that he may not put it back.”⚠2",
     {"2": ("עקר ד\"ה לא יחזיר", "Shabbat 37a, a baraita: 'If he removed [the pot] — all agree that he may not put it "
            "back; the words of R. Meir.' עקר ד\"ה = עקר, דברי הכל.")}),
    (128, "rows", 0, "on the soil of Judaism.", "on the soil of Judaism⚠+.",
     {"+": ("כן היה מנהגו של סקרטס", "Diogenes Laertius 1.33: Hermippus ascribes the threefold thanks (a human being, "
            "not a beast; a man, not a woman; a Greek, not a barbarian) to Thales, others to Socrates; it is not a "
            "daily blessing (see the note in part 33). That R. Meir knew the Greek story is Weiss's conjecture.")}),
    (128, "rows", 2, "(Sanhedrin 24a),", "(Sanhedrin 24a⚠+),",
     {"+": ("ויהי כמשל בפיהם", "In Sanhedrin 24a the saying is Ravina's, a Babylonian amora of the last generations: "
            "'whoever sees R. Meir in the house of study, it is as though he uproots mountains of mountains and grinds "
            "them one against the other.'")}),
    (128, "rows", 2, "they did not fix the halakhah according to him,", "they did not fix the halakhah according to him⚠+,",
     {"+": ("לא קבעו הלכה כמותו", "Eruvin 13b gives another reason, in the name of R. Aḥa bar Ḥanina: they did not "
            "fix the halakhah according to him 'because his colleagues could not reach the end of his reasoning', "
            "for he gave reasons for calling the unclean clean and the clean unclean.")}),
    # ---- part 54 (u189)
    (189, "rows", 4, None, None,
     {"1": ("מפסיקים לפורים", "Soferim 21:1 in full: 'they break [the fasts] for Purim, following the custom of our "
            "rabbis in the West, to fast the three days of the fast of Mordecai and Esther separately, and after "
            "Purim, Monday, Thursday and Monday.' The fasts are kept apart, after Purim, not on three days in a row "
            "before it.")}),
]

HEB = [("v2_05_20", 22, "ובש\"ס שם", "ובמ\"ס שם")]


def main(apply):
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
                assert k in r["notes"], (n, kind, ri, k, list(r["notes"]))
            assert f"⚠{k}" in r["en"], (n, kind, ri, k)
            r["notes"][k] = {"he": he, "note": note}
    for stem, line, old, new in HEB:
        f = ROOT / "data" / "he" / f"{stem}.txt"
        raw = f.read_bytes().decode("utf-8")
        lines = raw.split("\n")
        assert lines[line - 1].count(old) == 1, (stem, line, old)
        lines[line - 1] = lines[line - 1].replace(old, new)
        if apply:
            f.write_bytes("\n".join(lines).encode("utf-8"))
    if apply:
        for n, d in units.items():
            d.setdefault("edits", []).append("30-Nov-2026: corrections, notes and answers from Codex's review of parts "
                                             "41-44 (scripts/fix_parts41_44_review.py)")
            (WORK / f"u{n}.json").write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
    print(len(EDITS), "edits in", len(units), "units;", len(HEB), "Hebrew reading;", "written" if apply else "dry run")


if __name__ == "__main__":
    main("--apply" in sys.argv)
