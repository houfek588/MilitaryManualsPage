# Revize – dávka K (str. 191–208, sken 200–217)

Šestá kniha, první rozhovor (začíná na str. 181). Na stranách jsou jen početní tabulky: na lichých stranách
„The Table of Battels in proportion of equalitie“ (šiky čtvercové co do mužstva, 11 sloupců), na sudých tabulky
batalionů (dělení na 3, 5 a 7 batalionů). Každá strana má `nadpis` úrovně 3 a `obrazek`, str. 208 navíc závěrečný
odstavec. Stav: všech 18 stran `zkontrolovano`, `overeno_clovekem: false`. Kontrola: `over_strany.py … --prisne`
→ 18 stran, 0 chyb, 0 varování.

## Postup
- Sken: vykreslení PDF `raw/…pdf` (`pdftoppm`, PDF strana = sken + 1): celé strany při 90 dpi (výřez, nadpis,
  živé záhlaví a číslo strany), sporné číslice ve výřezech 250–400 dpi. Dočasné soubory jsem smazal.
- Všechny tabulky jsem přepočítal. U tabulek šiků jsem vypočítal očekávané hodnoty sloupců 4–11 (skript)
  a porovnal je s výřezy řádek po řádku. Tabulky batalionů jsem přepsal do pomocného souboru a skriptem ověřil
  čtvercovost, počet batalionů, součet a zbytek nebo přesah.

## Přehled změn
| Str. | Změna |
|---|---|
| 191 | Popis: sloupce 6–9 přeformulovány podle Barretova výkladu (str. 185), příklad doplněn o manipuly. Nová pozn. 2: 11 tiskových a početních chyb a obecná poznámka ke sloupci 11 (viz níže). |
| 192 | Nová poznámka: chybějící nebo chybné zbytky, nečtvercové **1520** (překladatel je nezmínil), přesahy bez *ouer*. |
| 193 | Nová poznámka: 12 chyb (mimo jiné sl. 11 „2260“ místo 2660, 6889 po 3 „2292“). |
| 194 | Popis a poznámka **opraveny**: 1530 a 1601 nejsou chyby sazby, ale autorovy chybné „čtverce“, se kterými zbytky souhlasí. 2681 je zřejmě 2601. Šik 6889 má na 5 vytištěno **šest** batalionů. Zbytek 7056 „35“ (správně 135). |
| 195 | Ověřena chybějící „7“. Doplněno: 6400 po 15, 6084 po 17, posun sl. 10–11. |
| 196 | **Oprava tvrzení překladatele:** „1025“ (4×) není chyba za 1024, ale za **1225** (35²): 4 × 1225 + 1156 + 28 = 6084. Poznámka s dalšími 7 nesrovnalostmi. |
| 197 | Nová poznámka: 9 chyb (mimo jiné 5776 po 3 „1295“ místo 1925). |
| 198 | Nová poznámka: „1155“ místo 1156, chybné zbytky a přesahy bez *ouer*. |
| 199 | Nová poznámka: 5 chyb (4761 po 9, 4624 po 7, 4356 po 9 a 13). |
| 200 | Ověřeno „4252“. Doplněno: 4900 na 7 má jen 6 batalionů (chybí 676), 1520 (3×), 739, chybné zbytky, nesmyslné rozdělení 4225 na 7. |
| 201 | Ověřeno „3369“. Doplněno 5 chyb a informace, že od šiku 3600 chybí obestavění 9 řadami. |
| 202 | Upřesněno: 739 se opakuje (4×) a zbytky jsou spočteny s ním. Zbytky u 3364 nesouhlasí (čísla batalionů zřejmě opsána od 3249). |
| 203 | Ověřeno „3925“. Doplněno 5 chyb a „2554“ (asi 1554). V popisu doplněno obestavění 9 řadami u šiku 2704. |
| 204 | Nová poznámka: u 3136 vytištěno šestkrát 625, řada chybějících zbytků, 739 (3×). |
| 205 | Nová poznámka: 11 chyb (mimo jiné 1521 po 3 „316“ místo 507, 1849 po 3 „516“ místo 616, dolní odmocnina u 1296 „56“). |
| 206 | Nová poznámka: „676“ u 1849 je zřejmě 576 (zbytek 23 pak sedí). Další chybné zbytky. |
| 207 | Ověřeny „Booke 5.“ a „141“ místo 121. Navíc jen jedna chyba (484 po 5: zbytek „3“, správně 4). Popis: sl. 10–11 jsou posunuté a u 64 a 49 chybějí. |
| 208 | Nová pozn. 1 (chyby, přesahy bez *ouer*). Pozn. ke „g.“ přečíslována na 2, „g.“ ověřeno při 400 dpi a doplněn výklad „g[rand]“. |

Typy oprav: 0 změn `de` (nadpisy i závěrečný odstavec str. 208 souhlasí se skenem), 0 věcných změn překladu nadpisů.
Ve 3 popisech byla opravena chybná tvrzení (str. 194, 196, 202). Doplněno 18 poznámek o tiskových a početních
chybách a 1 obecná poznámka ke sloupci 11. Markery `[^n]` jsou v nadpisech (stejně jako na str. 189 a 190).

## Výřezy obrázků
Všech 18 výřezů (`obrazky/obrazec-200.jpg` … `obrazec-217.jpg`, šířka 1200 px) obsahuje celou tabulku i s řádkem
čísel sloupců. Nadpis, živé záhlaví ani text do nich nezasahují, proto jsem je nenahrazoval. Signatury S, S 2,
S 3, S 4 a T zasahují pod šikmou spodní linku (str. 195, 197, 199, 201, 207) a popis to uvádí. Výřezy str. 206
a 208 (jednoskupinové tabulky) mají vpravo asi 60 % prázdného okraje s prosvítající sazbou rubu. Nejde o chybu,
ale tabulka se na webu zobrazí drobná. Užší výřez by měl poměr asi 1 : 4, proto jsem ho nedělal (rozhodnutí
nechávám na člověku).

## Obecné zjištění (pozn. 2 na str. 191)
- Sloupec 11 (počet obestavujících střelců) Barret počítá jako 4 × odmocnina × počet řad a k tomu rohy. Rohy ale
  nepočítá jednotně: u 7 řad často 176–186 místo 196, u 5 řad na str. 203 vždy 120 místo 100. Odchylky 10–20 mužů
  proto nejsou tiskové chyby a v poznámkách je neuvádím. Uvádím jen zjevné chyby sazby (3627, 2260, 2554).
- Autor používá nečtvercová čísla 1530, 1601 a 739 soustavně a zbytky s nimi souhlasí. Jsou to tedy jeho početní
  chyby, ne chyby sazby. Naopak 1025 (str. 196), 1155 (str. 198), 676 u 1849 (str. 206) a 2681 (str. 194) jsou
  zřejmě chyby sazby.
- Slovo *ouer* stojí v celé dávce jen jednou (str. 198, 5625). Desítky přesahů jsou vytištěny bez něj nebo nejsou
  uvedeny vůbec.

## Sporná místa k rozhodnutí člověkem
1. **Str. 208, „battels of g.“** – EN: „The end of the Table of Battallions reduced out of the battels of g. and
   squares of men: vpon the right side of euery leafe.“ CS: „Konec tabulky batalionů vyvozených ze šiků g.[^2]
   a čtverců mužstva [uvedených] na pravé straně každého listu.“ Ve skenu je zřetelně „g.“. Výklad buď
   „g[rand]“ (srov. nadpis „grand square of men“), nebo zkomolené „eq.“. Ponecháno doslova s poznámkou.
   Alternativa: „…ze šiků g[rand = velkých] čtverců mužstva…“.
2. **Rozsah výčtu chyb** – v poznámkách jsou chyby sloupců 1–9 a zjevné chyby sloupce 11. Drobné nesoulady
   ve sloupci 9 (posunuté číslice) a nejednotné rohy ve sloupci 11 nejsou vypsány jednotlivě. Je potřeba rozhodnout,
   zda takový výčet stačí, nebo zda poznámky naopak zkrátit na nejdůležitější chyby (sloupce 1, 4 a 5).
3. **Str. 200, šik 4225 na 7 batalionů** (5 × 625 + 2 × 676 = 4477, tedy o 252 víc než šik, tisk „3“). Pravděpodobně
   mají být čísla 576 místo 625, správnou podobu ale nelze určit. V poznámce je uvedeno jen to, že čísla nesouhlasí.
4. **Výřezy str. 206 a 208** – ponechat široký výřez s prázdným okrajem, nebo udělat úzký vysoký (viz výše)?

## Nejistá čtení
- Str. 193, 7744 po 7: „11C6“ – poškozená číslice, nejspíš 1106 (správně). Jako chybu ji neuvádím.
- Str. 197, 5625 po 17: první číslice „·30“ se nevytiskla (330).
- Str. 199: „46:4“ (4624) je neostré, což popis uvádí.
- Str. 206, šik 1444: zbytek „81“ může být „8“ s nečistotou. V poznámce je uveden tak, jak je vytištěn.

## Návrhy do glosáře
- Potvrzuji návrhy překladatele (preklad-K.md): tvar „proportion of equalitie / equall proportion“ → *poměr
  rovnosti* (nové heslo nebo tvar u hesla „poměr (dělení)“). „grand square of men“ už glosář má u hesla „šik
  čtvercový co do mužstva“, v knize se ale (str. 185 a dále) překládá jako „velký čtverec co do mužstva“. Doporučuji
  sjednotit: buď přidat do glosáře poznámku „grand = velký“, nebo převést nadpisy na „velký šik čtvercový co do mužstva“.
- Nový tvar k heslu `obestavění (šiku)`: **impale / to impale** (svislé popisky str. 189 a 209: „The rankes to
  impale by“, „The number of shot that impale“).
- **ouer** (značka přesahu v tabulkách batalionů) – stačí poznámka, heslo není nutné.

## Osoby a místa
Žádné.
