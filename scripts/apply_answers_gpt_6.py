"""Answers of GPT (1-Dec-2026, sixth batch: vol. 4 and five vol. 3 readings), checked against corpora/sefaria
(Bava Metzia 67b, Mo'ed Katan 16a, Shabbat 157a), Weiss's own text and the scans.
Scans: v3_03_13:44 reads מ"ק (טז.), not (מז.); v4_05_18:47 reads ושכחו, not ושבחו.
Not changed: P88-15 (unknown), P89-5, P90-2, P90-6, P90-8, P92-8, P93-1, P93-4, P93-5, P94-18, P86-6, P87-13 (no new
fact we could check, or the present note already says it), P61-2 and P81-3 (readings not checked again).
Run once with --apply, then w_assemble.py 3, 4, w_titles.py, build_site.py, make_questions.py."""
import json
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parents[1]
WORK = ROOT / "data" / "work"

# (start of the present note, new note, [(old English, new English)], new Hebrew tag or None)
NOTES = [
    ("Talmudic term for the membrane",  # P88-16
     "בנכייתא: taking the produce of a pledged field with a deduction from the debt (Bava Metzia 67b: 'Rav Kahana, "
     "Rav Papa and Rav Ashi did not eat be-nakhyata; Ravina ate be-nakhyata'). The Ittur's 'according to Ravina' "
     "refers to that passage.",
     [("that they eat [meat] with the gall-bladder skin.\"", "that they eat [the produce of a pledge] with a "
       "deduction [be-nakhyata].\""),
      ("\"Our custom is to eat [it] with the skin, according to Ravina.\"", "\"Our custom is to eat with a "
       "deduction, according to Ravina.\"")], None),
    ("Clear in the image as ר\"ט העובד",  # P91-14
     "ר\"ט העובד = R. Tobiah ha-Oved, the Karaite Tobiah ben Moses; Weiss repeats 'R. T. says' (שר\"ט אומר) "
     "later in the note.",
     [("and say⚠", "and R. Tobiah ha-Oved said⚠")], None),
    ("Tractate Mo'ed Katan has only 29 folios",  # P63-3
     "The scan reads טז. (16a). Mo'ed Katan 16a: R. Simeon son of Rabbi and Bar Kappara study together, and Rabbi "
     "takes offence at Bar Kappara ('Bar Kappara, I do not know you at all!').",
     [("Mo'ed Katan (47a)", "Mo'ed Katan (16a)")], "מ\"ק (טז.)"),
    ("Not found in the Bavli text used here (Vilna, on Sefaria), neither on Shabbat 157a",  # P84-3
     "The print reads הלקטי קטנה וכו' (קנז.): Shabbat 157a, Rav Judah in Rav's name: 'there was a small passageway "
     "(הילקטי קטנה) between two houses, and there was impurity there'.",
     [("\"Gather for me a minor girl, etc.\"", "\"A small passageway [hilketi], etc.\"")], "הלקטי קטנה וכו' (קנז.)"),
    ("Printed לצער בניו",  # P83-9
     "The print reads לצער בניו, 'against the distress of his sons'; the next words say how: he marries off his "
     "grown sons first.",
     [("And he should take care to marry off⚠", "And he should take care not to distress⚠")], None),
    ("Probably the sixth century of the fifth millennium",  # P89-1
     "The sixth century of the fifth millennium of Creation: to AM 4600, 839/40 CE. Weiss places early Geonim 'in "
     "the second half of the sixth century' (p. 40).", [], None),
    ("Abbreviation מ\"ס kept",  # P85-9
     "מ\"ס = Middot Soferim, Weiss's commentary in his edition of the Mekhilta (Vienna 1865), which he cites "
     "elsewhere as 'my book Middot Soferim'.",
     [("the *M. S.*", "the *Middot Soferim*")], None),
    ("Note 7 on p. 61 does not name Neubauer",  # P90-20
     "Note 7 on p. 61 does not name Neubauer. Weiss names this work in ch. 5, p. 52, note 14 (נייאבויער בחבורו "
     "Zur Geschichte des Karäismus, printed with Appiryon Asah, Leipzig 1866); the number 7 does not match.", [],
     None),
    ("'There' is probably Likkutei Kadmoniyyot",  # P93-9
     "'There' is Likkutei Kadmoniyyot (Pinsker), p. 115: earlier in the same note Weiss cites בל\"ק צד קט\"ו.", [],
     None),
    ("ק\"ג unclear",  # P86-7
     "ק\"ג = (Teshuvot) Geonim Kadmonim (Berlin 1848), §1, where the responsum is ascribed to Rav Naḥshon; that is "
     "the version Weiss calls corrupted or forged.",
     [("Teshuvot ק\"ג", "Teshuvot G[eonim] K[admonim]")], None),
    ("מעבר taken as 'transference'",  # P92-7
     "דרך מעבר = figuratively: Weiss's own glossary of Karaite terms (p. 91, note 3) gives דרך משל — דרך מעבר.",
     [("by way of transference", "figuratively [derekh ma'avar]")], None),
    ("Subject of ושבחו is unclear",  # P94-19
     "The scan reads ושכחו, 'and they forgot': the Karaite critics forgot that the Sages' מעוברה is good biblical "
     "Hebrew (from עבר, Job 21:10).",
     [("and they praised⚠", "and they forgot⚠"), ("[the word] me'ubberah in the language of the Sages as pure "
       "biblical language", "that me'ubberah in the language of the Sages is pure biblical language")],
     "ושכחו כי מעוברה"),
]
HEBREW = [("v3_03_13.txt", "מ\"ק (מז.)", "מ\"ק (טז.)"), ("v4_05_18.txt", "ושבחו כי מעוברה", "ושכחו כי מעוברה")]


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
                            v["note"] = new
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
                                             "corpora/sefaria, Weiss's text and the scans (scripts/apply_answers_gpt_6.py)")
            p.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
    print(len(NOTES), "notes,", len(HEBREW), "Hebrew,", "written" if apply else "dry run")
    return sorted(p.name for p in changed)


if __name__ == "__main__":
    print(main("--apply" in sys.argv))
