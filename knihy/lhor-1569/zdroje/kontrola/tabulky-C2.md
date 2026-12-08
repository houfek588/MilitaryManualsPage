# Dávka C2 – tabulky třetí a čtvrté knížky (Lhor 1569)

Zpracováno 66 stran: třetí knížka 036r–060v (skeny 85–134), čtvrtá knížka 062r–069v (skeny 137–152).
Všem stranám je vyplněn `popis` bloku `obrazek` a nastaven `stav: prelozeno` (`overeno_clovekem: false`).
Na první stranu tabulek knížky se odkazuje `[[036r|první straně tabulek]]`, resp. `[[062r|první straně tabulek]]`.
`over_strany.py … --prisne`: 66 stran, 0 chyb, 0 varování.

Postup: každý výřez `tabulka-<sken>.jpg` jsem prohlédl celý. Kromě prvního a posledního řádku jsem každý řádek
porovnal s výpočtem: ve třetí knížce je to největší n, pro které n(n+1)/2 ≤ počet knechtů, a zbytek; ve čtvrté
knížce je to n(n+1)/2. Všechny nalezené odchylky jsem ověřil na výřezu skenu BSB v nativním rozlišení.

## Vadné výřezy
Žádné. Všech 66 výřezů obsahuje celou tabulku: záhlaví s názvy sloupců, všech 20 řádků (na 069v 7 vyplněných
a 13 prázdných) a všechny 4 sloupce včetně dvojitých rámových linek. Na 036r a 062r je nad tabulkou i řádek čísel
sloupců 1.–4. Mimo tabulku je jen číslo listu a signatura (L, L 2, … T), žádný text k přepsání.

## Třetí knížka (trojúhelníkový šik; Fendle | Knecht | Glid | Flügel)
Na každé straně je 20 řádků po 50 knechtech: strana k (k = 0–49) má rozsah 1000k + 50 až 1000(k + 1).

| sken | id | knechti |
|---|---|---|
| 85 | 036r | 50–1000 (praporce 1–2) |
| 86 | 036v | 1050–2000 |
| 87 | 037r | 2050–3000 |
| 88 | 037v | 3050–4000 |
| 89 | 038r | 4050–5000 |
| 90 | 038v | 5050–6000 |
| 91 | 039r | 6050–7000 |
| 92 | 039v | 7050–8000 |
| 93 | 040r | 8050–9000 |
| 94 | 040v | 9050–10 000 |
| 95 | 041r | 10 050–11 000 |
| 96 | 041v | 11 050–12 000 |
| 97 | 042r | 12 050–13 000 |
| 98 | 042v | 13 050–14 000 |
| 99 | 043r | 14 050–15 000 |
| 100 | 043v | 15 050–16 000 |
| 101 | 044r | 16 050–17 000 |
| 102 | 044v | 17 050–18 000 |
| 103 | 045r | 18 050–19 000 |
| 104 | 045v | 19 050–20 000 |
| 105 | 046r | 20 050–21 000 |
| 106 | 046v | 21 050–22 000 |
| 107 | 047r | 22 050–23 000 |
| 108 | 047v | 23 050–24 000 |
| 109 | 048r | 24 050–25 000 |
| 110 | 048v | 25 050–26 000 |
| 111 | 049r | 26 050–27 000 |
| 112 | 049v | 27 050–28 000 |
| 113 | 050r | 28 050–29 000 |
| 114 | 050v | 29 050–30 000 |
| 115 | 051r | 30 050–31 000 |
| 116 | 051v | 31 050–32 000 |
| 117 | 052r | 32 050–33 000 |
| 118 | 052v | 33 050–34 000 |
| 119 | 053r | 34 050–35 000 |
| 120 | 053v | 35 050–36 000 |
| 121 | 054r | 36 050–37 000 |
| 122 | 054v | 37 050–38 000 |
| 123 | 055r | 38 050–39 000 |
| 124 | 055v | 39 050–40 000 |
| 125 | 056r | 40 050–41 000 |
| 126 | 056v | 41 050–42 000 |
| 127 | 057r | 42 050–43 000 |
| 128 | 057v | 43 050–44 000 |
| 129 | 058r | 44 050–45 000 |
| 130 | 058v | 45 050–46 000 |
| 131 | 059r | 46 050–47 000 |
| 132 | 059v | 47 050–48 000 |
| 133 | 060r | 48 050–49 000 |
| 134 | 060v | 49 050–50 000 |

### První řádek (připomínka z disertace Andresové): POTVRZENO
Tisk má v prvním řádku: 50 knechtů, 10 v první řadě, 0 do křídel. Úplný trojúhelník s 10 muži v první řadě má
10 + 9 + … + 1 = 55 mužů, tedy o 5 víc, než je k dispozici. Správně má být 9 v první řadě (45 mužů) a 5 do křídel.
Uvedeno přímo v popisu na 036r. Autorův příklad z výkladu (300 → 24, nic do křídel) sedí: je to šestý řádek 036r.

### Nesrovnalosti (všechny uvedeny i v popisu dané strany)
- 036r: 800 knechtů → 38 v řadě, 20 do křídel; správně 39 v řadě (780), zbytek 20 sedí.
- 036v: 1300 → do křídel 24, správně 25.
- 037v: v Knecht je místo 3450 vytištěno **2450**; u 3500 je do křídel 41, správně 14 (přehozené číslice).
- 038r: 4950 → 98 / 99. Ze zbytku by šla postavit další řada; úplné řešení je 99 / 0.
- 043r: 14 550 → 169 / 185 (nedotaženo), správně 170 / 15.
- 046r: praporce 51 a 52 jsou o řádek výš (u 20 350 a 20 750 místo 20 400 a 20 800).
- 047r: 22 150 → 210 / 5, správně 209 / 205 (210 v řadě by vyžadovalo 22 155 mužů).
- 047v: 23 950 → do křídel 72, správně 79.
- 048v: v Knecht je místo 25 400 vytištěno **24 400**.
- 051r: 30 400–30 600 (246 v řadě) → zbytky 29, 79, 129, 179, 229, správně 19, 69, 119, 169, 219. Chyba je
  soustavná: o 10 víc v celém bloku, autor zřejmě počítal 246 · 247 / 2 = 30 371 místo 30 381.
- 051v: v Knecht je místo 31 950 vytištěno **31 050**.
- 053r: 34 250 → do křídel 159, správně 59; 34 900 → 284, správně 184.
- 055v: 39 450 → do křídel 100, správně 110.
- 056r: v Knecht je místo 40 750 vytištěno **49 750**.
- 058v: Glid v prvních dvou řádcích je **399**, správně 299; v posledním řádku je místo 46 000 vytištěno **56 000**.
- 060v: Glid v prvních dvou řádcích je **212**, správně 312; v posledním řádku (praporec 125) je místo 50 000
  vytištěno **40 000**.

Kromě těchto míst sedí všechny řádky s výpočtem.

## Čtvrtá knížka (trojúhelník obráceně; Fendle | Knecht | Glid | prázdný 4. sloupec)
Na straně je 20 řádků po jednom muži v první řadě: 10–329, tisk však končí 316. 4. sloupec nemá záhlaví a je prázdný.
Číslo praporce stojí u řádku, kde počet knechtů poprvé dosáhne dalšího násobku 400.

| sken | id | v první řadě | knechti |
|---|---|---|---|
| 137 | 062r | 10–29 | 55–435 |
| 138 | 062v | 30–49 | 465–1225 |
| 139 | 063r | 50–69 | 1275–2415 |
| 140 | 063v | 70–89 | 2485–4005 |
| 141 | 064r | 90–109 | 4095–5995 |
| 142 | 064v | 110–129 | 6105–8385 |
| 143 | 065r | 130–149 | 8515–11 175 |
| 144 | 065v | 150–169 | 11 325–14 365 |
| 145 | 066r | 170–189 | 14 535–17 955 |
| 146 | 066v | 190–209 | 18 145–21 945 |
| 147 | 067r | 210–229 | 22 155–26 335 |
| 148 | 067v | 230–249 | 26 565–31 125 |
| 149 | 068r | 250–269 | 31 375–36 315 |
| 150 | 068v | 270–289 | 36 585–41 905 |
| 151 | 069r | 290–309 | 42 195–47 895 |
| 152 | 069v | 310–316 | 48 205–50 086 (pak 13 prázdných řádků) |

Autorův příklad z výkladu (27 v první řadě → 378) sedí: je to 18. řádek 062r. Poslední řádek 316 → 50 086
(praporec 125) potvrzuje „biß vber die fünfftzig tausent Mann“ z 061r.

### Nesrovnalosti (uvedeny v popisu dané strany)
- 062v: 41 v řadě → **961**, správně 861.
- 064r: 99 → **4956**, správně 4950.
- 065r: 138 → **9691**, správně 9591.
- 067r: 218 → **23 821**, správně 23 871.
- Umístění praporců: 1 je až u 496 (správně 406, fol. 62 r); 5 je až u 2080 (správně 2016); 6 je až u 2556
  (správně 2415); u 4005 chybí 10 (uvedeno až u 4095); u 23 005 chybí 57; 64 je o řádek dříve (25 425 místo 25 651).
  Od praporce 66 dál je umístění pravidelné.

## Nejistá čtení
Žádná. Všechna čtení výše jsem ověřil na nativním výřezu skenu, sporná místa nezůstala.

## Návrhy pro glosář
Žádné nové. Používané termíny (praporec, knecht, řada, křídlo, trojúhelníkový šik) odpovídají `kniha.yaml`.
