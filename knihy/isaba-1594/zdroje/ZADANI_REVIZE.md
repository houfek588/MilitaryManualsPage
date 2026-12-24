# Zadání revize – Marcos de Isaba, Cuerpo enfermo de la milicia española (Madrid 1594)

Všechny strany jsou přeložené (`stav: prelozeno`). Úkol: nezávislá odborná korektura dávky – přepis `de` proti skenu, věrnost a čeština `cs`,
terminologie, poznámky. Pravidla přepisu, struktury a terminologie jsou v `ZADANI_AGENTUM.md` a platí dál. Nejdřív si přečti i `kniha.yaml`,
zprávu překladatele `zdroje/kontrola/preklad-*.md` své dávky a přehled glosáře `python -I nastroje/glosar_io.py knihy/isaba-1594`.

Překladatelé četli sken jen jednou a druhé porovnání celých stran neproběhlo. Porovnání řádek po řádku je proto hlavní část této práce,
ne namátková kontrola. Snímky jsou připravené ve složce uvedené v promptu (`hr/NNN.jpg`, NNN = pole `sken`), nic nestahuj.

## Sjednocení napříč knihou (závazné)
- *gouernador* (správce Milána, provincie, pevnosti) = **guvernér**, ne místodržící; *virrey, visorrey* = **místokrál**.
- *officiales / ministros del sueldo* = **úředníci žoldu**; *officiales* u setniny = **důstojníci**, jinak úředníci.
- *primera plana* = **první list** [soupisu setniny]; *plaça* = **místo** (ve vojsku), jinde náměstí, pevnost nebo prostranství podle smyslu.
- *Consejo de guerra* = **válečná rada** (královský úřad i porada u generálního kapitána; malým písmenem).
- *reformar* o setnině nebo terciu = **zrušit, rozpustit** (mužstvo se převede jinam); o důstojníkovi = zbavit velení, *reformado* = **důstojník bez velení**;
  jinak (žold, vojenství) = napravit, uspořádat. *reformacion* podle smyslu.
- *ventaja* = **příplatek**; *entretenimiento* = **vydržovací plat** (nebo vydržování, zábava podle smyslu); *entretenido* = **vydržovaný**.
- *ayuda de costa* = **příspěvek na výlohy**; *boleta* = **ubytovací lístek**; *contribuir, contribucion* = odvádět dávky, kontribuce; *mesa del estado* = **čestný stůl**.
- *saluaguardia* = **ochranná stráž** (voják poslaný chránit obec za poplatek), ochranný list jen tam, kde jde zjevně o listinu.
- *escriuano de racion / raciones* = **písař přídělů**, je-li jím neapolský úředník žoldu (*scrivano di razione*), vysvětli ho poznámkou jen jednou.
- *corregidor* = **korregidor**; *alguazil* = biřic; *castellano, alcayde* = kastelán.
- *nuestro señor el Rey* = král, náš pán; *Su Magestad* = Jeho Veličenstvo; *Turco* = Turek; *Sofi* = Sofí.
- České nadpisy nemají koncovou tečku. Číslo kapitoly jako v tisku (IIII, VIIII, XIIII; první slovem). Znak ¶ se v knize nepřepisuje.
- Iniciály kapitol se nevyřezávají. Vyřezané zůstávají jen erby (004), dvě velké iniciály předsádky (010, 016), kříž (033) a sv. Jakub (034).
- **Glosář byl po překladu doplněn** (janičár, šancovní koš, příkop ← *fosso*, plukovnictví, rejtar, první list, místo ve vojsku ← *plaça(s)*, úředník žoldu, důstojník bez velení, válečná
  rada, místokrál, korregidor, obouruční meč ← *montante*, prachovnice, ubytovací lístek, příspěvek na výlohy, ochranná stráž, obléhací věž, beranidlo, lebka, puklíř). Kde pojem
  glosáře v `cs` nemá odkaz, doplň ho: první výskyt na straně, tvar přesně podle `de`. Odkaz nedávej, když má španělské slovo na daném místě jiný význam.

## Na co se zaměřit
1. **`de` × sken řádek po řádku.** Vypadlý řádek nebo krátké slovo (*y, a, de, que, no, se, le*), rozepsané vlnovky, u/v, y/i, ç/z, ss/s, x/j, akcenty jen tištěné, konce řádků a stran.
   Pravopis tisku se neopravuje a tisková chyba zůstává. Slova slepená nebo roztržená jen sazbou se oddělují a spojují.
2. **`cs` × `de` větu po větě:** Isabova souvětí jsou volná a snadno se v nich zamění podmět, zápor, kdo koho odměňuje a kdo co ztrácí. Hlídej vypuštěné a přidané části,
   dvojí zápor, *hasta que no*, *sin que*, *por* + infinitiv. Falešní přátelé: *officio* = úřad, *licencia* = dovolení i propuštění, *prouecho* = užitek, *discurso* =
   rozprava, úsudek i průběh, *platico* = zkušený, *particular* = jednotlivec, soukromník, *razon* = důvod, *termino* = způsob, *proueer* = obsadit (místo), opatřit, *espiriencia* = zkušenost, *suceder* = následovat, *puesto* = stanoviště, *correr la posta* = jet poštou (na přepřežních
   koních). Pak čeština: žádné hispanismy, přirozený slovosled, plynulý přechod přes hranici strany. Neopravuj podle vkusu to, co je správně.
3. **Domnělé omyly předlohy.** Každou poznámku, která tvrdí, že se autor nebo tisk mýlí (součet, jméno, rok), znovu nezávisle ověř výpočtem a čtením. Neplatí-li, zruš ji.
4. **Poznámky z obecné znalosti** (osoby, bitvy, data): co není jisté, označ „patrně“ nebo škrtni. Místo, které je odhad, má mít poznámku. Zkontroluj značky `[^n]`,
   zkrať opakované výklady, poznámku, která jen opakuje glosář, odstraň.

## Postup a výstup
- Edituj jen své strany. Po každé straně ulož `stav: zkontrolovano`; `overeno_clovekem` zůstává `false`. Glosář a `kniha.yaml` neměň.
- Nakonec `over_strany.py … --prisne` (0 chyb) a `over_glosar_odkazy.py` (na svých stranách 0 nefunkčních odkazů).
- Zpráva `zdroje/kontrola/revize-<dávka>.md`: počty oprav podle druhu, důležité opravy, **sporná místa k rozhodnutí člověkem** (strana, ES + CS + důvod), nejistá čtení, tiskové a
  početní chyby, neověřená fakta.

Dávky jsou stejné jako v `ZADANI_AGENTUM.md` (A–R).
