"""Editor's calls for two notes that have no printed call (p. 236 n. 4, p. 243 n. 6), placed by sense / by the gap
in the print, with a ⚠ note in the English (as unit 419 did for p. 87 n. 5)."""
import json, re, sys
sys.stdout.reconfigure(encoding="utf-8")

def he(stem, old, new):
    p = f"data/he/{stem}.txt"; t = open(p, encoding="utf-8").read()
    assert t.count(old) == 1, (stem, old); open(p, "w", encoding="utf-8").write(t.replace(old, new))

def renum(r):
    order = []
    for k in re.findall(r"⚠(\d+)", r["en"]):
        if k not in order: order.append(k)
    m = {k: str(i + 1) for i, k in enumerate(order)}
    r["en"] = re.sub(r"⚠(\d+)", lambda x: "⚠" + m[x.group(1)], r["en"])
    r["notes"] = {m[k]: r["notes"][k] for k in order}

def en(unit, old, token, nhe, note):
    p = f"data/work/u{unit}.json"; d = json.load(open(p, encoding="utf-8"))
    hits = [r for r in d["rows"] if old in r["en"]]
    assert len(hits) == 1, (unit, old, len(hits)); r = hits[0]
    k = str(max([int(x) for x in r["notes"]] + [0]) + 1)
    r["en"] = r["en"].replace(old, old + token + "⚠" + k, 1); r["notes"][k] = {"he": nhe, "note": note}
    renum(r); json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)

he("v5_12_17", "או של זמן מאוחר.", "או של זמן מאוחר 4).")
en(448, "or of a later time", "{v5_12_17:4}", "או של זמן מאוחר 4)",
   "Editor's call: no call 4) is printed in the body of p. 236; placed here by sense (note 4 lists more of these sages).")
# the note on footnote 4 in u448 said 'No token placed': update it
d = json.load(open("data/work/u448.json", encoding="utf-8"))
for f in d["footnotes"]:
    for k, v in f.get("notes", {}).items():
        v["note"] = v["note"].replace("No token placed.", "Editor's call placed there.")
json.dump(d, open("data/work/u448.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)

he("v5_13_05", "(סי' קנ\"א). קצת", "(סי' קנ\"א) 6). קצת")
en(450, "Maharil filled his place after him (§151)", "{v5_13_05:6}", "(סי' קנ\"א) 6)",
   "Editor's call: no call 6) is printed on p. 243; the print leaves a space after (סי' קנ\"א), where the call stands here.")
print("done")
