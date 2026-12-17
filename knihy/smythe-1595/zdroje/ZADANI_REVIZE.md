# Zadání revize – Sir John Smythe, Instructions, Obseruations, and Orders Mylitarie (Londýn 1595)

Projekt `C:\Projects\RT\MilitaryManuals` (Python `python -I`, `sys.stdout.reconfigure(encoding='utf-8')`, UTF-8).
Kniha `knihy/smythe-1595`. Všechny strany jsou přeložené (`stav: prelozeno`). Tvým úkolem je odborná korektura
své dávky: věrnost originálu, plynulost češtiny, terminologie, přepis `de` proti skenu, poznámky.

Nejdřív přečti: `knihy/smythe-1595/zdroje/ZADANI_AGENTUM.md` (pravidla přepisu, bloků, marginálií, errat
a stahování skenu platí dál), `kniha.yaml`, zprávy překladatelů svých stran `zdroje/kontrola/preklad-*.md`,
oddíl „Sjednocení“ níže a přehled glosáře `python -I nastroje/glosar_io.py knihy/smythe-1595`.
Stahuj jen potřebné a dočasné obrázky po použití maž (jen ve své podsložce scratchpadu
`C:\Users\houfe\AppData\Local\Temp\claude\s\221499830651\scratchpad\sm-R<dávka>`).

## Sjednocení napříč knihou (závazné)
Platí terminologie z `kniha.yaml` a oddílu „Sjednocení“ v `knihy/smythe-1590/zdroje/ZADANI_REVIZE.md`; navíc:
- **Glosář byl po překladu doplněn:** nová hesla **polokopiník** (demilaunce, dimilaunces …) a **oddělení**
  (compertiment); **píka** (pique, piques, Pike) je nyní oddělena od **pikenýra** (piquer, piquers …) – dřív
  „piques“ vedlo na pikenýra, proto překladatelé u píky `{}` nepsali: doplň `{piques}` / `{pique}` u zbraně,
  `{piquers}` u vojáků. **Bubeník** (drommer, drummer) je oddělen od **bubnu** (drum). Doplněny tvary paces
  (krok), nové heslo **standarta** (Standard – už nevede na prapor), skirmishing (šarvátka), phifers (pištec), Reistres (rejtar), Sergeantes Maiors. Kde termín glosáře v `cs`
  nemá odkaz, doplň ho (první výskyt na stránce, tvar přesně podle `de`).
- **compertiment = oddělení** (s `{}`), NIKDY „oddíl“ – **troupe = oddíl**.
- **Sergeant Maior** = nejvyšší šikovatel; **Lord Marshall** = polní maršálek, **Lord high Marshall** = nejvyšší polní maršálek (ne „vrchní maršálek“);
  **maister of the Campe** = tábormistr (jiný důstojník než maršálek, bez `{}`); **Lord Lieutenant Generall** =
  generálporučík (bez „lord“; u Smytha vrchní velitel pod panovníkem – vysvětli v poznámce jednou v dávce);
  **Coronell** = plukovník; **Captaine** = kapitán; **Chieftaine** = velitel (bez `{}`).
- **rankes / files** = řady / zástupy; **squadron** = šik; **battell** = šik / voj podle smyslu; **Vauntgarde,
  battell, Rereward** = předvoj, hlavní voj, zadní voj.
- **score** = dvacet: „10. score paces“ → „deset dvacítek kroků (200 kroků)“ – číslo z tisku zachovej a přepočet
  dej do závorky nebo poznámky, jednotně v celé dávce.
- **common wealth** = stát (ne „obec“); **Prince** = panovník (u konkrétních knížat kníže); **Militia** =
  vojenské zřízení / vojenství podle smyslu.
- **Povely** česky v uvozovkách, anglické znění zůstává v `de`.
- **Errata:** v `de` zůstává znění tisku (v exempláři 1595 bývá oprava vepsaná rukou – smíš zmínit), na stránce
  poznámka „Errata opravují …“, překlad smí sledovat opravu. Ověř, že poznámky jsou na správné straně (errata
  počítají řádky tištěné strany) a doplň chybějící (`tcp/0035.txt`, strana `errata`).
- **Tiskové chyby** v `de` ponech a vysvětli stručně v poznámce; potichu neopravuj.
- **Návaznost na hranicích dávek** (`pokracovani: true`, rozdělená slova, věta přes stranu) ověř se sousední stranou;
  konec předchozí strany a začátek tvé musí dávat souvislou větu v `de` i `cs`.

## Postup
1. Pro každou stranu: porovnej `de` se skenem (namátkově celé odstavce, vždy marginálie, jména a čísla, začátek
   a konec strany), `cs` s `de` větu po větě (vynechávky, posuny smyslu, zápor, podmět, **čísla řad, zástupů,
   mužů a vzdáleností**), oprav terminologii, uhlaď češtinu (přirozený slovosled, žádné anglicismy, dlouhá souvětí
   rozděl), zkontroluj poznámky (věcná správnost – data, osoby, bitvy; stručnost) a značky `[^n]`.
2. `{Termín}` jen u tvarů, které glosář zná, při prvním výskytu na stránce, tvar přesně podle `de`. Neznámé
   termíny bez `{}` a návrh hesla do zprávy. Glosář needituj.
3. Na konci nastav `stav: zkontrolovano` (`overeno_clovekem` zůstává `false`).
4. `python -I nastroje/over_strany.py knihy/smythe-1595 <id …> --prisne` (s `PYTHONIOENCODING=utf-8`) – 0 chyb;
   `python -I nastroje/over_glosar_odkazy.py knihy/smythe-1595` – 0 nefunkčních.
5. Zpráva `knihy/smythe-1595/zdroje/kontrola/revize-<dávka>.md`: přehled oprav (typ a počet), **sporná místa
   k rozhodnutí člověkem** (EN + CS + důvod), nejistá čtení, návrhy hesel. Do odpovědi shrnutí do 10 řádků.

Edituj jen strany své dávky; sousední strany jen čti. Ukládej stranu po straně.
