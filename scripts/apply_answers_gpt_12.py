"""Apply GPT's twelfth answers (02-Dec-2026, data/work/gpt12-answers.md: 12 of the 120 questions of
QUESTIONS_FOR_MODELS_V5_FROM_PART_128.md, vol. 5, parts 128-141), after checking each one on the Daat scan (crops in
data/work/gpt12-crops/), Weiss's own other pages (pp. 21, 103, 156) and the Sefaria texts on disk (Esther, Isaiah, Job;
Kiddushin; Tur; and, fetched for this round into corpora/sefaria with gcloud: Prisha on the Tur
(Halakhah/Prisha.json), Teshuvot ha-Rivash and Teshuvot Maharil (Responsa/)).

Three Hebrew page lines change, where the scan shows the page file is wrong:
  v5_07_02 (p. 107, n. 1): תרל"א -> תרכ"א (no ascender: כ, as Weiss on pp. 21 and 103)
  v5_07_13 (p. 118, n. 4): תכ"י -> הכ"י (no foot of ת; the same form as ה in הטורים, הו"ל on the line)
  v5_13_02 (p. 240, n. 2): רודף -> דודך (final ך in the scan; Maharil §40 signs דודך הקטן יעקב הלוי)

Reads the unit files and page files from data/work/gpt12-backup/ (copied there on the first run) and writes
data/work/uNNN.json, data/he/*.txt and data/work/gpt12-result.tsv, so a second run gives the same result.

  py -3.13 -I scripts/apply_answers_gpt_12.py     (then w_assemble 5 check)"""
import csv
import json
import re
import shutil
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parents[1]
W = ROOT / "data" / "work"
HE = ROOT / "data" / "he"
B = W / "gpt12-backup"
UNITS = [423, 425, 427, 428, 430, 432, 449, 451]
PAGES = ["v5_07_02", "v5_07_13", "v5_13_02"]
(B / "he").mkdir(parents=True, exist_ok=True)
for n in UNITS:
    if not (B / f"u{n}.json").exists():
        shutil.copy2(W / f"u{n}.json", B / f"u{n}.json")
for s in PAGES:
    if not (B / "he" / f"{s}.txt").exists():
        shutil.copy2(HE / f"{s}.txt", B / "he" / f"{s}.txt")
D = {n: json.loads((B / f"u{n}.json").read_text(encoding="utf-8")) for n in UNITS}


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


def edit(n, find, repl=None, notes=(), he=None, newhe=None, sethe=None):
    """In unit n: replace `find` by `repl` in the one item that contains it; set note texts (notes=((k, text), ...);
    a key not yet in the item adds a note with Hebrew `newhe`); `he` asserts the Hebrew of the first existing note;
    `sethe` replaces that note's Hebrew (where the page line changes); renumber."""
    r = item(D[n], find)
    assert r["en"].count(find) == 1, find
    keys = [k for k, _ in notes if k in r["notes"]]
    if he:
        assert he in r["notes"][keys[0]]["he"], (r["notes"][keys[0]]["he"], he)
    if repl is not None:
        r["en"] = r["en"].replace(find, repl)
    for k, _ in notes:
        assert f"⚠{k}" in r["en"], (k, find)
    for k, text in notes:
        if k not in r["notes"]:
            r["notes"][k] = {"he": newhe, "note": text}
        else:
            r["notes"][k]["note"] = text
    if sethe:
        r["notes"][keys[0]]["he"] = sethe
    renumber(r)
    print(f"u{n}: {(repl or find)[:90]}")


DISK = "(Sefaria text on disk)"

# ---- Part 128
# P128-9: ד"ה / ר"ה; the note opens מאגרת ר' הלל and tells Solomon's mission from it. The small type does not part
# ד and ר clearly (the crop leans to ר), so the page file keeps ד"ה and the English follows the sense.
edit(423, "And according to the account of *D. H.*⚠3 he went", "And according to R. Hillel's account⚠3 he went",
     he='ספור ד"ה',
     notes=(("3", "Page file ד\"ה; in the scan the first letter may be ר (ד and ר are hard to part in this small "
                  "type). Read ר\"ה, R. Hillel: the note opens with his letter (מאגרת ר' הלל הנ\"ל) and tells "
                  "Solomon's mission from it; no chronicle (דברי הימים) is named."),))
# P128-10: the scan has תרכ"א, as Weiss gives this book on pp. 21 and 103
edit(423, "printed in Leipzig (5)631 [1871]⚠4.", "printed in Leipzig (5)621 [1861]⚠4.", he='תרל"א',
     sethe='הנדפס בליפסיא תרכ"א',
     notes=(("4", "Printed תרכ\"א (scan; the page file had תרל\"א), the year Weiss gives this book also on p. 21 "
                  "(לפסיא תרכ\"א) and p. 103 (ליפסיא תרכ\"א). The Iggerot Kena'ot on disk (Sefaria, Iggerot "
                  "HaRambam) are from Kovetz Teshuvot ha-Rambam, Leipzig 1859 (תרי\"ט), so (5)621 [1861] is not "
                  "its title year. GPT reports (from T. R. Marvin's dissertation) that the letters on Solomon "
                  "Petit are at fol. 23a ff. of that edition; not checked."),))

# ---- Part 129
# P129-14: merge with the refcheck note of today (§67); Perishah explains (50)89
edit(425, "in Ḥoshen Mishpat §87⚠1 that", he='פ"ז',
     notes=(("1", "Printed פ\"ז (clear). The passage on the year of release (according to Ri in (50)88, according "
                  "to Rashi in (50)89) stands in Tur Ḥoshen Mishpat §67 (Sefaria text on disk), not in §87; פ\"ז is "
                  "a misprint for ס\"ז. The date (50)89 for Rashi is kept: it is what the Tur text on disk prints; "
                  "Perishah on §67 (Sefaria text on disk) reads 'לרש\"י בשנת פ\"ז' and says some printings have "
                  "פ\"ט here and in Yoreh De'ah §331, a misprint. Weiss follows those printings."),))
# P129-16: both occurrences are right
edit(425, "and the beginning of Oraḥ Ḥayyim⚠1 and the beginning", he='או"ח',
     notes=(("1", "Printed so (clear), and right: most of Oraḥ Ḥayyim from the first commentator (Aboab), the "
                  "beginning of Oraḥ Ḥayyim and of Yoreh De'ah from the second (ibn Ḥabib); the two commentaries "
                  "overlapped. Kept."),))
# P129-17: הכ"י, 'the manuscript'
edit(425, "in *Beit Talmud*, year 4, [p.] 430⚠1; the copy from which he copied it",
     "in *Beit Talmud*, year 4; the manuscript⚠1 from which he copied it", he='תכ"י', sethe='שנת ד\' הכ"י',
     notes=(("1", "Printed הכ\"י (the page file had תכ\"י): in the enlarged scan the first letter has no foot of ת "
                  "and has the form of ה in הטורים and הו\"ל on the same line. הכ\"י = 'the manuscript', subject of "
                  "אשר ממנו העתיק מלא טעיות; there is no page number."),))
# P129-24: the note ends so
edit(427, "and still, perhaps⚠3.", "yet it remains only a possibility⚠3.", he="אולי",
     notes=(("3", "Printed ועדיין אולי. (full stop): nothing is lost; Weiss's reservation on Zunz's attribution, "
                  "'and it is still [only] a perhaps'."),))

# ---- Parts 130-132
# P130-1: עם הספר from Esther 9:25
edit(427, "And so he says on the book⚠1:", "And thus he wrote [cf. Esther 9:25]⚠1:", he="עם הספר",
     notes=(("1", "Printed עם הספר (clear), kept: the phrase of Esther 9:25, אמר עם הספר, 'he commanded by letter' "
                  f"{DISK}, used for a written statement. The quotation is from the Maggid Mishneh's introduction "
                  "to the Book of Seasons."),))
# P130-12: הכ"ם = הריני כפרת משכבו
edit(428, "the Ran with the addition “of blessed memory”⚠2;",
     "the Ran with the addition “of blessed memory, may I be an atonement for his resting place”⚠2;", he='הכ"ם',
     notes=(("2", "Printed ז\"ל הכ\"ם (scan). הכ\"ם = הריני כפרת משכבו, the formula used within twelve months of "
                  f"a father's death (Kiddushin 31b, {DISK}); hence Atlas's inference that the Ran had died "
                  "shortly before."),))
# P131-7: Rivash §101
edit(430, "than to justify him⚠2,", "than to vindicate him [cf. Isaiah 53:10; Job 33:32]⚠2,", he="דכאו",
     notes=(("2", "Rivash, Responsa §101 (Teshuvot ha-Rivash, Sefaria text on disk): 'יותר הייתי חפץ דכאו מאשר "
                  "חפצתי צדקו', joining Isaiah 53:10 (חפץ דכאו) and Job 33:32 (חפצתי צדקך) "
                  f"{DISK}."),))
# P132-14: רבו from ריב
edit(432, "both lived and worked, and both served as rabbis⚠4, in Valencia",
     "both lived and worked, and also quarrelled [with each other]⚠4 in Valencia", he="רבו",
     notes=(("4", "Read רָבוּ (from ריב), 'quarrelled': on p. 156 Weiss speaks of R. Ḥasdai's quarrels (ריבותיו) "
                  "with R. Amram and of Rivash's rebuke (§445). 'Served as rabbis' or 'grew great' is possible but "
                  "fits the context less well."),))

# ---- Parts 140-141
# P140-14: Maharil §40 is signed דודך הקטן יעקב הלוי
edit(449, "and it is signed: “the little one who pursues, Jacob ha-Levi.”",
     "and it is signed: “your uncle, the little one, Jacob ha-Levi⚠2.”", newhe="וחותם דודך הקטן יעקב הלוי",
     notes=(("1", "The Hebrew naturally reads 'his uncle Mahari\"g raised the difficulty to him', which is how "
                  "Güdemann read it; Weiss reverses it on the evidence of responsum §40, signed by Jacob ha-Levi "
                  "(Maharil) as 'your uncle', so Maharil was the uncle and Mahari\"g the nephew."),
            ("2", "Page file רודף; the scan has a final ך (רודך or דודך: ר and ד are hard to part in this type). "
                  "Teshuvot Maharil §40 (Sefaria text on disk), on the Ḥanukkah lamp, ends 'דודך הקטן יעקב הלוי "
                  "תלמיד'. Read דודך."),))
# P141-3: drop '[setting]'
edit(451, "until Mahari'a, [setting] his transgression before him⚠1, answers saying:",
     "until Mahari'a confronted him with his transgression to his face⚠1, answering:", he="פשעו",
     notes=(("1", "Printed so (clear). פשעו בפניו: Isserlein put the man's transgression to his face, i.e. rebuked "
                  "him; the words that follow open with הרפה ידך 'withdraw your hand'."),))

for n in UNITS:
    (W / f"u{n}.json").write_text(json.dumps(D[n], ensure_ascii=False, indent=1), encoding="utf-8")
print(f"saved {len(UNITS)} units")

# ---- Hebrew page lines (scan)
FIX = {"v5_07_02": ('בס\' אגרות קנאות הנדפס בליפסיא תרל"א.', 'בס\' אגרות קנאות הנדפס בליפסיא תרכ"א.'),
       "v5_07_13": ('תלמוד שנת ד\' תכ"י אשר', 'תלמוד שנת ד\' הכ"י אשר'),
       "v5_13_02": ("רודף הקטן יעקב הלוי.", "דודך הקטן יעקב הלוי.")}
for s, (a, b) in FIX.items():
    t = (B / "he" / f"{s}.txt").read_text(encoding="utf-8")
    assert t.count(a) == 1, (s, a)
    (HE / f"{s}.txt").write_text(t.replace(a, b), encoding="utf-8")
    print(f"{s}: {a} -> {b}")

# ---- result table
A, P, N = "applied", "in part", "not"
RES = {
    "P128-9": (P, "u423: 'according to R. Hillel's account'; note: read ר\"ה (Hebrew page kept ד\"ה)",
               "Note opens מאגרת ר' הלל (v5_07_02); scan: ד/ר not clear in the small type, leans to ר"),
    "P128-10": (P, "v5_07_02 Hebrew תרל\"א -> תרכ\"א; u423: Leipzig (5)621 [1861]; note: 1859 edition, GPT's fol. 23a "
                   "not checked", "Scan: תרכ\"א clear (GPT and we had read תרל\"א); Weiss pp. 21, 103 (v5_03_02, "
                   "v5_06_19) also תרכ\"א; Iggerot Kena'ot on disk: Leipzig 1859. Marvin not opened"),
    "P129-14": (P, "u425: note (refcheck §67 kept) adds Perishah on (50)89 vs (50)87; English kept",
                "Prisha on Tur ḤM 67 (fetched to corpora): לרש\"י בשנת פ\"ז ... במקצת ספרים ... פ\"ט כי ט\"ס; Tur on "
                "disk prints פ\"ט"),
    "P129-16": (A, "u425: note: both Oraḥ Ḥayyim right (misprint suggestion removed)", "Scan and syntax: רוב או\"ח מן "
                "הראשון vs תחלת או\"ח ... מן השני"),
    "P129-17": (A, "v5_07_13 Hebrew תכ\"י -> הכ\"י; u425: 'year 4; the manuscript from which'; '[p.] 430' removed",
                "Scan 8x: no foot of ת; same form as ה in הטורים/הו\"ל on the line; sense: הכ\"י אשר ממנו העתיק מלא "
                "טעיות"),
    "P129-24": (A, "u427: 'yet it remains only a possibility'; note: nothing lost", "Page file and print: ועדיין אולי. "
                "with full stop"),
    "P130-1": (A, "u427: 'And thus he wrote [cf. Esther 9:25]'; note: עם kept", "Esther 9:25 אמר עם הספר (on disk); "
               "print עם הספר"),
    "P130-12": (A, "u428: 'of blessed memory, may I be an atonement for his resting place'; note", "Scan: ז\"ל הכ\"ם; "
                "Kiddushin 31b (on disk): הריני כפרת משכבו ... תוך שנים עשר חדש"),
    "P131-7": (A, "u430: 'vindicate him [cf. Isaiah 53:10; Job 33:32]'; note: source found", "Teshuvot ha-Rivash §101 "
               "(fetched to corpora): יותר הייתי חפץ דכאו מאשר חפצתי צדקו; Isaiah 53:10, Job 33:32 on disk"),
    "P132-14": (A, "u432: 'and also quarrelled [with each other] in Valencia'; note", "p. 156 (v5_09_07): ריבותיו עם "
                "החכם ר\"ע, Rivash §445 rebuke"),
    "P140-14": (A, "v5_13_02 Hebrew רודף -> דודך; u449: 'your uncle, the little one, Jacob ha-Levi' + new note; note 1 "
                "rewritten", "Scan: final ך; Teshuvot Maharil §40 (fetched to corpora), Ḥanukkah lamp, ends דודך הקטן "
                "יעקב הלוי תלמיד"),
    "P141-3": (A, "u451: 'confronted him with his transgression to his face, answering'; '[setting]' removed",
               "v5_13_13: פשעו בפניו יענה לאמר: הרפה ידך"),
}
q = (ROOT / "QUESTIONS_FOR_MODELS_V5_FROM_PART_128.md").read_text(encoding="utf-8")
heb = dict(re.findall(r"\n#### (P\d+-\d+)[^\n]*\n\n- \*\*Hebrew:\*\* ([^\n]*)", q))
assert set(RES) <= set(heb), set(RES) - set(heb)
with open(W / "gpt12-result.tsv", "w", encoding="utf-8-sig", newline="") as f:
    w = csv.writer(f, delimiter="\t", lineterminator="\n")
    w.writerow(["id", "hebrew", "status", "what_changed", "evidence"])
    for i in RES:
        w.writerow([i, heb[i], *RES[i]])
c = {s: sum(1 for v in RES.values() if v[0] == s) for s in (A, P, N)}
print("result:", c)
