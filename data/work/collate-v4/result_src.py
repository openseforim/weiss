import sys, csv
sys.stdout.reconfigure(encoding="utf-8")
from pathlib import Path
D = Path(r"C:\Users\ezrab\Ezra Brandt\Claude\judaica\weiss-dor-dor\data\work\collate-v4")
rows = list(csv.DictReader(open(D / "list.tsv", encoding="utf-8"), delimiter="\t"))
dec = {
 0: ("a", 'וה"נ', "⚠ removed"),
 1: ("a", "בני'", "RSL clear; note rewritten (abbreviation rendered by sense)"),
 2: ("b", 'ה"ח', "RSL also unclear (ה/ח)"),
 3: ("a", "הטעות", "⚠ removed"),
 4: ("a", "שרבן", "RSL also reads שרבן; sense note kept"),
 5: ("a", "וחלף", "Hebrew והחליף corrected to וחלף; English unchanged; ⚠ removed"),
 6: ("a", "ברכיה", "⚠ removed"),
 7: ("c", "ש\"ה סי' ל\"ט)", "Daat clearly ש\"ה without '('; RSL (Vilna 1904) reads (ש\"ת סי' ל\"ט); note kept, RSL reading added"),
 8: ("a", "הזרע", "RSL also reads הזרע; sense note kept"),
 9: ("a", "הכא לחם יומים", "⚠ removed"),
 10: ("b", "בהר גפא", "RSL also unclear"),
 11: ("a", "נעצב", "⚠ removed"),
 12: ("b", "הינא", "RSL also shows הינא; read הונא"),
 13: ("a", 'ש"ד', "⚠ removed"),
 14: ("a", "וסוף", "⚠ removed"),
 15: ("a", "53", "Hebrew and English 58 -> 53; ⚠ removed"),
 16: ("a", "same text", "RSL clear; note about rendering left unchanged"),
 17: ("b", "כלי", "RSL also reads כלי"),
 18: ("a", '91', "Hebrew and English ח\"א 1 -> 91; ⚠ removed"),
 19: ("a", "הכל", "⚠ removed"),
 20: ("b", "8?", "RSL also unclear (single broken figure)"),
 21: ("a", "ברע", "RSL clear; sense note left unchanged"),
 22: ("a", "ומקראיהם", "RSL clear; sense note left unchanged"),
 23: ("a", "במדרשו", "⚠ removed"),
 24: ("a", "הנותרים", "⚠ removed"),
 25: ("a", "ברייתא", "Hebrew בריתא -> ברייתא (RSL and Daat); והכם same in both; note rewritten"),
 26: ("b", 'דר ח ור"ה', "RSL also damaged"),
 27: ("b", "4א", "RSL shows the same sign"),
 28: ("a", "same text", "print clear; sense note left unchanged"),
 29: ("b", "ש־ גן", "RSL has the same gap"),
 30: ("a", "פקודי", "RSL clear; note rewritten, sense still unclear"),
 31: ("b", "סחרו/סתרו", "RSL also unclear between ח and ת"),
 32: ("a", "same text", "sense note left unchanged"),
 33: ("b", "1(!)", "RSL: ! faint; p. 89 has the same 1(!)"),
 34: ("b", "נמוגים/נמונים", "RSL also unclear"),
 35: ("a", "ותם", "RSL also reads ותם; misprint note kept"),
 36: ("a", 'כ"ש', "RSL also reads כ\"ש; misprint note kept"),
 37: ("b", "9?", "RSL also unclear"),
 38: ("a", "אתים ונהולים", "RSL reads the same; sense note kept"),
 39: ("a", "מדתם", "Hebrew מרחק -> מדתם; English adds 'their measure'; ⚠ removed"),
 40: ("a", "מצדיית", "RSL reads the same; sense note kept"),
 41: ("a", '(מ"ק כ.)', "Hebrew כו -> כ.; English Mo'ed Katan 26 -> 20a; ⚠ removed"),
 42: ("b", "ש?", "RSL also unclear (looks like שז)"),
 43: ("a", "עשה", "Hebrew עש' -> עשה; ⚠ removed"),
 44: ("a", 'א"ע', "⚠ removed"),
 45: ("a", "צ:", "RSL also reads צ:; reference note kept"),
 46: ("a", 'ר"י', "⚠ removed"),
 47: ("a", "בנספחות 1(!)", "Hebrew and English add the figure 1; note rewritten"),
 48: ("a", "סלסול תיקונם", "RSL clear; note rewritten (obscure phrase)"),
 49: ("a", "אולי", "⚠ removed"),
 50: ("a", "עוד", "⚠ removed"),
 51: ("a", "תועבות", "⚠ removed"),
 52: ("a", "תקף אמרתם", "Hebrew הלא -> תקף; English 'Did you not say' -> 'You have indeed said'; note rewritten"),
 53: ("a", "אשר עברו / ונסתרו", "Hebrew חמש נסתרו -> ונסתרו; English '...' -> 'transgressed and hid themselves'; note rewritten"),
 54: ("a", "ומעשהו", "Hebrew ומעשקו -> ומעשהו; English 'dealings' -> 'conduct'; ⚠ removed"),
 55: ("a", "התמים", "Hebrew התכים -> התמים; ⚠ removed"),
 56: ("a", "כי יושם", "⚠ removed"),
 57: ("a", "ואשמו", "Hebrew האשם -> ואשמו; English 'the fault [was theirs]' -> 'and they were at fault'; ⚠ removed; catchword כן not repeated on p. 94"),
}
old = {i: r["he"] for i, r in enumerate(rows)}
with open(D / "result.tsv", "w", encoding="utf-8-sig", newline="") as f:
    w = csv.writer(f, delimiter="\t")
    w.writerow(["unit", "item", "decision", "old_reading", "new_reading", "remark"])
    for i, r in enumerate(rows):
        d, new, rem = dec[i]
        w.writerow([r["unit"], r["item"], d, old[i], new, rem])
from collections import Counter
print(Counter(v[0] for v in dec.values()), len(dec), len(rows))
