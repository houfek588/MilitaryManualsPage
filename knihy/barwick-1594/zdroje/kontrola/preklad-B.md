# Barwick 1594 – dávka B (005r–013v, sken 22–39): přepis a překlad

Všech 18 stran má `stav: prelozeno`, `overeno_clovekem: false`. `over_strany.py --prisne`: 0 chyb, 0 varování.
`over_glosar_odkazy.py`: v mých stranách 0 nefunkčních odkazů (jediný nefunkční `{doubletes}` je na 019r, mimo dávku).
Text `de` je podle EEBO-TCP a každá strana je zkontrolovaná se skenem (začátek a konec, kustody, marginálie, čísla).

## Obsah stran
- **005r–006v, Druhá rozprava** (nadpis na 005r): dvojčata Tresmainové, kteří ve Francii nikdy neveleli a doma padli;
  nejdřív se má naučit poslouchat; nezkušený velitel nad zkušenými. Příběh plukovníka Edwarda Randalla (Randolpha) u Derry
  1566: vjel do salvy vlastních arkebuzírů a padl, kroniky ho chválí a stateční kapitáni zůstali zapomenuti.
- **006v–008r, Třetí rozprava** (nadpis na 006v): nepořádky v Nizozemí, šik u Tilbury 1588 (lučištníci byli prý
  „správně“ vzadu); setniny mají mít různé počty (100–600), pluky 1000–3000. Poměr zbraní na 100 mužů: 35 obrněných
  pikenýrů, 30 mušket, 20 kalivrů, 15 sudlic, halapartn nebo partyzán. Na 008r odstavec s iniciálou „It is supposed …“:
  kalivr je jen arkebuza větší ráže („pièce de calibre“).
- **008r–010r, Čtvrtá rozprava** (nadpis na 008r): arkebuza a výstroj arkebuzíra (forma na koule, doutnák, nabiják se
  šroubky, prachovnička, morion, meč a dýka); doporučuje španělský bandalír místo prachovnice. Příklady: Saint-Quentin,
  Gravelines 1558, Renty 1554 (400 francouzských arkebuzírů padlo za jedno dopoledne), Cambrai, Bouvignes a Dinant 1554
  (Julián Romero).
- **010r–011v, Pátá rozprava** (nadpis na 010r): mušketa (zabije muže ve zkoušené zbroji na 200 yardů, v obyčejné zbroji
  na 400 a neobrněného na 600 yardů); lehká děla na valech (falkonety, robinety, varhany, base, hákovnice). Polemika se
  Smythem o vlhku, dešti, míření a „point and blancke“ × „point blank“. Barwick střílel z luku do 17 let a po 4–5 měsících
  s arkebuzou by se utkal s kterýmkoli lučištníkem.
- **011v–012v, Šestá rozprava** (nadpis na 011v, „… prouing the Long-bowe to be farre inferiour vnto the firie weapons“):
  Barwickovy začátky v Boulogni (1549–1550) a v Guînes pod Sirem Johnem Wallopem. Lučištníci boulogneské posádky nic
  nevykonali, jeho setnina byla až na 14 mužů samí arkebuzíři, setnina kapitána Basseta naopak bez arkebuzírů.
- **012v–013v, Sedmá rozprava** (nadpis „The 7. Discourse.“ na 012v): střetnutí u Buckhole (listopad 1549, dokončení je
  na 014r). Wallopovo nařízení, kapitáni se vrátili kvůli lijáku, Francouzi odehnali dobytek, poplach a Wallopovy
  nadávky, pak útok 280 Angličanů na sešikované Francouze: 117 pěších zabito a zajat pan de Outings.

## Hranice stran a rozdíly TCP × sken
- Kustody jsou ve skenu ověřené a rozdělená slova přesunutá na stranu, kde končí: know-|ledge (005r→005v), ene-|mies
  (005v→006r), hun-|dred (006v→007r), mat-|ter (008v→009r), argu-|ments (011v→012r), hea-|ring (013r→013v).
- **006v/007r:** TCP má za „two hundred.“ nový odstavec („Againe, if …“). V tisku ale „dred. Againe“ stojí na jednom řádku
  bez odsazení. Odstavec proto pokračuje (`pokracovani: true` na 007r, „Againe“ je uvnitř odstavce).
- **005r, marginálie:** TCP „Tre[…]smaynes“, ve skenu je „Treis-|maynes“, přepsáno „Treismaynes“.
- **005v:** TCP „offaire conditions“, ve skenu „of faire“.
- **011r:** TCP „in the […]ight“, ve skenu je „right“ s poškozeným r.
- Přepis zkratek: „y•“ (y s nadepsaným e) → „ye“ (jako u Smythe), „wēt“ → went, „nūber“ → number, „cōparison“ →
  comparison; tečky „▪“ vypuštěny, resp. nahrazeny tečkou.
- **Tiskové chyby ponechané v `de`** (vysvětlené v poznámce nebo zjevné): konwe (005r marg.), othoers, guern (006v),
  Sapniards (009r), ag (011r), „through the the woods“ (013v).
- **Errata (035r)** mají na stranách poznámku: fol. 5, ř. 32 „mine owne knowledge“ (005r) a „lieftenants → leutenants“
  (007r, 013v).

## Nejistá čtení a sporná místa
1. **007v, marginálie „The proper showes of weapons for foot bands.“** Význam slova „showes“ je nejasný (snad tisková
   chyba). Přeloženo „Náležité rozvržení zbraní“.
2. **008v, marginálie „A Harquebuzer neede not being perfect to incounter a man at armes.“** Věta je neúplná (chybí asi
   *fear*). Přeloženo „Arkebuzír, je-li dokonale vycvičen, nemusí se bát utkat s kyrysníkem“.
3. **009r, „5000. men at armes, & archers“:** francouzští „archers“ zde nejsou pěší lučištníci, ale jezdci ordonančních
   setnin. V `cs` je „lučištníků {archers}“ s vysvětlující poznámkou. Lze zvážit i „archerů“.
4. **006r, „he was slaine with his owne men and freends“:** chápu to tak, že Randall padl salvou vlastních arkebuzírů
   („vlastními muži“). Jde o Barwickův výklad, kroniky (Holinshed) líčí jeho smrt jinak.
5. **007r, „Countie of Creance“:** osobu se nepodařilo určit. **010r, „Curriers“:** druh lehké arkebuzy, přesný význam
   je nejistý.
6. **011r, „when the Harquebuze or Musket doo take the leuel from the button of his sight“:** přeloženo neosobně
   („když se arkebuzou nebo mušketou míří od knoflíku hledí …“).
7. **006v, „the best was to be placed in the front, and the woorst in the rereward“:** ironii jsem zachoval neutrálním
   „to nejlepší … to nejhorší“, tj. lučištníci jako nejhorší zbraň patří dozadu.
8. **Neurčená místa:** Mon pleasure a mon gardenet (012r), Mewnam Bridge (snad Newnham Bridge / Nieulay), Sindercase
   Church, Buckhole/Buckhold (013r–v). „Hambletewe“ jsem určil jako Ambleteuse (od srpna 1549 opět francouzské), což
   sedí s datací „Nov. 3. Edw. VI“ = 1549.
9. **005v, „about the tenth yeere of her Maiesties raigne“:** Randolph padl 12. 11. 1566, tedy v 8.–9. roce vlády.
   Barwickův údaj je ponechán a vysvětlen v poznámce.

## Terminologie (použito, glosář needitován)
- Odkazy `{}` jsem dával jen u tvarů, které glosář po normalizaci najde. Bez odkazu zůstaly tvary, které glosář nezná:
  Lieftenaunt/Lieftenants/Liefetenant, Corporalles of the fielde, Sargeants maiors, Partesants, tuch boxe, skowring sticke,
  Fawcon, Fauconits, Robinets, Organpipes, Hagbuts a crooke, Cros-bowe, pointe blancke, Larum, Gouernor, Harquebuzies,
  Cannonier.
- Překlady: Chieftaine = velitel (bez `{}`), score = dvacet (10/20/30 score yardů → 200/400/600 [yardů]), Gentleman
  Porter = šlechtický vrátný, watching and warding = noční i denní stráž, Campe time = za polního tažení, composition =
  vzdát se na smlouvu.

## Návrhy do glosáře (knihy/barwick-1594/glosar.yaml nebo glosar/jazyky/en.yaml)
| id | cs | anglické tvary | kategorie | pozn |
|---|---|---|---|---|
| poručík (doplnit tvary) | poručík | Lieftenaunt, Lieftenants, Liefetenant, leutenants | hodnost | Barwickův pravopis; errata opravují na *leutenants* |
| polní kaprál (doplnit) | polní kaprál | Corporalles of the fielde | hodnost | |
| nejvyšší šikovatel (doplnit) | nejvyšší šikovatel | Sargeants maiors | hodnost | |
| partyzána (doplnit) | partyzána | Partesant, Partesants | zbraň | |
| prachovnička (doplnit) | prachovnička | tuch boxe | výstroj | |
| nabiják (doplnit) | nabiják | skowring sticke | výstroj | |
| přímý výstřel (doplnit) | přímý výstřel | pointe blancke, point blancke, pointe blanck | střelba | Barwick polemizuje se Smythovým „point and blancke“ |
| kuše (doplnit) | kuše | Cros-bowe | zbraň | |
| guvernér (doplnit) | guvernér | Gouernor | hodnost | nefunkční i na 030r |
| poplach (doplnit) | poplach | Larum | | „strike the Larum“ = bít na poplach |
| falkonet (doplnit) | falkonet | Fauconit, Fauconits | dělo | |
| falkon (doplnit) | falkon | Fawcon | dělo | „Fawcon shot“ = dostřel falkonu |
| hákovnice (doplnit) | hákovnice | Hagbuts a crooke, Harquebuze with crooks | zbraň | |
| arkebuza (doplnit) | arkebuza | Harquebuzies, Haquebuzies | zbraň | |
| robinet (nové) | robinet | Robinet, Robinets | dělo | nejlehčí polní dělo |
| varhany (nové) | varhany (varhanové dělo) | Organpipes | dělo | více hlavní na jedné lafetě |
| base (nové) | base (komorové dělko) | Bases | dělo | malé komorové dělo na otočném čepu |
| currier (nové) | currier | Curriers | zbraň | druh lehké arkebuzy; význam nejistý |
| kanonýr (nové) | kanonýr | Cannonier, Canonere | osoba | |
| luk v pažbě (nové) | luk v pažbě | Long-bowe in a Tyller, Tiller-bowe | zbraň | luk na pažbě se spouští |
| zápalná jehla (nové) | zápalná jehla | priminge Iron | výstroj | k pročištění zápalného otvoru |
| licí pánev (nové) | licí pánev | casting panne | výstroj | k tavení olova na koule |

## Osoby a místa pro rejstřík
- **Osoby:** Tresmainové (Nicholas a Andrew Tremayne, †1563 Le Havre), Sir Richard Lee, Edward Randall (Randolph,
  †1566), kapitáni Cornewall, Gorlay, Skreuen, Ward, Haruy (Harvey); Sir John Smythe; císař Karel V., Jindřich II.,
  vévoda Savojský (Emanuel Filibert), François de Guise (marginálie 008r), hrabě de Creance (?), Julián Romero;
  Sir John Wallop, kapitán Basset, hrabě z Oxfordu (John de Vere), kapitáni Hugh Smith, Thomas Sibell, Matson (na 014r),
  pan de Outings, Muse.
- **Místa:** Irsko (Derry), Nizozemí, Tilbury, Saint-Quentin, Gravelines, Renty, Cambrai, Bouvignes (Bouaigne), Namur,
  Máza (Moose), Dinant (Denant), Boulogne (Boleigne), Calais (Callice), Guînes (Guines/Guynes), Ardres (Arde),
  Hammes (Hams), Ambleteuse (Hambletewe), Mewnam Bridge, Sindercase Church, Buckhole/Buckhold, Mon pleasure a mon
  gardenet.

## Obrázky
V dávce nejsou žádné obrázky (sken 22–39 je jen text s marginálními glosami).
