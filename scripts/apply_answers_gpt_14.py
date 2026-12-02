"""Apply GPT's fourteenth answers (02-Dec-2026, data/work/gpt14-answers.md: 10 more of the questions of
QUESTIONS_FOR_MODELS_V5_FROM_PART_128.md, vol. 5, parts 128-141), after checking each one on the Daat scan (crops in
data/work/gpt14-crops/), Weiss's own text on other pages (pp. 139, 141-142, 207, 210, 227, 244) and the Sefaria texts
on disk (Genesis 26:26 with Onkelos and Rashi; and, fetched for this round into corpora/sefaria with gcloud: Ohr
Hashem and Sefer HaIkkarim (Jewish Thought/), Beit Yosef (Halakhah/)). Not on disk: Or ha-Shem, introduction
(he.wikisource; the Sefaria copy lacks the passage) and the Montefiore catalogue record of Joshua Lorki's letter.
The NLI pages for Kevod Elohim (P139-9) answered 403 and the Frankfurt PDF is over 10 MB: not checked.

One Hebrew page line changes, where the scan shows the page file is wrong:
  v5_11_22 (p. 219, n. 8): שבל"ם -> שבל"ס (the last letter is a closed samekh in the scan, 4x)
Kept as printed (noted): נגה (p. 205; clear in the scan), בבבותיהן (p. 205; the second letter is round and broken,
not a clear ב; not changed), פל"ט (p. 218; blurred), ואחות (p. 244; clear, no ז).

Reads the unit files and page files from data/work/gpt14-backup/ (copied there on the first run) and writes
data/work/uNNN.json, data/he/v5_11_22.txt and data/work/gpt14-result.tsv, so a second run gives the same result.

  py -3.13 -I scripts/apply_answers_gpt_14.py     (then w_assemble 5 check)"""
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
B = W / "gpt14-backup"
UNITS = [441, 442, 444, 445, 447, 448, 450]
PAGES = ["v5_11_22"]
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


def edit(n, find, repl=None, key=None, he=None, note=None, sethe=None):
    """In unit n: replace `find` by `repl` in the one item that contains it; assert note `key` has Hebrew `he`;
    set its note text (and its Hebrew, where the page line changes). Marks and numbers stay as they are."""
    r = item(D[n], find)
    assert r["en"].count(find) == 1, find
    assert he in r["notes"][key]["he"], (r["notes"][key]["he"], he)
    if repl is not None:
        r["en"] = r["en"].replace(find, repl)
    assert f"⚠{key}" in r["en"], (key, find)
    r["notes"][key]["note"] = note
    if sethe:
        r["notes"][key]["he"] = sethe
    print(f"u{n}: {(repl or find)[:90]}")


DISK = "(Sefaria text on disk)"

# P136-13: Joshua Lorki's letter to Pablo de Santa María (Solomon ha-Levi)
edit(441, "and to the sage R. Simeon⚠1 ha-Levi of Lorca.", key="1", he="שמעון הלוי הלורקי",
     note="Printed so (clear). The letter printed in Divrei Ḥakhamim is by Joshua Lorki (יהושע הלורקי), not "
          "'Simeon': the Montefiore collection catalogue (Hirschfeld ms. 301) has 'Letter from Joshua Lorki "
          "(Spain, ca. 1400) to the apostate Don Solomon ha-Levi (Pablo de Santa Maria)'. So 'ha-Levi' belongs to "
          "the addressee, Pablo. Weiss himself calls the later apostate Gerónimo 'יהושע הלורקי בשמו היהודי' (pp. "
          "207, 210). The English keeps Weiss's name.")
# P136-6: גבה בשכלו, as in Weiss ch. 14
edit(442, "in his intellect he shone⚠1 above", "in his intellect he towered⚠1 above", key="1", he="נגה בשכלו",
     note="Printed נגה ('shone'), clear in the scan (נ, then ג). Read גבה, 'towered': Weiss refers to ch. 14, and "
          "there (p. 141) writes 'אמרו עליו כי גבה בשכלו על כל הפהילוסופים בזמנו' (from R. Joseph Jabez, Or "
          "ha-Ḥayyim ch. 12), and on p. 142 again 'אשר גבה בשכלו על הפהילוסופים'. The Hebrew page keeps the "
          "misprint.")
# P136-7: בסבותיהן (Crescas, introduction to Or ha-Shem)
edit(442, "the commandments of the Torah in their sections⚠2 according to",
     "the commandments of the Torah with their reasons⚠2 according to", key="2", he="בבבותיהן",
     note="Page file בבבותיהן; in the scan the second letter is round and broken (not a clear ב). Read "
          "בסבותיהן, 'with their reasons': Crescas, introduction to Or ha-Shem (he.wikisource), 'כשיחובר חיבור "
          "כולל מצוות התורה בסיבותיהן, לפי חומר נושאן, ובציור גדריהן וכלליהן'; Weiss himself on p. 139 has "
          "'בסבותיהם לפי חומר נושאם ובציור גדריהם וכלליהם', and on this page Crescas faults Maimonides for not "
          "noting 'סבות הדברים'. The Hebrew page line is kept as in the page file.")
# P137-3: Ikkarim I.1 and I.4
edit(444, "(ch. 1, ch. 4⚠1)", "([Treatise I,] ch. 1, ch. 4⚠1)", key="1", he='פ"א פ"ד',
     note="Printed so, with no treatise number: Sefer ha-Ikkarim, Treatise I, chs. 1 and 4 " + DISK + ". I.1: "
          "'אין ביאת המשיח עקר לתורת משה ... כי כבר יצוייר מציאותה זולתו. ואמנם הוא עקר פרטי לדת הנוצרים שלא "
          "יצוייר מציאותה זולתו'; I.4: 'כי גם הנוצרים עושים ממנו עקר ... והוא עקר פרטי להם שלא יצוייר מציאות דתם "
          "זולתו'. Weiss says Albo 'hints' (רומז), but Albo names the Christians in both places.")
# P137-9: Ikkarim IV.29
edit(445, "in IV, ch. 39⚠2,", "in IV, ch. 29⚠2,", key="2", he='פל"ט',
     note="The second letter is blurred in the print (the page file has ל, ch. 39). Read כ, ch. 29: Sefer "
          "ha-Ikkarim IV.29 " + DISK + " has the passage Weiss describes, 'ומכאן יצא לחכמי הקבלה דעת הגלגול', "
          "and it ends 'והשם יודע', as Weiss quotes.")
# P137-10: שבל"ס = שבלי ספק (Hebrew page line corrected)
edit(445, "since⚠1 the later pilpulists", "for doubtless⚠1 the later pilpulists", key="1", he='שבל"ם',
     sethe='שבל"ס',
     note="Page file had שבל\"ם; the scan (4x) shows a closed samekh: שבל\"ס = שבלי ספק, 'for doubtless'. Weiss "
          "uses בל\"ס so elsewhere (p. 244, 'והוא בל\"ס אותו ר\"פ'). Hebrew page line corrected.")
# P138-9: note 13 -> note 6
edit(447, "in note 13⚠1)", key="1", he="בהערה 13",
     note="Printed 13 (clear), a misprint: the notes of this chapter run only to 10. Pollak's biography of R. "
          "Isaac Arama, at the beginning of his commentary on the Akedah (Mekor Ḥayyim), is cited in note 6 (p. "
          "227: 'בתחלת חבורו כתב גם תולדות הרב בעל עקדה'). The English keeps Weiss's number.")
# P139-9: Kevod Elohim, date
edit(448, "in the year (5)365 [1605 CE]⚠1.", key="1", he='שס"ה',
     note="Printed so (שס\"ה = 1605). GPT reports that the NLI catalogue and a Frankfurt collection catalogue date "
          "Kevod Elohim, Constantinople, (5)345 [1585]; not checked here (the NLI pages refused the request).")
# P139-10: R. Joseph Taitatzak (Beit Yosef YD 64)
edit(448, "the Rav R. Joseph of Maitatzk⚠1 testified", "the Rav R. Joseph Taitatzak⚠1 testified", key="1",
     he="מאיטאצק",
     note="Printed מאיטאצק (clear). Weiss's source, Beit Yosef, Yoreh De'ah 64 " + DISK + ", has 'ושמעתי בשם "
          "הרב מהר\"ר יוסף טאיצ\"ק נר\"ו שזהו החלב שהיו נוהגין בו היתר בני ארגו\"ן עד שבא הרב הגדול מהר\"ר יצחק "
          "ליאון ז\"ל וחלק עליהם ואסרו להם': R. Joseph Taitatzak. Note that the Beit Yosef there names R. Isaac "
          "Leon, not R. Isaac Canpanton, as the one who forbade it.")
# P140-26: ואחות מרעהו ~ ואחזת מרעהו (Genesis 26:26)
edit(450, "and the brotherhood⚠3 of his companion R. David Sprintz",
     "and of the circle of his friends [cf. Genesis 26:26]⚠3 R. David Sprintz", key="3", he="ואחות מרעהו",
     note="Printed ואחות (clear in the scan; no ז). Probably for ואחזת מרעהו, Genesis 26:26 " + DISK + ", which "
          "Onkelos renders וסיעת מרחמוהי and Rashi 'סיעת מאוהביו', 'a company of his friends' (Rashi also gives "
          "Ahuzzath as a personal name). The Hebrew page keeps ואחות.")

for n in UNITS:
    (W / f"u{n}.json").write_text(json.dumps(D[n], ensure_ascii=False, indent=1), encoding="utf-8")
print(f"saved {len(UNITS)} units")

# ---- Hebrew page lines (scan)
FIX = {"v5_11_22": ('להתקיים שבל"ם המפלפלים', 'להתקיים שבל"ס המפלפלים')}
for s, (a, b) in FIX.items():
    t = (B / "he" / f"{s}.txt").read_text(encoding="utf-8")
    assert t.count(a) == 1, (s, a)
    (HE / f"{s}.txt").write_text(t.replace(a, b), encoding="utf-8")
    print(f"{s}: {a} -> {b}")

# ---- result table
A, P, N = "applied", "in part", "not applied"
RES = {
    "P136-6": (A, "u442: 'he towered' (was 'shone'); note; Hebrew page kept נגה (misprint)",
               "Weiss pp. 141-142 (ch. 14): כי גבה בשכלו על כל הפהילוסופים בזמנו; אשר גבה בשכלו; scan 4x: נגה printed"),
    "P136-7": (A, "u442: 'with their reasons' (was 'in their sections'); note; Hebrew page kept",
               "Or ha-Shem introduction (he.wikisource): חיבור כולל מצוות התורה בסיבותיהן, לפי חומר נושאן; Weiss p. "
               "139: בסבותיהם לפי חומר נושאם; scan 8x: second letter round and broken"),
    "P136-13": (P, "u441: note only (Joshua Lorki to Solomon ha-Levi = Pablo); English keeps 'Simeon'",
                "Montefiore catalogue (Hirschfeld ms. 301): Letter from Joshua Lorki ... to the apostate Don Solomon "
                "ha-Levi (Pablo de Santa Maria); folio numbers not seen; Weiss pp. 207, 210 יהושע הלורקי"),
    "P137-3": (A, "u444: '([Treatise I,] ch. 1, ch. 4)'; note quotes I.1 and I.4; Albo names Christians",
               "Sefer ha-Ikkarim I.1 and I.4 (Sefaria, fetched to disk): עקר פרטי לדת הנוצרים / עקר פרטי להם"),
    "P137-9": (A, "u445: 'IV, ch. 29' (was 39); note; Hebrew page kept (blurred letter)",
               "Sefer ha-Ikkarim IV.29 (on disk): ומכאן יצא לחכמי הקבלה דעת הגלגול ... והשם יודע"),
    "P137-10": (A, "u445: 'for doubtless' (was 'since'); note; v5_11_22 Hebrew שבל\"ם -> שבל\"ס",
                "scan 4x: closed samekh; Weiss p. 244 והוא בל\"ס"),
    "P138-9": (A, "u447: note only (read note 6, p. 227); English keeps 'note 13'",
               "ch. 20 notes run 1-10 (pp. 222-231); p. 227 n. 6: תולדות הרב בעל עקדה (Pollak)"),
    "P139-9": (P, "u448: note hedged ('GPT reports ...; not checked'); English keeps 1605",
               "NLI pages 403; Frankfurt PDF over 10 MB; not checked"),
    "P139-10": (A, "u448: 'R. Joseph Taitatzak' (was 'of Maitatzk'); note: BY names R. Isaac Leon",
                "Beit Yosef YD 64 (Sefaria, fetched to disk): מהר\"ר יוסף טאיצ\"ק ... בני ארגו\"ן ... מהר\"ר יצחק ליאון"),
    "P140-26": (P, "u450: 'and of the circle of his friends [cf. Genesis 26:26]' (was 'the brotherhood of his "
                   "companion'); Hebrew page kept ואחות",
                "scan 8x: ואחות, no ז (GPT's ואחוזת not in the print); Genesis 26:26, Onkelos, Rashi (on disk) סיעת "
                "מאוהביו"),
}
q = (ROOT / "QUESTIONS_FOR_MODELS_V5_FROM_PART_128.md").read_text(encoding="utf-8")
heb = dict(re.findall(r"\n#### (P\d+-\d+)[^\n]*\n\n- \*\*Hebrew:\*\* ([^\n]*)", q))
assert set(RES) <= set(heb), set(RES) - set(heb)
with open(W / "gpt14-result.tsv", "w", encoding="utf-8-sig", newline="") as f:
    w = csv.writer(f, delimiter="\t", lineterminator="\n")
    w.writerow(["id", "hebrew", "status", "evidence", "what_changed"])
    for i in RES:
        w.writerow([i, heb[i], RES[i][0], RES[i][2], RES[i][1]])
c = {s: sum(1 for v in RES.values() if v[0] == s) for s in (A, P, N)}
print("result:", c)
