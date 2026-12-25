# Revize 1 – dávka A (titul, 002r–007v)

Hotovo: titul, 002r, 002v, 003r, 003v, 004r, 004v, 005r, 005v, 006r, 006v, 007r, 007v (13 stran, `stav: zkontrolovano`).
`de` čteno na pruzích verze PDF řádek po řádku, sporná slova a čísla porovnána s verzí `iiif` (u 007v je `iiif` rozmazaná a nerozhoduje).
`over_strany.py --prisne`: 13 stran, 0 chyb, 0 varování. `over_glosar_odkazy.py`: 0 nefunkčních.

## Počty oprav
| Druh | Počet |
|---|---|
| Přepis `de` | 1 |
| Věcná chyba překladu | 0 |
| Čeština a srozumitelnost | 3 (004r, 006r poznámka 1, 007v) |
| Popisy obrazců | 2 (003v, 004v druhý) |
| Poznámky (doplnění) | 1 (titul) |

## Opravy (před → po, důvod)
- **003r `de`**: „appoincte“ → „appoinctte“; za ligaturou ct stojí ještě t, zřetelně v obou verzích snímku.
- **titul, pozn. 1**: doplněno, že v „di-uers“ je vysazeno n místo u.
- **003v, popis prvního obrazce**: zadní části nejsou „o celou svou délku“ za první; jejich přední řada stojí v úrovni poslední řady první části.
- **004r**: „U výše zapsaného obrazce o osmdesáti jednom muži“ → „U výše uvedeného obrazce s osmdesáti jedním mužem“.
- **004v, popis druhého obrazce**: doplněno, že čelo je patrně vpravo (úsudek podle ostatních obrazců, nápis chybí).
- **007v**: přestavěno souvětí o porovnání dvou vojsk („aby se … dalo posoudit, kdyby … které z nich“ → „které ze dvou stejně početných vojsk by mělo výhodu, kdyby …“); smysl beze změny.

## Přepočet
Odmocniny a zbytky souhlasí: 100 = 10²; 200 = 14² + 4; 35000 = 187² + 31; 81 = 9²; 121 = 11²; 3969 = 63²; 5776 = 76²; 2809 = 53²; 4000 = 63² + 31; 120 = 10² + 20; 123 = 11² + 2; 50 = 7² + 1.
Pochodové sledy: 3 × 63 = 189 řad po 21; 3 × 76 = 228 řad (25/26/25); 3 × 53 = 159 řad (18/17/18); 4000 mužů = 190 řad po 21 a 10 mužů. Rozestupy 10 × 7 = 70 stop, 10 × 3 = 30 stop.

Kroužky počítány skriptem ze snímku a kontrolovány okem; všechny počty v popisech souhlasí.

| Obrazec | Kroužky | Ostatní znaky |
|---|---|---|
| 002r, 002v | 100, 100 | – |
| 003r | 81 (3 × 27) | čáry a–b, c–d po 9 řadách |
| 003v | 79 (27 + 25 + 27) | A místo dvou kroužků |
| 003v-b | 80 | A místo jednoho |
| 004r | 79 | A místo dvou, 18 H |
| 004r-b | 100 (30 + 40 + 30) | 20 H |
| 004v | 100 | A mezi řadami, 20 H |
| 004v-b | 121 (44 + 33 + 44) | 22 H |
| 007r | 100 (1 až 19) | – |

Všech deset výřezů je úplných a čitelných, nejvýš 104 kB.

## Prověřená tvrzení a nejistá čtení
- **003v, rozdíl proti Tartagliovi: potvrzen.** Tartaglia 044r vede obě zadní části „dalla banda destra, ouer sinistra della prima“, třetí „à canto della seconda parte“, a prapor staví „nel meggio della seconda parte“ (bod B, i v obrazci). Whitehorne má „the one on the righte hande, and the other on the lefte hande“ a prapor v první části, shodně s vlastním obrazcem. Poznámka zůstává.
- **Titul „diuers“**: první písmeno druhého řádku je v obou verzích n, tedy „di-/ners“. V `de` ponecháno „diuers“ s poznámkou. Stejně vypadá u jako n v „figure“ (004r) a „fouresquare“ (003r dole).
- **003r, třetí „81“**: první znak má tvar malého s a výšku malého písmene. Podle smyslu (81 = 27 × 3) jde o 8; v `de` ponecháno „.81.“.
- **003r „iorneing“**: čtení potvrzeno jen zčásti; předposlední písmeno je n s nespojenými dříky, u nelze vyloučit.
- **005v**: 2809, 53, 159, 18 i 17 jsou zřetelná. „.71.“ je v obou verzích opravdu 71 (tisková chyba, má být 17). „is as muche“: první písmeno je poškozené a. „ouerplus onelye“ je setřené, ale čitelné.
- **007v „.46.“**: zřetelné ve verzi PDF, `iiif` je rozmazaná. Tartaglia 048r má 49.

## Tiskové chyby ponechané v `de`
titul „Fugures“; 003r „fowresqaure“; 004v „perting“; 005v „.71.“; 006r „parts .lxiii. to a rancke“ (správně 63 řad na část, Tartaglia 046r); 006v „nnmber“, „awaies“; 007v „bewene“, „.46.“ a posunutá závorka.

## Sporná místa k rozhodnutí
1. **Obrácené u/n v celé knize** (titul „diners“, 003r, 004r): edice je zatím tiše čte podle smyslu, ale 006v „nnmber“ ponechává. Navrhuji psát u/n podle smyslu a „nnmber“ nechat, nebo rozhodnout jednotně pro celou knihu.
2. **006r** „the sayde rancke to be deuided into three parts .lxiii. to a rancke“ → „řada se má rozdělit na tři části po 63 v řadě“. Přeloženo doslova i s chybou a vysvětleno poznámkou; alternativou je smysl v textu („sled řad … po 63 řadách“) a doslovné znění v poznámce.
3. **002r** „so manye oughte to be set in araye“ → „po tolika se mají muži stavět do šiku“; Tartaglia 043r má „per fila“ (do řady). Ponecháno podle Whitehorna.
4. **004v**: u druhého způsobu řazení stojí uprostřed druhá část, prapor by tedy patřil do ní; Whitehorne to neříká. Poznámku jsem nerozšiřoval.

## Fakta z obecné znalosti
002v: Vegetius, 3. kniha, kap. 14–15 (rozestupy v šiku). Odkaz má i edice Tartaglii; na textu Vegetia neověřeno.

## Návrhy do glosáře
Žádné nové.
