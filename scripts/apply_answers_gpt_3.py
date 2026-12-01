"""Answers of GPT (1-Dec-2026, third batch), checked against corpora/sefaria (Berakhot 62a-b; Ḥagigah 3a and
Yerushalmi Ḥagigah 1:1, 2:2; Mishnah Yadayim 3:5; Sifra Tazria; Mishnah Demai 6:6 and Bartenura; Tosafot on Sotah
24a; Yerushalmi Megillah 1:1; Yalkut Shimoni 761; Soferim 2:6) and the scans. Three readings corrected on the scan:
v2_02_12:15 כב: (not סב:), v2_07_145:29 בדוחק (not ברוחק), v2_10_07:35 בשטין (not בשמין).
Not changed: P30-11, P37-44, P53-7, P22-5 (no new fact that we could check), P67-4 (unknown).
Run once with --apply, then w_assemble.py 1, w_assemble.py 2, w_titles.py, build_site.py, make_questions.py."""
import json
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parents[1]
WORK = ROOT / "data" / "work"

# (start of the present note, new note, [(old English, new English)], new Hebrew tag or None)
NOTES = [
    ("Image could also be read",  # P31-7
     "The scan reads כב: (22b), which does not fit. Berakhot 62a has the demon of the privy (קבלה דבית הכסא "
     "צניעותא ושתיקותא), and 62b the serpent in the privy (דרקונא); 62 is probably meant.",
     [("43b, 62b;", "43b, 22b [probably 62a–b];")], "כב:"),
    ("In Ḥagigah 3a the speakers are",  # P39-2: the old note is kept, the Yerushalmi added
     None, [], None),
    ("Mishnah Yadayim 3:5 and Eduyot 5:3 say only",  # P39-12
     "Eduyot 5:3 gives the dispute (Beit Shammai: Ecclesiastes does not render the hands unclean; Beit Hillel: it "
     "does), and R. Simeon in Yadayim 3:5 counts it among the leniencies of Beit Shammai. Yadayim 3:5 dates the "
     "decision to 'the day they seated R. Eleazar ben Azariah in the academy' (Ben Azzai, from seventy-two elders). "
     "No source connects the dispute with the assembly in the upper chamber of Ḥananiah ben Hezekiah (Shabbat 1:4, "
     "the eighteen decrees) or with a tied vote; that is Weiss's reconstruction.", [], None),
    ("In Sifra Tazria 1:1 the exposition",  # P40-31
     "Sifra Tazria (Yoledet), ch. 1: the exposition of 'and on the day' (Leviticus 12:3) is anonymous (1:1). In 1:2 "
     "a disciple argues that without 'and on the day' one might count seven days and eight, fifteen in all; R. Akiva "
     "answers: 'You dived into mighty waters and brought up a potsherd in your hand! Has it not already been said: he "
     "that is eight days old shall be circumcised (Genesis 17:12)?'", [], None),
    ("Literal rendering of the Talmudic phrase",  # P17-8
     "Literal rendering. Yerushalmi Ḥagigah 2:2, of Menaḥem: 'some say he went out from one measure to another; some "
     "say he went out כנגד פניו', and it goes on: he and eighty pairs of scholars, whose faces were blackened, for "
     "they were told 'write on the horn of an ox that you have no share in the God of Israel'. So the phrase may mean "
     "that he went out against his will.", [], None),
    ("Compressed phrase; rendered as",  # P19-12
     "Weiss prints פ\"א מ\"ו; the Mishnah is Demai 6:6: 'Beit Shammai say: a man may sell his olives only to a "
     "ḥaver; Beit Hillel say: also to one who tithes (למעשר)'. Bartenura there: 'say that perhaps he will eat them "
     "before they sweat' (שמא יאכלם קודם שיזיעו), and 'wherever we can attribute, we attribute'. Read שתולין as "
     "ש+תולין, 'since we suppose'.",
     [("Demai 1:6: the House of Hillel held that one may sell his olives for tithe, and we do not fear that they "
       "will exude liquid,", "Demai 1:6 [6:6]: the House of Hillel held that one may sell his olives [even] to one "
       "who tithes, and we do not fear that they will sweat, since we suppose [that he will eat them first],")],
     None),
    ("sense unclear; rendered literally",  # P45-16
     "The scan reads שנכנסו בדוחק: the commentators who reconcile the uses of 'the Torah speaks in the language of "
     "men' were driven to strained explanations. Compare Tosafot on Sotah 24a: 'it is hard to reconcile the "
     "passages on \"the Torah speaks [in the language of men]\"' (וקשה ליישב שמועות דד\"ת).",
     [("Sotah (24a), “that they entered with difficulty.”", "Sotah (24a), where they were driven to strained "
       "explanations.")], "סוטה (כד.) שנכנסו בדוחק"),
    ("Meaning unclear; rendered literally",  # P48-12
     "Yerushalmi Megillah 1:1: 'Rabbi made himself public (מפרסם עצמו) on two days of the year: he bathed on the "
     "seventeenth of Tammuz and planted on Purim.'",
     [("he made himself public", "he acted publicly"),
      ("on the two days, and bathed on the seventeenth of Tammuz,", "on two days [of the year]: he bathed on the "
       "seventeenth of Tammuz,")], None),
    ("sense of בגדול unclear",  # P53-4
     "Yalkut Shimoni, Ḥukkat, remez 761: Hillel is asked 'in what garment is the heifer burned?' He answers 'in the "
     "great [garments]' (בגדול); they say 'only in white'; at the end they ask 'did Eleazar wear the garments of the "
     "high priest (בגדי גדול) in his father's lifetime?'",
     [("burn the heifer be-gadol.\"", "burn the heifer in the great [garments of the high priest].\"")], None),
    ("Left in transliteration; probably 'Macedonians'",  # P57-3
     "מוקדנים = Macedonians. Page 119 has nothing on them; p. 19 has 'Polybius testified of the Macedonians "
     "(המוקדונים) that it was their custom to share their wives', and the index gives Polybius 19. So 119 is "
     "probably a misprint for 19.",
     [("Muqdanim", "Macedonians")], None),
    ("Sense of the quoted phrase uncertain; Weiss cites",  # P54-24
     "The scan reads בשטין, that is בשיטין, 'for the lines'. Soferim 2:6: 'but for the lines they give a reason' "
     "(אבל בשיטין נותנין טעם): forty-two lines to a column for the forty-two stages of the journeys, sixty for the "
     "myriads of Israel, seventy-two for the elders, ninety-eight for the curses of Deuteronomy.",
     [("\"but [aval] with spices they gave a reason\"", "\"but [aval] for the lines they gave a reason\"")],
     "אבל בשטין נתנו טעם"),
]
P39_2_ADD = (" The Yerushalmi (Ḥagigah 1:1) reads 'all are your disciples (הכל תלמידיך) and we drink of your "
             "waters', and ends with R. Joshua: 'a generation in which R. Eleazar ben Azariah is present is not "
             "orphaned' (אין הדור יתום שרבי לעזר בן עזריה בתוכו).")
HEBREW = [("v2_02_12.txt", "מג: סב:", "מג: כב:"), ("v2_07_145.txt", "שנכנסו ברוחק", "שנכנסו בדוחק"),
          ("v2_10_07.txt", "אבל בשמין נתנו", "אבל בשטין נתנו")]


def main(apply):
    hits = {n[0]: [] for n in NOTES}
    changed = {}
    for p in sorted(WORK.glob("u*.json")):
        d = json.loads(p.read_text(encoding="utf-8"))
        for kind in ("rows", "footnotes"):
            for r in d.get(kind, []):
                for k, v in (r.get("notes") or {}).items():
                    for old, new, en, tag in NOTES:
                        if v.get("note", "").startswith(old):
                            hits[old].append((p.name, kind, k))
                            v["note"] = new if new else v["note"] + P39_2_ADD
                            if tag:
                                v["he"] = tag
                            for a, b in en:
                                assert r["en"].count(a) == 1, (p.name, a)
                                r["en"] = r["en"].replace(a, b)
                            changed[p] = d
    for old, h in hits.items():
        assert len(h) == 1, (old, h)
        print(h[0], "<-", old[:45])
    texts = {}
    for f, a, b in HEBREW:
        path = ROOT / "data" / "he" / f
        t = texts.get(path) or path.read_text(encoding="utf-8")
        assert t.count(a) == 1, (f, a)
        texts[path] = t.replace(a, b)
    if apply:
        for path, t in texts.items():
            path.write_text(t, encoding="utf-8")
        for p, d in changed.items():
            d.setdefault("edits", []).append("1-Dec-2026: notes rewritten from GPT's answers, checked on "
                                             "corpora/sefaria and the scans (scripts/apply_answers_gpt_3.py)")
            p.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
    print(len(NOTES), "notes,", len(HEBREW), "Hebrew readings,", "written" if apply else "dry run")


if __name__ == "__main__":
    main("--apply" in sys.argv)
