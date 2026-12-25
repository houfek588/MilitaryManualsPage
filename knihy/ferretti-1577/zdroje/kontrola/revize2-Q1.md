# Druhé kolo revize, dávka Q1 – rejstřík, strany 1–6 a 18–23

Hotovo: rejstrik-1 rejstrik-2 rejstrik-3 rejstrik-4 rejstrik-5 rejstrik-6 rejstrik-18 rejstrik-19 rejstrik-20 rejstrik-21 rejstrik-22 rejstrik-23

**Jak kontrolováno.** Přečten celý dnešní český text knihy (s. 1–126, oba listy čtenářům, venovani-3) a každé heslo dávky porovnáno s odkazovanou stranou; italský text otevřen u sporných hesel.
Všech 12 stran rejstříku přečteno na skenu (celé strany): pořadí, čísla i „alla medema“ souhlasí, v `de` není žádná oprava.
`over_strany.py --prisne`: 12 stran, 0 chyb, 0 varování; `over_glosar_odkazy.py`: 0 nefunkčních odkazů. Beze změny: rejstrik-1, 4, 6.

## Počty oprav
| Druh | Počet |
|---|---|
| `de` | 0 |
| Cíl odkazu | 1 (21) |
| Srozumitelnost a čeština hesel | 13 (2, 3, 5, 18 třikrát, 20, 21 třikrát, 22 dvakrát, 23) |
| Poznámky nové / přepsané | 3 (19, 22 dvakrát) / 2 (21, 22) |

Žádná oprava textu z dávek P1–P8 nevyžaduje změnu hesla v této dávce.

## Věcné opravy
| Strana | Před → po | Důvod |
|---|---|---|
| 21 | *Qual parti deue possedere … i seruitij di momento* 36: odkaz 072 → 075, poznámka přepsána | S. 75 má *trattar negotio di qualche momento per il suo Signore* a hned za tím účel zbrojného povolání, což je následující heslo s „alla medema“. Obě hesla tak mají jedno společné chybné číslo a jejich pořadí odpovídá textu. |
| 22 | *Ciascuna habbia il compartimento…* 22.102: znění ponecháno, nová poznámka 1 | „V každém družstvu“ je správně: s. 22 má tatáž slova (*ciascuna Squadra habbia il compartimento d'ogni sorte d'Arme*). S. 102 žádá opak, zbraně v nočním šiku oddělené; číslo patří k heslu o nočních šicích, kde stojí znovu. |
| 22, 19 | *croce soda* 90: nová poznámka | S. 90 kříž jen ohlašuje, popis je na 98 a kresba na 99; stejně už to měla rejstrik-4. |
| 22 | nůžky (*forbice*): poznámka doplněna | Styward 1581, str. 27, tak nazývá dva spojené klíny. |
| 20 | „oplývat vynalézavostí, aby víc platil“ → „znamenal“ | četlo se o placení |
| 5 | „Praxe v mnoha věcech“ → „[Potřebuje] praxi v mnoha věcech“ | heslo nedávalo smysl |
| 23 | „Povinnost ducha svobodného a ušlechtilého“ + „[je doporučit druhému dobrý postup]“ | bez obsahu nebylo jasné, o jakou povinnost jde (s. 110) |
| 22 | „Kdy se má [zákop] za řádně zřízený“ → „Kdy se [zákop] pokládá…“ | dvojznačné „má se za“ |

Ostatní zásahy jen doplňují podmět nebo předmět v `[…]` (2 zbraní, 3 touha, 18 ústup a šarvátka, 21 voják třikrát, 22 šik) nebo upravují češtinu (18 Scipio).

## Odhadnuté cíle odkazů ze SPORNA_MISTA.md
| Heslo | Rozhodnutí |
|---|---|
| rejstrik-21 *Qual parti deue possedere* (36) | Nově s. 75, viz výše. Důvod je silný, v poznámce zůstává „patrně“. Lze uzavřít. |
| rejstrik-3 čtvercové šiky (96, 98) | Potvrzeno 86 a 88. S. 86 oba tvary výslovně srovnává; pravidlo pro šik čtvercový co do mužstva je jen na s. 88 a rejstrik-22 pro ně číslo 88 má. Lze uzavřít. |
| rejstrik-5 *Sue operationi degne di lode* (88) | Zůstává odhad, s. 117: chválí kapitánovo počínání ve srovnání s doktorovým a mluví o *l'operatione che si essequisse*. Vyloučit nelze ani s. 118. |
| rejstrik-8 *Commissioni tacitamente* | Mimo dávku (Q2). |

## Zbylá sporná místa
| Strana | IT | CS | Důvod |
|---|---|---|---|
| 5 | Sue operationi degne di lode 88 | Jeho činy hodné chvály → s. 117 | viz výše |
| 23 | Voti offerti alla Maestà di Dio, alla medema | Přání vznesená k Velebnosti Boží → venovani-3 | Slovo *voti* v textu knihy není (hledáno strojově v celém `de`); cíl i význam (přání × sliby) jsou úsudek, poznámka to říká. |
| 19 | Che in questo vfficio è necessario il molto saper variare (96) | → s. 32 | Slova odpovídají, na s. 32 však jde o nejvyššího šikovatele (poznámka). |
| 2 | Come piu facilmente le si resista 43.44 | Jak se mu dá snáze odolat | Čísla ponechána, výstižnější je s. 80 (poznámka). |

## Pro vedení knihy
- `SPORNA_MISTA.md`, oddíl Rejstřík: rejstrik-21 opravit na 36 → 75 a spolu s rejstrik-3 přesunout mezi rozhodnutá.
- V textu knihy jsem při čtení chybu, která by se týkala hesel této dávky, nenašel. Návrhy do glosáře: žádné.
