import sys, json, re
from collections import defaultdict, Counter
sys.stdout.reconfigure(encoding="utf-8")
W = r"C:\Users\ezrab\Ezra Brandt\Claude\judaica\weiss-dor-dor\data\work"
I = W + r"\italics"

REJECT = {
    ("u304", "f8", "eonim"), ("u304", "f8", "admonim"),
    ("u318", "f0", "ppiryon"), ("u318", "f0", "sah"),
    ("u327", "f5", "olomon"), ("u327", "f5", "eib"),
    ("u327", "f9", "imḥah"), ("u327", "f9", "insker"),
    ("u331", "f0", "anina"), ("u331", "f8", "attithiah"),
    ("u327", "r4", "ṣere"), ("u328", "r2", "resh"), ("u336", "f3", "alef dalet"),
}

# (unit, item, unique context, target inside context)
MANUAL = [
    ("u303", "r4", "kal va-ḥomer from a mourner", "kal va-ḥomer"),
    ("u316", "r6", "(a) Kal va-ḥomer", "Kal va-ḥomer"),
    ("u316", "r6", "rule of kal va-ḥomer", "kal va-ḥomer"),
    ("u316", "r6", "by kal va-ḥomer from", "kal va-ḥomer"),
    ("u316", "r6", "(h) Mah matzinu", "Mah matzinu"),
    ("u315", "r2", "by binyan av, or by mah matzinu", "binyan av"),
    ("u315", "r2", "or by mah matzinu", "mah matzinu"),
    ("u315", "r2", "[lamed min ha-lamed]", "lamed min ha-lamed"),
    ("u315", "f4", "derive a binyan av", "binyan av"),
    ("u316", "f4", "matter of binyan av", "binyan av"),
    ("u316", "f4", "adds a binyan av", "binyan av"),
    ("u316", "f4", "that a binyan av", "binyan av"),
    ("u316", "r0", "[al pi ha-torah]", "al pi ha-torah"),
    ("u316", "r2", "masters of rikkuv transgressed", "rikkuv"),
    ("u320", "r1", "stab an am ha-arets", "am ha-arets"),
    ("u337", "r0", "an am ha-aretz", "am ha-aretz"),
    ("u331", "f1", "[ketubbat benin dikhrin]", "ketubbat benin dikhrin"),
    ("u337", "r0", "(ketubbat benin dikhrin)", "ketubbat benin dikhrin"),
    ("u327", "f8", "[ḥasin Yah]", "ḥasin Yah"),
    ("u324", "r2", "[halakhot ketu'ot]", "halakhot ketu'ot"),
    ("u307", "r4", "halakhah ketu'ah [", "halakhah ketu'ah"),
    ("u309", "f5", "Adkhart mai avadt be-orta", "Adkhart mai avadt be-orta"),
    ("u310", "f1", "El Adon al kol ha-ma'asim", "El Adon al kol ha-ma'asim"),
    ("u327", "r4", "piyyut \"El Adon,\"", "El Adon"),
    ("u335", "r2", "Shema koli", "Shema koli"),
    ("u333", "f7", "Terem e'eneh", "Terem e'eneh"),
    ("u323", "r0", "'u-ve-hikkavetz betulot'", "u-ve-hikkavetz betulot"),
    ("u323", "r2", "formula \"tanya\"", "tanya"),
    ("u323", "r4", "El melekh ne'eman", "El melekh ne'eman"),
    ("u337", "f0", "Kanta, kaḥla", "Kanta"),
    ("u311", "r3", "barley [aviv]", "aviv"),
    ("u318", "r0", "barley [aviv]", "aviv"),
    ("u327", "r4", "the word mi applies", "mi"),
    ("u327", "f2", "[dai]", "dai"),
    ("u334", "r2", "heap [tel]", "tel"),
    # u320 f0: glossary of Karaite terms
    ("u320", "f0", "Kabbalah [tradition]", "Kabbalah"),
    ("u320", "f0", "Mah matsinu [", "Mah matsinu"),
    ("u320", "f0", "Safek [", "Safek"),
    ("u320", "f0", "Inyan [", "Inyan"),
    ("u320", "f0", "Meyuḥad [", "Meyuḥad"),
    ("u320", "f0", "Laddun [", "Laddun"),
    ("u320", "f0", "Derekh mashal [", "Derekh mashal"),
    ("u320", "f0", "Takhlit [", "Takhlit"),
    ("u320", "f0", "Romez [", "Romez"),
    ("u320", "f0", "Tena'ah [", "Tena'ah"),
    ("u320", "f0", "Tanokh⚠", "Tanokh"),
    ("u320", "f0", "Reshut or", "Reshut"),
    ("u320", "f0", "Gadol [", "Gadol"),
    ("u320", "f0", "Gezerat shavah:", "Gezerat shavah"),
    ("u320", "f0", "Sevarah [", "Sevarah"),
    ("u320", "f0", "Umdana [", "Umdana"),
    ("u320", "f0", "Ḥilluk [", "Ḥilluk"),
    ("u320", "f0", "Hokhaḥah or", "Hokhaḥah"),
    ("u320", "f0", "Ḥal, yaḥul", "Ḥal"),
]

def protected(s):
    p = [False] * len(s)
    for rx in (r"\{[^}]*\}", r"\*[^*]*\*", r"⚠\d*"):
        for mo in re.finditer(rx, s):
            for i in range(mo.start(), mo.end()):
                p[i] = True
    return p

spans = defaultdict(list)  # (u, item) -> [(a, b, src)]
for l in open(I + r"\rev2.tsv", encoding="utf-8"):
    n, k, ctx = l.rstrip("\n").split("\t", 2)
    u, it, pos = k.split()
    span = ctx.split("<<", 1)[1].split(">>", 1)[0]
    a = int(pos)
    if span.startswith("'"):
        span = span[1:]; a += 1
    if (u, it, span) in REJECT:
        continue
    spans[(u, it)].append((a, a + len(span), span))

# sugya (singular) everywhere in 302-337
ALL = {}
for u in range(302, 338):
    d = json.load(open(f"{W}\\u{u}.json", encoding="utf-8"))
    ALL[f"u{u}"] = d
    for kind, arr in (("r", d["rows"]), ("f", d["footnotes"])):
        for i, x in enumerate(arr):
            for mo in re.finditer(r"\bsugya\b", x.get("en") or ""):
                spans[(f"u{u}", f"{kind}{i}")].append((mo.start(), mo.end(), "sugya"))

def get(u, it):
    d = ALL[u]
    arr = d["rows"] if it[0] == "r" else d["footnotes"]
    return arr[int(it[1:])]

for u, it, ctx, tgt in MANUAL:
    s = get(u, it)["en"]
    c = s.count(ctx)
    assert c == 1, (u, it, ctx, c)
    a = s.index(ctx) + ctx.index(tgt)
    spans[(u, it)].append((a, a + len(tgt), tgt))

counts = Counter()
for (u, it), lst in spans.items():
    x = get(u, it)
    s = x["en"]
    prot = protected(s)
    lst = sorted(set(lst), key=lambda t: (t[0], -t[1]))
    merged = []
    for a, b, t in lst:
        assert s[a:b] == t, (u, it, a, t, s[a:b])
        if any(prot[a:b]):
            print("SKIP protected", u, it, t); continue
        if merged and a < merged[-1][1]:
            if b > merged[-1][1]:
                merged[-1] = (merged[-1][0], b)
            continue
        merged.append((a, b))
    for a, b in reversed(merged):
        s = s[:a] + "*" + s[a:b] + "*" + s[b:]
    x["en"] = s
    counts[u] += len(merged)

for u, d in ALL.items():
    with open(f"{W}\\{u}.json", "w", encoding="utf-8") as f:
        json.dump(d, f, ensure_ascii=False, indent=1)
print(" ".join(f"{u}:{counts[u]}" for u in sorted(ALL)))
print("total", sum(counts.values()))
