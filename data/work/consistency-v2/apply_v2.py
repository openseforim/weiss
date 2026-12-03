"""Consistency pass, vol. 2 (u101-u194), 03-Dec-2026. Rules 1-5, 7 by an explicit list; rule 6 (italics) by a
reviewed list of transliterated tokens (from find2.py's types.tsv). Writes data/work/consistency-v2.tsv.

  py -3.13 -I data/work/consistency-v2/apply_v2.py          (dry run: prints counts, writes the TSV to the folder)
  py -3.13 -I data/work/consistency-v2/apply_v2.py --apply  (backs up and writes the unit files)
"""
import collections
import json
import re
import shutil
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parents[3]
WORK = ROOT / "data" / "work"
BACK = WORK / "consistency-backup"
APPLY = "--apply" in sys.argv

# ---- rules 1-5, 7: (unit, unique old text, new text, rule, note) ----------------------------------------------
EXPLICIT = [
    (160, "the new messianic community", "the new Christian community", "3", "העדה החדשה המשיחית"),
    (109, "of [the Laws of] Kilayim", "of [Hilkhot] Kilayim", "5", "פ\"ז ה\"ג מכלאים"),
    (109, "of [the Laws of] Shabbat", "of [Hilkhot] Shabbat", "5", "פ\"ו הכ\"ד משבת"),
    (128, "*Halakhot Gedolot*, Laws of Mi'un", "*Halakhot Gedolot*, Hilkhot Mi'un", "5", "בה\"ג הל' מאון"),
    (136, "to the Laws of Mezuzah", "to Hilkhot Mezuzah", "5", "להל' מזוזה"),
    (160, "(Laws of Fasts)", "(Hilkhot Ta'aniyyot)", "5", "הל' תעניות"),
    (192, "(Laws of Fasts)", "(Hilkhot Ta'aniyyot)", "5", "הל' תעניות"),
    (189, "in the Laws of the Torah Scroll of Alfasi", "in Hilkhot Sefer Torah of Alfasi", "5", "בהלכות ס\"ת של הרי\"ף"),
    (141, "Sifra Metsora", "Sifra Metzora", "7", "ts -> house form tz (as Metzora elsewhere in vol. 2)"),
    (141, "Sifra Tsav", "Sifra Tzav", "7", "ts -> house form tz"),
    (173, "Sifra Metsora", "Sifra Metzora", "7", "ts -> house form tz"),
    (173, "Bava Metsi'a", "Bava Metzi'a", "7", "ts -> house form tz"),
    (173, "Tosefta Beitsah", "Tosefta Beitzah", "7", "ts -> house form tz"),
    (173, "Yerushalmi Beitsah", "Yerushalmi Beitzah", "7", "ts -> house form tz"),
    (173, "Beitsah 33a", "Beitzah 33a", "7", "ts -> house form tz"),
    (168, "at ḥalitsah", "at ḥalitzah", "7", "ts -> house form tz"),
    (164, "[peirot tsevurin]", "[peirot ẓevurin]", "7", "ts -> ẓ"),
    (162, "Tsadi.", "Ẓadi.", "7", "index letter heading; ts -> ẓ"),
    (194, "Tsadi.", "Ẓadi.", "7", "index letter heading; ts -> ẓ"),
]
LEFT = [
    ("u149 v2_07_182:fn3; u182 v2_08_22:fn3", "1", "land of Edom / chiefs of Edom", "left: biblical Edom (Genesis 36)"),
    ("u160 v2_07_230:fn2; u191 v2_10_16:fn2", "1", "Caesarea, daughter of Edom", "left: quotation of Megillah 6a (Edom = Rome there); owner may want 'daughter of Edom [i.e., Rome]'"),
    ("u149 v2_07_182:20; u182 v2_08_22:20", "5", "Laws of the Physicians", "left: Yerushalmi's name of a collection, not a code section (u181 has Hilkhot ha-Rof'im)"),
    ("u190 v2_10_11:1", "5", "the laws of Derekh Eretz", "left: collection of baraitot, not a code section"),
    ("vol. 2", "7", "tz (Metzia, Beitzah, Tzav, He-Ḥalutz ...)", "left: tz is the house form of vols. 1-3 (vol. 3 has Metzia 128x); only ts was changed. A few ẓ forms (He-Ḥaluẓ, Ẓevi, Beẓah, Meẓora) exist beside tz forms; owner to decide one form"),
    ("vol. 2", "2", "Ishmael", "none: only R. Ishmael and the son of Bar Kokhba's time (Simeon and Ishmael, Sanhedrin) occur"),
    ("vol. 2", "4", "holy tongue", "none found"),
]

# ---- rule 6 --------------------------------------------------------------------------------------------------
ACCEPT = set("""
pisqa piska parashah parashat parashiyyot terumah va-ḥomer gezerah shavah terefah terefot middot middah pilpul pilpulim
tanu rabbanan ḥalitzah ḥalitzot havayot havayah ḥallah ḥallot hekkesh hekkeshim hekesh heqqesh masoret la-masoret
notarikon binyan eruv eruvin yesh mazikin tefillin orlah sotah prozbul prosbul tana tani tanina tanya le-totafot totafot
la-mikra la-miqra akh rak lulav lulavim matzah matzot derekh karet kav ovin remez ketubbah ketubah kil'ayim kilayim
mamzer mezuzah minim nevelah nevelot pe'ah shofar ḥaver ḥazakah derashah derashot etrog hadar leḥem litra maneh mitzvah
mitzvot muktzeh pega perash perat revi'it shevut shevutim ḥazzan ḥazzanim ḥazzana ḥullin asmakhta bikkurim aḥer
lemor le'mor mi-ma'al mi-neged ke-neged nami hakhi olelot se'ah semukhim semukhin tzitzit zimmah adon adun ve-adon ve-adun
afilu agunah agunot arayot arukhot rakkot aval de-khetiv demai denar ehyeh gamin etin gematriot ḥamurot doreshei
hoshi'ah itti ketu'ot qeṭi'ot qeṭu'ot kevateh kiddushin maror matzinu ba-meh melog metzukim mi'un mi'ut mi-divrei
mikhsat mikveh minut minḥah ha-minḥah mishrat anavim naḥam nevukhim nikhsei retushin otahen me-otahen pardes pega'im
polemos rakin revi'ah ribbui u-mi'ut sela semadar shedim shor shtut tishteh tisteh trapezin tzedakah
ve-alehem ve-hu ve-im ye'akhel ya'akhil yetamme yitma ḥamushim ḥatnenu afael akhin aqal aqalin aqalqalot amarkalim
androgynos apotiqi diyatiqi ashekh aylonit aḥerim ba'alei terisin ba-elim ba-illemim illemim elim ba-ḥova ba-zeh
le-aʿbara be-aramyuta bara be-vigdo vah be-matnita be-aḥad bnot kikim burgani dema diatheke hypotheke dofek golel
eino inyan epikorsim epikorsut ervat eḥad zeh fructus pendentes percepti separati nullius dereticatae gavlul gilui
ha-'osheq ha-oshek ha-davah be-niddatah ha-motzi ha-tzaddik halakhta harnirk tianus havei he'etiku higgid ishut
kafosin kefusin kelusin kloskin kansu kanasti konsin kerazim kedetanu kedetanya lekhedetanu lekhedetanya kelalin
u-feratin u-ferat reva'i kini matnita kodesh hillulim kozbiyot kulhu le-akalkalot le-akel le-etano le-maḥar le-olam
lektika lelammedkha lema mesayya mashakh negad nagad ngd mshkh massekhet mativ megilta meitivei mekhilteh melammed
meshikhah meshushot nemushot mesolelot meturgeman millu'im mish'arotam mish'iritam modim muries peirot meḥubarin
telushin ẓevurin pereq peritzim petiḥot poryon qodshekha de-aggadta sadran se'ur siduk sedeh ha-ba'al sefiaḥ sefiḥim
sefiḥin sekhvi setamot shavin shevu'ayim shiv'im shidra sifrei kosmin to'in to'im stratiotai sugya sugyot ta'am
ke-ikkar talmuda tereisar apei hilkheta ha-olam soferim tikrei tiqrei tipsha'ei tirosh tumtum tzivui tzova u-khetiv
batreih hakha va-ho ve-ha'avartem ve-hayu ve-khol ve-ramineh ve-tana ve-tani ve-tanu ve-tanya veha ḥaif reisheih yarod
yat yemim omerim yeteret yiḥud yode'im ḥakham ḥalak ḥalal ḥaroset ḥavarburotav ḥayyah ḥayyot ḥitzonah ṭevel kallah
mishpat nosh hena hennah hayah taḥash temimah zevul vivaria antichresis ranak bardas erelim yathon sefiaḥ
ha-dir ha-dar idor oti otam atem kol ha-aretz ha-arets ke-shem mi-shmeh di-fulani li-fulani aitiveh
maftir haftarah havdalah talit mattirin et-hen
""".split())
CTX = set("""et gam min av ra oni am amei kal qal em mai bat ani tuna mi beit eretz tikkun res al ha lo ta shema leh na bein
ki ve-ka melekh ve-eḥad sof davar""".split())
CAPOK = {"Motzi", "Kal", "Qal", "Gezerah", "Tikkun", "Akh", "Em", "Al", "Yesh", "Bavla'ei", "Ani", "Pega", "Akhin", "Etin"}
CAPACC = {"Akhin", "Etin"}
# standalone short words, by pattern (group 1 = the word to italicize)
MANUAL = [
    r"\bevery (et)\b", r"\bexpounding (et) and gam\b", r"\bexpounding et and (gam)\b", r"\bevery et and (gam)\b",
    r"\bat times (et)\b", r"\bevery (gam)\b", r"\bcertain (min)\b", r"\bthis (min)\b", r"\bword (min)\b",
    r"\b(min) and \*?aḥer", r"s\.v\. [\"“](mi)[\"”,]", r"\bas (et)-hen\b", r"\b(ta shema)\b", r"\"(et)\" of",
    r"“(et)” of", r"\b(lo sof davar)\b",
]
NOT = {"be-Rabbi", "ha-Alexandri", "ve-Alexandri", "yod-he", "u-Matzah", "ve-R"}

TOK = re.compile(r"[A-Za-zḥẓṭṣḤẒṬṢʿʾ'’\-]+")


def masked(s):
    m = list(s)
    for rx in (r"\{[^}]*\}", r"\*[^*]*\*", r"⚠\d*"):
        for mo in re.finditer(rx, s):
            for i in range(mo.start(), mo.end()):
                m[i] = " "
    return "".join(m)


def status(tok):
    if tok in NOT:
        return "N"
    key = tok.replace("ʿ", "")
    low = key.lower()
    cap = key[:1].isupper()
    if not cap and (key in ACCEPT or tok in ACCEPT):
        return "A"
    if cap and tok in CAPACC:
        return "A"
    if cap and tok in CAPOK:
        return "C"
    if not cap and low in CTX:
        return "C"
    return "N"


def italicize(s):
    ms = masked(s)
    toks = []
    for mo in TOK.finditer(ms):
        a, b = mo.start(), mo.end()
        while b > a and ms[b - 1] in "'’-":
            b -= 1
        while a < b and ms[a] in "'’-":
            a += 1
        if a < b:
            toks.append((a, b, ms[a:b], status(ms[a:b])))
    spans = []
    i = 0
    while i < len(toks):
        if toks[i][3] == "N":
            i += 1
            continue
        j = i
        while j + 1 < len(toks) and toks[j + 1][3] != "N" and ms[toks[j][1]:toks[j + 1][0]] == " ":
            j += 1
        run = toks[i:j + 1]
        if any(t[3] == "A" for t in run):
            spans.append((run[0][0], run[-1][1]))
        i = j + 1
    for rx in MANUAL:
        for mo in re.finditer(rx, ms):
            g = 1 if mo.groups() else 0
            a, b = mo.span(g)
            if not any(x <= a < y or x < b <= y for x, y in spans):
                spans.append((a, b))
    spans.sort()
    out = s
    for a, b in reversed(spans):
        out = out[:a] + "*" + out[a:b] + "*" + out[b:]
    return out, [s[a:b] for a, b in spans]


def main():
    log = []
    cnt = collections.Counter()
    words = collections.Counter()
    used = collections.Counter()
    for u in range(101, 195):
        p = WORK / f"u{u}.json"
        if not p.exists():
            continue
        d = json.loads(p.read_text(encoding="utf-8"))
        changed = False
        for kind, arr in (("r", d["rows"]), ("f", d["footnotes"])):
            for it in arr:
                ref = it["start"] if kind == "r" else f"{it['page']}:fn{it['n']}"
                s = it["en"]
                for (uu, old, new, rule, note) in EXPLICIT:
                    if uu == u and old in s:
                        n = s.count(old)
                        s = s.replace(old, new)
                        used[(uu, old)] += n
                        cnt[rule] += n
                        log.append((f"u{u}", ref, rule, old, new + (f" ({note})" if note else "")))
                new, ws = italicize(s)
                if ws:
                    assert new.replace("*", "") == s.replace("*", ""), (u, ref)
                    assert new.count("*") % 2 == 0, (u, ref)
                    cnt["6"] += len(ws)
                    words.update(ws)
                    log.append((f"u{u}", ref, "6", "", "; ".join(f"*{w}*" for w in ws)))
                if new != it["en"]:
                    old_en = it["en"]
                    assert len(re.findall(r"[.?!]", old_en)) == len(re.findall(r"[.?!]", new)), (u, ref)
                    assert re.findall(r"\{[^}]*\}|⚠\d+", old_en) == re.findall(r"\{[^}]*\}|⚠\d+", new), (u, ref)
                    it["en"] = new
                    changed = True
        if changed and APPLY:
            BACK.mkdir(exist_ok=True)
            if not (BACK / p.name).exists():
                shutil.copy2(p, BACK / p.name)
            with open(p, "w", encoding="utf-8") as f:
                json.dump(d, f, ensure_ascii=False, indent=1)
    for (uu, old, new, rule, note) in EXPLICIT:
        if not used[(uu, old)]:
            print("NOT FOUND", uu, old)
    out = WORK / "consistency-v2.tsv" if APPLY else WORK / "consistency-v2" / "dry.tsv"
    with open(out, "w", encoding="utf-8-sig") as f:
        f.write("unit\trow_or_footnote\trule\told\tnew_or_left\n")
        for r in log:
            f.write("\t".join(r) + "\n")
        for r in LEFT:
            f.write(f"{r[0]}\t\t{r[1]}\t{r[2]}\t{r[3]}\n")
    print(dict(cnt))
    with open(WORK / "consistency-v2" / "italic_words.tsv", "w", encoding="utf-8") as f:
        for w, n in words.most_common():
            f.write(f"{n}\t{w}\n")


main()
