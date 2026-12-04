# Zadání revize – Robert Barret, The Theorike and Practike of Moderne Warres (Londýn 1598)

Projekt `C:\Projects\RT\MilitaryManuals` (Python `python -I`, `sys.stdout.reconfigure(encoding='utf-8')`, UTF-8).
Kniha `knihy/barret-1598`. Všechny strany jsou přeložené (`stav: prelozeno`). Tvým úkolem je odborná korektura
své dávky: věrnost originálu, plynulost češtiny, terminologie, přepis `de` proti skenu, poznámky a obrázky.

Nejdřív přečti: `knihy/barret-1598/zdroje/ZADANI_AGENTUM.md` (pravidla přepisu, bloků, marginálií a obrázků
platí dál), `kniha.yaml`, zprávu překladatele své dávky `zdroje/kontrola/preklad-<dávka>.md` a přehled glosáře
`python -I nastroje/glosar_io.py knihy/barret-1598`.

**Sken:** IIIF archivu (iiif.archive.org) vrací často 503. Použij `https://archive.org/download/<id>/page/n<sken>_w1600.jpg`
(detail `_w4000`, kde `<id>` = `bim_early-english-books-1475-1640_the-theorike-and-practik_barret-robert_1598`),
nebo PDF `raw/<id>.pdf` přes `pdftoppm` (PDF strana = sken + 1). **Disk C: je skoro plný** – stahuj jen to, co
potřebuješ, a dočasné obrázky po použití mazej (jen ve své podsložce scratchpadu).

## Sjednocení napříč knihou (závazné)
- **company / band / bande** = **setnina** (glosář: heslo setnina; `{company}` už nevede na „kompanie“).
- **Campe-maister / Camp-maister / Maestre de Campo** = **plukovník** (Barret ho sám vykládá jako velitele pluku
  čili tercia, synonymum Coronell/Colonell). Kde překladatel napsal „polní maršálek“ pro samotné Campe-maister,
  oprav na „plukovník“ a poznámku přizpůsob (stačí jednou v dávce: „Campe-maister (šp. maestre de campo) –
  u Barreta velitel pluku, tedy plukovník“).
- **Campe-maister Generall / Camp-maister Generall** = **polní maršálek**; **Lord high Marshall / high Marshall /
  Lord Marshall** = **nejvyšší maršálek** (týž úřad, odkaz `{…}` vede na heslo polní maršálek).
- **Generall / Lord Generall / Lord high Generall** = generál / nejvyšší generál; **Captaine Generall** = generální
  kapitán; **Generall of the Artillerie / Captaine Generall of the Artillery** = **generál dělostřelectva**;
  **Maister of the Ordinance** = **mistr dělostřelectva** (oba odkazují na heslo zbrojmistr).
- **Sergeant Maior** = nejvyšší šikovatel; **Sergeant Maior Generall** = generální nejvyšší šikovatel;
  **Caporall / Cabo de squadra** = kaprál; **Cabo de camera** = velitel světnice; **Lanspesado** = lancpesáda;
  **Alferes / Ensigne-bearer / Abanderado** = praporečník (alféres jen v poznámce nebo jako cizí slovo).
- **Battallion** = **batalion** (ne „menší šik“, ne „prapor“). **squadron** jako útvar v šiku = **šik** (u čtverců
  „čtverec“); **squadra / squadron** jako oddíl 25 mužů pod kaprálem = **družstvo**.
- **battell** = šik; jako střed vojska vedle předvoje a zadního voje = **hlavní voj**. **vaward / vantgard** =
  předvoj, **rereward** = zadní voj – ale **uvnitř jednoho šiku** (přední a zadní řady) = **čelo / týl** (nikdy
  „zadek“), **traine** = týl.
- **Campe** = ležení; kde znamená celé vojsko („every Campe hath…“) = vojsko. **quarter** v ležení = kvartýr,
  na hradbách pevnosti = **úsek** (hradby).
- **shot** = střelci (jednotlivec střelec); **troupe** = oddíl; **file** = zástup (muži za sebou), **rank** = řada.
- **Pike** = píka (zbraň) / pikenýr (muž); **armed pike** = pikenýr v půlzbroji; **Calliuer** = kalivr;
  **Hargulatier / Argoletier** = argoletýr; **Lancier / Launce (jezdec)** = kopiník; **light horse** = lehká jízda.
- **Bisognio** = zelenáč (nováček); **place of armes** = shromaždiště; **Corps de guard** = hlavní stráž;
  **Sentinell** = hlídka; **Round** = obchůzka, **counter round** = protiobchůzka; **Word / watch word** = heslo.
- **Mluvčí:** v `cs` „Šlechtic:“ / „Kapitán:“ na začátku repliky; oslovení „Gentlemen“ = „pánové“. Vykání jednomu
  adresátovi s příčestím v jednotném čísle („řekl jste“, „měl byste“).
- **Nadpisy:** kniha = úroveň 1; rozhovor („The first Dialogue“) a nadpis oddílu o úřadu („The Campe-maister
  Generall or high Marshall …“, „The election and office of a Sergeant Maior“) = úroveň 2; kurzivní mezititulky
  (Bulwarkes, Cauallero, The ditch, Annotations …) a nadpisy obrazců a tabulek = úroveň 3. Jiné nadpisy nepřidávej.
- **Číselné tabulky a obrazce** jsou obrázky s popisem (`obrazek`), ne přepsané tabulky. Zkontroluj Readem každý
  obrázek své dávky: obsahuje celý obrazec / tabulku a nic z okolního textu? Popis odpovídá? Špatný výřez nahraď
  (stejné jméno souboru, šířka 1200 px).
- **Glosář:** `{Termín}` jen u tvarů, které glosář zná (viz výpis `glosar_io.py`), při prvním výskytu na stránce,
  tvar přesně podle `de`. Neznámé termíny bez `{}` a návrh hesla do zprávy. Glosář needituj.
- Tiskové chyby nech v `de` a vysvětli poznámkou (už je většinou hotovo – jen ověř).

## Postup
1. Pro každou stranu: porovnej `de` se skenem (namátkově celé odstavce, vždy marginálie a čísla), `cs` s `de`
   větu po větě (vynechávky, posuny smyslu, zápor, podmět, čísla), oprav terminologii podle výše uvedeného,
   uhlaď češtinu (přirozený slovosled, žádné anglicismy), zkontroluj poznámky (věcná správnost, stručnost).
2. Na konci nastav `stav: zkontrolovano` (`overeno_clovekem` zůstává `false`).
3. `python -I nastroje/over_strany.py knihy/barret-1598 <id …> --prisne` – 0 chyb.
4. Zpráva `knihy/barret-1598/zdroje/kontrola/revize-<dávka>.md`: přehled oprav (typ a počet), **sporná místa
   k rozhodnutí člověkem** (EN + CS + důvod), nejistá čtení, návrhy hesel. Do odpovědi shrnutí do 10 řádků.

Edituj jen strany a obrázky své dávky; sousední strany jen čti. Ukládej stranu po straně.
