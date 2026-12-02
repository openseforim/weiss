"""Apply GPT's thirteenth answers (02-Dec-2026, data/work/gpt13-answers.md: 7 more of the questions of
QUESTIONS_FOR_MODELS_V5_FROM_PART_128.md, vol. 5, parts 128-141), after checking each one on the Daat scan (crops in
data/work/gpt13-crops/), Weiss's own text on the page and the texts on disk (Psalms, Esther, 1 Chronicles, Daniel;
Teshuvot ha-Rivash; Ketubot with Rashi; Mishnah Ḥullin), and, not on disk: Maggid Mesharim, Vayakhel (he.wikisource)
and the introduction to Sha'arei Dura (asif.co.il PDF, p. 33, n. 109).

GPT's remark on P128-10 is not used (settled in round 12 as תרכ"א).
No Hebrew page line changes: the scan does not show a page file wrong (P129-19: the first letter of כמירי is broken;
the page file keeps it, the English follows Maggid Mesharim).

Reads the unit files from data/work/gpt13-backup/ (copied there on the first run) and writes data/work/uNNN.json and
data/work/gpt13-result.tsv, so a second run gives the same result.

  py -3.13 -I scripts/apply_answers_gpt_13.py     (then w_assemble 5 check)"""
import csv
import json
import re
import shutil
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parents[1]
W = ROOT / "data" / "work"
B = W / "gpt13-backup"
UNITS = [425, 433, 435, 442, 449, 450]
B.mkdir(parents=True, exist_ok=True)
for n in UNITS:
    if not (B / f"u{n}.json").exists():
        shutil.copy2(W / f"u{n}.json", B / f"u{n}.json")
D = {n: json.loads((B / f"u{n}.json").read_text(encoding="utf-8")) for n in UNITS}


def item(d, text):
    hits = [r for r in d["rows"] + d["footnotes"] if text in r["en"]]
    assert len(hits) == 1, (text, len(hits))
    return hits[0]


def edit(n, find, repl=None, key=None, he=None, note=None):
    """In unit n: replace `find` by `repl` in the one item that contains it; assert note `key` has Hebrew `he`;
    set its note text. Marks and numbers stay as they are (no note is added or removed)."""
    r = item(D[n], find)
    assert r["en"].count(find) == 1, find
    assert he in r["notes"][key]["he"], (r["notes"][key]["he"], he)
    if repl is not None:
        r["en"] = r["en"].replace(find, repl)
    assert f"⚠{key}" in r["en"], (key, find)
    r["notes"][key]["note"] = note
    print(f"u{n}: {(repl or find)[:90]}")


DISK = "(Sefaria text on disk)"

# P129-19: Maggid Mesharim, Vayakhel: 'וקרינא ליה ירוחם טמירי דאיהו טמיר בגנתא דעדן'
edit(425, 'he called him "Yeruḥam כמירי"⚠1.', 'he [the maggid] called him "Yeruḥam the Hidden"⚠1.',
     key="1", he="כמירי",
     note="Page file כמירי; in the scan the first letter is small and broken (not a clear כ). Read טמירי, 'the "
          "Hidden': Maggid Mesharim, Vayakhel (he.wikisource), 'וקרינא ליה ירוחם טמירי דאיהו טמיר בגנתא דעדן' "
          "('I call him Yeruḥam the Hidden, for he is hidden in the Garden of Eden'), and twice more 'ירוחם "
          "טמירי' in the same section. The Hebrew page line is kept as printed.")
# P132-20: Rivash §187
edit(433, "and to you how precious are thoughts⚠2 [cf. Psalms 139:17]", key="2", he="רעים",
     note="The first letter of רעים is unclear in the print (looks like ה). Read רעים: the quotation is from Rivash, "
          "Responsa §187 (Teshuvot ha-Rivash, Sefaria text on disk), 'ולך נתכנו מחשבות השכל ולך מה יקרו רעים "
          "לבאר תעלומות'. It adapts Psalms 139:17, 'ולי מה יקרו רעיך' " + DISK + ".")
# P133-7: כ"ה = כל הבשר (Ḥullin ch. 8)
edit(435, "(Ḥullin, ch. 25⚠1)", "(Ḥullin, ch. *Kol ha-Basar*⚠1)", key="1", he='כ"ה',
     note="Printed פ' כ\"ה = פרק כל הבשר, the eighth chapter of Ḥullin (Mishnah Ḥullin 8:1 opens כל הבשר, " + DISK
          + "); Ḥullin has twelve chapters, so not 'chapter 25'. The introduction to Sha'arei Dura (asif.co.il "
          "edition, PDF p. 33, n. 109) cites Agudah, Ḥullin ch. 8, item 120 (קכ'): 'ושמעתי משם מורינו הרב רבינו "
          "יצחק מדורא', on liver left in salt. (GPT gave item 102; the PDF has 120.) The Agudah itself not checked.")
# P136-5: עם הספר, as at P130-1 (Esther 9:25)
edit(442, "And he said in the book⚠1 that", "And he wrote [cf. Esther 9:25]⚠1 that", key="1", he="עם הספר",
     note="The middle letter of הספר is broken in the print (הס?ר); read הספר. אמר עם הספר is the phrase of "
          "Esther 9:25 " + DISK + ", used for a written statement, as Weiss uses it on p. 130 (part 130). Not 'at "
          "the close of the book': for that Weiss writes בסוף הספר (same page, line 41).")
# P140-4: מבין עם תלמיד, 1 Chronicles 25:8
edit(449, "by every discerning one together with a student⚠3,",
     "by expert and student alike [cf. 1 Chronicles 25:8]⚠3,", key="3", he="מבין עם תלמיד",
     note="Printed so. מבין עם תלמיד is from 1 Chronicles 25:8, 'כקטן כגדול מבין עם תלמיד' " + DISK + ": the "
          "skilled and the learner alike.")
# P140-17: קודם = לפני, Weiss's own explanation
edit(449, "and so I argued⚠1 *kodem* Maharash", key="1", he="דנתי",
     note="The verb is unclear in the print; read דנתי, 'I argued' (perhaps only 'I discussed [the matter]'; the "
          "passage in Maharil's Minhagim not checked). קודם = לפני, 'before, in the presence of': Weiss says so in "
          "this note and compares Aramaic קדם מלכא, 'before the king' (Daniel 2:11 and elsewhere, " + DISK + ").")
# P140-7: פרווהא = פרוודהא, Ketubot 54a with Rashi
edit(450, "to the land of the Neckar and to all the province⚠2 to examine",
     "to the land of the Neckar and to all its surrounding towns⚠2 to examine", key="2", he="פרווהא",
     note="Printed פרווהא (clear) = Aramaic פרוודהא: Ketubot 54a, 'בבל וכל פרוודהא ... נהרדעא וכל פרוודהא', and "
          "Rashi there, 'פרוודהא - כרכים הסמוכים לה' (Sefaria texts on disk): the towns around a city.")

for n in UNITS:
    (W / f"u{n}.json").write_text(json.dumps(D[n], ensure_ascii=False, indent=1), encoding="utf-8")
print(f"saved {len(UNITS)} units")

# ---- result table
A, P, N = "applied", "in part", "not applied"
RES = {
    "P129-19": (A, "u425: 'he [the maggid] called him \"Yeruḥam the Hidden\"'; note; Hebrew page kept כמירי",
                "Maggid Mesharim, Vayakhel (he.wikisource): וקרינא ליה ירוחם טמירי דאיהו טמיר בגנתא דעדן (3 times "
                "ירוחם טמירי); scan 4x: first letter broken, not a clear כ"),
    "P132-20": (A, "u433: note only (source Rivash §187; adaptation of Ps 139:17); English kept",
                "Teshuvot ha-Rivash §187 (on disk): ולך מה יקרו רעים לבאר תעלומות; Psalms 139:17 (on disk) ולי מה "
                "יקרו רעיך"),
    "P133-7": (P, "u435: '(Ḥullin, ch. *Kol ha-Basar*)'; note gives Agudah item 120, not GPT's 102",
               "Mishnah Ḥullin 8:1 (on disk) כל הבשר; Sha'arei Dura introduction PDF p. 33 n. 109: אגודה, חולין פרק "
               "ח' אות קכ' ושמעתי משם ... רבינו יצחק מדורא. Agudah itself not opened"),
    "P136-5": (P, "u442: 'And he wrote [cf. Esther 9:25]' (as P130-1); 'at the close of the book' removed; not "
                  "'acknowledged' (that is ומודה בפיו, next sentence)",
               "Esther 9:25 (on disk) אמר עם הספר; v5_11_07 line 41 בסוף הספר; line 18 ומודה בפיו"),
    "P140-4": (A, "u449: 'by expert and student alike [cf. 1 Chronicles 25:8]'; note",
               "1 Chronicles 25:8 (on disk) כקטן כגדול מבין עם תלמיד"),
    "P140-7": (A, "u450: 'and to all its surrounding towns'; note (פרובינצא removed)",
               "Ketubot 54a (on disk) בבל וכל פרוודהא; Rashi on Ketubot (on disk) כרכים הסמוכים לה"),
    "P140-17": (P, "u449: note only (קודם = לפני, Weiss's own קדם מלכא); 'argued' kept, 'discussed' as option",
                "Weiss's n. 4 (v5_13_03, scan): והחליף לפני בקודם ... קדם מלכא כמו לפני המלך; Daniel 2:11 (on disk) "
                "קדם מלכא; Maharil's Minhagim not checked"),
}
q = (ROOT / "QUESTIONS_FOR_MODELS_V5_FROM_PART_128.md").read_text(encoding="utf-8")
heb = dict(re.findall(r"\n#### (P\d+-\d+)[^\n]*\n\n- \*\*Hebrew:\*\* ([^\n]*)", q))
assert set(RES) <= set(heb), set(RES) - set(heb)
with open(W / "gpt13-result.tsv", "w", encoding="utf-8-sig", newline="") as f:
    w = csv.writer(f, delimiter="\t", lineterminator="\n")
    w.writerow(["id", "hebrew", "status", "evidence", "what_changed"])
    for i in RES:
        w.writerow([i, heb[i], RES[i][0], RES[i][2], RES[i][1]])
c = {s: sum(1 for v in RES.values() if v[0] == s) for s in (A, P, N)}
print("result:", c)
