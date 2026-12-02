import sys, json, re
sys.stdout.reconfigure(encoding="utf-8")
from wordfreq import zipf_frequency

W = r"C:\Users\ezrab\Ezra Brandt\Claude\judaica\weiss-dor-dor\data\work"
ROMAN = set("""halakhah halakhot halakhic aggadah aggadic midrash midrashim mishnah tosefta baraita baraitot tannaim tanna amoraim amora saboraim geonim gaon sanhedrin beit din torah talmud gemara kabbalah piyyut piyyutim yeshivah yeshivot exilarch karaites karaite rabbanites rabbanite masorah ibid sugya""".split())
DIAC = re.compile(r"[ḥẓṭṣḤẒṬṢʿʾ]")
PREF = re.compile(r"^(ha|he|ve|va|u|be|ba|bi|le|la|li|ke|ka|mi|me|she|de|di|al|el|lo|ve-ha|u-va)-", re.I)
TOK = re.compile(r"[A-Za-zḥẓṭṣḤẒṬṢ'’\-]+")

def masked(s):
    # blank out tokens, ⚠ marks and existing italics
    m = list(s)
    for rx in (r"\{[^}]*\}", r"\*[^*]*\*", r"⚠\d*"):
        for mo in re.finditer(rx, s):
            for i in range(mo.start(), mo.end()):
                m[i] = " "
    return "".join(m)

def flag(w):
    core = w.strip("'’-")
    if not core:
        return False
    lw = core.lower()
    if lw in ROMAN:
        return False
    if DIAC.search(core):
        return not core[0].isupper()
    if core[0].isupper():
        return False
    if PREF.match(core):
        return True
    if "'" in core[1:-1] and not re.search(r"'(s|t|re|ll|ve|d)$", core):
        return True
    parts = core.split("-")
    return any(p and zipf_frequency(p.lower(), "en") < 2.6 for p in parts)

units = range(302, 338) if len(sys.argv) < 2 else [int(a) for a in sys.argv[1:]]
for u in units:
    d = json.load(open(f"{W}\\u{u}.json", encoding="utf-8"))
    for kind, arr in (("r", d["rows"]), ("f", d["footnotes"])):
        for i, it in enumerate(arr):
            s = it.get("en") or ""
            ms = masked(s)
            hits = [mo for mo in TOK.finditer(ms) if flag(mo.group())]
            # merge hits close together
            spans = []
            for mo in hits:
                a, b = mo.start(), mo.end()
                while b > a and ms[b-1] in "'’-": b -= 1
                while a < b and ms[a] in "'’-" and not (ms[a] in "'’" and a+1<b): a += 1
                if spans and re.fullmatch(r"[ \-]*", ms[spans[-1][1]:a]) is not None and a - spans[-1][1] <= 1:
                    spans[-1][1] = b
                else:
                    spans.append([a, b])
            for a, b in spans:
                print(f"u{u}\t{kind}{i}\t{a}\t{s[a:b]}\t{s[max(0,a-50):a]}<<{s[a:b]}>>{s[b:b+40]}".replace("\n", " "))
