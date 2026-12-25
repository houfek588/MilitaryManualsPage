# Whitehorne 1573 – překlad, dávka E (048r–052r)

Všech 9 stran přepsáno ze skenu a přeloženo, `stav: prelozeno`. Přepis čten z `iiif/` (050r a 052r z verze PDF), sporná místa porovnána v druhé verzi.
`over_strany.py --prisne`: 0 chyb, 0 varování. `over_glosar_odkazy.py`: z této dávky nevede jen `{cortin}` (050v).

## Obsah
- 048r: nafukovací kožený pás k přechodu řeky, vyobrazení `obrazky/obrazec-048r.jpg` (výřez z iiif, zkontrolován).
- 048v–049r: dorozumívání světly v noci, klíč písmen, příklad „Man“.
- 049v–050r: oslovení čtenáře. 050v–051v: obsah. 052r: tiráž (nadpis `[Colophon]` / „[Tiráž]“ je doplněk edice).

## Čtení ve skenu
- 048r *Soudiour* (bez l) – tak v tisku, ponecháno. *Horsemenstaues* (051v) je slité, rozděleno na *Horsemen staues*.
- 048v popisek klíče *twco* (za *twoo*): c je zřetelné v obou verzích, ponecháno. Závěrečná 0 v čísle 10 je zalitá barvou; 10 potvrzuje počet písmen.
- 049v *vpon the the same enterprise* – zdvojené *the* je v tisku, ponecháno. Závorka u Luculla začíná kulatou a končí hranatou.
- 049v konec: *kinde* je u okraje oříznuté (zbývá část e), kustoda *o[f]*.
- 052r *Ihon*: první písmeno je poškozené, vypadá jako ligatura; čteno I podle titulu a tiráže Catanea 1574 z téže dílny.
- 051v *fireworkes:* – dvojtečka a chybějící číslo listu jsou v tisku.

## Klíč písmen (048v)
Dvě tabulky: a–l (11 písmen) jedním světlem, m–w (10 písmen) dvěma světly; pořadí v části = počet ukázání. Čísla přepočítána, sedí.
První sloupec v `cs` obsahuje doplněné popisky v hranatých závorkách. Zkouška: M = 2 světla 1×, a = 1 světlo 1×, n = 2 světla 2×; souhlasí s textem 049r.
V klíči chybějí x, y, z (poznámka). Vzhled dvanáctisloupcové tabulky na mobilu jsem nekontroloval.

## Číslování a obsah
- Kapitola na 048v má v tisku číslo xli, které už nese 046r; 048r má xlii. Správně by byla 43. Číslo ponecháno, poznámka.
- Všechna čísla listů v obsahu souhlasí se skutečnými začátky kapitol (ověřeno ve skenu každé kapitoly). Chybí jen číslo u „Howe to make diuers compositions of fireworkes“ (správně 46 r, poznámka s odkazem).
- Položka „An example of the quadrante forme…“ je rozdělená přes 050v/051r (tak v tisku); číslo a odkaz jsou na 051r.

## Sporná místa
- 048r *from the girdle steede downe warde* → „hlouběji než po pás“ (girdlestead = pas), poznámka.
- 048v *as farre as a burning glas can caste the sunne, or a hat … maye perfectlye bee decerned* → zápalné sklo / klobouk jako denní znamení; technika není v textu vysvětlena, přiznáno v poznámce.
- 048v, 051v *without sending anye message* → „bez posílání jakéhokoli vzkazu“; *message* může znamenat i posla.
- 049v *by whose procurement the Angly…* → „na jejichž popud“ (tj. Britů).
- 049v–050r *most verteous life, and gouernement of Alexander Seuerus … with manye other Princes … could not … saue or defende them selues* – volná anglická stavba; přeloženo „ani … život a vláda …, ani mnozí jiní panovníci a státy nemohli … uchránit ani ubránit sami sebe“.
- 049v *sufficient skillfull men* → „dost zkušených mužů“.

## Dějinné narážky (049v, 050r) – poznámky psány z obecné znalosti, NEOVĚŘENO v pramenech
- Vortigern jako král Anglů: podle Bedy a tradice byl králem Britů. Celý oddíl (Frankové, Burgundi, Vortigern, jméno Anglie) odpovídá Machiavelliho *Istorie fiorentine*, kniha I. Sasové v textu nejsou, Whitehorne mluví jen o Anglech.
- Řekové a Turci: patrně Jan VI. Kantakuzenos, 40. léta 14. století; srov. Machiavelli, *Vladař* 13.
- Lucullus: Cicero, *Academica* II, 1–2.
- Alexander Severus (222–235, zabit vojáky): srov. *Vladař* 19.
- Závěr 050r (štěstěna, klid, bouře za pěkného počasí): téměř doslova *Vladař* 24. Whitehorne předlohu nejmenuje. Doporučuji revizorovi ověřit v textu Machiavelliho.

## Návrhy do glosáře
- **kurtina**: tvar `cortin` (050v; též v pevnostech).
- **kapitán**: tvar `Capitain` (048v) – přeloženo „velitel“, proto bez `{}`.
- **ledek** `Saltepeter`, **mina** `Muines`, **zápalný otvor** `toucheholes`, **nůžky (šik)** `Sheeres`, **pila (šik)** `Sawe`: tvary z obsahu, v překladu zatím bez `{}`.
- Nová hesla k úvaze: *ohnivá trouba* (`trombes`, `trunckes`), *divoký oheň* (`wilde fire`), *ohňové dílo* (`fireworke`), *lutum sapientiae*.
- Pozor: tvar `girdle` patří v `en.yaml` heslu „opasek střelců“; na 048r jde o plovací pás, proto tam `{Girdle}` není. Neodkazovat.
- Rejstřík: Vortigern, Lucullus, Alexander Severus, William Williamson, John Wight; Anglové, Britové, Frankové, Burgundi.

## Názvy kapitol v obsahu (ke sjednocení s nadpisy)
Doslova převzaty z hotových nadpisů: 002r–022r, 033r, 034r, 034v; 048r a 048v jsou z této dávky. Ostatní názvy (023v, 027v, 038v–046r) jsou mé, protože nadpisy na cizích stranách ještě chyběly; sjednotit po dokončení dávek S1, S2, M a F1–F3.
U 013r nese kapitola číslo xix, obsah čísla kapitol neuvádí.

| List | Název |
|---|---|
| 002r | Dokonalé pravidlo, jak postavit muže do čtvercového šiku, ať je jich jakýkoli počet |
| 003r | Jak zjistit, po kolika mužích v řadě lze pochodovat, aby se dali náhle postavit do čtvercového šiku a jejich prapor se ocitl uprostřed |
| 006v | Jak sestavit určitý počet mužů nebo vojsko do šiku podobného klínu neboli trojúhelníku, aby byl schopen pochodovat hrotem proti nepříteli |
| 007v | Jak sestavit šik zvaný nůžky, který se za starých časů stavěl proti trojúhelníku |
| 008r | Jaká je výhoda postavit muže do trojúhelníkového šiku proti nepříteli, který neumí udělat šik zvaný nůžky a postavit ho proti němu, zvláště když je na jedné straně stejně mužů jako na druhé |
| 009r | Jak převést určitý počet mužů neboli vojsko do šiku, kterému se za starých časů říkalo pila |
| 010r | Jak z určitého počtu mužů neboli z vojska vytvořit šik podobný dvěma spojeným trojúhelníkům, aby mohli pochodovat jedním jeho rohem proti nepříteli |
| 011v | Co je nejlépe dělat, když nepřátelská děla střílela do vojska a pobila mnoho mužů |
| 013r | Jak rychle přeměnit vojsko, které stojí v čtvercovém bitevním šiku, v trojúhelníkový tvar, aniž by se porušily první řady, a bez nebezpečí zmatku |
| 016r | O dokonalém tvaru čili podobě pevných míst |
| 018v | Nejsilnější a nejdokonalejší způsob ze všech, jak stavět kurtinu čili zeď města nebo pevnosti |
| 022r | Příklad čtvercového tvaru, který dokazuje, že působí slabost a chatrnost |
| 023v | O povaze ledku a o tom, jak ho vyrábět a čistit |
| 027v | Jak vyrábět všechny druhy střelného prachu |
| 033r | Jakým způsobem se nabíjejí děla a jak se z nich střílí |
| 034r | Jak rychle dostat ven hřeby, které by někdo zradou nebo jinak zatloukl do zápalných otvorů děl |
| 034v | Jak vysoko si mají dnešní vojska cenit dělostřelectva a zda je pravdivé mínění, které se o něm všeobecně chová |
| 038v | O minách a ukládání prachu pod zem, čímž lze ohněm zničit nedobytné pevnosti, když k nim nelze dopravit děla |
| 039v | Jak zhotovit ohnivé trouby neboli roury jak k útoku na průlom nebo bránu, tak k jejich obraně, a k zapálení města, tábora nebo čehokoli jiného |
| 040r | Jak zhotovit láhve nebo hrnce s ohňovým dílem, které se vrhají na lodě nebo mezi muže v bitevním šiku |
| 040v | Jiné složení ohňového díla |
| 041r | Kovové koule, které se vrhají mezi muže v bitevním šiku nebo jinam a při rozprsknutí způsobí úžasnou škodu |
| 041v | Jak připravit hrnce a koule s ohňovým dílem k házení rukou |
| 042v | Jak zhotovit koule divokého ohně ke střelbě z děl nebo k házení rukama |
| 043r | Jak opatřit štíty ohňovým dílem k útoku na průlom nebo k jeho obraně |
| 043v | Jak zhotovit jiný druh ohňového díla |
| 043v | Jak zhotovit směs v kameni, která vodou nebo slinou zapálí oheň |
| 044r | Jak zhotovit jiný druh kamene k zapálení ohně vodou nebo slinou |
| 044r | Jak zhotovit lutum sapientiae |
| 045r | Jak zhotovit ohňové dílo k přivázání na hroty pík nebo jezdeckých kopí |
| 046r (číslo v tisku chybí) | Jak zhotovit rozličné směsi ohňových děl |
| 048r | Jak zhotovit vojákům nebo rybářům pás, s nímž mohou jít do vody a přejít řeku bez mostu i člunu |
| 048v | Jak psát a dosáhnout toho, aby se napsané dalo číst zdaleka, bez posílání jakéhokoli vzkazu |
