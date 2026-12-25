# Revize 3 – dávka R2 (006r–012v)

Hotovo: 006r 006v 007r 007v 008r 008v 009r 009v 010r 010v 011r 011v 012r 012v

**Jak se kontrolovalo.** Všech 14 stran jsem přečetl na snímku celých (verze PDF, tři pruhy; 011r v jednom obrázku) a text 13 stran (011r má jen obrazec) přepsal ze snímku znovu; přepis jsem porovnal s `de` programem
po slovech, číslech a znaménkách (tečky a mezery se neporovnávaly): 0 rozdílů. Přepis vznikl se znalostí `de`, není to tedy úplně slepé čtení. Verzi `iiif` jsem použil jen u části: celý prostřední pruh 010v, celý dolní pruh 006r a výřezy sporných míst
(007v „46“, 009v „5“, 012r „selerecie“ a „pase“). `cs` přečteno nejdřív samostatně, pak větu po větě proti `de` a proti Tartagliovi 45 v – 51 v. Zprávy prvních dvou kol otevřeny až potom.
`over_strany.py --prisne`: 0 chyb, 0 varování. `over_glosar_odkazy.py`: 0 nefunkčních.

## Počty oprav
| Druh | Počet |
|---|---|
| Přepis `de` | 0 |
| Překlad `cs` | 0 (jen nová značka poznámky na 012r) |
| Poznámky | 1 přepsaná (008r), 1 přesunutá a doplněná (012v → 012r) |
| Popisy obrázků | 1 (012v) |

Beze změny: 006r, 006v, 007r, 007v, 008v, 009r, 009v, 010r, 010v, 011r, 011v.

## Věcné opravy
- **008r, pozn. 1** „proto stojí v řadě dvakrát víc mužů, než kolik je řad“ → „a proto je jich v řadě víc, než kolik je řad“. Poměr 2 : 1 platí jen pro Whitehornův obrazec (14 : 7); z Tartagliových rozestupů 7 a 3 stopy (list 46 v)
  vychází 7 : 3, pro 100 mužů asi 15 mužů v řadě, a jeho obrazec má řady po 15. Doplněn odkaz na list 46 v; výklad u Whitehorna je označen „patrně“, protože on sám píše jen *fouresquare*.
- **012v → 012r** Poznámka o 14 mezerách proti 12 zabitým visela na konci 012v u věty o tempu pochodu, s níž nesouvisí. Je teď u „zabil nepřítel 12 mužů“ na 012r (pozn. 2) a nesoulad uvádí i popis obrazce 012v.
  Odkaz z poznámky 1 na 013r („stejně jako v předchozím“) platí dál.

## Výpočty (všechny znovu)
- 006r: 63² = 3969, zbytek 31; 63 : 3 = 21; 189 × 21 + 31 = 4000; poslední část 64 řad a 10 mužů. 007r: 100 = 10²; 120 − 100 = 20; 007v: 123 − 121 = 2; 50 − 49 = 1.
- 009v–010r: 4 × 25 = 100; 4 × 9 = 36; 144 : 36 = 4; celkem 244. 010v: 320 : 2 = 160; 160 − 144 = 16; 25 − 16 = 9; 169 a 151; 151 − 144 = 7. 012r: 144 = 12².
- Chyby předlohy, všechny vysvětlené poznámkou: 006r *.lxiii. to a rancke*, 007v 46 (= 49), 009v číslice 5, 010v 19 (= 9).

## Obrazce (kroužky spočítány programem z výřezu, sporné řady okem)
| Strana | Napočteno | Souhlas |
|---|---|---|
| 007r | 1, 3 … 19 = 100 | text i popis |
| 008r | 2 volné; 26, 11 + 11, 9 + 9, 7 + 7, 5 + 5, 3 + 3, 1 + 1 (= 2 × 49); klín 100 | text i popis |
| 008v | 7 × 14 = 98; klín 100 | popis; text má 100 (pozn. na 008r) |
| 009v | 4, 12, 20, 28, 36 = 100 | text i popis |
| 010r | 4, 12, 20, 28 a 5 × 36 = 244 | text i popis |
| 011r | 1 … 25 (169) a 23 … 1 (144) = 313; přebytek 6 | popis; text má 7 |
| 012v | 8, 9, 9, 9, 11 a 7 × 12 = 130 | popis; text má 12 mrtvých, mezer je 14 |

## Zvlášť zadaná místa
- **006r, tři části po 63:** dvojí *rancke* je na skenu jasné. Tartaglia 46 r: „partire le dette file in tre parte à .63. file per parte“. Smysl v textu a doslovné znění v poznámce jsou správně.
- **007v 46:** v PDF verzi zřetelně 46, `iiif` je rozmazaná. Tartaglia 48 r má 49.
- **009v 5:** číslice je zřetelná v obou verzích; Tartaglia 49 r má na tom místě jen „drieto à quelli“ (za ně). Vynechání v překladu s poznámkou platí.
- **010v 19:** v obou verzích zřetelné; Tartaglia 50 r má rovněž „.19.“, chyba je opravdu převzatá.
- **011v „the whole rancke“:** neporušené zástupy; Tartaglia 51 r „disconciar le file acconcie, per integrar le disconcie“. Řady po délce = zástupy, beze změny.
- **012r „selerecie“: rozhodnuto, čte se c.** Písmeno nepřesahuje střední výšku a nemá příčku; *t* na témž řádku (*incontinente*) má dřík výš a příčku.

## Zbylá sporná místa
- **011v** *some of the ranckes shall remaine withe a greater number of ranckes of menne (in length) in the Rerewarde, then in the Forewarde*: anglická věta je zmatená a „some of the ranckes“ Tartaglia nemá. Překlad ji drží
  („některým řadám v týlu zůstane větší počet zástupů než řadám v čele“), smysl podle Tartaglii dává poznámka 2. Volnější znění by bylo „takže v týlu zůstane víc zástupů než v čele“.

## Přes hranici dávky
- *in a suddaine* (006r) „náhle“ jako v nadpisu 003r, *at a soden* (005r) „rychle“. Obojí je možné, neměněno.
- `tartaglia-1554`, 051v: popis prvního obrazce uvádí 12 prázdných míst, na obrázku jich je 14 (řady 8, 9, 9, 9, 11). Neměněno, stejný nález má už druhé kolo.
- `SPORNA_MISTA.md`: položku 012r „selerecie“ lze vyřadit. Shodu nadpisů s obsahem na 050v jsem neověřoval (strana je mimo dávku), nadpisy zůstaly beze změny.

## Návrhy do glosáře
Žádné.
