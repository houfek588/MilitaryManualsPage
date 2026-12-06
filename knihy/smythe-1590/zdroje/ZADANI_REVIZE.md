# Zadání revize – Sir John Smythe, Certain Discourses (Londýn 1590)

Projekt `C:\Projects\RT\MilitaryManuals` (Python `python -I`, `sys.stdout.reconfigure(encoding='utf-8')`, UTF-8).
Kniha `knihy/smythe-1590`. Všechny strany jsou přeložené (`stav: prelozeno`). Tvým úkolem je odborná korektura
své dávky: věrnost originálu, plynulost češtiny, terminologie, přepis `de` proti skenu, poznámky a obrázky.

Nejdřív přečti: `knihy/smythe-1590/zdroje/ZADANI_AGENTUM.md` (pravidla přepisu, bloků, marginálií a obrázků
platí dál), `kniha.yaml`, zprávu překladatele své dávky `zdroje/kontrola/preklad-<dávka>.md`, oddíl
„Sjednocení“ níže a přehled glosáře `python -I nastroje/glosar_io.py knihy/smythe-1590`.

**Sken:** `https://iiif.archive.org/iiif/bim_early-english-books-1641-1700_certain-discourses-c_smythe-sir-john_1590%24<sken>/full/1600,/0/default.jpg`;
při chybě 503 `https://archive.org/download/bim_early-english-books-1641-1700_certain-discourses-c_smythe-sir-john_1590/page/n<sken>_w1600.jpg`
(detail `_w4000`). **Disk C: je skoro plný** – stahuj jen to, co potřebuješ, a dočasné obrázky po použití mazej
(jen ve své podsložce scratchpadu).

## Sjednocení napříč knihou (závazné)
Platí terminologie z `ZADANI_AGENTUM.md` a `kniha.yaml`; navíc a přednostně:
- **Glosář byl po překladu doplněn** (nová hesla generálporučík, mrtvé platy, kalivrník, rejtar, rapír, šosy,
  válečná sekera, janičár, brigantina, petrinál, svazek šípů, karabiník, šipka, kozí noha, tětiva a mnoho
  Smythových tvarů: Centinell, Sergeants Maiors, bodies of watches, collar, hearse, volee, Long Bowe, Sconse,
  Crossebowe …). Nefunkční `{…}` jsem odstranil – kde termín glosáře v `cs` nemá odkaz, doplň ho (první výskyt na
  stránce, tvar přesně podle `de`).
- **Captaine** = kapitán (hodnost). Kde jde o velké vojevůdce dějin („great Captaines“, Jozue, Alexandr, antičtí
  a orientální velitelé), = **vojevůdce**, bez `{}`. **Chieftaine** = velitel, bez `{}`.
- **Lieutenant generall** = generálporučík `{…}`; **Maestro(s) de Campo** = plukovník (velitel tercia; poznámka
  jednou v dávce), odkaz vede na plukovník; Campe-maister = polní maršálek.
- **Caliuer** = kalivr, **Caliuerer** = kalivrník; **Reister / Rutter** = rejtar; **Pistolettier** = pistolník;
  **Carabins** = karabiníci; **Argolettiers** = argoletýři; **Stradiots** = stradioti; **Crossebowe / Crossebower**
  = kuše / kušiník; **quarrell** = šipka; **gafle** = kozí noha.
- **flaske** = prachovnice (na hlavní nálož), **touchboxe** = prachovnička (na zápalný prach) – obojí odkazuje na
  heslo prachovnička; **touchpowder** = zápalný prach; **serpentine** = kohout; **scouring sticke** = nabiják;
  **rest / forke** = vidlice; **cartage** = prachová patrona; **Cannons** u ručnic = hlaveň (bez `{}`).
- **hearse** = široký šik (jako u Barreta); **volee** = salva; **battle / battaile** jako část vojska (Vaward,
  Battle, Rereward) = hlavní voj, jako útvar = šik, jako boj = bitva; **Milicia** = vojenské zřízení (nebo vojsko),
  bez `{}`; **dead payes** = mrtvé platy; **great Ordinance** = dělostřelectvo / děla.
- **Zbroj** podle glosáře: předloketnice, stehenice, náramenice, plátové rukavice, šosy, holenice, nákrčník, kyrys.
- **Oslovení:** „your Lordships“ = Vaše Milosti; Smythe mluví v 1. osobě – zachovej ji.
- **Errata:** v položce „X, for Y“ je X chybné znění tisku a Y správné („má být *Y* místo *X*“). `de` zůstává podle
  tisku; na stránce poznámka „Errata opravují …“, překlad smí sledovat opravu. Ověř, že poznámky errat jsou na
  správné straně (proeme list N = `u0NN`, v textu fol. N = `0NN`, „pag. 1“ = recto, „pag. 2“ = verso).
- **Rukopisné přípisky čtenáře** nejsou v `de`; v poznámkách jen čitelné a věcné, stručně. Slova tisku zakrytá
  inkoustem: čtení z výřezu `_w4000`, nejisté v `[…]` nebo s poznámkou.
- **Nadpisy:** Proeme začíná nadpisem úrovně 1 „SIR IOHN SMYTHE his Proëme Dedicatorie …“, oslovení „Right
  Honorable and most noble Lordes:“ je odstavec; úroveň 1 dále seznam autorů, errata a titul rozprav na 001r;
  úroveň 2 jen podnadpisy errat a mezititulky na 045v („A briefe comparison …“) a 047v („An exhortation …“).
- **Návaznost na hranicích dávek** (`pokracovani: true`, rozdělená slova) ověř i se sousední stranou.

## Postup
1. Pro každou stranu: porovnej `de` se skenem (namátkově celé odstavce, vždy marginálie, jména a čísla), `cs`
   s `de` větu po větě (vynechávky, posuny smyslu, zápor, podmět, čísla), oprav terminologii podle výše
   uvedeného, uhlaď češtinu (přirozený slovosled, žádné anglicismy, dlouhá Smythova souvětí rozděl), zkontroluj
   poznámky (věcná správnost – data, osoby, bitvy; stručnost) a značky `[^n]`.
2. `{Termín}` jen u tvarů, které glosář zná, při prvním výskytu na stránce, tvar přesně podle `de`. Neznámé
   termíny bez `{}` a návrh hesla do zprávy. Glosář needituj.
3. Na konci nastav `stav: zkontrolovano` (`overeno_clovekem` zůstává `false`).
4. `python -I nastroje/over_strany.py knihy/smythe-1590 <id …> --prisne` – 0 chyb.
5. Zpráva `knihy/smythe-1590/zdroje/kontrola/revize-<dávka>.md`: přehled oprav (typ a počet), **sporná místa
   k rozhodnutí člověkem** (EN + CS + důvod), nejistá čtení, návrhy hesel. Do odpovědi shrnutí do 10 řádků.

Edituj jen strany a obrázky své dávky; sousední strany jen čti. Ukládej stranu po straně.
