# 3. revize – Solms 1559, dávka K6A (6-titul – 6-013v)

Postupoval jsem podle `zdroje/ZADANI_REVIZE3.md`. Pracoval jsem jen s přepisem `de` v YAML (skeny ani OCR jsem neotevíral), `de` a strukturu bloků jsem neměnil. Sousední stranu `5-026v` jsem jen četl; konec Páté knihy na titul Šesté knihy navazuje. `6-013v` končí součtem a `6-014r` začíná pokračováním (*Von der Drosser wegen…*), takže i tento přechod sedí.

Kontrola:
- `over_strany.py … --prisne` → **27 stran, 0 chyb, 1 varování**. Jde o `6-002r` *an die fein*, autentický tvar, vysvětlený v poznámce.
- `over_glosar_odkazy.py` → 0 nefunkčních odkazů.
- Ve všech stranách zůstává `overeno_clovekem: false` a `stav: zkontrolovano`.

Všechny součty a výpočty rejstříků (6-007r – 6-013v) jsem přepočítal: 15 bacenů = 1 zl.; denní sazby jsou 6 / 3 / 12 bacenů na koně / trénního koně / vůz. Kde jsem našel nové nesrovnalosti, doplnil jsem poznámky (viz níže).

## Přehled změn po stranách

| strana | věcné opravy a plynulost | odkazy `{}` | poznámky |
|---|---|---|---|
| 6-titul | – | – | ověřeno: 28. 5. 1544 (juliánský kalendář) byla středa |
| 6-001r | – | − `hauffen` (heslo *šik*, v textu „houf“ = vojsko) | – |
| 6-001v | *auff solche maß stellen* „postavit je podle míry“ → „postavit je tak, jak je zapsáno dále“ | − `geuierdte Ordnung` (duplicita *šik*), − `hauffen` (duplicita, „houf“) | – |
| 6-002r | – | − `Fendlein` (duplicita), − `stirn` (vedlo na *čelo bašty*, jde o koňský čelní plát), − `büchsen` (vedlo na *dělo*, jde o pušku), − `abmusterung` (duplicita *přehlídka*); + `Bub` (pachole) | – |
| 6-002v | *mit gůten leuten vnd Reuttern gebraucht vnd geübt* „zběhlý v [zacházení s] dobrými lidmi“ → „zkušený a vycvičený ve službě mezi dobrými lidmi a jezdci“ | − `Stirn` (*čelo bašty*), − `spieß` (vedlo na *píka*, u jízdy jde o kopí, viz pozn. 1), − `Büchsen` (*dělo*), − `Harnisch` (duplicita *zbroj*) | pozn. 3 zkrácena (výklad „flo.“ opakoval glosář) |
| 6-003r | – | − `Musterung`, − `Reutterei` (duplicity) | – |
| 6-004r | – | + `Metz`; − `Reissiger`, − `Musterplatz` (duplicity); − `hauffen` („vojsko“ ≠ *šik*) | – |
| 6-004v | – | − `hauffen` („vojsko“); + `Instruction` | – |
| 6-005r | *seiner Lieb* „Jeho Milosti“ → „Jeho Lásce“ (2×, sjednoceno s 6-017r); *stehlen büglin … Achsseln* → „náramenicích“, *Dielingen* → „stehenicemi“, *pantzer Ermel* → „pancéřovými rukávy“ (vše podle hesel); *mit … starcken schüssen verfast* „schopnými silných výstřelů“ → „i silnými náboji“ (sjednoceno s 6-017r) | − `Reutter`, − `Hauptharneschen` (duplicity); − `Feurbüchsen` (vedlo na *ohnivý moždíř*) | pozn. 1 doplněna o titul „Jeho Láska“; pozn. 2 zpřesněna (bez anachronických „pistolníků“); **nová pozn. 4**: *Romormeister* × *Komormeister* v paralelních výčtech |
| 6-005v | *vberentzig harnisch* „Zbylá zbroj“ → „Zbroj a koně nemocných, které tak zbývají“; *wagen Pferden* „vozní koně“ → „tažní koně“ (heslo) | − `gulden` (duplicita), − `droß` (vedlo na *trén*, jde o trénního koně); + `wagenpferden` | – |
| 6-006r | – | + `Geschütz` | – |
| 6-006v | – | − `Kriegßrecht` (vedlo na *soud*, v textu „válečné právo“), − `Krigßuolcks` (duplicita); + `meil` | – |
| 6-007r | – | − `Reisigen` (duplicita) | – |
| 6-007v | *Jörg Wachtmeister* → „Jörg, vachmistr“ (sjednoceno s 6-016r, kde stejný muž se stejnými 27 koňmi, 2 trénními koňmi a 2 vozy stojí jako „Georg, vachmistr“); *Einrosser* „jezdci s jedním koněm“ → „jednokoní jezdci“ (heslo) | + `Wachtmeister`; − `Einspennigen` (duplicita) | pozn. 2 doplněna (vachmistr) |
| 6-008v | – | – | pozn. 1: vypuštěno „jak je čteme ze skenu“ |
| 6-009v | „Přehlídkový lístek“ → „Přehlídková cedule“ (*Musterzettel*, sjednoceno s 6-007r, 6-007v, 6-009r) | − `Droß` (vede na *trén*), − `gemustert` (duplicita) | pozn. 2 sjednocena (cedule) |
| 6-010r | „přehlídkového lístku“ → „přehlídkové cedule“ | − `Musterzetels` (duplicita) | **nová pozn. 2**: hejtmanský zlatý je počítán ze 699 koní, ačkoli rejstříky dávají 713 |
| 6-010v | „přehlídkových lístků“ → „cedulí“ | − `anritgelt`, − `Reisigen`, − `gulden` (duplicity), − `Droß` (*trén*) | – |
| 6-011r | – | − `gulden`, − `Roß` (duplicity) | – |
| 6-011v | – | − `Roß`, − `gulden` (duplicity) | – |
| 6-012r | – | − `gulden` (duplicita), − `Droß` (*trén*) | – |
| 6-012v | – | − `flo.`, − `Roß` (duplicity), − `Droß` (*trén*) | pozn. 1 doplněna: u pol. 27 odpovídají částky 10½ dne (ne 11½), u pol. 28 asi 21–22 dnům (ne 22½) |
| 6-013r | – | − `Droß` (*trén*) | pozn. 2: „lístek“ → „cedule“ |
| 6-013v | – | − `flo.` (duplicita), − `Droß` (*trén*) | pozn. 2 a 3: „lístek“ → „cedule“; **nová pozn. 4**: koně dávají 521 zl. 0 bac. a trénní koně 7 zl. 4½ bac.; tištěné částky se liší o 3 bacenů opačným směrem, takže celkový úhrn 610 zl. 1½ bac. sedí |

**Rozhodnutí koordinátora *Rüstung* = „výzbroj“** (heslo `vyzbroj`) jsem uplatnil v celé dávce:
- 6-002r: k „výzbrojí“ doplněn odkaz `{rüstung}`.
- 6-005v: *die Gerüst … Rüstung vnnd gůte pferdt* „výstroj, zbroj a dobré koně“ → „jsou ještě vystrojeni a mají výzbroj {Rüstung} a dobré koně“.
- 6-002v, 6-003r a 6-003v už měly „výzbroj“ s odkazem.
- *Harnisch* zůstává „zbroj“.

Bez věcných změn zůstaly (zkontrolováno): 6-003v, 6-007r (text), 6-008r, 6-009r. Překlad dávky je celkově věrný a plynulý; úpravy plynulosti byly jen drobné.

**Přepočítané součty, které sedí:**
- 6-007r a 6-007v: 62/5/5/7 a 41/0/4/3½; úhrn 2548 zl.
- 6-008r: 52/6/4/4 a 33/5/2½/2½.
- 6-008v: 51/1/4/4, 54/0/4/4½ a 46/3/3/2½.
- 6-009r: 293/22/21/22½, 4460 zl.; Bortzfelt 51/2/4.
- 6-009v: 102/3/8, 1434 zl.
- 6-010r: 152/1/12/13, 2220 zl.; součty 10662 a 1865 zl.
- 6-010v: 290, 2155, 12817 zl.; 713/31/50/58½.
- Příjezdné Pflůga: strany 371 zl. 12, 282 zl. 9, 229 zl. 13, 362 zl. 13 a 345 zl. 7 bac. (s opravami v poznámkách); celkem 33933 bac. = 2262 zl. 3 bac.
- Bortzfelt: 610 zl. 1½ bac.

## Rozhodnutá stará sporná místa (revize2-kniha6-A)

1. **6-002r rotmistr místo rytmistra.** Ponechávám „rotmistr“. Aritmetika je jednoznačná: ½ zl. × 25 koní = 12½ zl., totéž dostává rotmistr ve služebním listu Mořice (6-005v: 25 zl. na 50 koní), kdežto rytmistr má 1 zl. z koně. Poznámka 1 to vysvětluje.
2. **Nesouhlasné součty (6-007v, 6-008v, 6-009r).** Všechny jsem přepočítal a poznámky odpovídají. Doplnil jsem nové poznámky na 6-010r (699 × 713), 6-012v (pol. 27, 28) a 6-013v (521 zl. / 7 zl. 4½).
3. **„Haupkman“ (6-008r).** `de` má *Hauptman*. Uzavřeno, beze změny.

## Sporná místa k rozhodnutí

1. ***vberleng / vberlengde* (6-007r, 6-007v, 6-008r, 6-009r)** – nadále „příplatek“. Moje hypotéza: *Überlänge* = peníze za dny navíc (prodloužení služby). Sazby 6 zl. / 3 koně = 2 zl. na koně a 4 zl. / 4 koně = 1 zl. na koně odpovídají při 24 kr./den (6-005v) celým 5, resp. 2½ dnům. Tomu by odpovídal překlad „příplatek za prodloužení“. Neověřeno, ponecháno.
2. **6-005r *auff derselben Leutenampts halben*** → CS „na poručický úřad“. Na 6-017r (dávka K6B) je paralelní místo přeloženo „na jejího poručíka z titulu jeho úřadu“. Doporučuji obě místa sjednotit, nejlépe na „za poručický úřad“ (plat plukovníka za to, že drží poručíka; srov. 6-010r *Auff jrer G. Leutenant* „na poručíka Jeho Milosti“).
3. **6-001r *besonder auff die so nicht die narung durchs Jar oder Junckern haben / vnnd auff jre Kost vnd Jarbesoldung in den Häusern sind*** → CS „…a jsou po domech na vlastní stravě a ročním služném“. Zápor *nicht* může platit i pro druhou část. Pak by šlo o jezdce, kteří nemají celoroční obživu ani junkra **a nejsou** u pánů na stravě a ročním služném, tedy o jezdce „bez pána“. Spojení „vlastní strava a roční služné“ je samo v sobě rozporné. Navrhuji: „…a nejsou po [panských] domech na stravě a ročním služném“. Neměnil jsem.
4. **6-006v *nach des Obersten Beuelhabers anschaffen*** → CS „nejvyššího velitele“. Možné je i čtení „plukovníkova velitele“, které by odpovídalo pozdějšímu *des Obersten oder deßselben Beuelhabers*. Ponecháno.
5. **Přehlídková cedule × lístek** – v dávce jsem sjednotil na „přehlídková cedule“. Na **6-015v** (K6B) zůstává „přehlídkový lístek“; doporučuji sjednotit.
6. **6-003v nadpis „Hertzog Moritz von Sachssen“** (`uroven: 2`) – přeneseno z 2. revize, beze změny.

## Podezřelá místa přepisu (`de` neměněno)

| strana | citace | navrhované čtení / pozn. |
|---|---|---|
| 6-004r | *zu ziehen / vnnd **reuter** gehabt hat* | *reiten* (přeloženo „táhnout a jet“) |
| 6-005r | ***Romormeister*** | paralelně 6-010r a 6-017r *Komormeister* (komorník); záměna R/K? (nová pozn. 4) |
| 6-008r | ***Rutzleben** vnd Wangertz* | 6-011v *Kutzleben* (durynský rod von Kutzleben); záměna R/K? |
| 6-010v | *die **samma*** | *summa* |
| 6-010v / 6-008r | *Ernst von **Schamberg*** × *Schonberg* | jméno se liší, patrně tisk |
| 6-011r / 6-008r | *Michael von **Schleinitz*** × *Michel von **Schlemitz*** | in/m – tisk, nebo přepis |
| 6-012v / 6-008v | *Kersten von **Wißdrucken*** × *Kerstgen **Wißdeucken*** | r/e – tisk, nebo přepis |
| 6-013r / 6-009r | *Grieß von Manderßheim* × *Gieß von Mandelsen* | patrně tisk |

## Chyby struktury
Nenašel jsem žádné. Přechody `pokracovani` (6-001r→6-001v→6-002r, 6-002v→6-003r, 6-003v→6-004r→6-004v, 6-005v→6-006r, 6-006r→6-006v, rejstříky 6-009r→6-013v) sedí.

## Návrhy do glosáře

| id | cs | de | kategorie | pozn |
|---|---|---|---|---|
| `korouhevnik` (nové) | korouhevník | Fendrich, Fendrichen, fendrichen (u jízdy) | velitele | Dnes vede na `prapornik` (6-005r, 6-010v); opakuji návrh K1B a 2. revize. |
| `prehlidkova-cedule` (nové) | přehlídková cedule | Musterzettel, Muster Zettel, Musterzedel, Musterzetel, Muster Zedel | zold | Seznam přehlídnutých koní, trénních koní a vozů jednoho houfu; tvary vyjmout z `prehlidka`. |
| `trenni-kun` / `tren` | trénní kůň | Droß, droß (v tabulkách Šesté knihy) | sluzba | V rejstřících knihy 6 znamená *Droß* jednoho trénního koně (počet). Dnes vede na `tren`; navrhuji pro solms výjimku nebo zařazení do `bez_odkazu`. |
| `celo-basty` | – | Stirn, stirn | – | Kolize: na 6-002r a 6-002v jde o koňský čelní plát (chanfron). Navrhuji nové heslo `celni-plat` („čelní plát“, kategorie `zbroj`) nebo `bez_odkazu`. |
| `pika` / `kopi` | kopí | Spieß, spieß (u jízdy) | zbrane | U jízdy jezdecké kopí; dnes vede na `pika` (6-002v). |
| `ohnivy-mozdir` | – | Feurbüchsen | – | Na 6-005r jde o jezdecké palné pušky. Tvar z hesla vyjmout nebo vytvořit heslo `puska`. |
| `delo` | – | Büchsen, büchsen | – | U jízdních střelců = puška (6-002r, 6-002v). Opakuji návrh K1A. |
| `soud` | – | Kriegßrecht | – | Na 6-006v „válečné právo“; navrhuji heslo `valecne-pravo`. |
| `sik` | – | Hauffen, hauffen | – | Často „houf / vojsko“ (6-001r, 6-001v, 6-004r, 6-004v); odkaz vede na „šik“. |
| `komornik` (nové) | komorník | Komormeister | velitele | Jeden z „6 vysokých úřadů“ (6-010r, 6-017r). |
| `hejtmansky-zlaty` (nové) | hejtmanský zlatý | Hauptmans gulden, ritmeister gulten | zold | Měsíčně 1 zl. z každého uznaného koně pro plukovníka / rytmistra (6-002r, 6-005r, 6-010r). |
| `tazny-kun` | tažný kůň | doplnit *wagen Pferden* | sluzba | 6-005v. |
| `karel-v` | Karel V. | doplnit *Carolo, Carols, Karl* | osoby | 6-titul, 6-007r. |
| `ryn` | Rýn | doplnit *Rein* | mista | 6-006v. |
| `frankfurt` | Frankfurt nad Mohanem | doplnit *Franckfurt* | mista | 6-titul, 6-003v, 6-004r a další. |

**Osoby a místa pro rejstřík:**
- Mořic Saský (*Moritz Hertzog zu Sachssen*)
- Albrecht II. Alkibiades (*Margraue Albrecht zu Brandenburg*)
- Christoph von Schauenburg (*Christoffel von Schawenburg / Schauwenberg*)
- Johan von Lier, pán z Berchemu
- Jean d'Andelot (*Herr von Andelot*)
- Andres Pflug (*Andres Pflůg*)
- Wilhelm z Fürstenbergu; Hans z Nassau
- místa: Špýr (*Speir*), Mohuč (*Meintz*), Oppenheim, Kaiserslautern (*Keisserßlautern*), Landau (*Landaw*), Hildesheim, Brunšvik (*Braunschweig*), Sommersburg
