import sys, json, re
sys.stdout.reconfigure(encoding="utf-8")
W = r"C:\Users\ezrab\Ezra Brandt\Claude\judaica\weiss-dor-dor\data\work"
NO = set("""adhesions al-'Ukbari aggadot beareth blemished aggadot completers compounders copyings corporealizing aggadot createdness cursers decisors denouncers despisers devisings emenders exilarch's exilarchate exilarchs firstlings forcedness fortiori gaonate gazings guilts holies homiletical hyperboles hyssops kabbalists knowers knoweth leniencies levir lovingkindness menstruant mishnayot misleader mortifications nazirite nazirite lightens ownerless perversities reasonings recensions responsa revilings searchings stiff-neckedness strayers stringencies toucheth tractates troublers untithed whored wisdoms ller nder oldberg zleve alberstam eroham yod vav tav dalet qamatz ḥiriqs molads nasi""".split("|") if False else [])
NOSET = set(x.strip() for x in """adhesions|aggadot|beareth|blemished aggadot|completers|compounders|copyings|corporealizing aggadot|createdness|cursers|decisors|denouncers|despisers|devisings|emenders|exilarch's|exilarchate|exilarchs|firstlings|forcedness|fortiori|gaonate|gazings|guilts|holies|homiletical|hyperboles|hyssops|kabbalists|knowers|knoweth|leniencies|levir|lovingkindness|menstruant|mishnayot|misleader|mortifications|nazirite|nazirite lightens|ownerless|perversities|reasonings|recensions|responsa|revilings|searchings|stiff-neckedness|strayers|stringencies|toucheth|tractates|troublers|untithed|whored|wisdoms|ller|nder|oldberg|zleve|alberstam|eroham|yod|vav|tav|dalet|qamatz|ḥiriqs|molads|nasi|al-Nahawandi expounded|grammarian al-Khal|rikkuv transgressed""".split("|"))
from spellchecker import SpellChecker
sp = SpellChecker()
KEEPKNOWN = set("goyim haftarah ha-torah ha-lamed kiddush matzot mezuzah mi-dam parashah pera pilpul shofar siddur sukkah tefillin terefah lamed".split())
out = []
for n, l in enumerate(open(sys.argv[1], encoding="utf-8")):
    u, it, pos, span, ctx = l.rstrip("\n").split("\t")
    if span in NOSET or span[0].isupper() or span.startswith("al-"):
        continue
    known = all(p.lower().strip("'") in sp for p in span.replace(" ", "-").split("-") if p)
    if known and span not in KEEPKNOWN:
        continue
    print(f"{n}\t{u} {it} {pos}\t{ctx}")
