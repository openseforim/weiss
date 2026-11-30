"""Corrections and notes to vol. 2, chapter 4 (part 33) from an outside review (Codex, 30-Nov-2026), checked against
the scan and the cited sources. Edits data/work/u107.json and u108.json; run once, then w_assemble.py 2, w_titles.py,
build_site.py. Same rules as fix_part30_review.py."""
import json
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
WORK = Path(__file__).resolve().parents[1] / "data" / "work"

EDITS = [
    (107, "rows", 1, "Greek and Roman opinions that entered the Oral Torah.", "Greek and Roman ideas that entered the Oral Torah.", {}),
    (107, "rows", 2, "are for us a sure sign that many of them found those who honored them among the Jews",
     "are for us a sure sign that these had admirers among the Jews", {}),
    (107, "rows", 2, "the true reason brought in the Yerushalmi, that it is because this is the way of idolatry;",
     "the true reason brought in the Yerushalmi, that it is because this is the way of idolatry⚠+;",
     {"+": ("סוטה", "The Bavli (Sotah 48a) has both accounts: Samuel's, that they cut the calf between its horns so that "
            "blood ran into its eyes, and a baraita that they beat it with sticks 'as is done before an idol'; the concern "
            "about the membrane of the brain follows the second. So the comparison with idolatry is in the Bavli too. That "
            "the aim was to make the animal nod is Weiss's hypothesis.")}),
    (107, "rows", 2, "(Plutarch, cited by Döllinger 209).", "(Plutarch, cited by Döllinger 209⚠+).",
     {"+": ("דעללינגער", "Plutarch (On the Obsolescence of Oracles 49) tells of the victim's movement at Delphi and of "
            "cold water poured on a goat; that water was poured into the ear, and that the Jerusalem custom had the same "
            "purpose, is Weiss's reconstruction (he cites Plutarch through Döllinger).")}),
    (107, "rows", 2, "the custom of Socrates,", "the custom of Socrates⚠+,",
     {"+": ("סוקראטעס", "Diogenes Laertius 1.33: Hermippus ascribes the threefold thanks (to Fortune: a human being, "
            "not a beast; a man, not a woman; a Greek, not a barbarian) to Thales, others to Socrates; it is not a daily "
            "prayer. On the Jewish side Menaḥot 43b has 'a boor', then discusses 'a slave' instead; the prayer books have "
            "the later form.")}),
    (107, "rows", 3, "without doubt from a Greek source.", "without doubt from a Greek source⚠+.",
     {"+": ("אנטיגנוס", "The saying (Avot 1:3) warns against serving for the sake of a reward; it does not deny that "
            "there is a reward. The Sifre that Weiss quotes next grounds service without reward in the command to love "
            "God. The Stoic parallel is real; that Stoicism gave Antigonus his words is Weiss's inference.")}),
    (107, "rows", 3, "(Avot ch. 1).", "(Avot ch. 1) [Avot 1:3].", {}),
    (107, "rows", 3, "—tishteh is written (Sotah 3a).", "—tishteh is written (Sotah 3a)⚠+.",
     {"+": ("תשטה", "Without points, ש can be read s or sh: תשטה, tisteh, 'go astray', can be read tishteh and recalls "
            "שטות, shetut, 'folly'. The saying speaks of folly that overtakes a man at the moment of sin; Weiss compares "
            "it with the Greek view that wrongdoing comes from an error of the mind.")}),
    (107, "rows", 4, "the Romans effected sevenfold on the Jews and their Torah",
     "the Romans effected sevenfold, that is, many times more, on the Jews and their Torah", {}),
    (107, "rows", 4, "the violence is still in his hands (Ta'anit 16a).", "the violence is still in his hands (Ta'anit 16a⚠+).",
     {"+": ('(תענית ט"ז.)', "In Ta'anit 16a Samuel expounds the repentance of Nineveh (Jonah 3:8): even one who had built "
            "a stolen beam into a palace tore the palace down. It is a homily on Nineveh, weaker evidence for an old "
            "Babylonian civil law than Weiss's wording suggests.")}),
    (107, "rows", 4, "only it differs in its conditions.", "only it differs in its conditions⚠+.",
     {"+": ("שנים עשר הלוחות", "The remedies and reasons differ: the House of Hillel give the owner the value of the "
            "beam, 'for the sake of those who repent' (Gittin 55a); Roman law keeps the owner's title, forbids removing "
            "the beam while it is in the building, and gives an action for double value (Justinian, Institutes 2.1.29).")}),
    (107, "rows", 4, "as when they counted him for the quorum of ten in the synagogue (Berakhot 47b);",
     "as when they counted him for the quorum of ten in the synagogue (Berakhot 47b⚠+);",
     {"+": ('(ברכות מ"ז:)', "In Berakhot 47b R. Eliezer first freed his slave and then counted him; the counting is not "
            "the act from which freedom is inferred. Weiss uses the same story in chapter 3 (part 32) for another "
            "argument.")}),
    (107, "rows", 4, "put on tefillin in his presence (Gittin 40a);", "put on tefillin in his presence (Gittin 40a⚠+);",
     {"+": ("(גיטין מ'.)", "Gittin 40a first says that a slave who puts on tefillin before his master goes free, then "
            "quotes a baraita that he does not, and reconciles them: he goes free when the master himself put the "
            "tefillin on him. It is the master's act, not his silence, that frees the slave.")}),
    (107, "rows", 4, "*hrnirk-tianos*⚠1", "*hrnirk-tianos*⚠1",
     {"1": ("ובהרנירק = טיאנוס", "Transliterated as printed (a Greek term split by '='); the third letter may be ג rather "
            "than נ on the scan. The Yerushalmi parallel (Gittin 4:4) has a similar form, הרנירק טיאונוס; the explanation "
            "as a banquet of friends is the one Weiss adopts. The Greek word is not identified.")}),
    (107, "rows", 5, "such as the condition “on condition that he eat pork” (Gittin 84b).",
     "such as the condition “on condition that she eat pork” (Gittin 84b⚠+).",
     {"+": ('(גיטין פ"ד:)', "The case is on Gittin 84a: a husband gives a divorce on condition that she eat pork. Rava "
            "distinguishes there between a condition that cannot be fulfilled and one that is forbidden but possible, "
            "with different effects; the match with the Roman categories is less close than Weiss says.")}),
    (107, "rows", 5, "and it is called abandoned property [nikhsei retushin] (Bava Metzi'a 38b;",
     "and it is called property left behind [nikhsei retushin] (Bava Metzi'a 38b⚠+;",
     {"+": ("נכסי רטושין", "Printed רטושין (the usual form is נטושין). In Bava Metzi'a 38b this is property that its "
            "owner left behind of his own will when he went away; he does not give up his ownership. Roman res "
            "derelictae are things thrown away with the intent to give up ownership, so the match is not exact.")}),
    (107, "rows", 5, "according to which money acquires even when the thing acquired has not been handed over;",
     "according to which money acquires even when the thing acquired has not been handed over⚠+;",
     {"+": ("בדיניהם", "Roman law separates the contract of sale, binding once the price is agreed, from the transfer of "
            "ownership, which needs delivery (traditio); payment alone does not transfer ownership. Which law the speaker "
            "in Bekhorot 13a meant by 'their laws' is open.")}),
    (107, "rows", 5, "This antichresis is interest", "This antichresis [the use of a pledge in place of interest] is interest", {}),
    (107, "rows", 5, "(Lex. 11 § 1, Dig. 20, 1);", "(Lex. 11 § 1, Dig. 20, 1⚠+);",
     {"+": ("Dig. 20, 1", "Digest 20.1.11.1 (Marcian) describes antichresis, the creditor's use of the fruits of the "
            "pledge in place of interest; the limit to the legal rate of interest comes from other texts.")}),
    (107, "footnotes", 2, "the possession [ḥazakah] of land, which is three years,",
     "the presumption of title [ḥazakah] from three years' possession of land⚠+,",
     {"+": ("חזקת קרקע", "The Mishnah's ḥazakah (Bava Batra 3:3) supports a claim that the land was bought; possession "
            "without a claim does not count. Roman usucapio itself makes the possessor the owner; the Twelve Tables set "
            "two years for land, and Justinian three years for movables and ten or twenty for land.")}),
    (107, "footnotes", 0, "(Gittin 20a⚠1)", "(Gittin 20a⚠1)",
     {"1": ("גיטין כ'.", "Read as כ' (20a); the parallel cited in the text is Gittin 40a (מ'), where the tefillin case "
            "stands; possibly a misprint or a misreading of the small type.")}),
    (107, "rows", 7, "The first Messianists [Christians], who were faithful Jews",
     "The first Messianists [the earliest Jewish followers of Jesus], who were faithful Jews", {}),
    (108, "rows", 1, "Behold, it is now some four hundred years", "Behold, it is now some four hundred years [counted from Weiss's time]", {}),
    (108, "rows", 1, "the leaders of the renewal set their eyes", "the leaders of the renewal [the Reformers] set their eyes", {}),
    (108, "rows", 1, "is this not a faithful sign that the belief in unity alone is the faith of their heart?",
     "is this not a faithful sign that the belief in unity alone is the faith of their heart⚠+?",
     {"+": ("אמונת הייחוד", "Weiss's judgment of the Reformers' inner belief. Their own public confession (Augsburg "
            "Confession, art. 1, 1530) affirms both the unity of God and the three persons of the Trinity.")}),
    (108, "rows", 1, "the peoples of the renewal worked", "the peoples of the renewal [the Protestant peoples] worked", {}),
    (108, "rows", 3, "when you made the gentiles an abomination,⚠1 their daughters and their wives steeped in lewdness",
     "when you deemed the sons of the gentiles detestable,⚠1 their daughters and their wives steeped in lewdness",
     {"1": ("בתתכם בני הגוים שקץ את בנותיהם ונשיהם לשטופות בזימה", "Elliptic phrase; read in the light of p. 30, where "
            "Weiss names their sons, their daughters and their wives.")}),
    (108, "rows", 3, "you would give thanks from the bottom of your heart before the Lord and before men that the harsh "
                     "judgments",
     "you would acknowledge from the bottom of your heart, before the Lord and before men, that the harsh judgments", {}),
]

units = {n: json.loads((WORK / f"u{n}.json").read_text(encoding="utf-8")) for n in (107, 108)}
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
                                     "(scripts/fix_part33_review.py)")
    (WORK / f"u{n}.json").write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
print(f"{len(EDITS)} edits applied")
