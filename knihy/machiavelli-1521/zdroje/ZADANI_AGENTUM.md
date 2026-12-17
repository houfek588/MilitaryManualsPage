# Společné zadání pro agenty – Niccolò Machiavelli, Libro della arte della guerra (Florencie 1521)

Projekt: `C:\Projects\RT\MilitaryManuals` (Windows; Python spouštěj `python -I`, v Pythonu nastav
`sys.stdout.reconfigure(encoding='utf-8')`; soubory zapisuj v UTF-8). Kniha: `knihy/machiavelli-1521`.
Nejdřív přečti: `PRAVIDLA_PREKLADU.md`, `knihy/machiavelli-1521/kniha.yaml` (hlavně `poznamky_k_prekladu` – zdroj,
struktura, dialog, obrazce, terminologie) a přehled glosáře `python -I nastroje/glosar_io.py knihy/machiavelli-1521`.
Vzorem italských knih jsou Cornazzano 1520 (`knihy/cornazzano-1520`, týž tiskař Giunta) a Della Valle 1528;
**Salazar 1536** (`knihy/salazar-1536`) je španělské zpracování právě tohoto díla – jeho terminologii a obrazce
můžeš porovnat, ale překládej italský text.

## ORIGINÁL JE ITALSKY
Pole **`de` obsahuje italský text** (název pole je historický, znamená „originál“), `{Termín}` v `cs` je italský
tvar z tisku. Německá pravidla OCR (§ 2) a německá výchozí terminologie (§ 3) neplatí – platí `kniha.yaml`.

## Strany, skeny a pomocný text
- Strany jsou kostry (`stav: chybi_original`, `bloky: []`). Pole `id`, `list`, `strana`, `sken` neměň.
  `titul` (fol. 1 r, sken 9), `002r` … `124v`. **List N r = sken 2N + 7, list N v = sken 2N + 8.**
- **Sken**: `knihy/machiavelli-1521/obrazky/sken-NNNN.jpg` (NNNN = sken čtyřmístně, jedna strana). Je to **malý
  náhled z prohlížeče RAH, asi 250 × 440 px** – větší rozlišení RAH automaticky nevydá. Neotvírej celou stranu
  jen jednou: rozřízni ji na 3–4 vodorovné pruhy s přesahem a každý zvětši ×3 (PIL `crop` + `resize` s
  `Image.LANCZOS`, JPEG) do **své podsložky scratchpadu** a čti po pruzích. Text Wikisource (níže) ti řekne, co
  na straně stojí; ze skenu ber pravopis (u/v, h, et/&, akcenty, apostrofy, zkratky), interpunkci, hranice
  odstavců a replik a první/poslední slovo strany. Pokud existuje `raw/machiavelli-1521/sken-NNNN.jpg` (ručně
  stažená stránka ve větším rozlišení), použij ji přednostně.
- **Strany, kde náhled nestačí** (nečitelné řádky, slabý otisk, obrazce, errata, tabulka značek, sporné hranice
  stran), přepiš co nejlépe s `[slovo?]` / `[nečitelné]` a vypiš je ve zprávě v oddílu **„Stáhnout ve větším
  rozlišení“** (id strany, sken, co je nejisté). Autor projektu je stáhne ručně a strana se pak opraví. Soubory `sken-*.jpg` jsou zároveň náhledy pro web – **neměň je, nemaž je a nepřidávej
  nové `sken-*`**. Dočasné obrázky po použití mazej.
- **OCR není.** Pomůckou ke čtení je moderní vydání z Wikisource: `zdroje/wikisource/NN-*.txt` (po knihách;
  modernizovaný pravopis, interpunkce i členění odstavců, mluvčí jako „Fabrizio.“). Místo najdi hledáním výrazných
  slov. **Do `de` piš text podle skenu 1521** (pravopis, interpunkce, odstavce tisku), Wikisource jen zrychlí
  čtení a pomůže u nezřetelných míst – rozdíly čtení (jiné slovo, vynechávka) uveď ve zprávě, ne v textu.

## Přepis tisku
- Kurzíva, oktáv, asi 26 řádků na stranu. Pravopis tisku zachovej (u/v: hauere, uirtu, Vno; et / & podle tisku;
  h: huomo, hebbe, hauendo; ti: militia, ragionatione; dvojhlásky a zdvojení podle tisku), dlouhé ſ → s, akcenty
  a apostrofy podle tisku (à, è, ò; ch'e, l'arme). Zkratky rozepiš: vlnovka nad samohláskou → n/m (cõ → con,
  quãdo → quando, nõ → non), q̃ → que, ꝑ → per, p̃ → pre, ꝙ / q̄ → quod/quam podle smyslu, đ → de. Iniciálu doplň do slova.
- Rozdělené slovo na konci řádku spoj. Vynech živé záhlaví (LIBRO / PRIMO …), foliaci, signatury (a ij) a kustody.
- Co nejde přečíst, označ `[nečitelné]`; nejisté čtení `[slovo?]`; obojí uveď ve zprávě.

## Bloky
- Odstavce podle tisku. **Dialog:** každá replika = nový blok `odstavec`, i když tisk nezačíná nový řádek (jméno
  verzálkami uprostřed řádku: „… dissi. FABRITIO. Io credo …“). V `de` jméno ponech („FABRITIO. Io credo …“),
  v `cs` tučně na začátku: **Fabrizio.**, **Cosimo.**, **Zanobi.**, **Battista.**, **Luigi.** Odstavec přes hranici
  stran: na další straně `pokracovani: true`. **Slovo rozdělené přes hranici stran patří celé na stranu, kde končí.**
- **Nadpisy** (nevymýšlej další): úroveň 1 = titul, „Proemio di Niccolo Machiavegli … sopra il libro dell'arte della
  guerra a Lorenzo di Filippo Strozzi …“, začátky knih („Libro primo dell'arte della guerra di Niccolo Machiavegli
  cittadino et segretario fiorentino, a Lorenzo di Filippo Strozzi patritio fiorentino.“ – celý nadpis jako jeden blok),
  „Niccolo Machiavegli … a chi legge“, „Errata“, „Registrum“; úroveň 2 = jednotlivé obrazce („Figura prima“ …).
- **Titul (fol. 1 r):** nadpis; rukopisné přípisky (razítko knihovny, poznámka o schválení k četbě z r. 1815)
  nepřepisuj, zmiň je v poznámce. **124 v:** jen obrázek (tiskařský znak Giuntů – lilie) s popisem.
- **Ozdobné iniciály** (dřevořezové, s rostlinným dekorem) nevyřezávej, zmiň je jen v poznámce na první straně.
- **Vysvětlivky značek (115 v):** blok `tabulka` (sloupce: značka | italsky | česky); značky přepiš co nejvěrněji
  Unicode znaky, nejisté popiš v poznámce. **Popis obrazců (116 r):** odstavce podle tisku.
- **Obrazce (116 v – 123 r):** nadpis úrovně 2 podle živého záhlaví („FIGURA PRIMA“ – Obrazec první) + blok
  `obrazek` se `soubor: sken-NNNN.jpg` a podrobným `popis`: co obrazec ukazuje (podle 116 r a výkladu v knihách
  III, V a VI), rozmístění značek, přepis a překlad nápisů (CARRIAGGI ET DISARMATI, FRONTE, via di piazza …).
  Obrazce přes dvoustranu (sken 246–247 aj.) popiš na obou stranách a uveď, že pokračuje na sousední straně.
  Tištěnou foliaci obrazců (16–20 místo 116–120) zmiň v poznámce na 116 r.
- **Errata (123 v – 124 r):** každá položka = řádek bloku `seznam` (de a cs stejný počet položek; cs = „kap. / list
  …, ř. …: … → …“ podle smyslu – nejdřív zjisti, co čísla znamenají); registr a tiráž = odstavce.

## Překlad (`cs`)
- Věrný, čtivý (plynulost „středně“), uhlazená renesanční próza dialogu – Machiavelli píše jasně a argumentačně,
  zachovej stavbu argumentu, ale čeština nesmí kopírovat dlouhé italské periody, kde by byla nesrozumitelná.
- `{Termín z tisku}` **jen u termínů glosáře** (hodnosti, jednotky, zbraně, zbroj, šiky, ležení, opevnění) při
  prvním výskytu na stránce – ne u obecných slov (virtù, fortuna, ordine ve smyslu „řád“, disciplina …). Kde glosář
  chybí, zvol překlad, drž ho v celé dávce a navrhni heslo do zprávy (glosář needituj).
- Klíčové pojmy drž jednotně: ordine / ordini = řád, uspořádání (vojenský řád) – ne „rozkaz“; ordinanza = domobrana
  (Machiavelliho florentská milice), jinde šik podle smyslu; virtù = zdatnost / statečnost podle smyslu; deletto =
  odvod; giornata = bitva.
- **Poznámky:** antické osoby, bitvy a místa (Machiavelli čerpá z Livia, Polybia, Vegetia, Frontina, Caesara, Josepha),
  současníci a události italských válek (Karel VIII., Ludvík XII., Ravenna 1512, Novara 1513, Marignano 1515,
  Cerignola 1503, Švýcaři, landsknechti, Gonzalo de Córdoba …), osoby z kroužku Orti Oricellari, nejasná místa;
  tiskové chyby v `de` ponech a vysvětli (oprava podle tištěných Errat na 123 v – 124 r, pokud ji uvádějí). Stručně.
- Překladatel nastaví `stav: prelozeno`, kontrolor `stav: zkontrolovano`; `overeno_clovekem` zůstává `false`.

## Výstup
- Edituj jen strany své dávky; stranu před a za dávkou jen čti (návaznost vět a replik).
- Pomocné soubory a výřezy jen ve **vlastní podsložce scratchpadu**. Ukládej stranu po straně (při přerušení limitem
  se pokračuje od první strany, která ještě nemá stav `prelozeno`).
- Po dokončení: `python -I nastroje/over_strany.py knihy/machiavelli-1521 <id …> --prisne` – 0 chyb.
- Zprávu ulož do `knihy/machiavelli-1521/zdroje/kontrola/<preklad|revize>-<dávka>.md`: přehled stran (hranice knih),
  nejistá čtení ze skenu a rozdíly proti Wikisource, sporná místa (IT + CS + důvod), návrhy hesel (id, cs, italské
  tvary, kategorie, pozn), osoby a místa. Do odpovědi vrať shrnutí do 10 řádků.
