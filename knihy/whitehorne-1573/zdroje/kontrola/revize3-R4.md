# Revize 3 – dávka R4 (020r–023r, 033r–038r)

Hotovo: 020r 020v 021r 021v 022r 022v 023r 033r 033v 034r 034v 035r 035v 036r 036v 037r 037v 038r (18 stran).

Postup: všech 13 textových stran (022r, 022v, 033r–038r) jsem ze skenu (verze z PDF, celé strany) přepsal dřív, než jsem otevřel `de`, a přepis porovnal programem; mezery kolem interpunkce porovnání nebere v úvahu.
Ve druhé verzi snímku jsem ověřil jen rozdíly (022r, 037r). Pět nákresů jsem prohlédl v uložených výřezech; písmena nákresů 3, 5, 6 a 7 (021r, 020r, 020v, 023r) i ve zvětšení, nákres 4 (021v) jen ve výřezu.
Staré zprávy jsem otevřel až potom. Italské znění *Discorsi* jsem otevřené neměl, srovnání s Machiavellim jsou z obecné znalosti.

`over_strany.py --prisne`: 0 chyb, 0 varování. `over_glosar_odkazy.py`: 0 nefunkčních.

## Počty oprav
| Druh | Počet |
|---|---|
| přepis `de` | 0 |
| párování | 1 (033v) |
| jednoznačnost `cs` | 1 (036v) |
| čeština | 4 (035r 2×, 035v, 036v) |
| poznámky | 2 (035v, 036v) |
| popisy nákresů | 1 (020r) |

Beze změny: 020v, 021r, 021v, 022r, 022v, 023r, 033r, 034r, 034v, 036r, 037r, 037v, 038r.

## Přepis
Porovnání našlo pět věcných rozdílů a v žádném nebyla chyba v `de`: 022r *artillerle*, 036v *aagainste* a 037r *appoincted* má tisk opravdu tak; 037r *Not with|standing* je dělení na konci řádku a znaménko
za *hurtes* na téže straně je čárka (ve verzi `iiif` má ocásek).

## Opravy
| Strana | Před → po | Důvod |
|---|---|---|
| 036v | „ve větším nebezpečí než v oněch dobách, kdyby měli zlézat město …, při nichž by se neobjevovali“ → „než v oněch dobách, mají-li zlézat město …, při nichž se neobjevují“; upravena pozn. 3 | rozhodnutí druhého kola (jde o dnešní vojáky) platí, ale „kdyby“ se v češtině pojilo se starověkem; poznámka teď uvádí i doslovné znění |
| 036v | „dojde k týmž způsobům, k jakým docházelo“ → „sáhne se k týmž způsobům jako“ | doslovný převod |
| 035r, 035v | „bez jakéhokoli srovnání víc / užitečnější“ → „nesrovnatelně víc / užitečnější“ | doslovný převod *withoute comparison*; 019v už má „nesrovnatelně“ |
| 035r | „Kdo jde s takovým nepořádkem a vlažností do průlomu“ → „v takovém nepořádku a tak vlažně k průlomu“ | vazba |
| 035v, pozn. 1 | doplněno, že *let* může znamenat i „připustit“; pak by zápor nadbytečný nebyl | druhé možné čtení se stejným smyslem věty |
| 033v | první blok má `pokracovani: true` | řádek *Nowe to leuell it* není v tisku odsazený; stejně se zachází s 035r, 036r a 037r |
| 020r, popis | doplněno, že konce dvou čar u plošiny vlevo od A připomínají písmena (snad S a R) | druhé kolo to mělo jen ve zprávě; ve zvětšení se od ostatních kroužků zřetelně liší |

## Prověřeno podle zadání
- **Nákresy proti textu 019r–022v:** poznámky a popisy souhlasí s obrázky. 021r: čára ke Q vychází z dolního F. 021v: chybějí C a F, domky stojí u E a H. 023r: děla B 3, D 3, F 4; u bašty L je znak podobný Y, E a C jsou ve šrafování sotva znatelná.
- **Logika kapitoly 27 (034v–038r):** prošel jsem ji větu po větě; převrácený zápor, podmínku ani záměnu obránce a útočníka jsem nenašel.
- **036r** *with armes*: „boj zbraní v ruce“ vyhovuje zbraním i pažím (Machiavelli má patrně *braccia*); beze změny.
- **037v** *if it behind*: chybějící *be* a dvojznačné *before* vysvětluje pozn. 3; výklad souhlasí se smyslem Machiavelliho.
- **033r:** dvě třetiny z 21 liber jsou 14, souhlasí.
- **Jména a data** (Brescia 1512, Ravenna 11. 4. 1512, Cerignola 28. 4. 1503, Lodovico Pico 1509, Novara 6. 6. 1513, Čáldirán 1514, mamlúci 1516–1517) odpovídají obecné znalosti, v pramenech jsem je neověřoval.
  „Patrně“ zůstává u výkladu 24 let (037r) a u ztotožnění tureckých vítězství (038r).

## Zbylá sporná místa
1. **037v** *Againe on the backe it cannot hurte thee …* – „Ani když je ti v zádech“. Doslovné a v souvislosti srozumitelné; překladatel Thomson tu má palbu z boku. Rozhodlo by nahlédnutí do italského vydání.
2. **036v** *had to skale* – výklad podle souvislosti a Machiavelliho, doslovné znění je v poznámce.
3. **020r** – nečitelné znaky u hrotů bašt D a G a možná písmena S a R u plošiny vlevo od A.
4. **021r** – čtení B místo E a N místo Z plyne z pořadí písmen, ne z tvaru.

## Pro vedení knihy
- `SPORNA_MISTA.md`: u 036v už neplatí znění „kdyby měli“, nově je „mají-li“.
- Návrhy hesel a tvarů: žádné.
