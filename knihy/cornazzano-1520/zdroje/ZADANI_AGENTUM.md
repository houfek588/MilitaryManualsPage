# Společné zadání pro agenty – Antonio Cornazzano, De re militari (Florencie 1520)

Projekt: `C:\Projects\RT\MilitaryManuals` (Windows; Python spouštěj `python -I`, v Pythonu nastav
`sys.stdout.reconfigure(encoding='utf-8')`; soubory zapisuj v UTF-8). Kniha: `knihy/cornazzano-1520`.
Nejdřív přečti: `PRAVIDLA_PREKLADU.md`, `knihy/cornazzano-1520/kniha.yaml` (hlavně `poznamky_k_prekladu`),
`glosar/zaklad.yaml` a `glosar/jazyky/it.yaml`. Vzorem italských knih jsou hotový Tartaglia (`knihy/tartaglia-1554`)
a Della Valle (`knihy/della-valle-1528`) – smíš se podívat, jak tam vypadají strany a terminologie, ale překládej
tento text.

## ORIGINÁL JE ITALSKY A VE VERŠÍCH
Pole **`de` obsahuje italský text** (název pole je historický, znamená „originál“), `{Termín}` je italský tvar z tisku.
Německá pravidla OCR (§ 2) a německá výchozí terminologie (§ 3) neplatí. Dlouhé **ſ** převeď na s, zkratky rozepiš
(q̃ → que, cõ → con, ẽ → en, ꝑ → per, p̃ → pre, & ponech), u/v a i/j ponech podle tisku (hauere, uirtu, iusto),
apostrofy a spojení slov podle tisku (lantiche, dellarte), akcenty podle tisku.

Báseň je psána v **tercínách** (terza rima, rým aba bcb cdc …; každá tercína začíná v tisku verzálkou odsazenou
vlevo). Kapitola končí jedním osamoceným veršem.

## Strany
- Strany jsou kostry (`stav: chybi_original`, `bloky: []`). Pole `id`, `list`, `strana`, `sken`, `sken_jinde` neměň.
  Úvod: `titul` ([1] r, sken 5), `001v` (předmluva vydavatele), `002r` – `004v` (TABULA); text `005r` … `183v`,
  `184v` (tiskařský znak Giuntů – jen obrázek). Převod list → sken se v exempláři mění (viz `kniha.yaml → sken.poznamka`);
  vždy ber `sken` ze strany.
- **Originál PŘEPISUJ ZE SKENU.** OCR (`zdroje/ocr_ia/NNNN.txt`, NNNN = sken na 4 číslice) je slabé (ſ → f, rozbité
  verzálky), slouží jen k orientaci. Sken (číslo bez nul):
  `curl -sL -o <tvoje-podsložka-scratchpadu>/sNNN.jpg "https://iiif.archive.org/iiif/bub_gb_4ZoqHCi4uhkC%24<sken>/full/max/0/default.jpg"`
  (plný sken asi 1530–1650 × 2500 px; pevná šířka větší než sken vrací 403, proto `full/max`; souřadnice výřezů jsou v nativním rozlišení), drobné písmo zvětši výřezem `…%24<sken>/<x>,<y>,<w>,<h>/1400,/0/default.jpg`
  (`-L` je nutné, server přesměrovává). Vynech živé záhlaví (LIBRO / PRIMO …), číslo listu, signatury (a ij) a kustody.
- **Strany se `sken_jinde`** (051v, 054v, 142v, 066v) přepisuj z obrázku v `sken_jinde.obrazek` (místo `{sirka}` dej
  1600). 051v, 054v a 142v jsou z florentského přetisku 1536, který kopíruje vydání 1520 stranu po straně – přidej
  poznámku „Strana v exemplářích vydání 1520 chybí; text podle přetisku Florencie 1536.“ 066v je z druhého exempláře
  1520. Návaznost na sousední strany ověř (rým tercín musí pokračovat).
- **Bloky**:
  - Nadpisy podle `poznamky_k_prekladu` (kniha = úroveň 1, kapitola „Capitolo …“ = úroveň 2). Formuli „Capitolo primo
    del primo libro del arte militare de messer Antonio Cornazano“ přelož celou jako jeden nadpis.
  - **Text = jedna tercína na blok** `typ: odstavec`; `de` jako víceřádkový řetězec (`|-`), každý verš na vlastním
    řádku; `cs` = věrný PROZAICKÝ překlad celé tercíny na jednom řádku (bez dělení na verše, bez rýmu). Vynechaný
    podmět nebo nutné doplnění dej do [hranatých závorek]. Závěrečný osamocený verš kapitoly připoj k poslední tercíně
    (blok má 4 verše). Věta přecházející přes tercínu: přelož každou tercínu zvlášť a rozděl větu v témž místě
    (česky srozumitelně, bez „…“).
  - Tercína přes hranici stran: verše patří na stranu, kde jsou vytištěny; první blok další strany má
    `pokracovani: true` a cs pokračuje ve větě.
  - Předmluva (001v), titul a tiráž jsou próza: odstavce 1 : 1 podle tisku. TABULA: každý oddíl knihy = nadpis
    (úroveň 2), kapitoly jako `seznam` (de a cs stejný počet položek).
- **Obrázky**: kniha má jen iniciály a tiskařský znak (titul, [184] v). Iniciály nevyřezávej (doplň písmeno do slova).
  Obrázek na titulu a [184] v vyřízni sám: zjisti obdélník v plném skenu, stáhni
  `…/bub_gb_4ZoqHCi4uhkC%24<sken>/<x>,<y>,<w>,<h>/<min(w,1000)>,/0/default.jpg` do
  `knihy/cornazzano-1520/obrazky/drevorez-<sken>.jpg`, výsledek otevři a zkontroluj; blok `obrazek` s českým `popis`.
- **Překlad (`cs`)**: věrný, čtivý (plynulost „středně“), tón poučné básně o válečném umění. `{Termín z tisku}`
  **jen u termínů glosáře** (vojenské hodnosti, jednotky, zbraně, zbroj, opevnění, ležení), při prvním výskytu na
  stránce – NE u obecných slov (virtù, fortuna, gloria, arte …). Kde glosář chybí, zvol překlad, drž ho v celé dávce
  a navrhni heslo do zprávy (glosář needituj).
- **Poznámky**: antické osoby, bitvy a místa (Cornazzano čerpá z Vegetia, Frontina, Livia, Valeria Maxima), italští
  kondotiéři 15. století (Colleoni, Sforza, Braccio, Piccinino, Carmagnola …), mytologické narážky, nejasná místa;
  tiskové chyby v `de` ponech a vysvětli. Neopakuj výklad glosáře. Stručně.
- Překladatel nastaví `stav: prelozeno`, kontrolor `stav: zkontrolovano`; `overeno_clovekem` zůstává `false`.

## Výstup
- Edituj jen strany své dávky; stranu před a za dávkou jen čti (návaznost tercín a vět).
- Pomocné soubory a skeny jen ve **vlastní podsložce scratchpadu**. Ukládej stranu po straně (při přerušení limitem
  se pokračuje od první strany, která ještě nemá stav `prelozeno`).
- Po dokončení: `python -I nastroje/over_strany.py knihy/cornazzano-1520 <id …> --prisne` – 0 chyb.
- Zprávu ulož do `knihy/cornazzano-1520/zdroje/kontrola/<preklad|revize>-<dávka>.md`: přehled stran (s hranicemi
  knih a kapitol), nejistá čtení ze skenu, sporná místa (IT + CS + důvod), návrhy hesel (id, cs, italské tvary,
  kategorie, pozn), osoby a místa. Do odpovědi vrať shrnutí do 10 řádků.
