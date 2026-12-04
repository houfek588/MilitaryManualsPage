# Revize – dávka J (str. 173–190, sken 182–199)

Všech 18 stran má teď `stav: zkontrolovano` a `overeno_clovekem: false`. Kontrola
`python -I nastroje/over_strany.py knihy/barret-1598 173 … 190 --prisne` skončila s 0 chybami a 0 varováními.
`over_glosar_odkazy.py` v dávce nenašel žádný nefunkční odkaz `{…}`.
Každou stranu jsem porovnal se skenem (`archive.org/download/<id>/page/n<sken>_w1600.jpg`, detaily `_w4000`).
Zkontroloval jsem všechny marginálie, čísla a hranice stran a Readem i všech 6 obrázků.

## Přehled oprav

| typ | počet | kde |
|---|---|---|
| přepis `de` (kustoda/hranice stran) | 1 | 186/187: „at 100“ na konci str. 186 je kustoda. Text „at 100 rankes …“ teď začíná na str. 187 (de i cs upraveno na obou stranách). |
| přepis marginálie | 2 | 175: *Captaine Carlail in the Indias* (dříve *Carleil … Indies*); 179: *proceedes* |
| terminologie podle ZADANI_REVIZE | 4 | 180: Camp-maister Generall = **polní maršálek** (dříve „generální polní maršálek“), Captaine Generall of the artillery = **generál dělostřelectva**, doplněno {Captaine Generall}; 173, 175: *Camisada(s)/Camisado* = kamisáda {Camisadas} (heslo už v glosáři), dříve „noční přepad (kamisáda)“; 175: {conuoies} = doprovody |
| věcné opravy překladu | 9 | 174: „with the states that he held in Italy“ (přišel i o državy, dříve „poražen i se státy“); 175: „with more then good speede“ (ve větším spěchu, než by si přáli); „for not applying quickenesse … actions haue bin greatly hindered“ (podniky velmi utrpěly, dříve „zmařeny“, a chyběla vazba „naopak tam, kde…“); výčet podniků s rychlostí přestavěn; 177: doplněno vynechané „than the same“ (než právě ony); 178: výrok Františka I. v obecném přítomném čase; „preparations“ = přípravy; 182: „as to so victorious a people seemed … correspondent“ (jak se na tak vítězný lid slušelo); 183–185: *folio* = strana (dříve „list“), shodně s poznámkami |
| plynulost a gramatika | asi 20 | např. 173 „kteří knížata“ → „kdo jim vládne“; 174 shoda podmětu u Azincourtu; 181 věta se squadron/pikes; 182 „jeden druhého podporoval“; 183–185 „postoupí vzhůru rameno k rameni“ → „seřadí se rameno k rameni“; 178 replika šlechtice o Hannibalovi |
| poznámky věcně opraveny | 4 | 174 n. 11: Caesarův výrok je *Bellum Gallicum* 7,19, ne Suetonius (Aug. 25); 175 n. 14: Scipionův výrok podle Historia Augusta (Ant. Pius 9,10); 176 n. 6: *curtilax* je tesák, ne „kord“; 184 n. 8: ani „folio 191“ nesedí (šik 3481 je až na str. 201) |
| obrázky | 1 | `obrazec-195.jpg` nově vyříznut z `_w4000`, šířka 1200 px. Starý výřez ořízl dole poslední řady oddílů a nahoře oblouky šarvátkářů. Do nového vlezly horní tahy titulku „In this figure…“, proto jsem je v levém dolním rohu vybílil. Ostatní výřezy (196, 197, 197b, 198, 199) jsou úplné, popisy odpovídají a součty v popisech a poznámkách sedí. |

Tiskové chyby (*therereby*, *warrre*, „198“ místo 186, „folio 16“, „348“, chyby v tabulkách str. 189–190) zůstaly
v `de`. Poznámky k nim jsem ověřil přepočtem všech hodnot sloupce 11 (str. 189) a všech zbytků (str. 190).

## Sporná místa k rozhodnutí člověkem

1. **176 – nedokončená věta** „… and will by no meanes be reencouraged thereunto: as did“ (zbytek řádku je v tisku
   prázdný). CS: „… nijak se nedají znovu povzbudit. Jako to učinil[^2]“. Navrhuji ponechat i s poznámkou o vypadlém příkladu.
2. **186 – umístění poznámky o chybném čísle strany „198“**. Teď stojí v textu za „{armed Pikes}[^1]“. Šlo by ji přesunout k nadpisu obrazce.
   Nechal jsem ji na místě.
3. **173/177 – Campe/Campes = vojsko × ležení.** 177 „reforme their Campes“ = „napravit svá vojska {Campes}“ podle
   zadání (Campe jako celé vojsko). Odkaz pak vede na heslo ležení, což je přijatelné.
4. **180 – „Captaine Generall of the men at armes, lances, and light horse“** = „generální kapitán kyrysníků, kopiníků
   a lehké jízdy“. Zadání pro tuto funkci jiný titul (např. „generál jízdy“) neurčuje, takže jsem ponechal doslovný.
5. **181 – „hearst“** = „široký šik (hearst)“ bez `{}`. Glosář zná jen *Hearst Battell* a samotný tvar *hearst*
   se nenormalizuje na heslo. Navrhuji doplnit tvar (viz níže).
6. **Sousední dávky:** na str. 118, 104 a dalších zůstává „generální polní maršálek {Camp-maister Generall}“. Patří
   to jiným dávkám, jen upozorňuji kvůli jednotnosti s ZADANI_REVIZE.
7. **Obrazky 198/199** měly čas změny 21:06, tedy těsně před mou revizí. Obsahově jsou v pořádku a neměnil jsem je.

## Nejistá čtení

- 174: „Fran:e“ (poškozené c) přepsáno jako *France*. Ponecháno.
- 189: řádek 9801 po 5, sloupec 11 je na mikrofilmu rozmazaný („20 0“). Výpočet dává 2080.
- 185: *Maniple* přepsáno správně, mikrofilm ukazuje „Mample“.

## Návrhy do glosáře (`glosar/jazyky/en.yaml`)

| id | cs | en (tvary z tisku) | kategorie | pozn |
|---|---|---|---|---|
| siroky-sik (doplnit tvar) | široký šik | hearst | šik | samotné *hearst* (181) |
| kamisada (doplnit tvar) | kamisáda | Camisado | boj | *Camisado* (175) se normalizuje jinak než *Camisada* |
| kavalgada | jízdní výpad (kavalgáda) | Caualgados | boj | šp. *cabalgada*, nájezd jízdy za kořistí a potravinami |
| general-delostrelectva | generál dělostřelectva | Captaine Generall of the artillery | úřad | podle ZADANI_REVIZE; heslo zbrojmistr má *Captaine generall of the Artillerie*, tvar *artillery* v něm chybí |
| opasek-strelcu | opasek (střelci opasku) | girdle, girdled, girdling, girdling shot | šik | obestavění šiku řadami střelců |
| obestaveni (doplnit) | obestavění | impale, impaling, impalement, empale | šik | doplnit k heslu „obestavění (šiku)“ |
| pulpika | půlpíka | halfe pikes | zbraně | |
| sudlice | sudlice | bils, Bill | zbraně | heslo v sloučeném glosáři pro EN chybí |
| tesak | tesák | curtilax | zbraně | krátký široký sečný meč (cutlass) |
| valecny-pokladnik | válečný pokladník | Treasurer of warre | úřad | už je v hesle pokladník, jen ověřit |

## Osoby a místa

Beze změny proti zprávě překladatele (`preklad-J.md`). Doplňuji jen: Christopher Carleill (marginálie *Carlail*);
Historia Augusta a Caesarovy *Zápisky o válce galské* jsou citovány v poznámkách.
