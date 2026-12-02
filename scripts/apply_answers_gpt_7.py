"""Apply GPT's seventh answers (02-Dec-2026, on QUESTIONS_FOR_MODELS_V4.md: E3-E9, P117-3/5/11/12), after checking
each one on Weiss's text (data/he), the scans and the Sefaria texts on disk (Kessef Mishneh on Tefillin 3:5 downloaded
for E5). Unverifiable parts of the answers (page ranges, a manuscript variant) are left out.

  py -3.13 -I scripts/apply_answers_gpt_7.py     (edits data/work/uNNN.json; then w_assemble 4, seg apply, build)"""
import json
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
W = Path(__file__).resolve().parents[1] / "data" / "work"


def load(n):
    return json.loads((W / f"u{n}.json").read_text(encoding="utf-8"))


def save(n, d):
    (W / f"u{n}.json").write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")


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
    r["notes"] = new


def edit(n, find, repl=None, note=None, drop=None):
    """In unit n: replace `find` by `repl` in the item that contains it; set the text of note k (note=(k, text));
    or drop note k (its ⚠ must be gone from repl) and renumber."""
    d = load(n)
    r = item(d, find)
    if repl is not None:
        r["en"] = r["en"].replace(find, repl)
    if note:
        r["notes"][note[0]]["note"] = note[1]
    if drop:
        r["notes"].pop(drop)
    renumber(r)
    save(n, d)
    print(f"u{n}: {(repl or find)[:70]}")


# E3: no conjunction in the print: Elijah the Elder is Hai Gaon's brother-in-law (pp. 281-282)
edit(357, "a contemporary of R. Elijah the Elder, his brother-in-law, [and] of Rav Hai Gaon,⚠1",
     "a contemporary of R. Elijah the Elder, the brother-in-law of Rav Hai Gaon,⚠1",
     note=("1", "So Weiss: Elijah the Elder was the brother-in-law of Rav Hai Gaon and disputed with him in person "
                "(he cites *Or Zarua*, part 1, §19); the print has no conjunction between the two names. The kinship "
                "itself is Weiss's statement."))
# E4: the two scholars of the appendix (p. 315)
edit(363, "The first is by the scholar Y. H. Sh.⚠1", "The first is by the scholar Y. H. Sh. [Joshua Heschel Schorr]⚠1",
     note=("1", "יה\"ש = Yehoshua Heschel Schorr; his essay is in the Hebrew part of *Tiferet Seivah*, the jubilee volume "
                "for Zunz (1884), and Weiss discusses its p. 134."))
edit(363, "The third is by the scholar S. Z. Ḥ. H.⚠2", "The third is by the scholar S. Z. Ḥ. H. [Solomon Zalman Ḥayyim Halberstam]⚠2",
     note=("2", "ש. ז. ח. ה. = Shelomoh Zalman Ḥayyim Halberstam, whose letter to the publisher is printed in the Paris "
                "1886 edition of *Halakhot Pesukot* (*Halakhot Re'u*); Weiss cites its p. V on the next page."))
# E5: "Rambam of Cordova" (p. 268, note 14) comes from the text of the responsum to Lunel as Kesef Mishneh quotes it
d = load(354)
k = next((r, kk) for r in d["rows"] + d["footnotes"] for kk, v in r.get("notes", {}).items() if "מקורט" in v["he"])
k[0]["notes"][k[1]]["note"] = ("Printed so in both scans. Weiss follows Maimonides' responsum to the sages of Lunel on the "
                               "order of the passages in the tefillin, as quoted in *Kesef Mishneh* on Hilkhot Tefillin 3:5: "
                               "there the author of the treatise on tefillin that misled Maimonides is called \"R. Moses bar "
                               "Maimon of Cordova\" (checked on the Sefaria text); Karo already asks whether this is a namesake "
                               "or an error in the responsum.")
save(354, d)
print("u354: note on Rambam of Cordova")
# E6: Weiss's own date for Alcuin is (4)540 [780 CE], the sixth century of the millennium (p. 199)
d = load(340)
r = [x for x in d["rows"] if x["start"] == "v4_09_22:28"][0]
r["notes"]["1"]["note"] = ("Printed so. Weiss himself dates Alcuin's letter (4)540 [780 CE], in the sixth century of the "
                           "millennium; the \"emperor Charles\" of the story of the family from Lucca is not named further "
                           "(only the next story says \"Charles the Great\"). So no CE bracket is added here.")
save(340, d)
print("u340: note on the seventh century")
# E7: ibn Danan is a witness for Kallir's date (p. 169)
edit(335, "on the testimony of Rav Saadia ibn Danan⚠1",
     note=("1", "Read as R. Saadia ibn Danan of Granada (15th century), not Saadia Gaon. Weiss cites his testimony, with "
                "Saadia Gaon's commentary on *Sefer Yeẓirah*, for Kallir's being much earlier than Saadia (by way of the "
                "introduction to *Teshuvot Talmidei Dunash*, p. XLVIII); so a saying of Hai Gaon in a text ascribed to "
                "Kallir by Botarel is an anachronism."))
# E8: פ"ה ה"ח is probably repeated from the reference three lines below (p. 294)
edit(359, "(Mo'ed Katan ch. 5⚠2, § 8)",
     note=("2", "Printed פ\"ה (ch. 5); Mo'ed Katan has only three chapters. The pair פ\"ה ה\"ח is probably repeated by "
                "mistake from the reference three lines below (*Hagahot Maimuniyyot*, Hilkhot Evel 5:8); the passage of "
                "the Rosh meant is not identified."))
# E9: Megillat Sedarim is a misprint: Weiss explains the title Megillat Setarim on the next page (pp. 236-237)
edit(348, "*Megillat Sedarim*⚠2",
     note=("2", "Printed מגלת סדרים (also RSL); on the next page Weiss explains the title מגלת סתרים (\"therefore it "
                "was called Megillat Setarim\"), and the index has it under that form: a misprint. Kept as printed."))
# P117-3, P117-5: index entries (pp. 55, 308)
edit(364, "*genai barukh*⚠1 55", "Ganai Barukh 55", drop="1")
edit(364, "Isaac *MRB*⚠2, that is, the Riv", "Isaac of Regensburg, that is, the Riv", drop="2")
# P117-11, P117-12: index entries (pp. 69, 172; p. 19 "ספר הישר בקבלה מעשית")
edit(365, "*Sefer ha-Yashar* on tradition⚠2 20", "*Sefer ha-Yashar*, on [practical] Kabbalah 20", drop="2")
edit(365, "The burden of inheritance⚠1 69", "*Sevel ha-yerushah* [inherited tradition, a Karaite term] 69", drop="1")
