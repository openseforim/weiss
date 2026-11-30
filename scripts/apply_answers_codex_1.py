"""Apply Codex's first answers (30-Nov-2026) to QUESTIONS_FOR_MODELS.md: 24 of 349 questions; P30-11, P33-12 (no change)
and P32-19 ('unknown') need nothing. Each entry: (question id, unit, list kind, index, local note key, English edits
[(old, new)], new note text or None to remove the ⚠ mark and its note). Run once; then w_assemble.py 2 (and 1),
w_titles.py, build_site.py, make_questions.py."""
import json
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
WORK = Path(__file__).resolve().parents[1] / "data" / "work"

A = [
    ("P2-13", 5, "rows", 1, "1", [], "Printed באותיות: the biblical הָאֹתִיּוֹת, 'the things to come' (Isaiah 41:23), "
     "made plain by אשר תבואנה; Weiss uses the same phrase in vol. 2, p. 2 (answer by Codex)."),
    ("P2-19", 5, "footnotes", 0, "1", [], "The middle word is unclear in the small type (it looks like מתח ההטא); read "
     "מונח החטא, 'that is where the sin lies', which fits the argument of the note."),
    ("P2-21", 5, "footnotes", 1, "2", [], "So printed (ב\"ב ט\"ו: וזבחים ל'). The passages are Bava Batra 15a and Menaḥot "
     "30a, where the last eight verses and R. Simeon's objection that the Torah could not have lacked even one letter "
     "are discussed; Zevaḥim 30a does not fit. Kept as printed."),
    ("P4-12", 7, "footnotes", 3, "1", [], "First letter unclear in the print (ג or נ); read גיסי, 'my brother-in-law': "
     "Weiss calls R. Ḥayyim Oppenheim his brother-in-law."),
    ("P4-6", 8, "rows", 0, "2", [], "Weiss asks what precedent could extend the make-up of the second month (Numbers "
     "9:9–12), which is for the Passover offering, to a whole seven-day festival (2 Chronicles 30:21)."),
    ("P7-5", 12, "footnotes", 1, "1", [("further in M.E., ch. 9.", "further in M. E. [*Me'or Einayim*], ch. 9.")],
     "מ\"ע read as מאור עינים: Weiss has named the book and cited two of its chapters earlier in the same note; ועוד "
     "takes up the references again after Kirchheim."),
    ("P21-14", 38, "footnotes", 1, "2", [("by the scholar A. E.⚠2", "by the scholar A. E. [Abraham Epstein]⚠2")],
     "אע\"ש: Abraham Epstein, author of Mi-Qadmoniyyot ha-Yehudim (Vienna 1887), whom Weiss names in full just before."),
    ("P24-4", 45, "rows", 1, "1", [("(Mekhilta Mishpatim with M\"S ch. 20;⚠1",
                                    "(Mekhilta Mishpatim with M. S. [*Middot Soferim*], ch. 20;⚠1")],
     "מ\"ס = מדות סופרים, Weiss's own commentary printed with his edition of the Mekhilta (Vienna 1865)."),
    ("P28-9", 47, "rows", 33, "3", [("Yerukmo⚠3 210", "Yerukmo⚠3 [Yurkamo] 210")],
     "Yurkamo (יורקמו), the angel of hail, who offers to cool the furnace of Hananiah, Mishael and Azariah "
     "(Pesaḥim 118a); listed as printed."),
    ("P33-25", 107, "footnotes", 2, "1", [], "Read שְׁמָהּ, 'its name': the subject of מוכיח (שם is masculine), with עליה "
     "referring to the ḥazakah. Whether the name proves a Roman origin is Weiss's claim."),
    ("P37-12", 114, "footnotes", 6, "1", [], "אר\"י = R. Yoḥanan: in Yerushalmi Berakhot 1:4 (Venice 3b) the saying that "
     "the heavenly voice went forth at Yavneh is R. Bibi's in the name of R. Yoḥanan."),
    ("P48-7", 178, "footnotes", 2, "1", [("The column [of light]⚠1 of the moon", "The shaft [of light] of the moon")], None),
    ("P48-17", 178, "footnotes", 8, "1", [("against R. Y. b. Y.;⚠1", "against R. Y. b. Y. [R. Yose son of R. Judah];⚠1")],
     "ריב\"י = R. Yose son of R. Judah, the author of the kal va-ḥomer in Mo'ed Katan 7b."),
    ("P48-22", 178, "footnotes", 13, "2", [("the settlement of a country⚠2", "the ways of civil life⚠2")],
     "Literally 'the settlement of a country' (ישוב מדינה). The Mekhilta has already spoken of teaching a son a trade; "
     "Rabbi adds the duties of life in the community."),
    ("P48-26", 178, "footnotes", 17, "3", [("appear right regarding the value, and the words of R. Yose regarding the offspring",
                                            "appear right regarding the [menstrual] blood, and the words of R. Yose regarding the child")],
     "Both names are printed ר\"י. In Yerushalmi Yevamot 4:11 the saying is 'R. Judah on the blood and R. Yose on the "
     "child' (so the Mechon Mamre text); some texts give the names the other way round. דמים here is menstrual blood."),
    ("P49-4", 179, "rows", 4, "4", [], "צ\"ע = צריך עיון, 'requires examination': Weiss's own reservation about the "
     "Yerushalmi reference. The saying is also in Avot 6:8; the Yerushalmi passage he meant is not found."),
    ("P51-15", 184, "footnotes", 9, "1", [("supports R. Y., and whoever", "supports R. Y. [Yoḥanan], and whoever"),
                                          ("supports R. H.”", "supports R. H. [Hoshaya]”")],
     "R. Yoḥanan and R. Hoshaya: the Yerushalmi (Kilayim 7:5 in the Vilna division, on Mishnah Kilayim 7:7) pairs "
     "משתשליש with R. Yoḥanan and משתשריש with R. Hoshaya."),
    ("P51-17", 184, "footnotes", 10, "2", [("“What did they teach, N. R. or K. R.?”⚠2",
                                            "“What did they teach, N. R. [neta reva'i, 'fourth-year planting'] or K. R. [kerem reva'i, 'fourth-year vineyard']?”⚠2")],
     "נ\"ר = נטע רבעי, כ\"ר = כרם רבעי: which wording of the Mishnah to teach (Yerushalmi Ma'aser Sheni 5:1, Venice 55d, "
     "where 'vineyard' stands first)."),
    ("P52-13", 185, "footnotes", 6, "2", [], "The passage is Tosefta Ḥagigah 3:5 in the usual numbering; which printing "
     "Weiss used, with ch. 4, is not known."),
    ("P52-14", 185, "footnotes", 6, "3", [("are there wipings in the Sanctuary? Rather, he thrusts the cake into the ...,⚠3",
                                           "can there be dry food in the case of holy food? Rather, he spears the cake with a spindle⚠3")],
     "בכוש: with a spindle (כוש); the Tosefta adds 'or with a splinter' (או בקיסם). נגובין are dry foods, and קודש "
     "here is sacrificial food."),
    ("P52-20", 186, "footnotes", 4, "1", [], "So printed (כ\"ד:); the passage on the 'sword of peace', Pharaoh Necho "
     "and Josiah, with Lamentations 4:20, is at Ta'anit 22b."),
    ("P54-20", 189, "footnotes", 2, "2", [("taught as numbered lists.⚠2", "taught as numbered lists.")], None),
]

units = {}
for qid, n, kind, i, k, edits, note in A:
    d = units.setdefault(n, json.loads((WORK / f"u{n:03d}.json").read_text(encoding="utf-8")))
    r = d[kind][i]
    assert k in r["notes"], (qid, k, list(r["notes"]))
    for old, new in edits:
        assert r["en"].count(old) == 1, (qid, old[:40], r["en"].count(old))
        r["en"] = r["en"].replace(old, new)
    if note is None:
        assert f"⚠{k}" not in r["en"], qid
        del r["notes"][k]
        # renumber the row's remaining notes 1..n in order of their marks
        import re
        order = [m for m in re.findall(r"⚠(\d+)", r["en"])]
        old_notes = r["notes"]
        mp = {o: str(j + 1) for j, o in enumerate(order)}
        r["en"] = re.sub(r"⚠(\d+)", lambda m: f"⚠{mp[m.group(1)]}", r["en"])
        r["notes"] = {mp[o]: old_notes[o] for o in order}
    else:
        r["notes"][k]["note"] = note
for n, d in units.items():
    d.setdefault("edits", []).append("30-Nov-2026: answers by Codex to QUESTIONS_FOR_MODELS.md (scripts/apply_answers_codex_1.py)")
    (WORK / f"u{n:03d}.json").write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(A), "answers applied to", len(units), "units")
