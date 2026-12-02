# Vol. 4 addendum to scripts/BRIEF.md (units 302 onward, 01-Dec-2026)

The brief was written for vol. 1. For vol. 4 (Vienna 1887):

- Pages of a paragraph that runs on beyond your next-unit page: OCR in
  `C:\Users\ezrab\Ezra Brandt\Claude\judaica\openseforim-scans\kaggle\merged\weiss-v4\STEM.txt`, images in
  `C:\Users\ezrab\Ezra Brandt\Claude\judaica\weiss-dor-dor\data\pages\v4\STEM.png`. Skip a page file that repeats the page
  before (the first page of a Daat file repeats the last page of the file before).
- Ignore the brief's remarks about the vol. 1 pilot and unit 2. The style model files it names (vol. 1) still apply; also
  read the first rows of `data\work\u302.json` (vol. 4, by an earlier agent) for the vol. 4 name forms.
- Your first page may begin in the middle of a paragraph or a footnote: skip those lines (the previous unit translates
  them), as the brief says.
- Vol. 4 covers the Saboraim and the Geonim. Name forms: the Saboraim (רבנן סבוראי); the Geonim; Rav Sherira Gaon (רש"ג);
  Rav Hai Gaon; Rav Saadia Gaon (רס"ג); Rav Yehudai Gaon; Rav Aḥai of Shabḥa and his *She'iltot*; *Halakhot Gedolot*
  (בה"ג); *Seder Rav Amram*; Sura, Pumbedita, Nehardea; the exilarch (ראש הגולה); Anan, the Karaites; Raavad (Abraham ibn
  Daud) for ראב"ד when he is the chronicler of *Sefer ha-Kabbalah*. Years: keep the Hebrew year as printed and add the
  common-era year in square brackets, e.g. "(4)600 [840 CE]".
- Second scan (added 01-Dec-2026): the Russian State Library copy, without the show-through that spoils many Daat
  pages from p. 94 on: `REPO\data\pages\v4-rsl\rsl_NNN.jpg` (867×1343), RSL page = printed page + 12; `MAP.tsv` there
  maps Daat stems to RSL files. Its title page says Vilna (Romm) 1904, "fourth edition, corrected with many additions";
  on pp. 94–137 its pages and lines are the same as Daat's. Where a Daat page has show-through, read it from RSL and
  use Daat only where RSL is unclear (small footnote type). Check the printed page number at the top of the RSL image,
  and if the RSL page's text differs from the Daat page (an added or changed passage), follow Daat and report it.
- Weiss's "sixth century" / "seventh century" (המאה הששית / השביעית) are centuries of the fifth millennium. Where no
  date bracket follows, add "[c. late 8th–early 9th century CE]" after "sixth century" and "[c. late 9th–early 10th
  century CE]" after "seventh century" (an exact year in brackets is better where the text gives one). If the events
  Weiss names do not fit that range (for example Charlemagne for "the seventh century"), add no bracket but a ⚠ note.
  Arithmetic: year (4)000 = 240 CE, so the Nth century of the fifth millennium = (4)(N−1)00–(4)(N−1)99 =
  240 + 100·(N−1) to 339 + 100·(N−1) CE (the seventh = 840–939); the sixth millennium begins (5)000 = 1240 CE, and
  its fourth century ends (5)400 = 1640 CE.
- ח"ג with a bare section number (ח"ג סי' ק"י) is *Ḥemdah Genuzah*; ש"צ ח"ג ש"N סי' N is *Sha'arei Ẓedek*, part 3,
  gate N; after another book's name (ס' האשכול ח"ג צד 50) it is part 3 of that book; בה"ג is *Halakhot Gedolot*.
- Transliterated Hebrew, Aramaic, Arabic or Greek words (a word Weiss discusses, a reading, a term given in brackets)
  are in italics: `the word *mi*`, `[*ke-av*]`, `*ḥasin Yah*`. Not in italics: names of people and places, tractates,
  biblical books, and the common terms the main brief lists in plain roman (halakhah, aggadah, Mishnah, Geonim ...).
- The owner's rules (02-Dec-2026): Weiss's Edom (אדום) in the Geonic and medieval chapters is Christendom: write
  "the Christians", "the Christian lands", "Christian [lit. Edomite]" for the language. His Ishmaelites (ישמעאלים)
  are "Muslims" (religion, wine, rule) or "Arabs" (a people, an army, the sciences); "the language of Ishmael" is
  "Arabic". (Biblical Edom and Ishmael stay.) Book titles are transliterated, with the English as a plain gloss:
  *Sefer Mekaḥ u-Mimkar* [on buying and selling]; *Hilkheta Gavrata*. A North African is "a Maghrebi" (מערבי) from
  the first time on; the Westerners (בני מערבא) of the Talmud and the Masorah are the scholars of the Land of Israel.
  Spell one name one way everywhere (מרון = Merwan).
- Footnote numbers start again at 1 with each chapter; a token for a call on the next unit's page uses the number
  printed there.
- Do not run git and do not use the network. Write no other files than those the brief names.
