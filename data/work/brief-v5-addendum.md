# Vol. 5 addendum to scripts/BRIEF.md (units 401 onward, 02-Dec-2026)

The brief was written for vol. 1. For vol. 5 (Vienna 1891: from the beginning of the sixth millennium, 1240 CE, to
the last expulsion from Spain and the end of the sixteenth century):

- Pages of a paragraph that runs on beyond your next-unit page: OCR in
  `C:\Users\ezrab\Ezra Brandt\Claude\judaica\openseforim-scans\kaggle\merged\weiss-v5\STEM.txt`, images in
  `C:\Users\ezrab\Ezra Brandt\Claude\judaica\weiss-dor-dor\data\pages\v5\STEM.png`. Skip a page file that repeats the page
  before (the first page of a Daat file repeats the last page of the file before).
- Ignore the brief's remarks about the vol. 1 pilot and unit 2. The style model files it names (vol. 1) still apply;
  also read the first rows of `data\work\u350.json` (vol. 4, by an earlier agent) and, when it exists,
  `data\work\u402.json` (the first unit of vol. 5) for the name forms.
- Your first page may begin in the middle of a paragraph or a footnote: skip those lines (the previous unit
  translates them), as the brief says. If your `input.txt` begins with the END of another unit's page (marked so), or
  ends with a STOP line, follow those marks and the `note` of your unit in `data\work\units-v5.json`.
- There is no second scan for vol. 5. Read every line from the Daat image; where the print is unclear, give your
  best reading with a ⚠ note.
- Vol. 5 covers the Rishonim of Spain, Provence, France, Ashkenaz and Italy. Name forms: the Rishonim; the Tosafists
  (בעלי התוספות) and the Tosafot; Maimonides (רמב"ם) and his *Mishneh Torah*, *Moreh Nevukhim*; the controversy over
  Maimonides' writings; Naḥmanides (רמב"ן); R. Jonah (רבנו יונה); Rashba (רשב"א, R. Solomon ben Adret); Rosh
  (רא"ש, R. Asher ben Jehiel); the *Tur* / *Arba'ah Turim* of R. Jacob ben Asher (בעל הטורים); Ritva; Ran; Rivash;
  R. Ḥasdai Crescas; Rabbenu Yeruḥam; the *Mordekhai*; *Hagahot Maimuniyyot*; Maharil; Mahari Weil; R. Israel
  Isserlein and his *Terumat ha-Deshen*; Mahari Bruna; Maharam Mintz; Maharik (R. Joseph Colon); R. Isaac Abravanel;
  R. Joseph Karo, *Beit Yosef*, *Shulḥan Arukh*; R. Moses Isserles (Rema); Maharshal; the Maharal of Prague; the
  *Zohar*, R. Simeon bar Yoḥai (רשב"י), R. Moses de León; Raavad for ראב"ד (R. Abraham ben David of Posquières) in
  this volume; Ra'ah (R. Aaron ha-Levi); Ramah (R. Meir ha-Levi Abulafia); R. Samson of Sens; R. Jonah of Gerona;
  חכמי ההר "the sages of the Mount [Montpellier]". A modern edition's year: "Paris (5)631 [1871]". Expand an abbreviated name the first time in a row (Rashba [R. Solomon ben Adret]) only where the
  reader needs it; after that the short form.
- Places: ספרד Spain; פרובינצא / פרובינציא Provence; צרפת France; אשכנז Ashkenaz (Germany, the first time in a
  chapter: "Ashkenaz [Germany]"); איטאליא Italy; פורטוגאל Portugal; פולין Poland; ארץ ישראל the Land of Israel.
  גלות ספרד "the expulsion from Spain"; גזרות קנ"א "the persecutions of (5)151 [1391]". חכמי המחקר / אנשי מחקר
  "the men of inquiry" (the philosophers); המתפלספים "the philosophizers"; חכמת הקבלה "Kabbalah"; המקובלים "the
  Kabbalists"; הפוסקים "the codifiers" (poskim).
- Years: keep the Hebrew year as printed and add the common-era year in square brackets. The sixth millennium begins
  (5)000 = 1240 CE, so (5)XXX = 1240 + XXX: "(5)151 [1391 CE]", "שנת רנ"ב" = "(5)252 [1492 CE]". A date that
  falls in the first months of the Jewish year may be one year earlier in CE; give the plain sum unless Weiss gives
  the month. Weiss's Nth century of the sixth millennium (המאה הראשונה / השנית ... לאלף הששי) = (5)(N−1)00–(5)(N−1)99
  = 1240 + 100·(N−1) to 1339 + 100·(N−1) CE: the first century = 1240–1339, the second = 1340–1439, the third =
  1440–1539, the fourth = 1540–1639. Where no date bracket follows his "first / second ... century", add one:
  "[c. 1240–1340 CE]", "[c. 1340–1440 CE]", "[c. 1440–1540 CE]", "[c. 1540–1640 CE]". If the events he names do
  not fit, add no bracket but a ⚠ note. A plain "sixteenth century" written with the common era (המאה הט"ז למספרם)
  stays as it is.
- Fifth-millennium dates (Weiss's look back): (4)000 = 240 CE, so the Nth century of the fifth millennium =
  240 + 100·(N−1) to 339 + 100·(N−1) CE (the ninth = 1040–1139). "The beginning of the sixth millennium" gets
  "[c. 1240 CE]" once per row or heading (its first occurrence), not every time.
- Headings as in u402: a Book title is one row (`# ספר ...`); the Book's summary is a second row (first line `# `,
  further lines `#+ `); then the chapter number row and the chapter summary row.
- Book titles are in italics, also short ones (*Likkutim*, *Kunteres Dina de-Garmi*, *Ḥiddushei Yevamot*). בעל
  המאור = "the author of *ha-Ma'or*" (R. Zeraḥiah ha-Levi; *ha-Me'orot* for המאורות).
- Weiss's chapter numbers are kept as printed, even where the print repeats or skips a number (the print has two
  chapters "ששה עשר" and seems to go from 22 to 25); add a ⚠ note to such a heading.
- Transliterated Hebrew, Aramaic, Arabic or Greek words (a word Weiss discusses, a reading, a term given in brackets)
  are in italics: `the word *mi*`, `[*ke-av*]`. Not in italics: names of people and places, tractates, biblical
  books, and the common terms the main brief lists in plain roman (halakhah, aggadah, Mishnah, Geonim, Rishonim,
  Tosafot, Kabbalah ...).
- The owner's rules (02-Dec-2026): Weiss's Edom (אדום) is Christendom: write "the Christians", "the Christian
  lands", "Christian [lit. Edomite]" for the language; "the kingdom of Edom" = "the Christian kingdoms"/"Christian
  rule". His Ishmaelites (ישמעאלים) are "Muslims" (religion, wine, rule) or "Arabs" (a people, an army, the sciences);
  "the language of Ishmael" is "Arabic". (Biblical Edom and Ishmael stay.) Weiss's המשיחיים / הדת המשיחית / הכנסיה המשיחית are "the Christians" / "the Christian religion" / "the Christian Church" (never "messianic" or "messianists"; lower-case "messianic" only for the hope of the Messiah). The nations (העמים, הגוים) in context:
  "the gentiles". Book titles are transliterated, with the English as a plain gloss where it helps: *Sefer
  ha-Terumah*, *Toledot Adam ve-Ḥavah*, *Ḥovot ha-Levavot* [Duties of the Heart]. A North African is "a Maghrebi"
  (מערבי). Spell one name one way everywhere; when in doubt, use the form already used in `data\en\part-1*.en.txt`
  (grep it).
- Footnote numbers: copy the numbers as printed (they may run through a chapter or restart on each page); a token
  for a call on the next unit's page uses the number printed there.
- Names fixed on 02-Dec-2026, use them: Rivash (not Ribash); R. Isaac ben Sheshet Perfet; Rashbaẓ and *Tashbeẓ*; Canpanton; *Ner Mitzvah*; Solomon Petit; R. Isaac (Eisik) Tyrnau; Cordoba (not Cordova or Córdoba); Honaine (not Honein); "Hebrew" for לשון הקודש (not "the holy tongue"); "Arabic [lit. the language of Hagar]" for לשון הגר; the books of the *Mishneh Torah* transliterated, in italics: *Sefer ha-Madda*, *Sefer Ahavah*, *Sefer Zemanim*, *Sefer Nashim*, *Sefer Kedushah*, *Sefer Zera'im*, *Sefer Kinyan*, *Sefer Mishpatim*, *Sefer Shofetim* … (never "the Book of Knowledge"). A footnote printed "*6)" is written "6)" (the parser reads only "*)" or a number).
- Spelling of צ (owner, 03-Dec-2026): **tz** in tractate names and Torah portions as Sefaria has them (Bava Metzia, Beitzah, Ki Tetze), in common words (mitzvah, matzah, tzitzit, ḥalitzah, ḥametz, muktzeh, eretz) and in *Sefer Yetzirah*, *Sefer ha-Mitzvot*, *Ner Mitzvah*; **ẓ** in names of people and places and in other book titles (Rashbaẓ, *Tashbeẓ*, Ẓemaḥ, *Sha'arei Ẓedek*, Ẓir).
- Do not run git and do not use the network. Write no other files than those the brief names.
