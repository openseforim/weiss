"""Vol. 3: the source claims in the model's notes, checked against corpora/sefaria (1-Dec-2026).

The notes of vol. 3 were written by Gemini 4 Argon, partly from memory. Each claim below was checked on the texts on
disk (Bavli, Midrash Rabbah, Mishnah): a word search for Weiss's cited words over the whole work, then a grounded
model check (the model saw only those texts), then a check of every verdict by hand. DROP: Weiss's printed reference
is right and the note's 'correction' is wrong. NOTE: the note is rewritten to what the text says.
Run once with --apply, then w_assemble.py 3, w_titles.py, seg_align.py apply 58-83, build_site.py, make_questions.py."""
import json
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
WORK = Path(__file__).resolve().parents[1] / "data" / "work"

DROP = [
    (229, "footnotes", 11, "1"),  # Megillah 16b as printed (בשביל משקל שני סלעים), not 10b
    (254, "rows", 8, "1"),        # Genesis Rabbah 12:15 as printed (מדת הרחמים / מדת הדין), not ch. 8
    (255, "rows", 4, "1"),        # Berakhot 17b: 'כל העולם כולו נזונין בצדקה' as Weiss quotes
    (256, "rows", 5, "2"),        # Numbers Rabbah 2:10 as printed (ותשובה מדה טובה), not ch. 20
    (257, "rows", 3, "1"),        # Genesis Rabbah 17:3 as printed (ומבשרך לא תתעלם), not ch. 16
    (257, "rows", 3, "3"),        # Genesis Rabbah 82:8 as printed (חוכר שדה אחת), not Sifre
    (257, "rows", 5, "2"),        # Kiddushin 15a as printed (כי טוב לו עמך — עמך במאכל), also 22a
    (257, "rows", 5, "4"),        # the same: not 14b
    (207, "rows", 3, "2"),        # Song of Songs Rabbah 2:5 reads היתה התורה כלל, as Weiss quotes
]
NOTE = [
    (217, "rows", 1, "1", "Sanhedrin 14a: R. Eleazar's saying there is 'לעולם הוה קבל וקיים', 'always be obscure and "
     "live'; 'humility keeps its owner alive' is Weiss's paraphrase of it."),
    (227, "footnotes", 1, "1", "Printed רשב\"ג; in Genesis Rabbah 3:4 the questioner is R. Simeon ben Yehotzadak, and "
     "the answer is R. Samuel bar Naḥman's."),
    (232, "rows", 0, "1", "Bava Metzia 70a has both: Rav Anan in Samuel's name, 'the money of orphans may be lent at "
     "interest' (מותר להלוותן ברבית), which Weiss gives, and below it 'near to gain and far from loss'."),
    (238, "footnotes", 0, "1", "Bava Metzia has 119 folios. Rav Shisha son of Rav Idi speaks with Rav Papa on Bava "
     "Metzia 109a; קמ. probably stands for קט."),
    (256, "rows", 9, "1", "Genesis Rabbah 60:12, on Genesis 24:57: 'from here, an orphan girl is married only with her "
     "consent' (אין משיאין את היתומה אלא על פיה)."),
    (257, "rows", 7, "2", "The saying is Rav Judah's, on Bava Metzia 59a; Weiss prints נט: (59b)."),
    (259, "rows", 3, "1", "Not found in the Bavli text used here (Vilna, on Sefaria), neither on Shabbat 157a as "
     "printed nor elsewhere."),
]


def renumber(r):
    order = re.findall(r"⚠(\d+)", r["en"])
    old = r["notes"]
    mp = {o: str(j + 1) for j, o in enumerate(dict.fromkeys(order))}
    r["en"] = re.sub(r"⚠(\d+)", lambda m: f"⚠{mp[m.group(1)]}", r["en"])
    r["notes"] = {mp[o]: old[o] for o in dict.fromkeys(order)}


def main(apply):
    units = {}
    get = lambda n: units.setdefault(n, json.loads((WORK / f"u{n}.json").read_text(encoding="utf-8")))  # noqa: E731
    for n, kind, i, k, note in NOTE:
        r = get(n)[kind][i]
        assert k in r["notes"] and f"⚠{k}" in r["en"], (n, kind, i, k)
        r["notes"][k]["note"] = note
    # drops last, highest key first within a row, so that the keys above stay valid
    for n, kind, i, k in sorted(DROP, key=lambda d: (d[0], d[1], d[2], -int(d[3]))):
        r = get(n)[kind][i]
        assert k in r["notes"], (n, kind, i, k, list(r["notes"]))
        assert len(re.findall(rf"⚠{k}(?!\d)", r["en"])) == 1, (n, kind, i, k)
        r["en"] = re.sub(rf"\s?⚠{k}(?!\d)", "", r["en"])
        del r["notes"][k]
    for n, d in units.items():
        for kind in ("rows", "footnotes"):
            for r in d.get(kind, []):
                if r.get("notes") or "⚠" in r["en"]:
                    renumber(r)
                    assert set(re.findall(r"⚠(\d+)", r["en"])) == set(r["notes"]), (n, kind)
        if apply:
            d.setdefault("edits", []).append("1-Dec-2026: source claims of the notes checked on corpora/sefaria "
                                             "(scripts/fix_v3_refcheck.py)")
            (WORK / f"u{n}.json").write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"{len(DROP)} notes dropped, {len(NOTE)} rewritten, in {len(units)} units;", "written" if apply else "dry run")


if __name__ == "__main__":
    main("--apply" in sys.argv)
