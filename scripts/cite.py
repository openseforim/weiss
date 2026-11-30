"""Turn the source citations in the English into Sefaria links (class "ref"). The site's /assets/os-verses.js shows
the text of an a.ref Sefaria link in a popup on click (ctrl/cmd click opens Sefaria), as in the other readers.

  link(html_text) -> html_text with <a class="ref" href="https://www.sefaria.org/..."> around each citation found
  py -3.13 -I scripts/cite.py      -> counts of citations found in data/en, and samples

Forms: Bible "Isaiah 58:13", "1 Samuel 2:3-5"; Bavli "Shabbat 56a", "Ḥagigah (5a, 13a)", "Bavli Shabbat 56a";
Mishnah "Kelim 17:16", "Mishnah Kelim 17:16"; "Yerushalmi Pe'ah 1:1"; "Tosefta Yoma 3" / "Tosefta Yoma 3:2";
"Genesis Rabbah 12" (and the other four Rabbot)."""
import re
import sys

BIBLE = {
    "Genesis": "Genesis", "Exodus": "Exodus", "Leviticus": "Leviticus", "Numbers": "Numbers",
    "Deuteronomy": "Deuteronomy", "Joshua": "Joshua", "Judges": "Judges", "Ruth": "Ruth",
    "1 Samuel": "I Samuel", "I Samuel": "I Samuel", "2 Samuel": "II Samuel", "II Samuel": "II Samuel",
    "1 Kings": "I Kings", "I Kings": "I Kings", "2 Kings": "II Kings", "II Kings": "II Kings",
    "Isaiah": "Isaiah", "Jeremiah": "Jeremiah", "Ezekiel": "Ezekiel", "Hosea": "Hosea", "Joel": "Joel",
    "Amos": "Amos", "Obadiah": "Obadiah", "Jonah": "Jonah", "Micah": "Micah", "Nahum": "Nahum",
    "Habakkuk": "Habakkuk", "Zephaniah": "Zephaniah", "Haggai": "Haggai", "Zechariah": "Zechariah",
    "Malachi": "Malachi", "Psalms": "Psalms", "Psalm": "Psalms", "Proverbs": "Proverbs", "Job": "Job",
    "Song of Songs": "Song of Songs", "Lamentations": "Lamentations", "Ecclesiastes": "Ecclesiastes",
    "Esther": "Esther", "Daniel": "Daniel", "Ezra": "Ezra", "Nehemiah": "Nehemiah",
    "1 Chronicles": "I Chronicles", "I Chronicles": "I Chronicles", "2 Chronicles": "II Chronicles",
    "II Chronicles": "II Chronicles",
}
TRACT = {
    "Berakhot": "Berakhot", "Pe'ah": "Peah", "Peah": "Peah", "Demai": "Demai", "Kilayim": "Kilayim",
    "Shevi'it": "Sheviit", "Sheviit": "Sheviit", "Terumot": "Terumot", "Ma'aserot": "Maasrot",
    "Ma'aser Sheni": "Maaser Sheni", "Ḥallah": "Challah", "Hallah": "Challah", "Orlah": "Orlah",
    "Bikkurim": "Bikkurim", "Shabbat": "Shabbat", "Eruvin": "Eruvin", "Pesaḥim": "Pesachim",
    "Pesahim": "Pesachim", "Pesachim": "Pesachim", "Shekalim": "Shekalim", "Yoma": "Yoma", "Sukkah": "Sukkah",
    "Beitzah": "Beitzah", "Betzah": "Beitzah", "Rosh Hashanah": "Rosh Hashanah", "Ta'anit": "Taanit",
    "Megillah": "Megillah", "Mo'ed Katan": "Moed Katan", "Moed Katan": "Moed Katan", "Ḥagigah": "Chagigah",
    "Hagigah": "Chagigah", "Yevamot": "Yevamot", "Ketubbot": "Ketubot", "Ketubot": "Ketubot",
    "Nedarim": "Nedarim", "Nazir": "Nazir", "Sotah": "Sotah", "Gittin": "Gittin", "Kiddushin": "Kiddushin",
    "Bava Kamma": "Bava Kamma", "Bava Metzia": "Bava Metzia", "Bava Metzi'a": "Bava Metzia",
    "Bava Batra": "Bava Batra", "Sanhedrin": "Sanhedrin", "Makkot": "Makkot", "Shevu'ot": "Shevuot",
    "Shevuot": "Shevuot", "Eduyot": "Eduyot", "Avodah Zarah": "Avodah Zarah", "Avot": "Pirkei Avot",
    "Horayot": "Horayot", "Zevaḥim": "Zevachim", "Zevahim": "Zevachim", "Menaḥot": "Menachot",
    "Menahot": "Menachot", "Ḥullin": "Chullin", "Hullin": "Chullin", "Bekhorot": "Bekhorot",
    "Arakhin": "Arakhin", "Temurah": "Temurah", "Keritot": "Keritot", "Me'ilah": "Meilah", "Tamid": "Tamid",
    "Middot": "Middot", "Kinnim": "Kinnim", "Kelim": "Kelim", "Ohalot": "Oholot", "Oholot": "Oholot",
    "Nega'im": "Negaim", "Parah": "Parah", "Tohorot": "Tahorot", "Mikva'ot": "Mikvaot", "Niddah": "Niddah",
    "Makhshirin": "Makhshirin", "Zavim": "Zavim", "Tevul Yom": "Tevul Yom", "Yadayim": "Yadayim",
    "Uktzin": "Oktzin",
}
RABBAH = {"Genesis": "Bereshit", "Exodus": "Shemot", "Leviticus": "Vayikra", "Numbers": "Bamidbar",
          "Deuteronomy": "Devarim"}
URL = "https://www.sefaria.org/"


def alt(keys):
    return "|".join(re.escape(k) for k in sorted(keys, key=len, reverse=True))


T = alt(TRACT)
LOC = r"\d+[ab](?:[–-]\d*[ab])?"
# order matters: Rabbah before Bible, prefixed forms before bare tractates
PAT = re.compile(
    rf"(?P<rab>\b(?:{alt(RABBAH)}) Rabbah) (?P<rabloc>\d+(?::\d+)?)\b"
    rf"|(?P<pre>\b(?:Yerushalmi|Jerusalem Talmud|Tosefta|Mishnah|Bavli)) (?P<pt>{T}) (?P<ploc>\d+(?::\d+)?[ab]?)(?![\w:])"
    rf"|(?P<book>\b(?:{alt(BIBLE)})) (?P<bc>\d+):(?P<bv>\d+(?:[–-]\d+)?)(?![\w:])"
    rf"|(?P<tr>\b(?:{T})) (?P<open>\(?)(?P<locs>{LOC}(?:, {LOC})*)(?![\w:])"
    rf"|(?P<mt>\b(?:{T})) (?P<mc>\d+):(?P<mm>\d+)(?![\w:])"
)


def a(ref, text):
    return f'<a class="ref" href="{URL}{ref.replace(" ", "_")}">{text}</a>'


def _sub(m):
    g = m.group
    if g("rab"):
        return a(f"{RABBAH[g('rab').split()[0]]} Rabbah.{g('rabloc').replace(':', '.')}", m.group(0))
    if g("pre"):
        t, loc = TRACT[g("pt")], g("ploc")
        pre = {"Yerushalmi": "Jerusalem Talmud ", "Jerusalem Talmud": "Jerusalem Talmud ", "Tosefta": "Tosefta ",
               "Mishnah": "Mishnah ", "Bavli": ""}[g("pre")]
        if pre == "Mishnah " and t == "Pirkei Avot":
            pre = ""
        if pre == "" and not re.search(r"[ab]$", loc):  # "Bavli X 3" (no folio side): not a link
            return m.group(0)
        return a(f"{pre}{t}.{loc.replace(':', '.')}", m.group(0))
    if g("book"):
        return a(f"{BIBLE[g('book')]}.{g('bc')}.{g('bv').replace('–', '-')}", m.group(0))
    if g("tr"):
        t = TRACT[g("tr")]
        locs = g("locs").split(", ")
        if not g("open") and len(locs) == 1:  # "Berakhot 31b": the whole citation is the link
            return a(f"{t}.{locs[0].replace('–', '-')}", m.group(0))
        head = f"{g('tr')} {g('open')}"
        out = [a(f"{t}.{locs[0].replace('–', '-')}", locs[0])] + [a(f"{t}.{x.replace('–', '-')}", x) for x in locs[1:]]
        return head + ", ".join(out)
    t = TRACT[g("mt")]
    return a(f"{'' if t == 'Pirkei Avot' else 'Mishnah '}{t}.{g('mc')}.{g('mm')}", m.group(0))


def link(text):
    """Link citations in an HTML string, but not inside tags or existing links."""
    parts = re.split(r"(<a\b.*?</a>|<[^>]+>)", text)
    return "".join(p if p.startswith("<") else PAT.sub(_sub, p) for p in parts)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    from pathlib import Path
    from collections import Counter
    root = Path(__file__).resolve().parents[1] / "data" / "en"
    c, n = Counter(), 0
    for p in sorted(root.glob("part-*.txt")):
        for m in PAT.finditer(p.read_text(encoding="utf-8")):
            kind = next(k for k in ("rab", "pre", "book", "tr", "mt") if m.group(k))
            c[kind] += 1
            n += 1
            if n % 400 == 0:
                print(kind, "|", m.group(0), "->", re.findall(r'href="[^"]+"', _sub(m)))
    print(dict(c), n)
