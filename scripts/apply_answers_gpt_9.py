"""Apply GPT's ninth answers (02-Dec-2026, gpt9-answers.md: section A of QUESTIONS_FOR_MODELS_V4.md, parts 85-104),
after checking each one on Weiss's text (data/he), the two scans (Daat and RSL, cropped and enlarged) and the Sefaria
texts on disk (Daniel, Isaiah, Esther, Leviticus, Numbers; Hullin, Mo'ed Katan; Epistle of Rav Sherira Gaon; Tur).
Claims on books we do not have (Saadia, Aboab's Menorat ha-Ma'or, catalogues, Brody) are left out. Answers that add
nothing checkable, or that the scans do not bear out, are not applied (gpt9-result.tsv).

Reads the unit files and the three Hebrew page files from data/work/gpt9-backup/ (copied there on the first run) and
writes data/work/uNNN.json and data/he/STEM.txt, so a second run gives the same result.

  py -3.13 -I scripts/apply_answers_gpt_9.py     (then w_assemble 4 check)"""
import json
import re
import shutil
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parents[1]
W = ROOT / "data" / "work"
HE = ROOT / "data" / "he"
B = W / "gpt9-backup"
UNITS = [306, 308, 309, 311, 313, 314, 315, 317, 320, 321, 323, 329, 331, 332, 334, 336, 337]
STEMS = ["v4_04_24", "v4_05_06", "v4_09_04"]
B.mkdir(exist_ok=True)
for n in UNITS:
    if not (B / f"u{n}.json").exists():
        shutil.copy2(W / f"u{n}.json", B / f"u{n}.json")
for s in STEMS:
    if not (B / f"{s}.txt").exists():
        shutil.copy2(HE / f"{s}.txt", B / f"{s}.txt")
D = {n: json.loads((B / f"u{n}.json").read_text(encoding="utf-8")) for n in UNITS}
H = {s: (B / f"{s}.txt").read_text(encoding="utf-8") for s in STEMS}


def item(d, text):
    hits = [r for r in d["rows"] + d["footnotes"] if text in r["en"]]
    assert len(hits) == 1, (text, len(hits))
    return hits[0]


def renumber(r):
    old, new, i = r.get("notes", {}), {}, 0

    def sub(m):
        nonlocal i
        i += 1
        new[str(i)] = old[m.group(1)]
        return f"⚠{i}"
    r["en"] = re.sub(r"⚠(\d+)", sub, r["en"])
    assert len(new) == len(old), ("note without mark", old.keys(), new.keys())
    r["notes"] = new


def edit(n, find, repl=None, note=None, drop=(), he=None, newhe=None):
    """In unit n: replace `find` by `repl` in the one item that contains it; set the text of note k (note=(k, text));
    drop notes (their ⚠ must be in `find` and gone from `repl`); renumber. `he` asserts the Hebrew of the note touched
    (or dropped); `newhe` sets it."""
    r = item(D[n], find)
    assert r["en"].count(find) == 1, find
    k = note[0] if note else (drop[0] if drop else None)
    if he:
        assert he in r["notes"][k]["he"], (r["notes"][k]["he"], he)
    for d in drop:
        assert f"⚠{d}" in find and f"⚠{d}" not in (repl or ""), (d, find)
    if repl is not None:
        r["en"] = r["en"].replace(find, repl)
    if note:
        r["notes"][note[0]]["note"] = note[1]
        if newhe:
            r["notes"][note[0]]["he"] = newhe
    for d in drop:
        r["notes"].pop(d)
    renumber(r)
    print(f"u{n}: {(repl or find)[:80]}")


def hebrew(stem, old, new):
    assert H[stem].count(old) == 1, (stem, old, H[stem].count(old))
    H[stem] = H[stem].replace(old, new)
    print(f"{stem}: {old} -> {new}")


# ---- Hebrew: three letters the scans show (RSL where Daat is damaged)
# P90-16 (p. 64): the letter after ש is a closed ם in both scans (its right stroke faint): רש"פ שם, Pinsker, ibid.
hebrew("v4_04_24", '(רש"פ שה)', '(רש"פ שם)')
# P92-5 (p. 79): Daat is damaged after ש; RSL reads שם
hebrew("v4_05_06", 'אדרת ש\' פי"א', 'אדרת שם פי"א')
# P104-12 (p. 180): RSL reads וכבדא clearly; in Daat the letter has lost its stem
hebrew("v4_09_04", "כנתא כחלא וכברא", "כנתא כחלא וכבדא")

# ---- Part 87
# P87-2: the subject of ותהי is המריבה (p. 24)
edit(306, "quarrels sometimes flared up among the sages too, and it became the seed⚠1 of dispute",
     "a quarrel sometimes flared up among the sages too, and it became the seed of dispute", drop=("1",),
     he="ותהי הזרע")
# P87-9: Hullin 52a, a bird stuck by one wing (p. 24, note 10)
edit(306, '"a bird that is caught by the joint of the wing"⚠1', '"a bird that is caught with birdlime by one wing"⚠1',
     he="בדבוקה",
     note=("1", "Printed בדבוקה בהר גפא (Daat; RSL בחר). The ruling is that of Ḥullin 52a on a bird stuck [with "
                "birdlime], דבוק ... בחד גפא, by one wing, which is permitted (checked on the Sefaria text); read "
                "בחד, \"by one wing\"."))
# ---- Part 88
# P88-9: the gloss explains reshut as "authorities" (p. 35, note 15; Mishnah Mo'ed Katan 3:3)
edit(308, '"And the Rabbis explain: optional letters, rulings of the authorities,"⚠1',
     '"And the Rabbis explain: letters of *reshut* [authority], [that is,] rulings of the authorities,"',
     drop=("1",), he="אגרות של רשות")
# P88-13: Weiss emends the same word to בכלה just before (p. 37, note 17)
edit(309, 'the reading there is "in the great Ikhat,"⚠1 which is an evident error',
     'the reading there is "in the great Ikhat" [for "at the great *kallah*"], which is an evident error',
     drop=("1",), he="באיכת")
# ---- Part 89
# P89-18: the names are in full in the line above (p. 50, note 11)
edit(311, "R. Ḥiyya and R. Oshaya⚠1. This is a thing", he='דר"ח',
     note=("1", "Printed דר ח ור\"ה (or ור\"ת; both scans): the last letter is not א. The names are given in full in "
                "the line above (דר' חייא ודר' אושעיא), so R. Ḥiyya and R. Oshaya are meant."))
# ---- Part 90
# P90-10: הספירים is not a word (p. 59)
edit(313, "and the other matters⚠1 that come in the Torah", "and the other narratives⚠1 that come in the Torah",
     he="הספירים",
     note=("1", "Printed הספירים (both scans), which is not a word; read הספורים, \"narratives\": what the Torah holds "
                "besides the commandments, statutes, judgments and teachings named before."))
# P90-16: רש"פ שם, after the reference to ל"ק כ"ב in the sentence before (p. 64)
edit(314, "(R. S. Pinsker, p. 5⚠1)", "(R. S. Pinsker, ibid.)", drop=("1",), he='רש"פ')
# ---- Part 91
# P91-6: צדייה = תכלית in Weiss's list of Karaite terms (p. 91, note 3)
edit(315, "known from the righteousness⚠1 of the Apostle", "known from the intent⚠1 of the Apostle", he="מצדיית",
     note=("1", "מצדיית, from צדייה, which Weiss's list of Karaite terms (p. 91, note 3: תכלית—צדייה) gives for "
                "תכלית, \"aim, purpose\". \"The Apostle\" is Moses in Karaite usage."))
# ---- Part 92
# P92-4: the verses with ורחץ בשרו במים (p. 79)
edit(317, 'and it is said there "and he shall bathe his flesh in water"⚠1', he="ורחץ בשרו",
     note=("1", "Both quotations as printed. ורחץ בשרו במים stands in Numbers 19:7–8 (the priest and the one who burns "
                "the red heifer, unclean until evening); Leviticus 15:13 (the *zav*) has ורחץ בשרו במים חיים; for the "
                "uncleanness of a corpse Numbers 19:19 has ורחץ במים (checked on the Sefaria text). Weiss does not say "
                "which verses R. Joseph ha-Ro'eh paired; no reference added."))
# P92-5: Adderet, ibid. (p. 79)
edit(317, "*Adderet*, section ⚠2, ch. 11", "*Adderet*, ibid.,⚠2 ch. 11", he="אדרת", newhe='אדרת שם פי"א',
     note=("2", "Daat is damaged after ש; RSL reads שם, \"ibid.\", that is, the same section (Women) as the *Gan Eden* "
                "reference before it."))
# ---- Part 94
DAN = "adapts ונצדק קדש of Daniel 8:14 (checked on the Sefaria text)"
edit(320, "and were held holy⚠1 by most of the Geonim", he="ונצדקו",
     note=("1", f"נצדקו קדש {DAN}; Weiss uses the phrase again on pp. 99 and 108, and יצדיקו קדש on p. 151. "
                "Rendered \"were held holy\"."))
# P94-6: תקף אמרתם, "the force of their saying"; שאמרו is third person (p. 93)
edit(320, '"You have indeed said⚠2, as they said, that it is permitted',
     '"The boldness of their word⚠2, that they said that it is permitted', he="תקף",
     note=("2", "תקף אמרתם, read תֹּקֶף אִמְרָתָם, \"the force [boldness] of their word\": the following שאמרו, \"that "
                "they said\", is in the third person, so the words are not addressed to \"you\". RSL reads תקף clearly "
                "(Daat unreadable under the show-through)."))
# ---- Part 95
edit(321, "(below, ch. 11⚠1)", he='לקמן פי"א',
     note=("1", "Printed פי\"א (both scans), but this passage is itself in chapter 11. Natronai's ruling is discussed "
                "again in ch. 12, p. 104, with the same words (לנדותו ולהבדילו מקהל ישראל); read פי\"ב."))
# ---- Part 96
# P96-10: במ"ע (p. 100, note 2)
edit(321, "cited in the journal⚠1 of R. A. Geiger", he='של רא"ג',
     note=("1", "Our file reads בט\"ע; the second letter is ט or מ in both scans. Weiss writes במ\"ע, \"journal\", for "
                "periodicals elsewhere in this volume (רא\"ג במ\"ע שלו, p. 43), so Geiger's journal is meant."))
# P96-4: ח"ג = Ḥemdah Genuzah, as throughout these pages (p. 106)
edit(323, "(*Ḥemdah Genuzah*⚠1 §50)", "(*Ḥemdah Genuzah* §50)", drop=("1",), he='ח"ג')
# P96-5: מנדינו (p. 107)
edit(323, "a fitting reply to those who slander our law⚠1 about lending",
     "a fitting reply to the slanderers who cast us out⚠1 about lending", he="מנדינו",
     note=("1", "מנדינו is clear in both scans. Read as \"those who cast us out\", the form of מנדיכם in Isaiah 66:5 "
                "(checked on the Sefaria text); the letters could also be מן דינו, \"from his ruling\"."))
# P96-6: Daniel 8:14 (p. 108)
edit(323, "it was held holy by all⚠1", he="נצדק",
     note=("1", f"So in both scans (RSL clear: ועל כן הלא לכל נצדק קדש). The phrase {DAN}, as on p. 91. Rendered "
                "\"held holy by all\"."))
# P96-16: the Epistle reads ונחית מיניה (p. 110, note 20)
edit(323, "and he went down⚠1 ..., and after that he reigned", "and he stepped down from it,⚠1 and after that he reigned",
     he="ונחית",
     note=("1", "Printed ונחית מנית (both scans). The Epistle of Rav Sherira Gaon reads ונחית מיניה, \"and he stepped "
                "down from it\" (checked on the Sefaria text); translated so."))
# ---- Part 99
# P99-12: Esther 8:3 (p. 136)
edit(329, "to remove the harm⚠1 of the deniers", "to remove the harm of the deniers [cf. Esther 8:3]", drop=("1",),
     he="רעת")
# P99-22: a nominal clause, הגזרה שבועה (p. 137, note 14)
edit(329, "he proves that the decreed oath⚠1 is from the Writings",
     "he proves from the Writings that a *gezerah* [decree] is an oath⚠1", he="שהגזרה",
     note=("1", "Read as a nominal clause, ש + הגזרה שבועה, \"that the *gezerah* is an oath\" (both scans print it "
                "so). What kind of *gezerah* the responsum treats is not checked here."))
# ---- Part 101
edit(331, "whose dawn⚠1 we would not know", he="שחרם",
     note=("1", "שחרם, literally \"their dawn\", echoes Isaiah 47:11, לא תדעי שחרה (checked on the Sefaria text), and "
                "goes with \"spreads light\" before it: matters whose sense lay in the dark. Rendered literally."))
edit(332, "who declare holy⚠1 every word", he="יצדיקו",
     note=("1", f"Printed so in both scans. יצדיקו קדש {DAN}, which Weiss uses on pp. 91, 99 and 108 (נצדקו קדש, "
                "נצדק קדש). Rendered \"declare holy\"."))
# ---- Part 102
# P102-4: לא נפונה כי, Weiss's idiom "we do not doubt that" (p. 168)
edit(334, "And we do not know⚠1 whether he also carried out his wish and fulfilled his word.",
     "And we do not doubt that he also carried out his wish and fulfilled his word.", drop=("1",), he="נפ")
# ---- Part 104
edit(336, "disputed the *She'iltot* and Rav Hai Gaon;⚠1", he='רה"ג',
     note=("1", "Read רה\"ג, Rav Hai Gaon (the second letter is worn in Daat). The Tur, Even ha-Ezer §34, quoting the "
                "Rosh, gives the dispute: R. Samuel ha-Nagid held that the blessing of betrothal does not need ten, "
                "Rav Hai that it does (checked on the Sefaria text)."))
edit(337, "*Kanta*, *kaḥla* and *kevara*⚠5", "*Kanta*, *kaḥla* [the udder] and *kevada* [the liver]⚠5", he="כנתא",
     newhe="כנתא כחלא וכבדא",
     note=("5", "RSL reads וכבדא clearly; in Daat the letter has lost its stem. כחלא, the udder, and כבדא, the liver, "
                "are treated together in Ḥullin 111a (checked on the Sefaria text). כנתא is left untranslated (cf. "
                "הדרא דכנתא, Ḥullin 48b, 113a)."))
edit(337, '"From Your place, our King" (Tur §221⚠2)', he='רכ"א',
     note=("2", "Printed so; the words \"From Your place, our King\" stand in Tur Oraḥ Ḥayyim §281, in the Kedushah of "
                "the Sabbath morning service (בקדושה של שחרית; the Tur cites Rav Natronai for the custom of the "
                "academies), not in §221 (blessings over rain); רכ\"א is a misprint for רפ\"א (checked on the Sefaria "
                "text)."))

for n in UNITS:
    (W / f"u{n}.json").write_text(json.dumps(D[n], ensure_ascii=False, indent=1), encoding="utf-8")
for s in STEMS:
    (HE / f"{s}.txt").write_text(H[s], encoding="utf-8")
print(f"saved {len(UNITS)} units, {len(STEMS)} Hebrew pages")
