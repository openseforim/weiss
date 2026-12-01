"""Answers of GPT (1-Dec-2026, second batch) to questions of QUESTIONS_FOR_MODELS.md, checked against corpora/sefaria
(Bavli; Tosafot on Bekhorot; Rashi on Eruvin; Midrash Tehillim; Pesikta Rabbati; Epistle of Rav Sherira Gaon;
Yerushalmi Sanhedrin) and the scans. Not changed: P39-7 and P39-11 (GPT agrees with the present notes).
Also: v3_08_22 line 39 reads אריסיה שלו (quail) on the scan; the unit model had 'corrected' it to תלו, and the
English had 'dates'.
Run once with --apply, then w_assemble.py 2, w_assemble.py 3, w_titles.py, build_site.py, make_questions.py."""
import json
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parents[1]
WORK = ROOT / "data" / "work"

# (start of the present note, new note, [(old English, new English) in the same row])
NOTES = [
    ("In Eruvin 73a the reference is only",  # P70-1
     "Eruvin 73a: Rav, in R. Ḥiyya's house, says 'we need not make an eruv, since we rely on R. Ḥiyya's table' "
     "(שהרי אנו סומכין על שולחנו של רבי חייא); the 'we' takes in others of the household. That Rav grew up there "
     "and that R. Ḥiyya taught and educated him is not in this passage.", []),
    ("Bava Metzia 70a has both",  # P71-2
     "Bava Metzia 70a: Rav Anan in Samuel's name, 'the money of orphans may be lent at interest' (מותר להלוותן "
     "ברבית). Rav Naḥman objects and asks what the case was; it proves to be a copper vessel of the orphans that "
     "Samuel hired out. Lower on the page a separate ruling allows lending orphans' money 'near to gain and far from "
     "loss' (קרוב לשכר ורחוק להפסד). The wording מלוינן להו ברבית, 'we lend it at interest', is Weiss's.",
     [("\"Money of orphans may be lent out in a manner near to interest [*le-karov le-sakhara*]\"",
       "\"The money of orphans, we lend it at interest\"")]),
    ("This story is not found on Zevaḥim 62a",  # P73-1
     "Zevaḥim 62a: Rav Joseph says that the altar may not be less than one cubit, and they laugh at him (מחכו "
     "עליה), since the Torah gives five cubits. Abaye: 'Perhaps the master means the place of the fire (מקום "
     "מערכה)?' Rav Joseph: 'The master, who is a great man, knows what I mean' (מר דגברא רבה הוא ידע מאי "
     "קאמינא). So Abaye's explanation is what Rav Joseph says he meant; that he called Abaye 'master' as a reward "
     "is Weiss's reading.", []),
    ("Literally: 'and because the master abstained",  # P74-1
     "Yoma 75b reads ובדיל רבה אכיל תלמידא, 'it was on the master's account that the disciple ate'; Weiss prints "
     "תלמידיה, 'his disciple'. The passage is about quail (שלו), which Rava's tenant brought him every day while "
     "Rav Ḥisda lived.",
     [("used to bring him dates every day", "used to bring him quail every day"),
      ("and because the master abstained, the disciple eats?!\"", "and it was on the master's account that the "
       "disciple ate.\"")]),
    ("Bava Metzia has 119 folios. Rav Shisha",  # P74-3
     "Bava Metzia has 119 folios; קמ. probably stands for קט. On Bava Metzia 109a Rav Shisha son of Rav Idi says to "
     "Rav Papa: 'If so, a palm tree that grew thicker: would the master (מר) claim its increase too?'", []),
    ("In Midrash Tehillim, פ\"א usually means",  # P69-18
     "Psalm 1: in Midrash Tehillim on Psalm 1 (Sefaria 1:18), 'Abba Tanḥuma said: to what are the righteous "
     "compared in this world?' (אבא תנחומא אמר).", []),
    ("ד\"א probably stands for",  # P66-4
     "ד\"א ל\"ט = ד' אלפים ל\"ט, the year 4039 from Creation (278/9 CE). The Epistle of Rav Sherira Gaon gives the "
     "same year in the Seleucid era: 'in the year 590 R. Yoḥanan and R. Eleazar died in one year' (ובשנת תק\"ץ "
     "איפטר ר' יוחנן ור' אלעזר בשתא חדא).",
     [("(*Dorot ha-Rishonim* [actually *Seder Tanna'im ve-Amora'im* / Sherira], 39 years, R. Sherira Gaon in his "
       "*Epistle*)", "(AM 4039, R. Sherira Gaon in his *Epistle*)")]),
    ("Exact sense of this elliptical",  # P81-2
     "Pesikta Rabbati 6, on 'and all the work was finished' (1 Kings 7:51): one exposition says that none of "
     "Solomon's craftsmen died or fell ill; another, that when they finished the work they died. The objection "
     "follows: 'Now you have expounded (דרשת) that not one of them fell ill or had pain in his eyes, and now you say "
     "that when the work was finished they died?' Weiss's text reads דרשה.",
     [("\"Now a homily of which not one of them fell short,\"", "\"Now you have expounded that not one of them fell "
       "ill,\"")]),
    ("In Berakhot 27b and Bekhorot 36a no witnesses",  # P38-33
     "In Berakhot 27b and Bekhorot 36a no witnesses testify: Rabban Gamaliel says 'stand on your feet and let them "
     "testify against you', and R. Joshua stands and concedes: 'If I were alive and he dead, the living could "
     "contradict the dead; but now that I am alive and he is alive, how can the living contradict the living?' "
     "Tosafot on Bekhorot 36a strike the words 'and let them testify against you' in both places ('what testimony "
     "belongs here?') and say that they came in from the story of King Yannai in Sanhedrin 19a.", []),
    ("צ\"ע = צריך עיון, 'requires examination': Weiss's own",  # P49-4
     "צ\"ע = צריך עיון, 'requires examination': Weiss's own reservation about the Yerushalmi reference. The passage "
     "is Yerushalmi Sanhedrin 11:3 in Sefaria's numbering: after R. Simeon ben Menasya's list of the qualities "
     "(also Avot 6:8), 'Rabban Simeon ben Gamaliel says: these seven qualities that the sages counted in the "
     "righteous were all fulfilled in Rabbi and his sons'. In the Yerushalmi the words are Rabban Simeon ben "
     "Gamaliel's, not R. Simeon ben Menasya's; that may be the reason for Weiss's reservation.", []),
]


def main(apply):
    hits = {n[0]: [] for n in NOTES}
    changed = {}
    for p in sorted(WORK.glob("u*.json")):
        d = json.loads(p.read_text(encoding="utf-8"))
        for kind in ("rows", "footnotes"):
            for r in d.get(kind, []):
                for k, v in (r.get("notes") or {}).items():
                    for old, new, en in NOTES:
                        if v.get("note", "").startswith(old):
                            hits[old].append((p.name, kind, k))
                            v["note"] = new
                            for a, b in en:
                                assert r["en"].count(a) == 1, (p.name, a)
                                r["en"] = r["en"].replace(a, b)
                            changed[p] = d
    for old, h in hits.items():
        assert len(h) == 1, (old, h)
        print(h[0], "<-", old[:45])
    he = ROOT / "data" / "he" / "v3_08_22.txt"
    t = he.read_text(encoding="utf-8")
    assert t.count("אריסיה תלו בכל יומא") == 1
    if apply:
        he.write_text(t.replace("אריסיה תלו בכל יומא", "אריסיה שלו בכל יומא"), encoding="utf-8")
        for p, d in changed.items():
            d.setdefault("edits", []).append("1-Dec-2026: notes rewritten from GPT's answers, checked on "
                                             "corpora/sefaria (scripts/apply_answers_gpt_2.py)")
            p.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
    print(len(NOTES), "notes,", "written" if apply else "dry run")


if __name__ == "__main__":
    main("--apply" in sys.argv)
