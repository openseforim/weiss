"""Corrections and notes to vol. 2, chapter 3 (part 32) from an outside review (Codex, 30-Nov-2026), checked against
the scan and the cited sources. Edits data/work/u105.json, u106.json and data/he/v2_02_24.txt; run once, then
scripts/w_assemble.py 2, w_titles.py, build_site.py. Same rules as fix_part30_review.py."""
import json
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parents[1]
WORK = ROOT / "data" / "work"

EDITS = [
    (105, "rows", 3, "The laws of the Greeks and the Romans that caused statutes [to be made] by way of opposition.",
     "The laws of the Greeks and the Romans that gave rise to [Jewish] statutes in opposition to them.", {}),
    (105, "rows", 4, "But is there not no number to all the things whose shamefulness the sages of Greece determined in "
                     "their teaching, and nevertheless they did not keep far from them in practice",
     "Yet are there not countless things whose shamefulness the sages of Greece determined in their teaching, and from "
     "which they nevertheless did not keep far in practice", {}),
    (105, "rows", 5, "the guarding of life from every kind of cruelty", "guarding oneself against every kind of cruelty", {}),
    (105, "rows", 6, "sometimes one woman belonged to four men.", "sometimes one woman belonged to four men⚠+.",
     {"+": ("המקדונים", "So Weiss. The passage is Polybius, Histories 12.6b.8, and there the people are the "
            "Lacedaemonians (Spartans): three or four men, or more if they were brothers, shared one wife, and the children "
            "were common to them. So both examples here are about Sparta.")}),
    (105, "rows", 6, "Dio Cassius 62.23).", "Dio Cassius 62.23⚠+).",
     {"+": ("דיא קסיאוס", "The youth was Sporus; the wedding in Greece and the honors given him are in Cassius Dio "
            "63.13.1–2. Imperial biography and satire show that such stories circulated; they are thin evidence for how "
            "common the practice was among the whole people.")}),
    (105, "rows", 6, "the number of idle men who had not taken wives", "the number of men⚠+ who had not taken wives",
     {"+": ("הריקים", "Printed הריקים, literally 'the empty ones' (ר and י are clear on the scan; not הרוקים, 'the "
            "bachelors'); the clause that follows shows that unmarried men are meant.")}),
    (105, "rows", 6, "(2.35)⚠1", "(2.35)⚠1",
     {"1": ("וטציטוס בזכרונותיו (2, 35)", "Printed (2, 35). The story of the women who registered as harlots under "
            "Tiberius (Vistilia) is Tacitus, Annals 2.85.")}),
    (105, "rows", 7, "being alone with a woman", "seclusion (yiḥud) with a woman", {}),
    (105, "rows", 7, "(Tobit 6:19; 22, 24)⚠1", "(Tobit 6:19; 22, 24)⚠1",
     {"1": ('(טוביה ו\' י"ט. כ"ב כ"ד)', "The second pair of figures is unclear on the scan, and Tobit exists in "
            "text forms with different verse numbers. The matching passage is the prayer of Tobias and Sarah before they "
            "come together, Tobit 8:4–8.")}),
    (106, "rows", 0, "(Suetonius, *Life of Octavian* 65);", "(Suetonius, *Life of Octavian* 65⚠+);",
     {"+": ("הילד אשר ילדה בתו", "Suetonius, Augustus 65.4, says that the mother was Julia the Younger, Augustus's "
            "granddaughter, and that he forbade the child to be acknowledged or reared; that it was to die by exposure is "
            "Weiss's conclusion.")}),
    (106, "rows", 0, "(the Roman law, Digestae 44 8, 8);⚠2", "(the Roman law, Digestae 44 8, 8);⚠2",
     {"2": ("(Digestae 44 8, 8)", "Numbering as printed; not a regular Digest citation. The claim of an unconditional "
            "right does not hold for the age of the emperors: Digest 48.9.5 tells that Hadrian deported a father who "
            "killed his son on a hunt, and says that a father's power must rest on affection, not on cruelty.")}),
    (106, "rows", 0, "rearranged the verse and expounded", "redivided the verse and expounded", {}),
    (106, "rows", 0, "this is the fetus\" (Sanhedrin 57b), their intention", "this is the fetus\" (Sanhedrin 57b⚠+), their intention",
     {"+": ('(סנהדרין נ"ז:)', "In Sanhedrin 57b this exposition is given in the name of R. Ishmael, beside another "
            "reading of the verse. That it was aimed at a Roman custom is Weiss's view. On 'a drug of sterility' compare "
            "Weiss's note 1, which separates preventing pregnancy from killing a fetus.")}),
    (106, "footnotes", 0, "(Ohalot 7:6;", "(Ohalot 7:6⚠+;",
     {"+": ('אהלות פ"ז מ"ו', "The Mishnah (Ohalot 7:6) reads 'once the greater part [of the child] has come out' "
            "(יצא רובו); 'its head' is the reading quoted in Sanhedrin 72b.")}),
    (106, "rows", 1, "the slave of every ḥaver was like a ḥaver (Avodah Zarah 39a).",
     "the slave of every ḥaver was like a ḥaver (Avodah Zarah 39a⚠+).",
     {"+": ('(ע"ז ל"ט.)', "A ḥaver is a person trusted in matters of purity and tithes; the source says that his "
            "slave is trusted as he is. Weiss takes this as evidence for the moral education of slaves in a Jewish house.")}),
    (106, "rows", 1, "completed the quorum of ten with him (Berakhot 47b).",
     "completed the quorum of ten with him (Berakhot 47b⚠+).",
     {"+": ('(ברכות מ"ז:)', "Berakhot 47b raises the prohibition against freeing a slave and allows R. Eliezer's act "
            "only because a commandment of the public is at stake; in the source it is an exception, not evidence that "
            "slaves were freed 'for a small cause'.")}),
    (106, "rows", 1, "were overpowered by sophistry, so that the moral thought on which the law was founded was lost to "
                     "them offhandedly.",
     "were overpowered by their own ingenuity, until they lost sight of the moral thought on which the law was founded.", {}),
    (106, "rows", 2, "(Aristotle, *Politics* 3, 1)", "(Aristotle, *Politics* 3, 1⚠+)",
     {"+": ("אריסטו. פוליטיקי", "The paired saying, the slave a living tool and the tool a lifeless slave, is in "
            "Nicomachean Ethics 8.11 (1161b), where Aristotle adds that friendship with a slave as a human being is "
            "possible; Politics 1.4 calls the slave a living possession and instrument.")}),
    (106, "rows", 2, "And like a domestic beast, a soul⚠1 subjected to the master", "And like a domestic beast, he is⚠1 "
                     "subjected to the master",
     {"1": ("וכבהמה הביתית נופס משועבד לאדון", "Printed נופס, which is not a word; the sense of the sentence is clear "
            "without it, and the word is left untranslated.")}),
    (106, "rows", 2, "(Gellius 14, 5)", "(Gellius 14, 5⚠+)",
     {"+": ("געליוס", "Printed so; the story is Gellius, Attic Nights 5.14 (Androclus and the lion, from Apion): one "
            "runaway slave thrown to the beasts, with an extraordinary end. That this was the usual end of slaves of "
            "little worth is Weiss's inference.")}),
    (106, "rows", 2, "(Seneca, *On Anger* 40, 3)", "(Seneca, *On Anger* 40, 3⚠+)",
     {"+": ("סיניקא", "The story is Seneca, On Anger 3.40: Vedius Pollio ordered a slave who broke a crystal cup to be "
            "thrown to his fish, and Augustus stopped it. It shows one master's cruelty and its condemnation; it says "
            "nothing of cutting off hands, and it is not a Roman penalty.")}),
    (106, "rows", 2, "(Seneca in his *Responses*⚠2 33, 5)", "(Seneca in his *Responses*⚠2 33, 5)",
     {"2": ("סיניקא בתשובותיו", "Literally 'Seneca in his responses'; perhaps Seneca the Elder's Controversiae. Not "
            "identified.")}),
    (106, "rows", 3, "They limited it by its conditions and measures", "They defined it by its conditions and measures", {}),
    (106, "rows", 3, "they throw it before him (*On Mercy* 6, 5).", "they throw it before him (*On Mercy* 6, 5⚠+).",
     {"+": ("סיניקא", "Seneca, On Clemency 2.6, does blame those who throw their gift to the poor and shrink from "
            "their touch; but his point is that the wise man will give willingly and with respect, as one man to another. "
            "That 'most Romans' gave so, and that this shows Roman teaching on the poor, is Weiss's reading.")}),
    (106, "rows", 3, "(Virgil in his poem on husbandry, 449, 2).⚠1", "(Virgil in his poem on husbandry, 449, 2).⚠1",
     {"1": ("(ווירגיל בשירו מעבודת האדמה 449, 2)", "The line is Georgics 2.499 (449 as printed): the countryman 'neither "
            "grieves in pity for the needy nor envies the rich'. Virgil describes a quiet life free of both disturbances; "
            "to read it as praise of hardness toward the poor is Weiss's step.")}),
    (106, "rows", 3, "in the late book of Daniel (ibid. 4:24).",
     "in the late book of Daniel (ibid. 4:24) [Daniel 4:24; 4:27 in many English Bibles]⚠+.",
     {"+": ('דניאל', "Daniel 4:24 is in Aramaic: 'redeem your sins by righteousness [tzidqah] and your iniquities by "
            "showing mercy to the poor.' That this is the first use of the word in this sense is Weiss's claim.")}),
    (106, "rows", 3, "\"One who lavishes should not lavish more than a fifth\" (Ketubot 50a).",
     "\"One who lavishes should not lavish more than a fifth\" (Ketubot 50a⚠+).",
     {"+": ("(כתובות נ'.)", "Ketubot 50a gives the reason for the limit: lest the giver himself come to depend on others. "
            "That praise of charity had led to excessive giving, in reaction to Rome, is Weiss's history.")}),
    (106, "rows", 3, "the enmity did not upset the line, and did not blind their eyes",
     "the enmity did not 'spoil the line' [cf. Genesis Rabbah 55:8], that is, it did not distort their judgment, and did "
     "not blind their eyes", {}),
]

units = {n: json.loads((WORK / f"u{n}.json").read_text(encoding="utf-8")) for n in (105, 106)}
for n, kind, ri, old, new, notes in EDITS:
    r = units[n][kind][ri]
    assert r["en"].count(old) == 1, (n, kind, ri, old[:50], r["en"].count(old))
    if "+" in notes:
        k = str(max([int(x) for x in r["notes"]] + [0]) + 1)
        new = new.replace("⚠+", f"⚠{k}")
        notes = {k: notes["+"]}
    r["en"] = r["en"].replace(old, new)
    for k, (he, note) in notes.items():
        r["notes"][k] = {"he": he, "note": note}
for n, d in units.items():
    d.setdefault("edits", []).append("30-Nov-2026: corrections and notes from an outside review, checked on the scan "
                                     "(scripts/fix_part32_review.py)")
    (WORK / f"u{n}.json").write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
# p. 24: the printed word is נופס (the transcription had נפש)
p = ROOT / "data" / "he" / "v2_02_24.txt"
t = p.read_text(encoding="utf-8")
assert t.count("הביתית נפש משועבד") == 1
p.write_text(t.replace("הביתית נפש משועבד", "הביתית נופס משועבד"), encoding="utf-8")
print(f"{len(EDITS)} edits applied")
