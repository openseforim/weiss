"""Answers of GPT (1-Dec-2026, fifth batch), checked against corpora/sefaria (Mekhilta Nezikin 17:8-10, Shabbat 96b,
Gittin 81a), Weiss's own text (index pp. 228-229; v1_10_07; v1_12_06; v1_12_20; v2_08_19; v3_10_08) and two page
images that GPT supplied (Lauterbach, Mekilta, vol. 1 p. xxxiv; M. Stein in Kahana, Ha-Sefarim ha-Ḥitsonim, p. 471).
Not changed: P37-8 (agrees), P3-17 (Shadal not on disk), P7-3 and P1-8 (pages in Gesenius and Niebuhr not checked),
P32-19 (unknown).
Run once with --apply, then w_assemble.py 1, 2, w_titles.py, build_site.py, make_questions.py."""
import json
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parents[1]
WORK = ROOT / "data" / "work"

# (start of the present note, new note, [(old English, new English)], new Hebrew tag or None)
NOTES = [
    ("Abbreviation ס\"ו unclear",  # P53-11
     "The print is unclear (ס\"ו or פ\"ו); read ק\"ו, קל וחומר. In the Mekhilta (Nezikin 17, Sefaria 17:8-10) "
     "'I might understand' (שומע אני) is followed two paragraphs later by 'further, an a fortiori argument' (עוד "
     "קל וחומר), in the order of Weiss's two excerpts.",
     [("and further ⚠", "and further, an *a fortiori* argument⚠")], None),
    ("Read בתנחומא; the clause is elliptic",  # P53-7
     "Read בתנחומא. Lauterbach (Mekilta de-Rabbi Ishmael, vol. 1, p. xxxiv, no. 15) lists the first printing of the "
     "Tanḥuma (Constantinople 1522), 'in which is embodied a whole section of the Mekilta'; the portions Weiss gives "
     "are presumably that section.", [], None),
    ("Expanded as Me'or Einayim",  # P22-5
     "מ\"ע פנ\"ז = Me'or Einayim (Azariah de Rossi), ch. 57. M. Stein (introduction to the Wisdom of Solomon in "
     "Kahana's Ha-Sefarim ha-Ḥitsonim, p. 471, citing Me'or Einayim, Yemei Olam, ch. 57) reports that de Rossi knew "
     "an Aramaic version and thought that King Solomon wrote the book in Aramaic 'to send it to some king in the far "
     "East'. Naḥmanides, in the introduction to his commentary on the Torah, says he saw 'the translated book called "
     "the Great Wisdom of Solomon'. Neither speaks of Hebrew.", [], None),
    ("Literal rendering; the phrase is obscure",  # P16-2
     "The print reads בעוכריו: 'and they were his undoing' (compare Judges 11:35, ואת היית בעכרי).",
     [("and were among those who passed by him", "and were his undoing")], "ותהיינה בעוכריו"),
    ("two words without a conjunction",  # P27-1
     "Two index words without a conjunction, as elsewhere in this index: faith and works. Weiss's pages discuss the "
     "relation of the two (e.g. 'merit comes not through the deed but through faith', שאין הזכות בא ע\"י המעשה כי "
     "אם ע\"י האמונה).", [("Faith, deed", "Faith, works")], None),
    ("abbreviation ד\"א left unexpanded",  # P27-2
     "ד\"א = דורות אחרונים, 'later generations': Weiss pairs the two titles in ch. 19 (Beit Shammai called 'the "
     "first generations', R. Dosa ben Harkinas 'the later generations'; Gittin 81a).",
     [("The first generations, d\"a", "The first generations, the later generations")], None),
    ("Abbreviation left unexpanded; perhaps R. Isaiah",  # P6-16
     "רי\"פ = R. Isaiah Pick (Berlin), glossator of the Talmud: Weiss uses the same abbreviation in vol. 2, ch. 21 "
     "(בהגהת רי\"פ), and gives the full name in vol. 3, part 77 (הרב ר' ישעיה פיק בהגהותיו לש\"ס).",
     [("And R. Y. P.", "And R. Isaiah Pick")], None),
    ("Sense unclear: perhaps 'great value",  # P7-12
     "קדומה = ancient: Weiss has just said that this psalm was used in prayer 'in very early times'; the sages "
     "esteemed it as they esteemed every ancient prayer. Berakhot 4b gives their own reasons (the alphabet, and "
     "'You open Your hand').",
     [("gave it great value for every early prayer", "held it in great esteem, as they did every ancient prayer")],
     None),
    ("Sense unclear; best reading",  # P50-9
     "הכרעת הכתוב ומדרשו: the judgment they drew from the verse and its exposition, as when R. Akiva identifies "
     "Zelophehad with the wood-gatherer (Shabbat 96b).",
     [("on the strength of their own reading of the verse and their midrash", "on the strength of what they took "
       "the verse and its exposition to imply")], None),
    ("Sense of 'שם' unclear here",  # P50-8
     "ובכ\"מ שם = and in several places there, that is, in the Sifre just cited.", [], None),
    ("Elliptic; rendered 'and after that",  # P49-11
     "Elliptic; the question is how long the dialecticians' victory lasted after Rabbi's death.",
     [("and after that, for how long — who knows?", "and how long their ascendancy lasted after that, who "
       "knows?")], None),
    ("v2_03_29:17 begins with",  # P36-12
     "v2_03_29:17 begins with a word ending in רים; the trace before it is too small to read, and שונים does not fit "
     "(it ends in נים). Left untranslated.",
     [("in various⚠", "in [...]⚠")], None),
]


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
    if apply:
        for p, d in changed.items():
            d.setdefault("edits", []).append("1-Dec-2026: notes rewritten from GPT's answers, checked on "
                                             "corpora/sefaria, Weiss's text and page images (scripts/apply_answers_gpt_5.py)")
            p.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
    print(len(NOTES), "notes,", "written" if apply else "dry run")
    return sorted(p.name for p in changed)


if __name__ == "__main__":
    print(main("--apply" in sys.argv))
