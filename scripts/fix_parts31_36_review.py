"""Corrections and notes to vol. 2, parts 31 and 34-36, from an outside review (Codex, 30-Nov-2026, on
REVIEW_REQUEST.md), checked against the cited sources. Edits the units; run once, then w_assemble.py 2, w_titles.py,
build_site.py, make_questions.py. Entry: (unit, kind, index, old English, new English, {note key or "+": (he, note)})."""
import json
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
WORK = Path(__file__).resolve().parents[1] / "data" / "work"

EDITS = [
    # part 31
    (104, "rows", 0, "is impure as a menstruant,", "is impure as a menstruant⚠+,",
     {"+": ("טפת דם כחרדל", "In Niddah 66a (and Berakhot 31a) R. Zeira reports that the daughters of Israel took on "
            "themselves to count seven clean days even after a drop of blood the size of a mustard seed; the seven clean "
            "days are the stringency in that report. Its Persian origin is Weiss's inference.")}),
    (104, "rows", 1, "\"the voice of the turtle [tor] is heard in our land, the flowers appear on the earth\" [Song of Songs 2:12]",
     "\"the voice of the turtledove [tor] is heard in our land, the blossoms appear on the earth\" [Song of Songs 2:12]⚠+",
     {"+": ("קול התור נשמע בארצנו, הנצנים נראו בארץ", "Weiss gives the two halves of Song of Songs 2:12 in reverse order. "
            "In Ta'anit 25b Ridya looks like a three-year-old heifer and directs the upper and lower waters; the verse is "
            "read with a play on Hebrew tor, 'turtledove', and Aramaic tora, 'ox'.")}),
    (104, "rows", 5, "(Berakhot 58b),", "(Berakhot 58b⚠+),",
     {"+": ("קברי ישראל שיתפלל לאלהים בעד המתים", "The blessing on seeing Jewish graves (Berakhot 58b) praises God who "
            "created the dead, sustained them, brought their death and will raise them; it asks nothing on their behalf. "
            "That it is a prayer for the dead is Weiss's description, on which his comparison with the Persians rests.")}),
    (104, "rows", 5, "(Berakhot 35a).", "(Berakhot 35a⚠+).",
     {"+": ("(ברכות לה.)", "The discussion of enjoying the world without a blessing begins on Berakhot 35a; the saying "
            "about robbery is on 35b, where R. Ḥanina bar Pappa says that such a man robs both the Holy One and the "
            "congregation of Israel.")}),
    # part 34
    (108, "rows", 5, None, None,
     {"1": ("כללים בסיגים", "So printed; compare the fuller heading of chapter 7 (part 36), 'Rules concerning fences, "
            "decrees and enactments', and the ten principles set out there.")}),
    (108, "rows", 10, "a house of study and a house of prayer.", "a house of study and a house of prayer⚠+.",
     {"+": ("בית מדרש ובית תפלה", "The accounts differ. In Gittin 56b Rabban Yoḥanan asks for 'Yavneh and its sages' "
            "among three requests; in Avot de-Rabbi Natan A, ch. 4, he asks to go to Yavneh, teach his disciples and "
            "establish prayer. Neither speaks of an imperial grant of the powers of the Sanhedrin in Jerusalem; the "
            "continuity of the court that follows is Weiss's reconstruction.")}),
    (108, "rows", 10, "(ibid. 31b);", "(ibid. 31b⚠+);",
     {"+": ("(שם ל\"א:)", "The Mishnah (Rosh Hashanah 4:4) states the enactment from the witnesses' side: even if the "
            "head of the court is elsewhere, they go only to the place of assembly. That the court could sanctify the "
            "month without its head is Weiss's conclusion; elsewhere (2:7) the head of the court says 'Sanctified'.")}),
    # part 35
    (110, "rows", 2, "see there in M\"S⚠1", "see there in M. S. [*Middot Soferim*]⚠1",
     {"1": ("ע\"ש במ\"ס", "במ\"ס = במדות סופרים, Weiss's own commentary printed with his edition of the Mekhilta "
            "(Vienna 1865).")}),
    (111, "rows", 0, None, None,
     {"1": ("ולא אמרו לו כלום", "So printed; in Ḥullin 116a it is Levi who said nothing to them. When Rabbi asks why he "
            "did not put them under the ban, Levi answers that it was the place of R. Judah ben Betera, and he thought "
            "they followed R. Yose the Galilean, who permitted fowl in milk. The story shows a local practice with a "
            "halakhic authority behind it; a general laxity, or a policy of giving up part of the prohibition, is "
            "Weiss's inference.")}),
    (110, "footnotes", 3, "are words of vanity.", "are words of vanity⚠+.",
     {"+": ("שאחר החרבן פסקו הקרבנות", "Legal possibility and history should be kept apart: R. Joshua reports a "
            "tradition that 'one may offer sacrifices even though there is no House' (Mishnah Eduyot 8:6). This bears "
            "on the law; whether sacrifices were in fact offered, and the questions of place and vessels, remain open.")}),
    # part 36
    (112, "rows", 3, "enacted to permit, in the Sabbatical year, the first two periods (Mo'ed Katan 3b;",
     "enacted to permit [plowing in] the first two periods before the Sabbatical year⚠+ (Mo'ed Katan 3b;",
     {"+": ("להתיר בשביעית שני פרקים הראשונים", "The two periods are the earlier limits for plowing orchards and "
            "fields in the sixth year (Mishnah Shevi'it 1:1, 2:1); the enactment permitted plowing until the seventh "
            "year began. That poverty after the destruction was its motive is Weiss's explanation.")}),
    (113, "rows", 1, "in the two first periods of the Sabbatical year⚠2", "in the two first periods before the Sabbatical year⚠2",
     {"2": ("בשני פרקים הראשונים בשביעית", "The two periods of plowing in the sixth year before the Sabbatical year "
            "(Mishnah Shevi'it 1:1, 2:1; Mo'ed Katan 3b–4a).")}),
    (113, "rows", 0, "they fixed it in the prayer (Berakhot 33a).", "they fixed it in the prayer (Berakhot 33a⚠+).",
     {"+": ("חזרו והענו קבעוה בתפלה", "Berakhot 33a goes on: one who said Havdalah in the prayer must also say it over "
            "the cup. So the return to the prayer did not simply cancel Havdalah over wine; the case is a weaker example "
            "of one enactment replacing another than Weiss's quotation suggests.")}),
    (113, "rows", 1, None, None,
     {"3": ("(מגלה ח':)", "On the next unit's page; the scan seems to read ח' (8b). The passage is Megillah 5b: R. Abba "
            "bar Zavda corrects the report: that year the Ninth of Av fell on the Sabbath, and Rabbi wished to set aside "
            "the postponed fast; the sages did not agree even to that.")}),
    (114, "rows", 2, None, None,
     {"1": ("ובברכות ל'.", "Berakhot 30a does mention waving the lulav: a baraita on one who sets out early on a "
            "journey says לולב ומנענע, '[they bring him] a lulav and he waves it'. Where in Hallel it was waved is in "
            "Mishnah Sukkah 3:9.")}),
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
    d.setdefault("edits", []).append("30-Nov-2026: corrections and notes from an outside review of parts 31, 34-36 "
                                     "(scripts/fix_parts31_36_review.py)")
    (WORK / f"u{n}.json").write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(EDITS), "edits in", len(units), "units")
