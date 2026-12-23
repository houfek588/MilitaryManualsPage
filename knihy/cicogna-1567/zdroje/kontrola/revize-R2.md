# Revize R2 – strany 002v–010v, 056v–060r (25 stran)

Všechny strany mají `stav: zkontrolovano`. `over_strany.py --prisne`: 0 chyb, 0 varování. `over_glosar_odkazy.py`: 0 nefunkčních odkazů.

## Jak se kontrolovalo
- **Tabulky 003v–010v (30 tabulek, 300 řádků) a 058r–060r (99 šiků a 25 doplňkových řádků).** Čísla jsem opsal ze zvětšených výřezů skenu 1567
  do samostatného souboru a teprve ten strojově porovnal s výpočtem, s `de` a s `cs`. U tabulek 100, 200, 11 000 a 12 000 jsem data viděl před čtením
  skenu, tam čtení není zcela nezávislé. `de` i `cs` se s opisem shodují beze zbytku, jiná tisková chyba než níže uvedené se nenašla.
- **Nadpisy kapitol 1–30** (znění, zkratky FANTI / F., číslo, pořadí): shodují se se skenem.
- **Výklady 002v, 003r, 056v, 057r, 057v:** `de` porovnáno se skenem řádek po řádku, `cs` s `de` větu po větě.
- **Vydání 1583** jsem otevřel jen u stran 003v, 006r, 006v, 007r, 007v, 009r, 009v, 057r (horní polovina) a 058v. Ostatní strany podle něj porovnané nejsou.

## Tiskové chyby v tabulkách (v `de` i `cs` ponechány, vysvětlené poznámkou)
| Strana | Tabulka / řádek | V tisku | Správně | Vydání 1583 |
|---|---|---|---|---|
| 003v | 200 | a 0 | a 10 | opraveno |
| 006r | 1200 | a 0 | a 10 | opraveno |
| 006v | 1400 | a 0 | a 10 | opraveno |
| 007r | 1500 po 12 | 125, zbývají 4 | 125, zbývá 0 | stejná chyba |
| 009r | 5000 po 6 | 834, zbývají 2 | 833, zbývají 2 | stejná chyba |
| 009v | 8000 | a 0 | a 10 | opraveno |
| 058v | šik o 36 řadách | 1400, 1296, zbývají 4 | 1300 mužů | stejná chyba |

Poškozené, ale čitelné: 007v (1700 po 11) poslední číslice čísla 154; 059v číslo 6800 vypadá jako „68c0“ (v `de` 6800).
Slova „per fila, saranno file“ chybějí v šesti tabulkách (1500–1800, 5000, 6000); ve vydání 1583 jsou.

Chyby, které má navíc jen vydání 1583 (bez poznámky): 200 má v záhlaví 100; 1200 po 11 bez zbytku 1 a po 12 se zbytkem 8; 1500 a 5000 „a 8“ místo „a 9“;
058v šik o 40 řadách má 1700 místo 1600.

## Příklady výpočtů a písmeno N
- 002v (1500 po 11 = 136 a 4; po 10 = 150) a 003r (13 000, 20 000, 100 000) souhlasí s tabulkami. Poznámka o sčítání zbytků na 003r je správná (20 000 po 7 = 2857 a 1).
- 057r: 5 řad = 20 je chyba předlohy (25), má ji i 1583. 056v „mille picche“ opravuje autor sám na 057r.
- 057v: příklad 3600 / 3700 souhlasí s tabulkou na 059r.
- Písmeno N stojí na všech pěti stranách pod sloupcem s počtem řad, tedy pod šestým políčkem, jak říká 057r.

## Opravy
**Přepis `de` (4 místa):** 057v, 059r, 059v, 060r – záhlaví „in Batt. a File / sono Picche“ → „in batt. a file / sono picche“ (velká písmena má tisk jen na 057r, 058r, 058v).

**Překlad `cs`:**
| Strana | Před | Po | Důvod |
|---|---|---|---|
| 002v | pohlédne na své místo do tabulky | do tabulky pro 1500, totiž na příslušné místo | „al suo luoco“ je místo v tabulce |
| 002v | nebudou si nad tím muset pokaždé lámat hlavu | nebudou si muset pokaždé přímo na místě lámat hlavu | „sopra il fatto“ |
| 002v | lze vypsat na kousek papíru a poznamenat si | z něj lze na kousek papíru vypsat ty tabulky | zdvojení |
| 003r | potom na tisíc sto a až do dvou tisíc | potom od tisíce jednoho sta až do dvou tisíc | smysl |
| 056v | první řádek nahoře psaný písmem | vypsaný slovy a stojící mimo políčka | „di litera scritta“ proti číslicím |
| 056v | Těch je po řadě jedenáct | Políček je po řadě jedenáct | nejasný podmět |
| 057r | dvěma řadami kolem šiku | dvěma řadami [na každé straně] kolem šiku | jinak to budí dojem dvou řad dokola |
| 057r | hlavním políčkem v tomto pořádku tabulky | hlavní políčko celého uspořádání této tabulky | kalk |
| 057r, 057v, 058r–060r | v šiku po [tolika] řadách | v šiku o [tolika] řadách | „po řadách“ nedává smysl |
| 057v | Zbývá ještě vám objasnit | Zbývá vám ještě objasnit | slovosled |
| 058r–060r | čtvercových šiků dokonalých na každé straně | šiků dokonale čtvercových na každé straně | závazný termín |

**Doplněk překladatele:** „počet mužů“ v záhlaví tabulek 057v–060r je v hranatých závorkách, v tisku nestojí.

**Odkazy do glosáře:** doplněno {FANTI} v nadpisech (tam, kde slovo není zkrácené na F.), {fila}, {file} v záhlaví tabulek, {file}, {picche} na 058r–060r, {file rotte} na 057r.

**Poznámky:** nová na 057r (nejasné „modo estremo“); na 007r, 007v a 009r doplněn pramen záhlaví (vydání 1583); na 058v–060r zkrácen opakovaný výklad N.

## Sporná místa k rozhodnutí
1. **057r** „comincia in questo modo estremo, cioè il numero di due file“ → „Začíná totiž od krajní hodnoty takto: dvěma řadami“. Obě vydání stejně, vazba je nejasná; odhad, má poznámku.
2. **056v** číslo kapitoly v tisku chybí; LXVII patří buď této tabulce, nebo úvodu na 060v. Ponechána poznámka.
3. **002v** „in ordinanza. Hanno“: nad tečkou je slabá šedá skvrna. Pokládám ji za prosvítání z rubu a nechávám tečku; dvojtečka vyloučená není.
4. **003r / 057r** *casella* je na 003r „sloupec“ (ultima casella = poslední sloupec), na 056v–057v „políčko“, protože autor tam počítá i jednotlivá slova řádku. Ponechal jsem obojí.

## Návrhy do glosáře
Žádné nutné. Heslo pro *casella* (sloupec, políčko tabulky) navrhla už dávka B; kvůli dvojímu překladu ho nedoporučuji.
