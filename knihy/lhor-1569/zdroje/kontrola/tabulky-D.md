# Dávka D – tabulky šesti knížek o dlouhém šiku (skeny 159–239)

Zpracováno 68 stran: u každé je vyplněn `popis` bloku `obrazek` a nastaven `stav: prelozeno` (`overeno_clovekem: false`).
Čísla nejsou přepsána. Kontrola: `python -I nastroje/over_strany.py knihy/lhor-1569 <68 id> --prisne` → 0 chyb, 0 varování.

## Stavba tabulek (z výkladu fol. 70 v – 72 r a z tabulek)

- Všech šest knížek má **stejné sloupce Fendle, Knecht a Glid** (zřejmě opakovaně použitá sazba), liší se jen sloupcem Mal.
  Na každé straně je 20 řádků, Glid roste o 1: 9–28, 29–48, … 209–224. Na poslední straně každé knížky je 16 řádků
  (209–224) a pod nimi čtyři prázdné řádky mřížky.
- **Knecht = Glid²** (81 = 9² … 50 176 = 224²). Výsledný čtvercový šik má Glid mužů v řadě a Glid řad.
- **Mal = Glid ÷ n**, zaokrouhleno dolů (n = počet mužů vedle sebe). Platí Knecht = Glid × n × Mal. Pochodový šik
  (Knecht ÷ n řad) se odlomí po každých Glid řadách. Vznikne Mal oddílů o šířce n, které se postaví vedle sebe.
  Je-li Glid dělitelný n, vyjde čtverec přesně. Jinak tabulka Mal zaokrouhlí dolů a zbude neúplný oddíl,
  o kterém autor nepíše.
- **Fendle = celé praporce po 400** (⌊Knecht / 400⌋). Číslo je vytištěno jen u řádku, kde počet poprvé dosáhne dalšího
  celého praporce (1 u 400, 2 u 841, 3 u 1225 …). Od 22 201 přibývá v každém řádku víc než 400 knechtů, proto má číslo
  každý řádek a některá čísla chybějí (např. 119 → 121, protože 47 961 < 48 000 a 48 400 = 121 × 400).
  V popisu jsem tedy význam sloupce upřesnil („uveden jen u násobků 400“ by tu neplatilo).
- Sloupce jsou nadepsány 1.–4. jen na první straně každé knížky.

## Ověření výpočtem (první strana každé knížky + příklady autora)

| knížka | id (sken) | ověřený řádek | výpočet |
|---|---|---|---|
| po 2 | 073r (159) | 400 \| 20 \| 10 | 20 × 2 × 10 = 400 = 20² ✓ |
| po 3 | 080r (173) | 576 \| 24 \| 8 | 24 × 3 × 8 = 576 = 24² ✓ |
| po 4 | 087r (187) | 400 \| 20 \| 5 | 20 × 4 × 5 = 400 ✓ |
| po 5 | 094r (201) | 625 \| 25 \| 5 | 25 × 5 × 5 = 625 ✓ |
| po 6 | 101r (215) | 576 \| 24 \| 4 | 24 × 6 × 4 = 576 ✓ |
| po 7 | 108r (229) | 196 \| 14 \| 2 | 14 × 7 × 2 = 196 ✓ |

- Příklad autora **3025 po pěti** (fol. 70 v – 71 r): tabulka 095r (sken 203) má 3025 | 55 | 11. Výpočet 55 × 5 × 11 = 3025 ✓.
- Příklad autora **8281 po sedmi** (fol. 71 v – 72 r): tabulka 110r (sken 233) má 8281 | 91 | **13**. Výpočet 91 × 7 × 13 = 8281 ✓.
  „21 mal“ v textu na 072r je chybné, což už uvádí poznámka [^1] na 072r. Do popisu 110r jsem to doplnil jen krátkou zmínkou.

## Rozsahy po stranách

Rozsahy Glid i Knecht jsou ve všech knížkách stejné (viz výše), proto je u každé knížky uveden jen seznam stran.
Praporce jsou uvedeny podle čísel vytištěných na straně.

| řádky (Glid) | Knecht | praporce | po 2 | po 3 | po 4 | po 5 | po 6 | po 7 |
|---|---|---|---|---|---|---|---|---|
| 9–28 | 81–784 | 1 | 073r (159) | 080r (173) | 087r (187) | 094r (201) | 101r (215) | 108r (229) |
| 29–48 | 841–2304 | 2–5 | 073v (160) | 080v (174) | 087v (188) | 094v (202) | 101v (216) | 108v (230) |
| 49–68 | 2401–4624 | 6–11 | 074r (161) | 081r (175) | 088r (189) | 095r (203) | 102r (217) | 109r (231) |
| 69–88 | 4761–7744 | 12–19 | 074v (162) | 081v (176) | 088v (190) | 095v (204) | 102v (218) | 109v (232) |
| 89–108 | 7921–11 664 | 20–29 | 075r (163) | 082r (177) | 089r (191) | 096r (205) | 103r (219) | 110r (233) |
| 109–128 | 11 881–16 384 | 30–40 | 075v (164) | 082v (178) | 089v (192) | 096v (206) | 103v (220) | 110v (234) |
| 129–148 | 16 641–21 904 | 41–54 | 076r (165) | 083r (179) | 090r (193) | 097r (207) | 104r (221) | 111r (235) |
| 149–168 | 22 201–28 224 | 55–70 | 076v (166) | 083v (180) | 090v (194) | 097v (208) | 104v (222) | 111v (236) |
| 169–188 | 28 561–35 344 | 71–88 | 077r (167) | 084r (181) | 091r (195) | 098r (209) | 105r (223) | 112r (237) |
| 189–208 | 35 721–43 264 | 89–108 | 077v (168) | 084v (182) | 091v (196) | 098v (210) | 105v (224) | 112v (238) |
| 209–224 + 4 prázdné řádky | 43 681–50 176 | 109–125 | 078r (169) | 085r (183) | 092r (197) | 099r (211) | 106r (225) | 113r (239) |
| prázdná mřížka | – | – | – | – | – | 099v (212) | 106v (226) | – |

**099v (212) a 106v (226):** Je na nich jen tištěná červená mřížka: 4 sloupce, řádek záhlaví a 20 řádků. Nemají
nadpisy sloupců ani čísla, prosvítají jen zrcadlově obrácené číslice z rubu (099r, resp. 106r). Na 099v prosvítá i
signatura „c 3“. Popsal jsem je jako prázdnou mřížku. Jiné prázdné mřížky (78 v, 85 v, 92 v, 113 v) edice vynechává
(viz `strany_poznamka` v `kniha.yaml`). Tyto dvě strany jsou zařazeny a je na člověku, zda je ponechat.

## Nesrovnalosti v tisku (uvedeny i v popisech)

Ověřeno proti výřezům v rozlišení 900 px. Položky označené (D) jsem ověřil i na detailu skenu z IIIF.

- **Chyby, které se opakují ve sloupci Knecht** (sazba použitá znovu): „7981“ místo 7921 (075r (D), 082r, 089r, 096r, 103r, 110r);
  „10709“ místo 10 609 (tytéž strany (D)); „19045“ místo 19 044 (076r (D), 083r, 090r, 097r, 104r; 111r má správně 19044);
  „28541“ místo 28 561 a „34929“ místo 34 969 (077r, 084r, 091r, 098r, 105r, 112r); „6869“ místo 6889 (088v, 095v, 109v);
  „20716“ místo 20 736 (076r (D), 083r).
- Chyby jen na jedné straně: 073v „481“ místo 841 (D); 075r Fendle „17“ místo 27 (D); 076r „19821“ místo 19 321 (D);
  076v „23400“ místo 23 409 a „27546“ místo 27 556; 077v „38204“ místo 39 204 (D); 080r „411“ místo 441;
  080v „1034“ místo 1024; 089r Glid „09“ místo 99; 089v „11811“ místo 11 881 a praporce 39/40 o řádek níž;
  091r Glid „274“ místo 174 a „35444“ místo 35 344; 092r „48749“ místo 49 729; 094v praporec 4 až u 1681;
  095v, 102v, 109v Glid „27“ místo 72; 095v chybí praporec 17; 098r Fendle „46“ místo 76; 098v „38481“ místo 36 481;
  112v Fendle „110“ místo 100.
- Sloupec Mal jsem systematicky nekontroloval. Při procházení jsem v něm chybu nezjistil (všude odpovídal ⌊Glid ÷ n⌋).
  Čísla nejsou přepsána, a tak výčet chyb v Knecht/Glid/Fendle nemusí být úplný.
- **Foliace:** Listy 85–96 jsou v tisku očíslovány o 36 méně: 85 r „49“ (D), 87 r „51“, 88 r „52“, 89 r „53“, 90 r „54“, 91 r „55“,
  92 r „56“, 94 r „58“, 95 r „59“, 96 r „60“. Od 97 r („97“) je foliace opět správná. Id stran se řídí skutečným
  pořadím listů (sken = 2N + 13), takže na edici to vliv nemá. U zasažených stran je to poznamenáno v popisu.
  Do `kniha.yaml` (strany_poznamka) by se to mohlo doplnit.

## Výřezy

Všech 68 výřezů `tabulka-<sken>.jpg` obsahuje celou tabulku i s dvojitým rámem. Žádný řádek ani sloupec není oříznut.
U 225 (106 r) sahá vpravo nahoře oříznuté číslo listu „106“ až k okraji výřezu, tabulka sama je ale celá. Vadné výřezy
nejsou.

## Nejistá čtení

Neuvádím žádné. Hodnoty uvedené jako tiskové chyby jsou v tisku zřetelné. U nejasnějších (481, 7981, 10709, Fendle 17,
19821, 20716, 38204, číslo listu 49) jsem čtení ověřil na detailu skenu.

## Návrhy pro glosář

Žádná nová hesla. Pro „Mal“ (v tisku „Mall“) se ve všech popisech používá „kolikrát (odlomit)“, Glid = řada.
`poznamky_k_prekladu` v `kniha.yaml` uvádí název 4. sloupce jako „Wall = ?“. Správně je **Mal/Mall = kolikrát**
a údaj by bylo vhodné opravit.
