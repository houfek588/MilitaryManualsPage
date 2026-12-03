# Společné zadání pro agenty – Girolamo Cataneo, Most briefe tables (Londýn 1574)

Projekt: `C:\Projects\RT\MilitaryManuals` (Windows; Python spouštěj `python -I`, v Pythonu nastav
`sys.stdout.reconfigure(encoding='utf-8')`; soubory zapisuj v UTF-8). Kniha: `knihy/cataneo-1574`.
Nejdřív přečti: `PRAVIDLA_PREKLADU.md`, `knihy/cataneo-1574/kniha.yaml` (hlavně `poznamky_k_prekladu`),
`knihy/cataneo-1574/glosar.yaml` a anglické tvary `glosar/jazyky/en.yaml` (česká hesla v `glosar/zaklad.yaml`).
Přehled závazné terminologie: `python -I nastroje/glosar_io.py knihy/cataneo-1574`. Vzorem knihy přepisované ze
skenu Internet Archive je `knihy/della-valle-1528` (italsky) – smíš se podívat, jak tam vypadají strany.

## ORIGINÁL JE ANGLICKY
Pole **`de` obsahuje anglický text** (název pole je historický, znamená „originál“), `{Termín}` je anglický tvar
z tisku. Německá pravidla OCR (§ 2) a výchozí německá terminologie (§ 3) neplatí; platí glosář a `poznamky_k_prekladu`.
Přepis: pravopis tisku zachovej (vnarmed, haue, iust, battayle, ranckes), dlouhé **ſ** → s, **VV / vv** → w,
zkratky rozepiš (þe → the, ẏ → the, þt → that, tilda nad samohláskou = n/m: cõmaunded → commaunded), „&“ ponech.
Ozdobné iniciály doplň do slova. Interpunkci a velká písmena ponech podle tisku.

## Strany
- Strany jsou kostry (`stav: chybi_original`, `bloky: []`). Pole `id`, `list`, `strana`, `sken` neměň.
  `titul` (sken 5), pak `002r` … `033v`; list [N] r = sken 2N + 3, list [N] v = sken 2N + 4.
- **Originál PŘEPISUJ ZE SKENU.** OCR archivu (`zdroje/ocr_ia/NNNN.txt`, NNNN = sken na 4 číslice) je slabé
  (fraktura: ſ čte jako f, w jako tv, r jako 2), slouží jen k orientaci. Sken (číslo = `sken`, BEZ nul):
  `curl -sL -o <tvoje-podsložka-scratchpadu>/sNN.jpg "https://iiif.archive.org/iiif/mostbriefetables00cata%24<sken>/full/1600,/0/default.jpg"`
  (plný sken má asi 2595 × 3688 px), drobné písmo zvětši výřezem
  `…/mostbriefetables00cata%24<sken>/<x>,<y>,<w>,<h>/1400,/0/default.jpg` (souřadnice v pixelech plného skenu;
  `-L` je nutné). Pomocné PDF celé knihy: `raw/mostbriefetables00cata.pdf` (strana PDF = sken).
  Vynech živé záhlaví („Examples to arme a battaile.“, „A way to marche.“, „Declara. of the Columnes.“, „The Epistle.“),
  signatury (A.ij, B.i) a kustody; slovo rozdělené přes hranici stran patří celé na stranu, kde končí.
- **Bloky**: nadpisy podle `poznamky_k_prekladu` (úroveň 1 = oddíl, 2 = příklad, 3 = obrazec), odstavce 1 : 1
  podle tisku, `pokracovani: true` u odstavce z předchozí strany. Výpočty (počty mužů, řad, odmocniny, zbytky)
  přelož přesně, čísla neměň; tiskové chyby v číslech ponech v `de` a vysvětli v poznámce.
  Marginálie (italská slova Marbrato, Disáborare, straagante u [4] v) jako poznámka pod čarou s výkladem.
- **Obrázky – vyřízni je sám.** Každý obrazec šiku (figure), schéma poměrů („AS“) a každá strana tabulky = blok
  `obrazek` se souborem `obrazec-<sken>.jpg` (druhý na téže straně `obrazec-<sken>b.jpg`), u tabulek
  `tabulka-<sken>.jpg`, s českým `popis`: co ukazuje, počty řad a mužů v řadě, přepis a překlad nápisů
  („Broade 115 footemen in a rancke“ – šířka 115 pěšáků v řadě; „Long 56 ranckes“ – hloubka 56 řad; „The sleeue
  of harkabuzers“ – rukáv arkebuzírů; „A horne“ – roh; „The wing of the light horsemen“ – křídlo lehkých jezdců).
  Popisek obrazce (např. „A raye, where one parte of the armed Pikes …“) je samostatný odstavec v `de`/`cs`.
  Soubor vytvoř: zjisti obdélník v plném skenu (podle náhledu, případně PIL na zmenšeném obrázku) a stáhni
  `…/mostbriefetables00cata%24<sken>/<x>,<y>,<w>,<h>/<min(w,1200)>,/0/default.jpg` do
  `knihy/cataneo-1574/obrazky/<soubor>.jpg`; výsledek **otevři a zkontroluj** (nic useknutého, málo okolního textu).
- **Tabulky ([7] r – [20] r, sken 17–43)**: strana = nadpis jen na první straně (`007r`: úroveň 1, `de: '[Tables]'`,
  `cs: '[Tabulky]'`) + jeden blok `obrazek` s výřezem celé tabulky včetně záhlaví I–XVI a signatury; čísla se
  nepřepisují. Popis: „Tabulka pro šiky o 100–450 pěšácích (sloupec I) …“ – rozsah ze sloupce I této strany,
  pro první stranu i stručný význam sloupců (podle výkladu na [5] r – [6] r), u dalších jen rozsah a odlišnosti
  (od 1200 mužů začínají skupiny řadou po 5 místo 3; poslední strana [20] r má jen skupinu 20 000 a prázdné řádky).
  Na první straně tabulek dej k obrázku poznámku, že čísla nejsou přepsána.
- **Překlad (`cs`)**: věrně a čtivě (plynulost „středně“), tón praktické vojenské příručky. `{Termín z tisku}` při
  prvním výskytu na stránce. Kde glosář chybí, zvol překlad, drž ho v celé dávce a navrhni heslo do zprávy
  (glosář needituj).
- **Poznámky**: osoby (Aloigi Avogadro, benátský senát), místa (Brescia, Lombardie), dobové reálie, nejasná místa;
  tiskové chyby ponech a vysvětli. Neopakuj výklad glosáře.
- Překladatel nastaví `stav: prelozeno`, kontrolor `stav: zkontrolovano`; `overeno_clovekem` zůstává `false`.

## Výstup
- Edituj jen strany své dávky; stranu před a za dávkou jen čti (návaznost vět).
- Pomocné soubory a skeny jen ve **vlastní podsložce scratchpadu**. Ukládej stranu po straně (při přerušení limitem
  se pokračuje od první strany, která ještě nemá stav `prelozeno`).
- Po dokončení: `python -I nastroje/over_strany.py knihy/cataneo-1574 <id …> --prisne` – 0 chyb.
- Zprávu ulož do `knihy/cataneo-1574/zdroje/kontrola/<preklad|revize>-<dávka>.md`: přehled stran, nejistá čtení ze
  skenu, sporná místa (EN + CS + důvod), seznam vyříznutých obrázků, návrhy hesel (id, cs, anglické tvary,
  kategorie, pozn), osoby a místa. Do odpovědi vrať shrnutí do 10 řádků.
