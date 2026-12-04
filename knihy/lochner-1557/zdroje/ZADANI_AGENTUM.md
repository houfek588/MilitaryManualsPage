# Společné zadání pro agenty – Zacharias Lochner, Zwey Büchlein der gerechneten Schlachtordnung (Norimberk 1557)

Projekt: `C:\Projects\RT\MilitaryManuals` (Windows; Python spouštěj `python -I`, v Pythonu nastav
`sys.stdout.reconfigure(encoding='utf-8')`; soubory zapisuj v UTF-8). Kniha: `knihy/lochner-1557`.
Nejdřív přečti: `PRAVIDLA_PREKLADU.md` a `knihy/lochner-1557/kniha.yaml` (hlavně `poznamky_k_prekladu` –
struktura, tabulky, závazná terminologie). Glosář: `python -I nastroje/glosar_io.py knihy/lochner-1557`.

## Kniha
Malá početní příručka (31 listů): věnování markraběti Jiřímu Fridrichovi Braniborskému, Zum Leser, dvě „knížky“
s krátkým úvodem a číselnými tabulkami čtvercových šiků, Beschluß a tiráž. Tisk není foliován; id stran
`titul`, `002r` … `031v` = list [N] r / v; **list [N] r = sken 2N + 3, [N] v = sken 2N + 4** (pole `sken` ve straně).

Sken (BSB, nativní šířka 1918 px; pevnou šířku zmenši podle potřeby):
`curl -sL -o <tvoje-podsložka-scratchpadu>/sNN.jpg "https://api.digitale-sammlungen.de/iiif/image/v2/bsb00032540_000NN/full/1918,/0/default.jpg"`
(NN = sken na 2 číslice, celé id má 5 číslic: `bsb00032540_00016`). Výřez v nativních souřadnicích:
`…/bsb00032540_000NN/<x>,<y>,<w>,<h>/<šířka>,/0/default.jpg`. OCR: `zdroje/ocr_bsb/00NN.txt` (fraktura, jen
k orientaci).

## A) Textové strany (překladatel)
`titul`, `002r`–`006r`, `011v`, `012r`, `031r`, `031v` (14 stran, stav `chybi_original`).
- Originál přepiš z OCR **opraveného podle skenu**: dobový pravopis (vnnd, Fendlein, geuierdt, Schlachtordenung),
  zkratky rozepiš (vñ → vnnd, ꝛc. → etc., ū → un), signatury (A ij, B iij) a kustody vynech, iniciály doplň do
  slova; slovo rozdělené přes hranici stran patří celé na stranu, kde končí. Odstavce 1 : 1 podle tisku.
- Nadpisy: úroveň 1 = věnování (adresa „Dem Durchleuchtigen … Fürsten vnd Herrn“ jako nadpis), „Zum Leser.“,
  „Das Erste Buch.“, „Das ander Buch.“, „Beschluß.“; úroveň 2 = „Innhalt des … Buchs der Schlachtordnung.“
  Titulní list: nadpis úrovně 1 (název) + odstavce podle tisku; datum M. D. LVII.
- Překlad věrný, čtivý (plynulost „středně“), oslovení E. F. G. = „Vaše knížecí Milost“ (V. k. M. jen tam,
  kde jde o zkratku v podpisu). Terminologie podle `kniha.yaml` (Fendlein = praporec, Knecht = knecht,
  Schlachtordnung = šik, geuierdt = čtvercový, Glied = řada, Flügel = křídlo, Feld = sloupec tabulky, Lini =
  řádek tabulky, Hackenschützen = **střelci z hákovnic**, nikdy „hákovníci“, Doppelsöldner = dvojžoldnéř).
  `{Termín z tisku}` jen u termínů glosáře, při prvním výskytu na stránce.
- Poznámky: markrabě Jiří Fridrich Braniborsko-Ansbašský (1539–1603, v r. 1557 osmnáctiletý), Ingolstadt,
  tiskař Gabriel Hayn (Norimberk), ověření autorových příkladů výpočtem (23 praporců = 9200 knechtů, √9200 → 95,
  zbytek 175; 2000 mužů = 5 praporců, 44 v řadě, 64 do křídel).
- Stav `prelozeno`, zpráva `zdroje/kontrola/preklad-text.md`.

## B) Tabulkové strany (kontrola čísel)
`006v`–`011r` (sken 16–25, První kniha: po praporcích 1–250, 27 řádků na stranu) a `012v`–`030v` (sken 28–64,
Druhá kniha: po 100 knechtech 100–100 000, 27 řádků, poslední strana 28). Strany už obsahují blok `odstavec`
(text vsazený do tabulky) a blok `tabulka` s **vypočtenými** čísly (sloupce: praporce | knechti = 400 × praporce,
resp. 100 × řádek | v řadě = celá část √knechtů | do křídel = knechti − řada²; stav `prelozeno`).
Úkol = ověřit vše podle skenu:
- **Každou buňku** porovnej se skenem (výřezy sloupců zvětšené tak, aby se daly bezpečně číst číslice 3/5/8,
  6/0). Kde tisk čísluje jinak, přepiš buňku v `de` **i** `cs` na hodnotu tisku a přidej poznámku
  („Tisk: 313, výpočtem 312 (312² = 97 344).“ – značku `[^n]` dej do buňky `cs`). Ověř i počet řádků, první a
  poslední řádek strany a čísla praporců v 1. sloupci Druhé knihy (jen u násobků 400).
  Seznam neshod OCR × výpočet je v `zdroje/kontrola/ocr_rozdily.txt` – většinou chyby OCR (6 ↔ 0, slepená čísla),
  ale nejdřív se podívej tam.
- **Text vsazený do tabulky** (blok `odstavec`) přepiš přesně podle tisku: šablona ve straně je jen odhad.
  Řádky: „Hat.“ (jen kde je), „Haben.“, „Auß solchen … gliedt.“, „Vnnd inn die flügel.“ – dělení slov a řádků
  sazby spoj (ge= uierdte → geuierdte, sch lacht → schlacht), zkratku ū rozepiš (ordnūg → ordnung), pravopis
  ponech (knechten / Knechten, Vnd in / Vnnd inn, flügel). `cs` uprav podle znění: „gemacht“ → „Udělá-li se
  z tolika knechtů čtvercový šik, …“, „geschlossen“ → „Sestaví-li se z tolika knechtů čtvercový šik, …“; „Má.“ /
  „Mají.“ a „A do křídel [zbude uvedený počet].“ ponech. Záhlaví tabulky neměň.
- Hotová strana: `stav: zkontrolovano` (`overeno_clovekem` nech `false`). Ukládej stranu po straně.
- Zpráva `zdroje/kontrola/tabulky-<dávka>.md`: odchylky tisku (strana, řádek, tisk × výpočet), změny textu
  v tabulce, nejistá čtení.

## Výstup (obojí)
- Edituj jen strany své dávky. Pomocné soubory a skeny jen ve **vlastní podsložce scratchpadu**.
- Po dokončení: `python -I nastroje/over_strany.py knihy/lochner-1557 <id …> --prisne` – 0 chyb.
- Glosář needituj – návrhy hesel do zprávy. Do odpovědi shrnutí do 10 řádků.
