"""Answers of GPT (1-Dec-2026) to four questions of QUESTIONS_FOR_MODELS.md (P33-12, P37-12, P37-39, P38-13), checked
against corpora/sefaria (Gittin 84a-b, Eruvin 41a, Kohelet Rabbah 7:7, Mishnah Yadayim 4:3). The notes are rewritten
to what the texts say. On P33-12 GPT called Weiss's 84b wrong; the baraita at the top of 84b gives the same condition,
so the reference may be right, and the note says so.
Run once with --apply, then w_assemble.py 2, w_titles.py, build_site.py, make_questions.py."""
import json
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
WORK = Path(__file__).resolve().parents[1] / "data" / "work"

# (start of the present note, new note)
NOTES = [
    ("Weiss writes שיאכל, 'that he eat'. The case is on Gittin 84a",
     "Weiss writes שיאכל, 'that he eat'; in the Gemara the husband says to his wife 'on condition that you eat pork' "
     "(על מנת שתאכלי בשר חזיר). On Gittin 84a Abaye treats this like a condition that cannot be fulfilled; Rava "
     "distinguishes it, because she can eat and be flogged. The baraita at the top of 84b, which Weiss's reference "
     "may mean, gives the same condition and rules that if it is fulfilled the divorce is valid; the Gemara says that "
     "this fits Rava and not Abaye. So the match with the Roman categories is less close than Weiss says."),
    ("In Eruvin 41a the words are R. Yoḥanan ben Nuri's",
     "In Eruvin 41a the words are R. Yoḥanan ben Nuri's, after Rabban Gamaliel's death, when R. Joshua came to annul "
     "his ruling on fasts that fall on New Moons, Ḥanukkah and Purim: 'I see that the body follows the head. All the "
     "days of Rabban Gamaliel we fixed the halakhah like him; now you seek to annul his words?' The Gemara adds: 'in "
     "the generation of Rabban Gamaliel they did as Rabban Gamaliel, in the generation of R. Yose they did as "
     "R. Yose.' Weiss extends the saying to the Patriarch's authority in general."),
    ("In Ecclesiastes Rabbah 7:7 his wife does not let him go",
     "In Ecclesiastes Rabbah 7:7, after Rabban Yoḥanan ben Zakkai's death the other disciples go to Yavneh, and "
     "R. Eleazar ben Arakh goes to his wife at Emmaus and waits for them to come to him. When they do not come he "
     "wants to go to them, and only then does his wife stop him: 'Who needs whom?' It is he who answers 'They need "
     "me', and she replies: 'Does the leather bag go to the mice, or the mice to the bag?' He stays until he forgets "
     "his learning. Weiss puts her advice at the start and gives her the words that in the midrash are his. The story "
     "of his misreading (החרש היה לבם for החדש הזה לכם) is Shabbat 147b, which adds that the sages prayed for him "
     "and his learning returned."),
    ("In Mishnah Yadayim 4:3 'What was new?' is R. Eliezer's question",
     "In Mishnah Yadayim 4:3 'What new thing was there in the house of study today?' is R. Eliezer's question; "
     "R. Yose ben Durmaskit only reports the vote. R. Eliezer weeps and says that he has a tradition from Rabban "
     "Yoḥanan ben Zakkai, back to a halakhah of Moses from Sinai, that agrees with it ('do not doubt your vote'). The "
     "Mishnah says nothing of the people's custom; that it had been different is Weiss's inference from the need for "
     "a vote."),
]


def main(apply):
    found = {old: [] for old, _ in NOTES}
    changed = {}
    for p in sorted(WORK.glob("u*.json")):
        d = json.loads(p.read_text(encoding="utf-8"))
        for kind in ("rows", "footnotes"):
            for r in d.get(kind, []):
                for k, v in (r.get("notes") or {}).items():
                    for old, new in NOTES:
                        if v.get("note", "").startswith(old):
                            found[old].append((p.name, kind, k))
                            v["note"] = new
                            changed[p] = d
    for old, hits in found.items():
        assert len(hits) == 1, (old, hits)
        print(hits[0], "<-", old[:50])
    if apply:
        for p, d in changed.items():
            d.setdefault("edits", []).append("1-Dec-2026: four notes rewritten from GPT's answers, checked on "
                                             "corpora/sefaria (scripts/apply_answers_gpt_1.py)")
            p.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
    print(len(NOTES), "notes,", "written" if apply else "dry run")


if __name__ == "__main__":
    main("--apply" in sys.argv)
