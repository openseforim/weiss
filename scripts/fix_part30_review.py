"""Corrections and notes to vol. 2, chapter 1 (part 30) from an outside review (GPT, 30-Nov-2026), checked against
the scan. Edits the units data/work/u102.json and u103.json; run once, then scripts/w_assemble.py 2.
Each replacement must match exactly once. A note is added as ⚠N with the next free number of its row."""
import json
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
WORK = Path(__file__).resolve().parents[1] / "data" / "work"

# (unit, row, old text, new text, notes to set {n or "+": (he, note)}); "+" = a new note, its mark is "⚠+" in new
EDITS = [
    (102, 1, "the doctrines of the Gentiles⚠1", "the laws of the nations⚠1",
     {"1": ("משפטי הגיים", "Printed הגיים; read הגוים. The same phrase, משפטי הגוים, is the title of chapter 2 (p. 10 "
            "and the table of contents), where Weiss treats the laws and customs of the nations among whom the Jews lived.")}),
    (102, 4, "Jerusalem came down wonderfully [Lamentations 1:9]", "Jerusalem's downfall was astonishing [Lamentations 1:9]", {}),
    (102, 4, "to give strength and might to the Torah", "to give strength⚠+ and might to the Torah",
     {"+": ("ולתת חוקה ועז לתורה", "The print reads חוקה (on the scan the middle letter is a short ו); translated as "
            "חזקה, 'strength', which the pair with עז requires.")}),
    (102, 5, "whenever even a very little political happiness was granted them, they bore and endured the yoke and were "
             "content with their portion, so long as",
     "at every period even a modicum of political well-being sufficed for them, and they bore and endured the yoke and "
     "were content with their portion, provided that", {}),
    (102, 6, "(Avot ch. 2)", "(Avot ch. 2) [Avot 2:8]", {}),
    (102, 6, "(Berakhot 17a).", "(Berakhot 17a)⚠+.",
     {"+": ('(ברכות י"ז.)', "Avot 2:8 gives Rabban Yoḥanan ben Zakkai's saying that man was created to study Torah; "
            "Berakhot 17a tells that no one, not even a gentile in the market, ever greeted him first. Weiss reads in these "
            "traditions a political outlook, peace with Rome and with the nations; the sources themselves speak of study "
            "and of courtesy.")}),
    (102, 7, "so that they would be ready for a general revolt against the Romans;",
     "so that they would be ready for a general revolt against the Romans⚠+;",
     {"+": ("מסעותיו", "The purpose of the journeys is Weiss's reconstruction. Rabbinic sources tell of R. Akiva's journeys, "
            "and Yerushalmi Ta'anit 4:5 says that he called Bar Koziba the King Messiah; no source says that he travelled "
            "to prepare the communities for a revolt.")}),
    (102, 7, "Hard as the grave was the jealousy with which he was jealous for Zion", "Fierce as the grave was his zeal for Zion", {}),
    (102, 8, "kept more and more apart in their appointed times⚠1", "kept more and more to themselves⚠1",
     {"1": ("להתבודד במועדם", "Weiss adapts Isaiah 14:31 ('none shall be alone in his appointed times'). In context the "
            "phrase means keeping apart from the nations in every part of life (dress, way of life, learning), not only at "
            "the festivals; the exact sense of במועדם is not certain.")}),
    (102, 8, "the destruction of the holy place⚠2", "the destruction of all that was sacred⚠2",
     {"2": ("על חרבן הקדש, והמקדש", "הקדש is set apart from המקדש by a comma: what was sacred in general, then the "
            "Temple, Zion and Jerusalem.")}),
    (102, 8, "Who is the man that built a house and dedicated it [Deuteronomy 20:5] in tears, remembering Zion?",
     "Whoever built a house dedicated it [Deuteronomy 20:5] in tears, remembering Zion.", {}),
    (102, 9, "kept apart in their appointed times⚠2", "kept to themselves⚠2",
     {"2": ("והתבודדו במועדם", "The same phrase as in the paragraph before (cf. Isaiah 14:31): keeping apart from the "
            "nations in all of life.")}),
    (102, 10, "a third party: the Messianic Jews.", "a third party: the Messianic Jews⚠+.",
     {"+": ("היהודים המשיחיים", "Weiss's term for the Jewish followers of Jesus in the first century, not the modern "
            "movement of the same English name. Further on he describes how the group changed under Paul.")}),
    (102, 10, "(Matthew 17:37⚠1)", "(Matthew 17:37⚠1)",
     {"1": ('(מתיא י"ז ל"ז)', "Matthew 17 has only 27 verses; 17:27 is probably meant. That passage (17:24–27) is about "
            "the Temple tax; the next reference, 22:21, is about the tribute to Caesar.")}),
    (103, 0, "for he was, by his own word, one of the disciples", "for he was, by his own word [Acts 22:3], one of the disciples", {}),
    (103, 0, "to the Jews and likewise to the nations of the earth.", "to the Jews and likewise to the nations of the earth⚠+.",
     {"+": ("כי הוא כלי חפץ לו", "Cf. Acts 9:15, where the words 'a chosen vessel, to bear my name before the gentiles … "
            "and the children of Israel' are said to Ananias about Saul; Acts 26:16–18 tells of a commission spoken to "
            "Paul himself. Weiss combines the two accounts.")}),
    (103, 1, "(to the Corinthians 1, 2, 3, 4)", "(to the Corinthians 1, 2, 3, 4) [1 Corinthians 2:3–4]", {}),
    (103, 1, "(Romans 3:9)", "(Romans 3:9⚠+)",
     {"+": ("(אל הרומים ג' ט')", "Romans 3:9 says that Jews and gentiles alike are under sin; in the same chapter (3:1–2) "
            "Paul says that the Jew has much advantage, first that the oracles of God were entrusted to him.")}),
    (103, 2, "(Eduyot 8:6⚠1)", "(Eduyot 8:6⚠1)",
     {"1": ('עדיות פ"ח מ"ו', "The saying is in Eduyot 8:7 (reference kept as printed), and it is said there of Elijah: his "
            "task is not to declare families pure or impure, to bring near or put far, but to make peace. Weiss applies it "
            "to the Messiah. In Bava Metzia 59b, cited next, it is a heavenly voice (bat qol) that is not heeded in matters "
            "of Torah.")}),
    (103, 3, "tore down the barrier⚠1", "tore down the [barrier]⚠1",
     {"1": ("והרסו מאפל המצות", "The word reads מאפל on the scan, which gives no clear sense; '[barrier]' is supplied "
            "from the clause that follows, the commandments 'that separated Israel from the peoples'.")}),
    (103, 4, "whose outer ways and practices were indeed known", "some aspects of whose ways and customs were known", {}),
    (103, 4, "most of the Essenes went up into it;", "most of the Essenes joined it⚠+;",
     {"+": ("עלו בה רוב האסיים", "This account of the end of the Essenes is Weiss's reconstruction; the ancient sources "
            "(Philo, Josephus, Pliny) do not say what became of them. Jellinek, cited below, is evidence only for Essene "
            "teachings in the late midrashim.")}),
    (103, 4, "and went up among the Pharisees", "and joined the Pharisees", {}),
    (103, 4, "after some of them went up among the Messianists and some among the Pharisees",
     "after some of them joined the Messianists and some the Pharisees", {}),
    (103, 4, "the sages of the generations that were before the destruction.",
     "the sages of the generations that were before the destruction⚠+.",
     {"+": ("לאחד מחכמי הדורות אשר היו לפני החרבן", "Weiss's argument rests on the attributions: no such midrash is "
            "ascribed to a sage before the destruction. The date of a surviving attribution is not always the date at "
            "which an interpretation arose.")}),
]

units = {n: json.loads((WORK / f"u{n}.json").read_text(encoding="utf-8")) for n in (102, 103)}
for n, ri, old, new, notes in EDITS:
    r = units[n]["rows"][ri]
    assert r["en"].count(old) == 1, (n, ri, old[:50], r["en"].count(old))
    if "+" in notes:
        k = str(max([int(x) for x in r["notes"]] + [0]) + 1)
        new = new.replace("⚠+", f"⚠{k}")
        notes = {k: notes["+"]}
    r["en"] = r["en"].replace(old, new)
    for k, (he, note) in notes.items():
        r["notes"][k] = {"he": he, "note": note}
for n, d in units.items():
    d.setdefault("edits", []).append("30-Nov-2026: corrections and notes from an outside review, checked on the scan "
                                     "(scripts/fix_part30_review.py)")
    (WORK / f"u{n}.json").write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
print(f"{len(EDITS)} edits applied")
