"""Answers of GPT (1-Dec-2026, fourth batch), checked against corpora/sefaria (Sotah 22a; Yerushalmi Sukkah 2:7,
Eruvin 5:2, Shevi'it 4:2, Kiddushin 3:13, Sanhedrin 11:3; Mishnah Tevul Yom 1:1, Eduyot 3:8; Tosefta Tevul Yom 2:1,
Zavim 1:2, Avodah Zarah 5:1; Bava Batra 90b; Bava Metzia 62b; Sukkah 56b) and the scans.
Scan: v2_09_14:41 reads רבית דבי ר"ח (not דבית). Not changed: P30-7, P34-4, P50-25, P69-1 (GPT agrees, or nothing to
check); P53-11 (the print is unclear and the Mekhilta on Sefaria has no ועוד קל וחומר there); P22-5, P53-7 (modern
books we cannot check).
New note: part 48, Weiss's 'Yerushalmi Sanhedrin 11:10' is 11:3 in Sefaria (the user found the link).
Run once with --apply, then w_assemble.py 1, 2, 3, w_titles.py, build_site.py, make_questions.py."""
import json
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parents[1]
WORK = ROOT / "data" / "work"

# (start of the present note, new note, [(old English, new English)], new Hebrew tag or None)
NOTES = [
    ("In Sotah 22a 'The Tannaim are destroyers",  # P38-31
     "Sotah 22a: a baraita, 'The Tannaim are destroyers of the world'; Ravina explains: 'those who rule halakhah "
     "from their mishnah'; and another baraita gives R. Joshua's words: 'Are they destroyers of the world? They are "
     "settlers of the world! … but those who rule halakhah from their mishnah.' Weiss joins the charge to its "
     "explanation; that it is aimed at R. Eliezer is his inference.", [], None),
    ("Abbreviation ר\"י not expanded: in this chapter",  # P40-37
     "ר\"י = R. Yoḥanan: Yerushalmi Sukkah 2:7, 'R. Yoḥanan in the name of R. Ishmael: … the first night is "
     "obligatory, and all the other days are optional (רשות)'.",
     [("Sukkah 2:7, R. Y.", "Sukkah 2:7, R. Yoḥanan")], None),
    ("abbreviation כ\"נ not clear",  # P28-3
     "כ\"נ = כהן: p. 107 reads 'בלגה בת כהן שהמירה דתה', 'Bilgah, a priest's daughter who changed her religion'. In "
     "Sukkah 56b she is Miriam bat Bilgah (מרים בת בילגה שהמירה דתה).",
     [("Bilgah, bat k\"n", "Bilgah, a priest's daughter")], None),
    ("Abbreviations; ר\"י may be R. Judah or R. Yose",  # P19-11
     "ר\"י = R. Judah: Mishnah Tevul Yom 1:1, 'R. Judah says: also that of rice'. In the Tosefta (Tevul Yom 2:1) the "
     "dispute of the Houses is reported by R. Ishmael son of R. Yoḥanan ben Beroka; Weiss's ריב\"ב shortens his "
     "name.",
     [("according to R. Judah and R. Yoḥanan ben Beroka", "according to R. Judah and [R. Ishmael son of] "
       "R. Yoḥanan ben Beroka")], None),
    ("Read שבע 'seven', but only five places follow",  # P34-15
     "The scan reads שבע. The five references give seven halakhot, since Eduyot 3:8 has three: 'three things R. Zadok "
     "declares unclean and the sages clean: the money-changer's nail, the chest of the grits-dealers, and the nail of "
     "a sundial'.", [], None),
    ("הקופץ taken as one who jumps up",  # P40-23
     "Weiss prints תוספתא זבחים; the passage is Tosefta Zavim 1:2. R. Akiva asks for reasons, and when R. Simeon "
     "reports a tradition he says: 'not everyone who jumps up (הקופץ) is praised, but the one who gives the reason'.",
     [("(Tosefta Zevaḥim 1)", "(Tosefta Zevaḥim [Zavim] 1)")], None),
    ("Abbreviation unclear (perhaps 'their places are')",  # P41-16
     "ש\"מ = של מקרא, 'of Scripture'; so also p. 129, note 1: וכלם דורש כפשוטו ש\"מ, 'in all of them he expounds "
     "according to the plain sense of Scripture'.",
     [("close to the plain sense are found at", "close to the plain sense of Scripture are at")], None),
    ("Abbreviation unclear; taken as שמע מינה",  # P44-8
     "ש\"מ = של מקרא, 'of Scripture'; so also p. 108, note 2: פירושיו הקרובים לפשוטו ש\"מ, 'his explanations close "
     "to the plain sense of Scripture'.",
     [("according to the plain sense, learn from this", "according to the plain sense of Scripture")], None),
    ("צ\"ע taken as 'requires study'",  # P48-10
     "צ\"ע = צריך עיון, 'requires examination'. Bava Batra 90b gives the permission to export wine, 'because it "
     "lessens frivolity', to R. Judah ben Betera, and then says of export to Syria 'and Rabbi permits'; in Tosefta "
     "Avodah Zarah 5:1 Rabbi himself says: 'I say that one may export wine to Syria, because it lessens frivolity'. "
     "The difference may be why Weiss marks the Tosefta.", [], None),
    ("Sense of צובא (a geometric arrangement)",  # P49-18
     "Yerushalmi Eruvin 5:2: Samuel says 'when they are made in a row' (בעשויים שורה); Bar Kappara 'when they are "
     "made צובה', that is, in a triangle, like the feet of a tripod, the middle village facing the gap between the "
     "other two.",
     [("when they are made like a tzova", "when they are made like a tripod [tzova]")], None),
    ("Phrase unclear (perhaps דתני דבי)",  # P52-17
     "The scan reads רבית דבי ר\"ח. Bava Metzia 62b: 'as Rav Safra taught in the [teaching on] interest of the house "
     "of R. Ḥiyya' (דתני רב ספרא ברבית דבי רבי חייא).",
     [("he mentions \"of the house", "he mentions \"the [teaching on] interest of the house")],
     "ומזכיר רבית דבי ר\"ח"),
    ("From OCR-only page v3_05_16: OCR reads פד ה\"ה",  # P68-2
     "The scan reads פ ד ה\"ה (ch. 4, hal. 5). The passage is Yerushalmi Shevi'it 4:2 in Sefaria's numbering, with "
     "R. Jeremiah and the words 'the court did not stand up and annul it' (לא עמד בית דין וביטל).", [], None),
    ("המ\"ו appears to be a misprint",  # P69-20
     "The print after פ\"ג ה\"ז is damaged (perhaps הט\"ו, '15'); the Yerushalmi on Kiddushin has four chapters, so "
     "'5:6' was wrong. In Sefaria's text R. Simlai's ruling in Antioch is Kiddushin 3:13 (רבי שמלאי הורי "
     "באנטוכיא).",
     [("Kiddushin 3:7, 5:6,", "Kiddushin 3:7, [15?],")], None),
]
# a new note: (unit English that it follows, Hebrew tag, note)
NEW = [("the Yerushalmi in Sanhedrin 11:10", "בסנהדרין פי\"א ה\"י",
        "In Sefaria's text of the Yerushalmi the passage is Sanhedrin 11:3, where the words 'these seven qualities "
        "… were all fulfilled in Rabbi and his sons' are Rabban Simeon ben Gamaliel's.")]
HEBREW = [("v2_09_14.txt", "ומזכיר דבית דבי", "ומזכיר רבית דבי")]


def renumber(r):
    order = list(dict.fromkeys(re.findall(r"⚠(\d+)", r["en"])))
    mp = {o: str(j + 1) for j, o in enumerate(order)}
    r["en"] = re.sub(r"⚠(\d+)", lambda m: f"⚠{mp[m.group(1)]}", r["en"])
    r["notes"] = {mp[o]: r["notes"][o] for o in order}


def main(apply):
    hits = {n[0]: [] for n in NOTES}
    new_hits = {n[0]: [] for n in NEW}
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
                for after, tag, note in NEW:
                    if after in r["en"]:
                        assert r["en"].count(after) == 1
                        new_hits[after].append((p.name, kind))
                        r.setdefault("notes", {})
                        key = str(max([int(x) for x in r["notes"]] + [0]) + 1)
                        r["en"] = r["en"].replace(after, f"{after}⚠{key}")
                        r["notes"][key] = {"he": tag, "note": note}
                        renumber(r)
                        changed[p] = d
    for old, h in list(hits.items()) + list(new_hits.items()):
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
                                             "corpora/sefaria and the scans (scripts/apply_answers_gpt_4.py)")
            p.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
    print(len(NOTES), "notes,", len(NEW), "new,", len(HEBREW), "Hebrew,", "written" if apply else "dry run")


if __name__ == "__main__":
    main("--apply" in sys.argv)
