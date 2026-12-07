# Společné zadání pro agenty – Diego de Salazar, Tratado de re militari (Alcalá 1536)

Projekt: `C:\Projects\RT\MilitaryManuals` (Windows; Python spouštěj `python -I`, v Pythonu nastav
`sys.stdout.reconfigure(encoding='utf-8')`; soubory zapisuj v UTF-8). Kniha: `knihy/salazar-1536`.
Nejdřív přečti: `PRAVIDLA_PREKLADU.md`, `knihy/salazar-1536/kniha.yaml` (hlavně `poznamky_k_prekladu` – zdroj,
struktura, obrazce, terminologie) a přehled glosáře `python -I nastroje/glosar_io.py knihy/salazar-1536`.

## ORIGINÁL JE ŠPANĚLSKÝ TISK
Pole **`de` obsahuje španělský text** (název pole je historický, znamená „originál“), `{Termín}` v `cs` je
španělský tvar z tisku. Německá pravidla OCR (§ 2) a německá terminologie (§ 3) neplatí – platí terminologie
z `kniha.yaml`. Dílo je volné španělské přepracování Machiavelliho „Dell'arte della guerra“ (dialog o sedmi
knihách); smíš se podívat, jak italské knihy edice (`knihy/della-valle-1528`, `knihy/cataneo-1574`) překládají
podobné pojmy, a drž se jich.

## Strany, skeny a OCR
- Strany jsou kostry (`stav: chybi_original`, `bloky: []`). Pole `id`, `list`, `strana`, `sken` neměň.
  `titul` (sken 3), `u001v` (rub titulu s druhým titulem a věnováním, sken 4), `u002r`, `u002v` (prolog, sken 5–6),
  `001r` … `066r` (list N r = sken 2N + 5, N v = sken 2N + 6; tiráž na 066r).
- **Sken** (BSB, IIIF): `https://api.digitale-sammlungen.de/iiif/image/v2/bsb10196118_<sken pětimístně>/full/1600,/0/default.jpg`
  (např. sken 7 → `bsb10196118_00007`). Detail: oblast v pixelech plného rozlišení (asi 2300 × 3330)
  `…/<x>,<y>,<w>,<h>/1400,/0/default.jpg` (oblast přesahující okraj server přesměruje – používej `curl -L`;
  skutečný rozměr snímku je v `zdroje/manifest_bsb10196118.json`). Stahuj `curl -s -L -A "Mozilla/5.0"` do **své podsložky scratchpadu**
  a otevři Readem. Sazba je hustá (asi 70 řádků) – čti stranu po třetinách (detail horní / střední / dolní třetiny
  v šířce 1400 px), jinak drobné zkratky nepřečteš.
- **OCR** BSB: `knihy/salazar-1536/zdroje/ocr_bsb/NNNN.txt` (NNNN = sken čtyřmístně). Je jen orientační (b/h,
  f/ſ, ç, zkratky, rozdělená slova) – **text přepisuj podle skenu**, OCR ti jen zrychlí čtení.
- **Disk C: je skoro plný** – dočasné obrázky po použití mazej (jen ve své podsložce scratchpadu).

## Přepis tisku
- Gotická rotunda. Pravopis tisku zachovej (u/v, i/j, y podle tisku: vna, auer, yo, ay; ç, ss, x, ph, th:
  dixo, exercito, Capitan; velká písmena podle tisku), dlouhé ſ → s, **akcenty nedoplňuj**, apostrof jen kde je
  stažení (dell', d'). Zkratky rozepiš: vlnovka / čárka nad samohláskou → n/m (cõ → con, grãde → grande,
  tiẽpo → tiempo), q̃ / ꝗ → que, ꝗ̃ → quien / que podle smyslu, ꝑ → per, ꝓ → pro, p̃ → pre, đ → de, ⁊ → y,
  tpo → tiempo, xpiano → christiano, dios / dõ → don podle smyslu. Iniciálu doplň do slova.
- Lomítko „/“ je čárka → čárka. Dvojtečka a tečka podle tisku. Rozdělené slovo na konci řádku spoj.
- Vynech živé záhlaví („Libro primero. Fol. j.“, „Libro“), foliaci, signatury (a iij) a kustody.
- Co nejde přečíst, označ `[…]` a uveď ve zprávě. Nejisté čtení `[slovo?]`.

## Bloky
- **Dialog:** každá promluva je nový odstavec; tisk ji uvozuje jménem mluvčího (Gran Capitan, Duque, Duq., G. C. …,
  často s ¶ / ¶ na začátku) – zkratku jména rozepiš a ponech na začátku `de` i `cs` („Duque. …“ → „Vévoda: …“).
  Mluvčí: **Gran Capitán** = Gonzalo Fernández de Córdoba (cs „Velký kapitán“), **Duque** = Pedro Manrique de Lara,
  vévoda z Nájery (cs „Vévoda“). Jiné odstavce podle tisku (¶, odsazení). Odstavec přes hranici stran: na další
  straně `pokracovani: true`. Slovo rozdělené přes hranici stran patří celé na stranu, kde končí.
- **Nadpisy** (nevymýšlej další): úroveň 1 = titul, rub titulu (druhý titul), „Prologo“, začátky knih („Libro
  segundo del arte de la guerra“); drobný řádek nad nimi („¶ Fin del libro primero.“) = odstavec. Úroveň 2 =
  případné tištěné mezititulky a nápisy u obrazců.
- **Obrazce** (sken 43, 46–50, 63–65, 84–85, 109 a další, které najdeš): blok `obrazek` se souborem
  `obrazec-<sken>.jpg` (druhý na stránce `obrazec-<sken>b.jpg`) v `knihy/salazar-1536/obrazky/` – výřez z plného
  rozlišení (IIIF region, JPEG kvalita 85, šířka nejvýš 1600 px; nezvětšuj). Výřez obsahuje celý obrazec včetně
  písmen a popisků, ne sloupec textu. Celostránkový obrazec = celá tisková plocha. Ke každému `popis` česky: tvar
  (šik, kříž, kruh, ležení …), co značí písmena a značky podle textu (C, P, S, A, CPS, SPC … – vysvětlení najdeš
  v textu před obrazcem nebo za ním; nevíš-li, napiš to), počty, nápisy s překladem (legenda na sken 42: „Capitan
  general“ apod.). Písmena obrazce do `de` nepřepisuj, nápisy s textem (legenda, popisky) přepiš do `popis`.
- **Titul (sken 3)**: dřevořezový rám a erb (štít s kostkami/„pavími“ a břevnem) – erb jako `obrazek`
  `titul-erb.jpg` s popisem (neidentifikuj naslepo); text titulu (červeno-černý tisk) jako nadpis + odstavce.
  Na skenu 4 je papír roztržený a část slov zakrytá – čti, co jde, zbytek doplň podle titulu na skenu 3
  v [hranatých závorkách] s poznámkou.
- Ozdobné iniciály a dřevořezové vinětky na začátku knih (postava v iniciále) nevyřezávej, jen zmiň v poznámce
  na první straně knihy.

## Překlad
- Věrný, čtivý (plynulost „středně“ – dlouhá souvětí rozděl). Oslovení „vuestra señoria“ = „Vaše Milost“,
  „señor“ = „pane“; v dialogu se vyká. Vynechané nutné doplnění do [hranatých závorek].
- Terminologie podle `kniha.yaml` a glosáře (`glosar/jazyky/es.yaml`); `{Termín z tisku}` **jen u termínů
  glosáře** (hodnosti, útvary, zbraně, zbroj, šik a jeho části), při prvním výskytu na stránce, tvar přesně podle
  `de` – NE u obecných slov (gente, guerra, hombres, enemigos …). Kde glosář chybí, zvol překlad, drž ho v celé
  dávce a navrhni heslo do zprávy (glosář needituj).
- Machiavelliho římské pojmy: legion = legie, cohorte = kohorta, manipulo = manipul, hastados / principes /
  triarios / velites = hastáti / principové / triáriové / velité, centurion = setník, decurion = dekurio.
  Švýcaři (Suyços), lancknechti (alemanes / lansquenetes), italské a španělské reálie z let 1495–1530 (Ravenna,
  Cerignola, Garigliano, Novara, Marignano, Pavia …) – poznámkou stručně, jen kde to pomůže.
- Čísla v `cs` arabsky. Výpočty mužů ověř a nesoulad uveď v poznámce.
- **Poznámky**: osoby, místa, bitvy, antické příklady (Livius, Vegetius, Frontinus – kde Salazar/Machiavelli
  cituje), tiskové chyby (v `de` ponech, vysvětli), nejasná místa. Stručně. Kde je pasáž zjevně převzatá
  z Machiavelliho a Salazar ji mění (španělské příklady místo italských), smíš to krátce poznamenat.
- Poznámky obsahující „: “ piš v YAML jako blok `|-` (nebo v uvozovkách).
- Překladatel nastaví `stav: prelozeno`, kontrolor `stav: zkontrolovano`; `overeno_clovekem` zůstává `false`.

## Výstup
- Edituj jen strany své dávky (a obrázky `obrazky/*-<sken>*.jpg` svých skenů); stranu před a za dávkou jen čti.
- Pomocné soubory a obrázky jen ve **vlastní podsložce scratchpadu**. Ukládej stranu po straně (při přerušení
  limitem se pokračuje od první strany, která ještě nemá stav `prelozeno`).
- Po dokončení: `python -I nastroje/over_strany.py knihy/salazar-1536 <id …> --prisne` – 0 chyb.
- Zprávu ulož do `knihy/salazar-1536/zdroje/kontrola/<preklad|revize>-<dávka>.md`: přehled stran (obsah
  stručně), nejistá čtení, sporná místa (ES + CS + důvod), návrhy hesel (id, cs, španělské tvary, kategorie,
  pozn), osoby a místa, seznam obrázků. Do odpovědi vrať shrnutí do 10 řádků.
