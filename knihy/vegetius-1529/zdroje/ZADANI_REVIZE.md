# Zadání revize – Vegetius, Vier bücher der Ritterschafft (Augsburg 1529)

Projekt `C:\Projects\RT\MilitaryManuals` (Python `python -I`, `sys.stdout.reconfigure(encoding='utf-8')`, UTF-8).
Kniha `knihy/vegetius-1529`. Strany jsou přeložené (`stav: prelozeno`). Tvým úkolem je odborná korektura své
dávky: věrnost originálu, plynulost češtiny, terminologie, přepis `de` proti skenu, poznámky a popisy dřevořezů.

Nejdřív přečti: `knihy/vegetius-1529/zdroje/ZADANI_AGENTUM.md` (pravidla přepisu, bloků, dřevořezů a stahování
skenu platí dál), `kniha.yaml`, `glosar.yaml`, zprávy překladatelů svých stran `zdroje/kontrola/preklad-<dávka>.md`,
oddíl „Sjednocení“ níže a přehled glosáře `python -I nastroje/glosar_io.py knihy/vegetius-1529`.
**Disk C: je skoro plný** – stahuj jen potřebné a dočasné obrázky po použití maž (jen ve své podsložce scratchpadu).

## Sjednocení napříč knihou (závazné)
- **Glosář byl po překladu doplněn** (knižní vrstva `glosar.yaml` a nová hesla obléhací věž, železný ježek, vrhací
  oštěp, liburna, kosovůz, cvičný kůl). Kde termín glosáře v `cs` nemá odkaz, doplň ho (první výskyt na stránce,
  tvar přesně podle `de`); odkazy na tvary, které vedou na nevhodné heslo, odstraň.
- **Ritter** = voják `{Ritter}` (lat. miles); kde latina má *equites*, = jezdec (bez `{}`); ve výčtu stavů
  (Fürst, Graf, Herr, Ritter, Knecht – přídavek) = rytíř (bez `{}`). **Ritterschafft** = vojenství / vojsko.
- **Zeug** = vojsko `{Zeug}` (exercitus) – glosář ho teď vede na „vojsko“; **spitz / spitze** = šik `{spitz}`
  (acies), ne špice. **Wagenburg** = ležení `{Wagenburg}` (castra).
- **Gerüst / Machinament** = stroj (bez `{}`); **Bolwerck** v knize IV (kap. 22, 29, 44) = vrhací stroj (tormenta),
  bez `{}`, jinde podle smyslu bašta / opevnění; **Armbrost** = kuše `{Armbrost}`, kde jde o balistu, poznámka;
  **Widder** = beran `{Widder}` (odkaz vede na heslo beranidlo); **Ziechthurn** = obléhací věž; **Antreyber,
  schnecke** (vinea, musculus, testudo) = stříška, příp. „želva“ s poznámkou – bez `{}`; **Füßeysen** = železný
  ježek; **schießlantze** = vrhací oštěp; **Tyrones / die jungen Ritter** = nováčci `{Tyrones}`.
- **Hodnosti:** Hauptmann = velitel (dux), u setniny hejtman; Fürst ve smyslu dux = vojevůdce; Vogt (praefectus)
  = fojt s poznámkou jednou v dávce; Marschalck = maršálek (bez `{}`); Rittermayster = velitel vojska (magister
  militum), ne rytmistr; Tribun, Centurio = tribun, setník.
- **Tiskové chyby** (*mit* místo *nit*, chybná čísla kapitol, Comelius …) zůstávají v `de`, překlad podle smyslu,
  poznámka u prvního výskytu na stránce stručně. **Odchylky od latiny**: překládá se němčina, latina v poznámce.
- **Dřevořezy:** zkontroluj popis proti výřezu `knihy/vegetius-1529/obrazky/drevorez-<sken>.jpg` (Read) – nic
  nepřidávat, co na obrázku není; nejisté určení výslovně jako nejisté; přiřazení ke kapitole jen podložené textem.
  Dřevořezy vytištěné napříč listem jsou ve výřezu ponechané tak, jak jsou v tisku – v popisu to uveď jednou větou.
  Výřez je špatně ohraničený (uříznutý, s textem) → napiš do zprávy, neopravuj.
- **Strany `095r`–`100v` nejsou přeložené** (návody na výrobu prachu) – nesahej na ně, nepřekládej je a nedoplňuj.
- **Návaznost na hranicích dávek** (`pokracovani: true`, rozdělená slova, věta přes stranu) ověř se sousední stranou.

## Postup
1. Pro každou textovou stranu: porovnej `de` se skenem (namátkově celé odstavce, vždy nadpisy, jména a čísla,
   začátek a konec strany, pořadí sloupců), `cs` s `de` větu po větě (vynechávky, posuny smyslu, zápor, podmět,
   čísla), oprav terminologii, uhlaď češtinu (přirozený slovosled, dlouhá souvětí rozděl), zkontroluj poznámky
   (věcná správnost – antické osoby a události, odkazy na latinu; stručnost) a značky `[^n]`.
2. `{Termín}` jen u tvarů, které glosář zná, při prvním výskytu na stránce, tvar přesně podle `de`. Neznámé
   termíny bez `{}` a návrh hesla do zprávy. Glosář needituj.
3. Na konci nastav `stav: zkontrolovano` (`overeno_clovekem` zůstává `false`).
4. `python -I nastroje/over_strany.py knihy/vegetius-1529 <id …> --prisne` (s `PYTHONIOENCODING=utf-8`) – 0 chyb;
   `python -I nastroje/over_glosar_odkazy.py knihy/vegetius-1529` – 0 nefunkčních.
5. Zpráva `knihy/vegetius-1529/zdroje/kontrola/revize-<dávka>.md`: přehled oprav (typ a počet), **sporná místa
   k rozhodnutí člověkem** (DE + CS + důvod), nejistá čtení, návrhy hesel, vady výřezů. Do odpovědi shrnutí do 10 řádků.

Edituj jen strany své dávky; sousední strany jen čti. Ukládej stranu po straně.
