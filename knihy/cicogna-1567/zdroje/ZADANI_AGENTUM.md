# Společné zadání pro agenty – Giovan Matteo Cicogna, Il primo libro del trattato militare (Benátky 1567)

Kniha `knihy/cicogna-1567`. Nejdřív přečti `PRAVIDLA_PREKLADU.md`, `PROFIL_OBORU.md` § 2, `kniha.yaml` (`poznamky_k_prekladu`),
přehled glosáře `python -I nastroje/glosar_io.py knihy/cicogna-1567` a vzorové strany `strany/012r.yaml` a `strany/023r.yaml`.
Originál je ITALSKY; pole `de` = italský text (historický název pole), `{termín}` v `cs` = italský tvar opsaný z `de`.

## Předloha
- **Závazný je sken prvního vydání 1567** (antikva, dobře čitelná). Adresa:
  `https://iiif.archive.org/iiif/bub_gb_lcBbCwuETQgC%24<sken>/full/1700,/0/default.jpg` (číslo `sken` je v souboru strany).
- **Pomůcky:** `zdroje/ocr_ia/NNNN.txt` (OCR téhož skenu, NNNN = sken), `zdroje/ocr_1583/<id>.txt` (OCR druhého vydání 1583, které první
  přetiskuje stranu po straně). Obě OCR jsou plné chyb (ſ/f, c/e, u/n, chybějící písmena, spojená slova). Text přepisuj ze skenu; OCR slouží jako
  koncept, který opravíš slovo po slovu.
- **Strany 36v, 37v, 38v a 62v v římském exempláři na snímcích chybějí.** Mají pole `sken_jinde` a přepisují se z vydání 1583:
  `https://iiif.archive.org/iiif/gpl_1738065%24<n>/full/1500,/0/default.jpg`, kde 36v = 92, 37v = 94, 38v = 96, 62v = 144.
  Na každou z nich dej poznámku: „Strana na snímcích římského exempláře prvního vydání chybí; text je podle druhého vydání z roku 1583.“
- Vydání 1583 (list N r = %24(2N + 19), N v = %24(2N + 20)) použij i tam, kde je sken 1567 poškozený. Opravuje-li druhé vydání významově text nebo
  číslo prvního, `de` nech podle 1567 a rozdíl uveď v poznámce („Druhé vydání (1583) má …“). Pravopisné rozdíly nikam nepiš.
- Pole `id`, `list`, `strana`, `sken`, `sken_jinde` neměň.
- **Errata prvního vydání** (sken 142) opravují: had na 11v (v první řadě chybí muž); 22v – pod šikem o 150 mužích má být 410 stop, ne 400;
  galéra na 30v – chybí osm mužů (po třech na každé straně zobce a dva na zádi); 34v – doktor Viola není doktor obojího práva, ale medicíny; 22r – místo
  manipulů „di file due“ má být „di file undici“. `de` nech, jak je v tisku na dané straně, a opravu uveď v poznámce.

## Přepis `de`
- Pravopis tisku: u/v (uogliono, hauere, VOLENDOSI), i/j, h (huomini, hora), „&“, apostrofy, přízvuky podle tisku (à, è, più/piu). `ſ` → s, ligatury rozepiš
  (ſſ → ss, ß → ss), vlnovku rozepiš (quāto → quanto, auāz. → auanz.). Velká `V` v nadpisech verzálkami nech (DVGENTO, TVTTE).
- Iniciálu spoj se slovem a kapitálky piš velkým počátečním: „VOLENDOSI“ → `Volendosi`.
- **Text sázený do klínu** (zužující se konec výkladu, někdy podruhé rozšířený, zakončený hvězdičkou) je jeden odstavec, pokračuje v téže větě. Hvězdičku vynech. Pozor
  na slova dělená bez spojovníku na konci řádku (`tut|te`, `fian|co`, `met|tere`).
- Vynech záhlaví (`LIBRO`, `PRIMO.`, `PROEMIO`), číslo listu, signaturu (A 2, K) a kustodu. Slovo dělené přes hranici stran patří celé na stranu, kde končí. Pokračující odstavec má `pokracovani: true`.

## Struktura
- **Úroveň 1:** titul, věnování, oba dopisy, obsah, název knihy na 001r, errata. **Úroveň 2:** proemium (001r), „Regola, e dichiaratione…“ (002v),
  „Che ad ogni capitano…“ (060v) a všechny číslované kapitoly („Bissa semplice“ a „Bissa doppia“ jsou úroveň 3). **Úroveň 3:** nadpisy výkladů („Dichiaratione della Battaglia…“). Číslo kapitoly patří do nadpisu: `BATTAGLIA QVADRA DI FANTI Cento e cinquanta. Capitolo XLII.` →
  „Čtvercový šik {BATTAGLIA QVADRA} o 150 pěšácích. 42. kapitola“. V `cs` bez tečky na konci a bez verzálek.
- **Obrazce:** blok `obrazek` na místě, kde v tisku stojí, `soubor: obrazec-<id>.jpg` a `popis`: co obrazec znázorňuje, počty řad a mužů v jednotlivých částech (spočítej kroužky), figurky
  a děla a překlad všech nápisů (FRONTE – čelo, FIANCO – bok, CODA / CHODA – týl, B – prapory). Nápisy uvnitř a kolem obrazce patří do popisu, ne do samostatných bloků; věta pod obrazcem („Questa battaglia quadra, uorrà
  spacio di terreno…“) je samostatný odstavec. Nesedí-li počet mužů v obrazci s textem, napiš to do poznámky.
- **Výřez obrazce vytvoř sám** ze skenu v plné šířce: celý obrazec i s nápisy, těsně, narovnaný, odstíny šedi, JPEG kvalita 80, šířka nejvýš 1200 px, pod 500 kB, do `obrazky/`.
  Tisk prosvítající z rubu potlač úrovněmi, např. v PIL `a.point(lambda v: 0 if v < 50 else min(255, int((v - 50) * 255 / 100)))`; u tmavých skenů (kolem 64–107) prahy uprav podle pozadí, aby kresba nezmizela. Výsledek vždy otevři a zkontroluj (vzor `obrazec-012r.jpg`). Iniciály a ozdoby nevyřezávej.
- **Tabulky** 003v–010v jsou předvyplněné **vypočtenými** hodnotami: každé číslo porovnej se skenem, `de` oprav podle tisku i tam, kde je v tisku chyba, tu vysvětli v poznámce a v `cs` nech číslo podle tisku. Nadpis v `de` doplň podle skenu
  (`ORDINANZA DI CENTO FANTI. Capitolo primo. TARIFFA.`). Tabulky 057v–060r přepiš ze skenu do sloupců [počet mužů | mužů na straně | pik v šiku | zbývá] a ověř výpočtem (n², rozdíl). Písmena N pod tabulkami vysvětluje text na 057r–057v.

## Terminologie této knihy
- **ordinanza = pochodový šik** (mužstvo v dlouhém proudu po 3–12 v řadě), **battaglia = šik** (sevřená sestava k boji). Rozdíl drž důsledně; *mettere in ordinanza* = seřadit do pochodového šiku, *serrare la battaglia* = sevřít šik.
- *fila* = řada; *a cinque per fila* = po pěti v řadě; *file cinquanta* = padesát řad. *manipolo* = manipul; *testa / fronte* = čelo, *coda* = týl (konec pochodového šiku), *fianco* = bok, *faccia* = strana, *cantone* = roh, *corno* = roh / křídlo, *banda, lato* = strana.
- *cauare, leuare file* = vyjmout řady (z pochodového šiku), *scauezzare* = přetrhnout, rozdělit, *tirar su* = přivést dopředu, *agguagliare* = vyrovnat, *affrontare le file* = přiložit řady k sobě čelem, *per trauerso* = napříč, *per il lungo* = podél.
- *tariffa* = tabulka; *casella* = políčko, sloupec; *auanza* = zbývá; *file rotte* = neúplné řady; *abbaco* = počty.
- *Sergente* = šikovatel, *Sergente maggiore* = nejvyšší šikovatel, *Capitano* = kapitán, *Gouernatore* = guvernér, *Alfiere* = praporečník, *insegna* = prapor, *compagnia* = kompanie, *fanti* = pěšáci, *picca* = píka (u počtu mužů pikenýr), *archibusiero* = arkebuzír, *tamburo* = buben / bubeník, *battaglione* = bataillon, *piazza* = prostranství (volné místo uvnitř šiku), *cernide* = domobrana (podle glosáře).
- Názvy šiků: *Bissa semplice / doppia* = jednoduchý / dvojitý had, *Caraguolo* = šnek, *a Galera* = galéra, *a Molinello* = mlýnek, *a Bissa Viola* = Violův had, *a Giglio* = lilie, *a Quadrangulo* = čtyřúhelník, *a Triangolo* = trojúhelník, *a Forcina* = vidlice, *a Restello* = hrábě, *a Rosa Lunata* = půlměsícová růže, *a Rampino* = hák, *a Laberinto* = labyrint, *a Diamante* = démant, *a S* = šik S,
  *a Scala* = žebřík, *a Stella* = hvězda, *a Croce* = kříž (křížový šik). V nadpisu: „Šik {BATTAGLIA} galéra {GALERA} o 500 pěšácích“; ve větě „šik ve tvaru lilie {Giglio}“.
- *battaglia quadra* = čtvercový šik, i když je obdélníkový; *quadra perfetta* = dokonale čtvercový; *quadra di terreno, e non di gente* = čtvercový co do plochy, ne co do mužstva.
- *piede* = stopa, *passo* (pl. *passa*) = krok (u autora 5 stop). Čísla v `cs`: v nadpisech a počtech mužstva arabsky (10 000), malá čísla v textu slovy.

## Překlad
- Věrný a přirozený, plynulost „středně“. Cicogna píše dlouhá souvětí s gerundii a neosobním *si*; rozděl je na přehledné kroky návodu („Vezme se…, přivede se…“), doplňky dej do `[ ]`. Návod musí vyjít: sečti řady a muže a porovnej je s obrazcem; nesedí-li, poznámka.
- Věnování vévodovi a dopisy: vykání, tituly „Vaše nejjasnější a nejvznešenější Výsost“ podle PROFIL_OBORU § 5; jednotně `Illustrissimo & Eccellentissimo Signore` = „nejjasnější a nejvznešenější pane“, `V. Illustriss. & Eccellentiss. Signoria` = „Vaše nejjasnější a nejvznešenější Panství“.
- `{termín}` jen u hesel glosáře, při prvním výskytu na straně. Vlastní jména do `{}` nedávej. Chybějící tvar nebo heslo navrhni ve zprávě; glosář needituj.
- Poznámky stručné a jen kde pomohou. Fakt si nevymýšlej; nejisté ztotožnění označ „snad“ nebo „patrně“ a uveď ve zprávě. U místních a osobních jmen (60v–65v) dej původní tvar do poznámky, je-li v překladu jiný.
  Poznámky s „: “ piš jako blok `|-`. Odkaz uvnitř knihy: `[[030v|list 30 v]]`.

## Výstup
- Překladatel nastaví `stav: prelozeno`, revizor `zkontrolovano`; `overeno_clovekem` zůstává `false`. Ukládej stranu po straně, cizí strany jen čti, necommituj, další agenty nespouštěj.
- Na konci `python -I nastroje/over_strany.py knihy/cicogna-1567 <id …> --prisne` (0 chyb) a `python -I nastroje/over_glosar_odkazy.py knihy/cicogna-1567` (ve tvé dávce jen tvary, které navrhuješ doplnit).
- Zpráva `zdroje/kontrola/<preklad|revize>-<dávka>.md`: nejistá čtení, sporná místa (IT + CS + důvod), nesrovnalosti v počtech, rozdíly vydání 1583, nejistá fakta, návrhy hesel a tvarů (id, cs, tvary, kategorie, pozn).

| Dávka | Strany | Obsah |
|---|---|---|
| A | titul, portret, venovani-1 – 4, spinelli-1 – 2, odpoved, obsah-1 – 3, errata | předsádka a závěr |
| B | 001r–010v | proemium, výklad k tabulkám, 30 tabulek |
| C | 011r–017v | had, šnek, pochodový šik, nošení píky, skládání šiků |
| D | 018r–025v | skládání šiků, rozestupy, obrazce, čtvercové šiky 100–300 |
| E | 026r–033v | čtvercové šiky 300–500, galéra, mlýnek |
| F | 034r–041v | Violův had, lilie, čtyřúhelník, trojúhelník, vidlice |
| G | 042r–049v | hrábě, růže, hák, labyrint, démant |
| H | 050r–056r | šik S, žebřík, hvězda, kříž, závěrečná úvaha |
| I | 056v–065v | tabulky čtvercových šiků, zbrojíři a zbraně, vojáci z různých zemí |
