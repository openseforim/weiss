"""tz (Sefaria's standard forms) for tractate names, Torah portions, common halakhic words, Sefer Yetzirah and
Sefer ha-Mitzvot, in all five volumes (owner, 03-Dec-2026). ẓ stays in names of people and places and other titles."""
import glob, json, re, sys, collections
sys.stdout.reconfigure(encoding="utf-8")
M = {"Bava Meẓia": "Bava Metzia", "Bava Meẓi'a": "Bava Metzia", "Bava Metzi'a": "Bava Metzia", "Bava Metsi'a": "Bava Metzia",
     "Beiẓah": "Beitzah", "Beẓah": "Beitzah", "Betzah": "Beitzah",
     "miẓvah": "mitzvah", "Miẓvah": "Mitzvah", "Miẓvot": "Mitzvot", "Miẓvat": "Mitzvat",
     "maẓẓah": "matzah", "maẓẓot": "matzot", "Maẓẓot": "Matzot", "Maẓẓah": "Matzah",
     "ẓiẓit": "tzitzit", "Ẓiẓit": "Tzitzit", "ḥaliẓah": "ḥalitzah", "ḥaliẓot": "ḥalitzot", "Ḥaliẓah": "Ḥalitzah",
     "ḥameẓ": "ḥametz", "Ḥameẓ": "Ḥametz", "mukẓeh": "muktzeh", "Mukẓeh": "Muktzeh",
     "areẓ": "aretz", "ereẓ": "eretz", "Ereẓ": "Eretz", "ẓedakah": "tzedakah", "ẓibbur": "tzibbur",
     "Meẓora": "Metzora", "Teẓe": "Tetze", "Yeẓe": "Yetze", "Mi-Keẓ": "Mikketz", "Mikkeẓ": "Mikketz",
     "Teẓavveh": "Tetzaveh", "Niẓavim": "Nitzavim", "Ẓav": "Tzav", "He-Ḥaluẓ": "He-Ḥalutz", "Yeẓirah": "Yetzirah"}
# words joined by a hyphen prefix (ha-Miẓvot, u-Maẓẓah, ha-areẓ, Va-Yeẓe) are matched as the part after the hyphen
pat = re.compile(r"(?<![A-Za-zḤḥẒẓ'])(" + "|".join(sorted(map(re.escape, M), key=len, reverse=True)) + r")(?![A-Za-zḤḥẒẓ])")
c, files = collections.Counter(), 0
for f in sorted(glob.glob("data/work/u[0-9][0-9][0-9].json")):
    t = open(f, encoding="utf-8").read()
    d = json.loads(t)
    if "rows" not in d:
        continue
    ch = 0
    for grp in ("rows", "footnotes"):
        for r in d.get(grp, []):
            new = pat.sub(lambda m: (c.update([m.group(1)]), M[m.group(1)])[1], r["en"])
            if new != r["en"]:
                r["en"] = new; ch += 1
            for v in r.get("notes", {}).values():
                nn = pat.sub(lambda m: (c.update([m.group(1)]), M[m.group(1)])[1], v["note"])
                if nn != v["note"]:
                    v["note"] = nn; ch += 1
    if ch:
        json.dump(d, open(f, "w", encoding="utf-8"), ensure_ascii=False, indent=1); files += 1
print(files, "files;", sum(c.values()), "changes;", dict(c.most_common()))
