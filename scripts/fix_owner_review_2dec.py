"""The owner's review notes of 02-Dec-2026 on vol. 4:
- Weiss's Edom (Christendom in the Geonic and medieval chapters) -> Christians / the Christian lands; his Ishmaelites ->
  Muslims (religion, wine, rule) or Arabs (an army, the sciences); "the language of Ishmael" -> Arabic. Vol. 4 only:
  in vols. 1-3 Edom and Ishmael are biblical, or Rome and the Arabs of Talmudic times.
- Hilkheta Gevireta -> Hilkheta Gavrata; Sefer Mekaḥ u-Mimkar: the transliteration is the title, the English a gloss.
- "Westerner [a North African]" -> Maghrebi, also at its first use; the Westerners (Ma'arba'ei) of the Masorah stay.
- Meron ha-Levi -> Merwan ha-Levi (the same name as R. Isaac ben Merwan).
  py -3.13 -I scripts/fix_owner_review_2dec.py"""
import json
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
W = Path(__file__).resolve().parents[1] / "data" / "work"
FIX = {
    313: [("Greek, Edomite,⚠2", "Greek, Christian [lit. Edomite],⚠2")],
    322: [("the wine of the Ishmaelites", "the wine of the Muslims"),
          ("religion of the Ishmaelites", "religion of the Muslims"),
          ("in the religion of Ishmael", "in the religion of the Muslims")],
    332: [("every land of Arabia and Edom", "every land of the Arabs and the Christians")],
    333: [("every land of Arabia and Edom", "every land of the Arabs and the Christians"),
          ("the land of Edom", "the Christian lands"),
          ("the sages of Ishmael", "the Muslim sages")],
    334: [("the land of Edom", "the Christian lands"),
          ("Roman and Edomite\" (p. 13)", "Roman and Christian [lit. Edomite]\" (p. 13)"),
          ("in the language of Ishmael,", "in Arabic [lit. the language of Ishmael],"),
          ("Arabic, Roman and Edomite", "Arabic, Roman and Christian [lit. Edomite]"),
          ("*Sefer Mekaḥ u-Mimkar* [*The Book of Buying and Selling*]", "*Sefer Mekaḥ u-Mimkar* [on buying and selling]")],
    337: [("namely the Ishmaelites,", "namely the Muslims,"),
          ("the Ishmaelite does not", "the Muslim does not"),
          ("not only the Ishmaelite's", "not only the Muslim's")],
    340: [("the sages of the land of Edom", "the sages of the Christian lands")],
    341: [("an army of Ishmaelites", "an army of Arabs"),
          ("of the Greeks and of the Ishmaelites", "of the Greeks and of the Arabs")],
    347: [("the king of the Ishmaelites in Spain", "the Muslim king in Spain"),
          ("the ships of Edom", "the Christian ships")],
    348: [("in the language of Ishmael [Arabic]", "in Arabic [lit. the language of Ishmael]")],
    349: [("rule of the Ishmaelites", "rule of the Muslims"),
          ("although he was a Westerner by birth", "although he was a Maghrebi [a North African] by birth")],
    350: [("the people of Edom [the Christian lands]", "the Christians"),
          ("a Westerner [a North African] by birth", "a Maghrebi by birth"),
          ("Gevireta", "Gavrata")],
    351: [("in the language of Ishmael, that is, Arabic", "in Arabic [lit. the language of Ishmael]"),
          ("Meron ha-Levi", "Merwan ha-Levi")],
    353: [("in the lands of Edom too", "in the Christian lands too"),
          ("the cities of Edom", "the Christian cities")],
    354: [("the other lands of Edom [Christendom]", "the other Christian lands")],
    356: [("from the land of Edom [Christian Europe]", "from the Christian lands"),
          ("disciples from Edom", "disciples from the Christian lands"),
          ("the sages of Edom", "the sages of the Christian lands")],
    364: [("the wine of the Ishmaelites", "the wine of the Muslims")],
}
for n, pairs in FIX.items():
    f = W / f"u{n}.json"
    d = json.loads(f.read_text(encoding="utf-8"))
    items = d["rows"] + d["footnotes"]
    for a, b in pairs:
        hits = sum(r["en"].count(a) for r in items)
        assert hits >= 1, (n, a)
        for r in items:
            r["en"] = r["en"].replace(a, b)
        print(f"u{n}: {hits}× {a[:40]} -> {b[:40]}")
    f.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
