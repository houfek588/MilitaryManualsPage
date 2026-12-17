# Zadání revize – Humfrey Barwick, A Breefe Discourse (Londýn, asi 1594)

Projekt `C:\Projects\RT\MilitaryManuals` (Python `python -I`, `sys.stdout.reconfigure(encoding='utf-8')`, UTF-8).
Kniha `knihy/barwick-1594`. Všechny strany jsou přeložené (`stav: prelozeno`). Tvým úkolem je odborná korektura
své dávky: věrnost originálu, plynulost češtiny, terminologie, přepis `de` proti skenu, poznámky a obrázky.

Nejdřív přečti: `knihy/barwick-1594/zdroje/ZADANI_AGENTUM.md` (pravidla přepisu, bloků, marginálií, obrázků
a stahování skenu platí dál), `kniha.yaml`, zprávu překladatele své dávky `zdroje/kontrola/preklad-<dávka>.md`,
oddíl „Sjednocení“ níže a přehled glosáře `python -I nastroje/glosar_io.py knihy/barwick-1594`.
**Disk C: je skoro plný** – stahuj jen potřebné a dočasné obrázky po použití maž (jen ve své podsložce scratchpadu).

## Sjednocení napříč knihou (závazné)
Platí terminologie z `kniha.yaml` a oddílu „Sjednocení“ v `knihy/smythe-1590/zdroje/ZADANI_REVIZE.md`; navíc:
- **Glosář byl po překladu doplněn** o Barwickovy tvary (Lieftenaunt, Sargeants maiors, Corporalles of the fielde,
  Partesant, tuch boxe, skowring sticke, pointe blancke, Gouernor, Larum, Fawcon, Fauconit, Hagbuts a crooke,
  Hargolet, Poldrands, Gantlet, coller, Taises, Iacks of maile, Surgion, Uambrases, Lance-knights, feelde peeces,
  Laborers, Battelyons, Launcer, Alfere, Casemat, Rearegard, caualrie, Cannonere, myners, Galliasses, Slaugh swordes,
  Organpipes, mace, Speare, Musketter, Cros-bowe, Battell Axes, Harquebuzies …) a nová hesla: lukostřelba (Archery),
  šalíř (Sallet), půlhákovnice (halfe Hake), zákopmistr (trench maister), předjezdec (vantcarreres, vauntcurrors),
  robinet, base (komorové dělko), zápalný otvor (touch hole), zápalná jehla (priming iron), plackart (placket),
  křesadlový zámek (snaphance), čelenka a náprsník koňské zbroje (chieffront, petron). Kde termín glosáře v `cs`
  nemá odkaz, doplň ho (první výskyt na stránce, tvar přesně podle `de`).
- **Cannon** = kanon (ne kartoun); **Petronel** = petrinál, **Petronelliers** = jezdci s petrinály (bez `{}`).
- **Launce**: jako zbraň = kopí (bez `{}`, nebo `{Speare}` u Speare), jako jezdec = kopiník `{Launce}`.
- **insconce / insconcing** = šancovat, šancování (bez `{}`); **Sconce** = šance.
- **Captaine** = kapitán; velcí vojevůdci dějin = vojevůdce (bez `{}`); **Chieftaine** = velitel (bez `{}`).
- **Zkratka y s nadepsaným písmenem** (TCP „ye“, „y•“, „yt“): v `de` VŽDY rozepsat podle smyslu – yͤ → the,
  yͭ → that. Zájmeno „ye“ (= vy) zůstává; rozhodni podle skenu (nadepsané e) a smyslu.
- **Velké U jako souhláska** (před samohláskou: TCP „Uauntgarde“, „Uambrases“, „Uiolence“, „Uicount“) – v černém
  písmu je to V: piš Vauntgarde, Vambrases, Violence, Vicount. Samohláskové U (Under, Upon) zůstává; malé u/v
  podle tisku.
- **Errata** (035r): fol. 2, ř. 6 → 40; fol. 5, ř. 32 → „mine owne knowledge“; „lieftenants“ → leutenants
  na různých místech; fol. 16 v, ř. 9 → „Harbebuziers or archers be most readiest“. `de` zůstává podle tisku,
  na stránce poznámka „Errata opravují …“, překlad smí sledovat opravu. Ověř, že poznámky jsou na správné straně
  (pozor: tištěné číslo „2“ je chybně na 1 v i na 2 r – rozhodni podle řádku 6, kde je číslo, které se má číst 40),
  a doplň chybějící (dávka C: 016v; dávka A: fol. 2).
- **Oslovení:** „your Lordship / your Honour“ = Vaše Milosti; Barwick píše v 1. osobě – zachovej ji.
- **Nadpisy** podle `ZADANI_AGENTUM.md`; rozpravy „The second discourse“ … „The 18. Discourse“ = úroveň 2.
- **Návaznost na hranicích dávek** (`pokracovani: true`, rozdělená slova, věta přes stranu) ověř se sousední stranou.

## Postup
1. Pro každou stranu: porovnej `de` se skenem (namátkově celé odstavce, vždy marginálie, jména a čísla, začátek
   a konec strany), `cs` s `de` větu po větě (vynechávky, posuny smyslu, zápor, podmět, čísla), oprav terminologii,
   uhlaď češtinu (přirozený slovosled, žádné anglicismy, dlouhá Barwickova souvětí rozděl, hovorový tón zachovej),
   zkontroluj poznámky (věcná správnost – data, osoby, bitvy; stručnost) a značky `[^n]`.
2. `{Termín}` jen u tvarů, které glosář zná, při prvním výskytu na stránce, tvar přesně podle `de`. Neznámé
   termíny bez `{}` a návrh hesla do zprávy. Glosář needituj.
3. Na konci nastav `stav: zkontrolovano` (`overeno_clovekem` zůstává `false`).
4. `python -I nastroje/over_strany.py knihy/barwick-1594 <id …> --prisne` (s `PYTHONIOENCODING=utf-8`) – 0 chyb;
   `python -I nastroje/over_glosar_odkazy.py knihy/barwick-1594` – 0 nefunkčních.
5. Zpráva `knihy/barwick-1594/zdroje/kontrola/revize-<dávka>.md`: přehled oprav (typ a počet), **sporná místa
   k rozhodnutí člověkem** (EN + CS + důvod), nejistá čtení, návrhy hesel. Do odpovědi shrnutí do 10 řádků.

Edituj jen strany a obrázky své dávky; sousední strany jen čti. Ukládej stranu po straně.
