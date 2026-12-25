# Revize 2 – dávka P1 (titul, 002r–010v)

Hotovo: titul, 002r, 002v, 003r, 003v, 004r, 004v, 005r, 005v, 006r, 006v, 007r, 007v, 008r, 008v, 009r, 009v, 010r, 010v (19 stran).

`de` porovnáno se skenem na všech stranách dávky (verze PDF, sporná místa i v `iiif`; ta je u 007v rozmazaná). Strany 005v, 006r, 009v a 010v jsem navíc
přepsal ze skenu znovu a porovnal programem slovo po slově a číslo po čísle: 0 rozdílů ve slovech a číslech. `cs` přečteno nejdřív samostatně, potom proti `de`.
`over_strany.py --prisne`: 19 stran, 0 chyb, 0 varování. `over_glosar_odkazy.py`: 0 nefunkčních.

## Počty oprav
| Druh | Počet |
|---|---|
| Přepis `de` | 2 (005v, 007v) |
| Význam v `cs` | 2 (002r, 006r) |
| Čeština a srozumitelnost | 7 (006r, 006v 2×, 007r, 007v, 010v 2×) |
| Poznámky | 1 nová (002r), 1 přepsaná (006r), 1 zrušená (006r), 1 doplněná (004v) |

Beze změny: titul, 002v, 003r, 003v, 004r, 005r, 008r, 008v, 009r, 009v, 010r.

## Věcné opravy
- **002r** „po tolika se mají muži stavět do šiku“ → „tolik mužů se má postavit do řady“ + poznámka. Viz rozhodnutá místa.
- **006r** „řada se má rozdělit na tři části po 63 v řadě“ → „jejich sled se má rozdělit na tři části po 63 řadách“ + poznámka s doslovným zněním. Viz rozhodnutá místa.
- **006r** „Chceme-li je[^1] náhle postavit“ → „Chceme-li [těch 4000 mužů] náhle postavit“. Zájmeno se v češtině vázalo na předchozích 31 mužů; doplněk nahradil poznámku.
- **006v, 007r** „přidávají se o dva muži víc“ → „přidávají se vždy další dva muži“, „do každé další řady se vždy přidají dva muži navíc“. Chybný pád po „o“ a u 007r nejasné, kam se přidává.
- **007v `de`** „number that can be taken“ → „nomber“: slovo je rozdělené přes stranu a na konci 007r stojí zřetelně „nom-“.
- **005v `de`** „first .53. ranckes“ → „first .53 ranckes“ (za číslem tečka není, v obou verzích snímku).
- **004v, pozn. 1** doplněno, že při druhém způsobu řazení stojí uprostřed druhá část a prapor patří do ní (Tartaglia 44 r: „doprostřed druhé části“). Je to úsudek z popsaného postupu, Whitehorne sám to neříká.
- **010v** „doplnit muži z druhé poloviny, totiž vzít z ní oněch 19 mužů“ → „…: vezme se z ní oněch 19 mužů“ (věta neměla stavbu).

## Rozhodnutá sporná místa
1. **002r „set in araye“** = do řady. Hned další příklad staví „tenne of these men in a rancke“, Tartaglia 43 r má na tomto místě „per fila“ a Whitehorne užívá *raies* pro řady i na 009r („anye other raies“). Doslovné „po deseti do šiku“ čtenáře mátlo; tvar z tisku je v poznámce.
2. **006r „the sayde rancke … three parts .lxiii. to a rancke“**: v textu je smysl, doslovné znění v poznámce. Věta s „po 63 v řadě“ odporovala předchozí větě (21 v řadě) i následující (poslední část má 64 řad) a shodovala se jen s chybou sazby nebo překladu.
3. **u/n v sazbě**: ponecháno čtení podle smyslu („diuers“, „fouresquare“); „nnmber“ na 006v zůstává.
4. **009v „behinde those 5 there“**: číslice 5 je na skenu zřetelná; překlad bez ní s poznámkou je správně, beze změny.

## Zbylá sporná místa
- **003r** třetí výskyt „.81.“: první číslice má tvar malého s, čteno 8 podle smyslu. Totéž „iorneing“ (n/u v zakončení). Na překlad nemá vliv.

## Přes hranici dávky
- *or an armie* se v nadpisech i textu překládá dvojím způsobem: „nebo vojsko“ (002r, 006v), „neboli vojsko“ (009r, 010r). Významově sedí obojí, protože jde o volbu mezi oddílem a vojskem, přesnější je „nebo“. Neměněno: nadpisy kap. 6 a 7 se musí shodovat s obsahem na 050v, který do druhého kola nepatří. Při úpravě změnit nadpisy 009r a 010r, text 009r a 010r a obsah najednou.
- Nadpis kap. 5 (008r) „Jaká je výhoda postavit muže …“ by plynuleji zněl „Jakou výhodu přináší postavit muže …“; ze stejného důvodu neměněno.
- Přechody 010v → 011r a všechny přechody uvnitř dávky čtou plynule.

## Návrhy do glosáře
Žádné. Tvar *araye* vede v glosáři na heslo pochodový šik; na 002r proto do `{}` nedán.
