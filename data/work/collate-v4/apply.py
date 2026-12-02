import sys, json, re
sys.stdout.reconfigure(encoding="utf-8")
from pathlib import Path
R = Path(r"C:\Users\ezrab\Ezra Brandt\Claude\judaica\weiss-dor-dor")
W = R / "data" / "work"
HE = R / "data" / "he"

units = {}
def U(u):
    if u not in units:
        units[u] = json.loads((W / f"{u}.json").read_text(encoding="utf-8"))
    return units[u]
def item(u, it):
    kind, i = it[0], int(it[1:])
    return (U(u)["rows"] if kind == "r" else U(u)["footnotes"])[i]

def remove_mark(obj, n):
    n = int(n)
    en = obj["en"]
    cnt = len(re.findall(rf"⚠{n}(?!\d)", en))
    assert cnt == 1, (n, cnt, en[:80])
    en = re.sub(rf"⚠{n}(?!\d)", "", en)
    nums = sorted(int(k) for k in obj["notes"])
    del obj["notes"][str(n)]
    for k in nums:
        if k > n:
            en = re.sub(rf"⚠{k}(?!\d)", f"⚠{k-1}", en)
            obj["notes"][str(k-1)] = obj["notes"].pop(str(k))
    obj["notes"] = {str(k): obj["notes"][str(k)] for k in sorted(int(x) for x in obj["notes"])}
    obj["en"] = en

def note(obj, n, text, he=None, append=False):
    nt = obj["notes"][str(n)]
    if append:
        nt["note"] = nt["note"].rstrip() + " " + text
    else:
        nt["note"] = text
    if he is not None:
        nt["he"] = he

def en_rep(obj, old, new):
    c = obj["en"].count(old)
    assert c == 1, (old, c)
    obj["en"] = obj["en"].replace(old, new)

def he_rep(stem, old, new):
    p = HE / f"{stem}.txt"
    t = p.read_text(encoding="utf-8")
    assert t.count(old) == 1, (stem, old, t.count(old))
    p.write_text(t.replace(old, new), encoding="utf-8", newline="\n")

# ---------- Hebrew files ----------
he_rep("v4_02_17", "והחליף", "וחלף")
he_rep("v4_03_12", "שם 58", "שם 53")
he_rep("v4_03_21", 'ח"א 1 ', 'ח"א 91 ')
he_rep("v4_04_07", "בספר בריתא", "בספר ברייתא")
he_rep("v4_04_27", "נדע מרחק", "נדע מדתם")
he_rep("v4_04_28", '(מ"ק כו)', '(מ"ק כ.)')
he_rep("v4_05_06", "אפריון עש' ח\"ב", 'אפריון עשה ח"ב')
he_rep("v4_05_16", "בנספחות (!))", "בנספחות 1(!))")
he_rep("v4_05_20", "הלא אמרתם", "תקף אמרתם")
he_rep("v4_05_20", "חמש נסתרו", "ונסתרו")
he_rep("v4_05_20", "ומעשקו", "ומעשהו")
he_rep("v4_05_20", "התכים", "התמים")
he_rep("v4_05_21", "האשם.", "ואשמו.")

# ---------- notes and English (edits first, removals last, highest number first) ----------
# u302
note(item("u302", "f5"), 1, "RSL reads בני' clearly; the abbreviation is rendered by sense ('the text of').")
remove_mark(item("u302", "f0"), 1)
# u303
note(item("u303", "f1"), 1, "(RSL also unclear.)", append=True)
remove_mark(item("u303", "f3"), 1)
# u304
note(item("u304", "f4"), 1, "RSL also reads שרבן.", append=True)
# u305
o = item("u305", "f3")
note(o, 3, "RSL (Vilna 1904) reads (ש\"ת סי' ל\"ט), i.e. *Sha'arei Teshuvah*.", append=True)
remove_mark(o, 2)
remove_mark(item("u305", "f1"), 2)
# u306
note(item("u306", "r3"), 1, "RSL also reads הזרע.", append=True)
note(item("u306", "f9"), 1, "(RSL also unclear.)", append=True)
remove_mark(item("u306", "f8"), 1)
# u307
o = item("u307", "r0")
note(o, 2, "(RSL also reads הינא.)", append=True)
remove_mark(o, 1)
remove_mark(item("u307", "f3"), 1)
remove_mark(item("u307", "f8"), 1)
# u308
o = item("u308", "f1")
en_rep(o, "p. 58;⚠3", "p. 53;⚠3")
remove_mark(o, 3)
# u309
o = item("u309", "r2")
en_rep(o, "part 1, 1;⚠2", "part 1, 91;⚠2")
note(o, 1, "(RSL also reads כלי.)", append=True)
remove_mark(o, 2)
remove_mark(item("u309", "f3"), 2)
note(item("u309", "f4"), 1, "(RSL also unclear.)", append=True)
# u310
remove_mark(item("u310", "f4"), 1)
# u311
remove_mark(item("u311", "f0"), 2)
note(item("u311", "f1"), 3, "RSL and Daat read ברייתא clearly; והכם so printed in both; rendering tentative.",
     he="והכם בספר ברייתא שלו הנק' מחוצה, מספרת באר היטב")
note(item("u311", "f4"), 1, "(RSL also unclear.)", append=True)
# u312
note(item("u312", "r2"), 3, "(RSL also unclear.)", append=True)
# u313
o = item("u313", "r2")
note(o, 1, "(RSL has the same gap.)", append=True)
note(o, 2, "RSL reads פקודי clearly; the sense is unclear, rendered 'appointed'. It may be part of a name or title in the quoted source.")
note(item("u313", "r3"), 1, "(RSL also unclear.)", append=True)
note(item("u313", "r5"), 3, "(In RSL the ! is faint; p. 89 has the same 1(!).)", append=True)
note(item("u313", "f2"), 1, "(RSL also unclear.)", append=True)
# u314
o = item("u314", "f2")
note(o, 1, "RSL also reads ותם.", append=True)
note(o, 2, "RSL also reads כ\"ש.", append=True)
note(item("u314", "f4"), 1, "(RSL also unclear.)", append=True)
# u315
note(item("u315", "r0"), 1, "RSL reads the same.", append=True)
o = item("u315", "r1")
en_rep(o, "so that we may know⚠1 in what way", "so that we may know their measure,⚠1 in what way")
remove_mark(o, 1)
note(item("u315", "r3"), 1, "RSL reads the same.", append=True)
o = item("u315", "f4")
en_rep(o, "(Mo'ed Katan 26⚠2)", "(Mo'ed Katan 20a⚠2)")
remove_mark(o, 2)
# u317
note(item("u317", "r1"), 2, "(RSL also unclear; it looks like שז.)", append=True)
remove_mark(item("u317", "r2"), 1)
# u318
remove_mark(item("u318", "f0"), 1)
note(item("u318", "f1"), 1, "RSL also reads צ:.", append=True)
remove_mark(item("u318", "f5"), 2)
# u319
o = item("u319", "r4")
en_rep(o, "in the Appendices (!)⚠1)", "in the Appendices 1(!)⚠1)")
note(o, 1, "RSL reads בנספחות 1(!) clearly, as on p. 60; no further page number is given.",
     he="(סהל בן מצליח בנספחות 1(!))")
note(item("u319", "r5"), 1, "RSL reads סלסול תיקונם clearly; an obscure rhymed phrase of Hadassi, rendered by sense.")
remove_mark(item("u319", "f0"), 1)
remove_mark(item("u319", "f1"), 1)
# u320 r1
o = item("u320", "r1")
en_rep(o, '"Did you not say⚠3, as they said,', '"You have indeed said⚠3, as they said,')
note(o, 3, "RSL reads תקף clearly (Daat unreadable under the show-through); sense uncertain, rendered 'you have indeed said'.",
     he="תקף אמרתם")
en_rep(o, "who ...⚠4?", "who transgressed and hid themselves⚠4?")
note(o, 4, "RSL reads אשר עברו / ונסתרו clearly; rendering tentative.", he="אשר עברו / ונסתרו")
remove_mark(o, 2)
# u320 r2
o = item("u320", "r2")
en_rep(o, "his dealings⚠1", "his conduct⚠1")
en_rep(o, "did not do so; the fault⚠4 [was theirs].", "did not do so, and they were at fault.⚠4")
remove_mark(o, 4)
remove_mark(o, 3)
remove_mark(o, 2)
remove_mark(o, 1)

for u, d in units.items():
    (W / f"{u}.json").write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8", newline="\n")
print("units written:", sorted(units))
