# Dávka C1 – popis tabulek první a druhé knížky (skeny 17–66, 69–79)

61 stran (`002r` … `026v`, `028r` … `033r`): vyplněn `popis` bloku `obrazek`, `stav: prelozeno`,
`overeno_clovekem: false`. Čísla nejsou přepsána. `over_strany.py … --prisne`: 0 chyb, 0 varování.

## Kontrola výřezů
Všech 61 výřezů `obrazky/tabulka-<sken>.jpg` je úplných: vždy celá mřížka s dvojitým rámem, záhlaví sloupců
a všech 20 řádků; žádný řádek ani sloupec není oříznutý. Číslování sloupců „1. 2. 3. 4.“ je vytištěno jen na
první straně knížky (sken 17 a 69). Mimo tabulku nejsou na stranách žádné texty (jen foliace, signatury). Vadný
výřez: žádný.

## První knížka (čtvercový šik z daného počtu knechtů)
Sloupce Fendle | Knecht | Glid | Flügel; 20 řádků na stranu, Knecht stoupá po 50, praporec je uveden u každého
násobku 400 (u 100 a 400 na fol. 2 r je ve sloupci Flügel místo 0 pomlčka).

| sken | id | Knecht první–poslední | praporce |
|---|---|---|---|
| 17 | 002r | 50–1000 | 1–2 |
| 18 | 002v | 1050–2000 | 3–5 |
| 19–66 | 003r–026v | každá další strana o 1000 výš: (k−1)·1000+50 až k·1000 (k = sken − 16) | násobky 400 v rozsahu |
| 66 | 026v | 49 050–50 000 | 123–125 |

Všechny první a poslední řádky odpovídají tomuto schématu (ověřeno vizuálně na každém výřezu).

## Druhá knížka (kolik knechtů je třeba na čtvercový šik s N v řadě)
Sloupce Fendle | Knecht | Glid | (prázdný 4. sloupec bez nadpisu); 20 řádků na stranu, Glid stoupá po 1,
Knecht = Glid². Fendle = počet celých praporců po 400, číslo je u řádku, kde přibude praporec (od fol. 31 v
téměř u každého řádku).

| sken | id | Glid | Knecht | praporce |
|---|---|---|---|---|
| 69 | 028r | 9–28 | 81–784 | 1 |
| 70 | 028v | 29–48 | 841–2304 | 2–5 |
| 71 | 029r | 49–68 | 2401–4624 | 6–11 |
| 72 | 029v | 69–88 | 4761–7744 | 12–19 |
| 73 | 030r | 89–108 | 7921 (vytištěno 7981) – 11 664 | 20–29 |
| 74 | 030v | 109–128 | 11 881–16 384 | 30–40 |
| 75 | 031r | 129–148 | 16 641–21 904 | 41–54 |
| 76 | 031v | 149–168 | 22 201–28 224 | 55–70 |
| 77 | 032r | 169–188 | 28 561 (vytištěno 28 541) – 35 344 | 71–88 |
| 78 | 032v | 189–208 | 35 721–43 264 | 89–108 |
| 79 | 033r | 209–224 | 43 681–50 176 | 109–125 (120 chybí podle pravidla: 47 961 → 119, 48 400 → 121) |

Na 033r je 16 vyplněných řádků a na konci 4 prázdné řádky mřížky.

## Nesrovnalosti v tisku (ověřeno na výřezu skenu v plném rozlišení, uvedeno i v popisu strany)
| sken | id | řádek | vytištěno | správně |
|---|---|---|---|---|
| 23 | 005r | 6900 – Glid | 33 | 83 (Flügel 11 sedí) |
| 47 | 017r | Knecht mezi 30 850 a 30 950 | 30 000 | 30 900 |
| 52 | 019v | 35 050 – Flügel | 51 | 81 |
| 54 | 020v | Knecht mezi 37 600 a 37 700 | 36 650 | 37 650 |
| 55 | 021r | 38 400 – Flügel | 357 | 375 |
| 56 | 021v | 40 000 – Glid | 201 | 200 (Flügel 0 sedí) |
| 58 | 022v | 41 650 – Glid/Flügel | 203 / 441 | 204 / 34 (chyba výpočtu, 204² = 41 616) |
| 61 | 024r | Knecht mezi 44 200 a 44 300 | 43 250 | 44 250 |
| 72 | 029v | Glid 83 – Knecht | 6869 | 6889 |
| 73 | 030r | Glid 89 – Knecht | 7981 | 7921 |
| 73 | 030r | Glid 103 – Knecht | 10 709 | 10 609 |
| 74 | 030v | Glid 123 – Knecht | 12 129 | 15 129 |
| 75 | 031r | Glid 133 / 136 / 138 – Knecht | 17 789 / 18 456 / 19 045 | 17 689 / 18 496 / 19 044 |
| 77 | 032r | Glid 169 / 187 – Knecht | 28 541 / 34 929 | 28 561 / 34 969 |
| 78 | 032v | Glid 193 – Knecht | 37 349 | 37 249 |

Ve druhé knížce byl sloupec Knecht zkontrolován úplně (každý řádek proti Glid²). V první knížce bylo
pořadí ve sloupci Knecht zkontrolováno úplně, sloupce Glid/Flügel jen namátkově při prohlížení – další drobné
chyby ve sloupcích Glid/Flügel nejsou vyloučeny.

## Ověření výkladu
Příklady z výkladu sedí s tabulkami: 1250 knechtů → 35 v řadě, 25 do křídel (002v); 21 v řadě → 441 knechtů
(028r).

## Návrhy pro glosář
Žádné nové (Fendle, Knecht, Glid, Flügel už jsou v terminologii knihy).
