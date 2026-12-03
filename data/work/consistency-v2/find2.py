"""Vol. 2 italics candidates (consistency pass 03-Dec-2026). Writes hits.tsv and types.tsv."""
import sys, json, re, collections
sys.stdout.reconfigure(encoding="utf-8")
from wordfreq import zipf_frequency
W = r"C:\Users\ezrab\Ezra Brandt\Claude\judaica\weiss-dor-dor\data\work"
O = W + r"\consistency-v2"
ROMAN = set("""halakhah halakhot halakhic aggadah aggadot aggadic midrash midrashim midrashic mishnah mishnayot tosefta baraita baraitot tannaim tanna tannaitic amoraim amora amoraic saboraim geonim gaon sanhedrin torah talmud talmudic gemara kabbalah yeshivah yeshivot exilarch masorah ibid nasi shema amen rabbi rav rabban""".split())
# italic vocabulary of vols. 3-5
VOC = collections.Counter()
for u in list(range(201,261))+list(range(301,367))+list(range(401,461)):
    try: d = json.load(open(f"{W}/u{u:03d}.json", encoding="utf-8"))
    except FileNotFoundError: continue
    for x in d["rows"]+d["footnotes"]:
        for s in re.findall(r"\*([^*]+)\*", x.get("en") or ""):
            for t in re.findall(r"[A-Za-zḥẓṭṣḤẒṬṢ'’\-]+", s):
                VOC[t.lower().strip("'’-")] += 1
DIAC = re.compile(r"[ḥẓṭṣḤẒṬṢʿʾ]")
PREF = re.compile(r"^(ha|he|ve|va|u|be|ba|bi|le|la|li|ke|ka|mi|me|she|de|di|al|el|lo|ve-ha|u-va)-", re.I)
TOK = re.compile(r"[A-Za-zḥẓṭṣḤẒṬṢ'’\-]+")
def masked(s):
    m = list(s)
    for rx in (r"\{[^}]*\}", r"\*[^*]*\*", r"⚠\d*"):
        for mo in re.finditer(rx, s):
            for i in range(mo.start(), mo.end()): m[i] = " "
    return "".join(m)
def flag(w):
    core = w.strip("'’-")
    if not core: return False
    lw = core.lower()
    if lw in ROMAN: return False
    if DIAC.search(core): return not core[0].isupper()
    if core[0].isupper(): return False
    if VOC[lw] >= 2 and zipf_frequency(lw, "en") < 3.0: return True
    if re.match(r"(?i)de-(rabbi|vei|rav|bei)$", core): return False
    if PREF.match(core): return True
    if "'" in core[1:-1] and not re.search(r"'(s|t|re|ll|ve|d)$", core): return True
    parts = core.split("-")
    return any(p and zipf_frequency(p.lower(), "en") < 2.6 for p in parts)
hits = open(O + r"/hits.tsv", "w", encoding="utf-8")
types = collections.Counter(); ex = {}
for u in range(101, 195):
    try: d = json.load(open(f"{W}/u{u}.json", encoding="utf-8"))
    except FileNotFoundError: continue
    for kind, arr in (("r", d["rows"]), ("f", d["footnotes"])):
        for i, it in enumerate(arr):
            s = it.get("en") or ""; ms = masked(s)
            hs = [mo for mo in TOK.finditer(ms) if flag(mo.group())]
            spans = []
            for mo in hs:
                a, b = mo.start(), mo.end()
                while b > a and ms[b-1] in "'’-": b -= 1
                while a < b and ms[a] in "'’-" and not (ms[a] in "'’" and a+1 < b): a += 1
                if spans and re.fullmatch(r"[ \-]*", ms[spans[-1][1]:a]) is not None and a - spans[-1][1] <= 1:
                    spans[-1][1] = b
                else: spans.append([a, b])
            for a, b in spans:
                sp = s[a:b]
                types[sp] += 1; ex.setdefault(sp, f"u{u} {kind}{i}: {s[max(0,a-60):a]}<<{sp}>>{s[b:b+50]}".replace("\n"," "))
                hits.write(f"u{u}\t{kind}{i}\t{a}\t{sp}\t{s[max(0,a-60):a]}<<{sp}>>{s[b:b+50]}".replace("\n"," ") + "\n")
with open(O + r"/types.tsv", "w", encoding="utf-8") as f:
    for t, n in sorted(types.items(), key=lambda x: (-x[1], x[0])):
        f.write(f"{n}\t{t}\t{ex[t]}\n")
print(len(types), sum(types.values()))
