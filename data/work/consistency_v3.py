"""Consistency pass, vol. 3 (u201-u260), 03-Dec-2026. Explicit, checked replacements only."""
import sys, json, re, shutil, csv
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
W = Path(__file__).resolve().parent
BK = W / "consistency-backup"
BK.mkdir(exist_ok=True)

# (unit, kind, key, old, new, rule)
E = [
 # Rule 1: Edom = Rome in Weiss's own words (Tanhuma discussion); quotations keep Edom
 (249, "row", "v3_11_15:35", "the second the decree of Edom;", "the second the decree of Rome [lit. Edom];", "1 Edom"),
 (249, "row", "v3_11_15:35", "Hadrian, king of Edom,", "Hadrian, king of Rome [lit. Edom],", "1 Edom"),
 # Rule 2: Ishmael / Mohammedans
 (229, "fn", "v3_07_12:20", "under an Ishmaelite than", "under an Ishmaelite [Arab] than", "2 Ishmael"),
 (248, "fn", "v3_11_10:17", "the kingdom of the Mohammedans", "the kingdom of the Muslims", "2 Ishmael"),
 (253, "row", "v3_11_36:1", "a Mohammedan house of prayer", "a Muslim house of prayer", "2 Ishmael"),
 (253, "row", "v3_11_36:1", "under the rule of Ishmael,", "under the rule of the Muslims [lit. Ishmael],", "2 Ishmael"),
 (253, "fn", "v3_11_37:24", "the kingdom of Ishmael.", "the kingdom of the Muslims [lit. Ishmael].", "2 Ishmael"),
 # Rule 5: Laws of X -> Hilkhot X (Hebrew checked: הל' / ה' ...)
 (241, "row", "v3_09_16:3", "end of Laws of Niddah", "end of Hilkhot Niddah", "5 Hilkhot"),
 (242, "row", "v3_09_19:1", "(Laws of Keri'at Shema 3:6)", "(Hilkhot Keri'at Shema 3:6)", "5 Hilkhot"),
 (242, "row", "v3_09_19:1", "(Laws of Nedarim 7:5;", "(Hilkhot Nedarim 7:5;", "5 Hilkhot"),
 (242, "row", "v3_09_19:1", "(Laws of Me'ilah 6:4)", "(Hilkhot Me'ilah 6:4)", "5 Hilkhot"),
 (242, "row", "v3_09_19:1", "(Laws of Yom Tov 8:16)", "(Hilkhot Yom Tov 8:16)", "5 Hilkhot"),
 (242, "row", "v3_09_20:37", "(Laws of Mamrim 2:1,", "(Hilkhot Mamrim 2:1,", "5 Hilkhot"),
 (242, "fn", "v3_10_03:2", "ch. 27 of Laws of Mekhirah", "ch. 27 of Hilkhot Mekhirah", "5 Hilkhot"),
 # Rule 5: Mishneh Torah sections in roman, not italic; נזירות = Nezirut
 (241, "row", "v3_09_16:3", "*Hilkhot Issurei Bi'ah*", "Hilkhot Issurei Bi'ah", "5 Hilkhot roman"),
 (241, "row", "v3_09_17:37", "*Hilkhot Yibbum*", "Hilkhot Yibbum", "5 Hilkhot roman"),
 (241, "row", "v3_09_17:37", "*Hilkhot Nezirot*", "Hilkhot Nezirut", "5 Hilkhot roman + name (Hebrew נזירות)"),
 (241, "row", "v3_09_17:37", "*Hilkhot Terumot*", "Hilkhot Terumot", "5 Hilkhot roman"),
 (241, "row", "v3_09_17:37", "*Hilkhot Korban Pesaḥ*", "Hilkhot Korban Pesaḥ", "5 Hilkhot roman"),
 (241, "row", "v3_09_17:37", "*Hilkhot Parah*", "Hilkhot Parah", "5 Hilkhot roman"),
 (241, "row", "v3_09_17:37", "*Hilkhot Shekhenim*", "Hilkhot Shekhenim", "5 Hilkhot roman"),
 (241, "row", "v3_09_17:37", "*Hilkhot Sheluḥin*", "Hilkhot Sheluḥin", "5 Hilkhot roman"),
 (241, "row", "v3_09_17:37", "*Hilkhot Mekhirah*", "Hilkhot Mekhirah", "5 Hilkhot roman"),
 (241, "row", "v3_09_17:37", "*Hilkhot Genevah*", "Hilkhot Genevah", "5 Hilkhot roman"),
 (241, "fn", "v3_09_18:9", "*Hilkhot Yesodei ha-Torah*", "Hilkhot Yesodei ha-Torah", "5 Hilkhot roman"),
 (241, "fn", "v3_09_18:9", "*Hilkhot Tzitzit*", "Hilkhot Tzitzit", "5 Hilkhot roman"),
 (241, "fn", "v3_09_18:9", "*Hilkhot Avodah Zarah*", "Hilkhot Avodah Zarah", "5 Hilkhot roman"),
 (241, "fn", "v3_09_18:9", "*Hilkhot Na'arah Betulah*", "Hilkhot Na'arah Betulah", "5 Hilkhot roman"),
 (241, "fn", "v3_09_18:9", "*Hilkhot Arakhin va-Ḥaramin*", "Hilkhot Arakhin va-Ḥaramin", "5 Hilkhot roman"),
 (249, "fn", "v3_11_18:36", "*Hilkhot Teshuvah*", "Hilkhot Teshuvah", "5 Hilkhot roman"),
]

LEFT = [
 (212, "row v3_03_26:27", "1 Edom", "Caesarea daughter of Edom", "left: the sages' place-name קסרין בת אדום, quoted"),
 (212, "row v3_03_26:27", "1 Edom", "Herod the Idumean", "left: Idumean (rule 1)"),
 (226, "fn v3_06_17:26", "1 Edom", "so Edom with blood", "left: quotation of the midrash (eschatological Edom)"),
 (248, "fn v3_11_10:17", "1/2", "mentions Edom and Ishmael", "left: names the words of the midrash Zunz cites"),
 (249, "row v3_11_15:35", "1 Edom", "neither Greece nor Edom ruled ... neither Edom nor Greece", "left: quotation of the Tanḥuma"),
 (249, "row v3_11_15:35", "1 Edom", "Edom precedes Greece", "left: about the word order in the quotation"),
 (253, "row v3_11_36:1", "2 Ishmael", "the children of Ishmael are destined", "left: quotation of Pirkei de-R. Eliezer"),
 (224, "row v3_06_10:13 / u255 v3_12_04:24", "2 Ishmael", "Abraham does not save Ishmael", "left: biblical Ishmael"),
 (250, "row v3_11_19:31", "5 Hilkhot", "*Hilkhot Gerim ve-Avadim*, *Hilkhot Tzitzit, Tefillin u-Mezuzot*", "left: titles of Minor Tractates, not code sections"),
 (241, "fn v3_09_18:9", "5 Hilkhot", "*Halakhot Ketanot*", "left: title of a part of the Mordekhai"),
 (0, "vol. 3", "7 ẓ", "tz (435 cases: Metzia, Beitzah, mitzvah, Tzedek ...)", "left: vol. 3 has no ts or ṣ; tz is used all through it and in vols. 4-5; owner to decide"),
]

ENDS = re.compile(r"(?<!\blit)[.?!]")

def check_same(old, new):
    assert len(ENDS.findall(old)) == len(ENDS.findall(new)), (old, new)

units = {}
for u, kind, key, old, new, rule in E:
    if u not in units:
        p = W / f"u{u:03d}.json"
        units[u] = json.load(open(p, encoding="utf-8"))
    d = units[u]
    if kind == "row":
        objs = [r for r in d["rows"] if r["start"] == key]
    else:
        objs = [f for f in d["footnotes"] if f"{f['page']}:{f['n']}" == key]
    assert len(objs) == 1, (u, key)
    o = objs[0]
    c = o["en"].count(old)
    assert c == 1, (u, key, old, c)
    check_same(old, new)
    toks = re.findall(r"\{[^}]+\}|⚠\d+", o["en"])
    o["en"] = o["en"].replace(old, new)
    assert toks == re.findall(r"\{[^}]+\}|⚠\d+", o["en"])

if "--write" in sys.argv:
    for u, d in units.items():
        p = W / f"u{u:03d}.json"
        b = BK / p.name
        if not b.exists():
            shutil.copy2(p, b)
        with open(p, "w", encoding="utf-8") as f:
            json.dump(d, f, ensure_ascii=False, indent=1)
    with open(W / "consistency-v3.tsv", "w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f, delimiter="\t")
        w.writerow(["unit", "row_or_footnote", "rule", "old", "new"])
        for u, kind, key, old, new, rule in E:
            w.writerow([f"u{u:03d}", f"{kind} {key}", rule, old, new])
        for u, where, rule, old, why in LEFT:
            w.writerow([f"u{u:03d}" if u else "", where, rule, old, why])
    print(f"written: {len(E)} changes in {len(units)} units, {len(LEFT)} left")
else:
    print(f"dry run OK: {len(E)} changes in {len(units)} units")
