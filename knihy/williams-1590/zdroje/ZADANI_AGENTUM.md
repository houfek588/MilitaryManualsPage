# Společné zadání pro agenty – Sir Roger Williams, A Briefe discourse of Warre (Londýn 1590)

Kniha `knihy/williams-1590`. Nejdřív přečti `PRAVIDLA_PREKLADU.md`, `PROFIL_OBORU.md` § 2, `kniha.yaml`
(`poznamky_k_prekladu`), přehled glosáře `python -I nastroje/glosar_io.py knihy/williams-1590` a vzorové strany
`strany/venovani-1.yaml`, `venovani-2.yaml` a `001.yaml`. Originál je ANGLICKY; pole `de` = anglický text (historický
název pole), `{Termín}` v `cs` = anglický tvar z `de`. Terminologickým vzorem jsou `knihy/barwick-1594`
a `knihy/smythe-1590` – autoři spolu vedou spor o tytéž zbraně.

## Předloha: dvě vydání, platí sken
- **Závazný je sken prvního vydání** (STC 25732.5, 62 stran). Dobře čitelná antikva, strana má asi 32 řádků.
- `zdroje/tcp/NNNN.txt` (NNNN = sken na 4 číslice) je ruční přepis **druhého** vydání z téhož roku, rozdělený podle
  stran prvního. Je to jen předloha k opravování: liší se skoro v každém řádku pravopisem (bee/be, ie/y, Colonell/
  Colonel, 10./ten, &/and, velká písmena), interpunkcí a místy i slovem. **Každý řádek proto porovnej se skenem
  a `de` uprav podle skenu.** Hranice odstavců také určuje sken (odsazený první řádek).
- Kde se vydání liší významem (jiné slovo, číslo, jméno, vynechaná věta), platí sken a rozdíl uveď v poznámce
  „Druhé vydání má …“. Zjevnou tiskovou chybu prvního vydání nech v `de` a vysvětli poznámkou; druhé vydání často
  ukazuje správné znění. Rozdíly jen v pravopisu nikam nepiš.
- **Převod:** strana N = sken N + 7; věnování sken 2–3, předmluva `ctenari-1`–`3` = sken 4–6. Pole `id`, `list`,
  `strana`, `sken` neměň.
- **Sken ke stažení** (hlavní exemplář):
  `https://iiif.archive.org/iiif/bim_early-english-books-1475-1640_a-briefe-discourse-of-wa_williams-sir-roger_1590_1%24<sken>/full/1500,/0/default.jpg`
- **Druhý exemplář téže sazby**, obvykle ostřejší (snímek = sken + 2):
  `https://iiif.archive.org/iiif/bim_early-english-books-1475-1640_a-briefe-discourse-of-wa_williams-sir-roger_1590%24<sken+2>/full/1500,/0/default.jpg`
  Výřez: místo `full` napiš `pct:x,y,š,v`. Pro čtení řež stranu na 2–3 pruhy s překryvem.
- OCR archivu je nepoužitelné.

## Přepis `de`
- Pravopis tisku (u/v, i/j, koncová -e, doo, bee, hee, wee, velká písmena), VV/vv → w, ſ → s. Vlnovku rozepiš
  (takẽ → taken, coũterscarfe → counterscarfe, thẽ → them/then podle smyslu). & ponech. Kurzívu neznač.
- Čísla přesně jako v tisku: „7000.“, „10.“, „3.“, „xj.“ – tečka za číslem zůstává.
- Iniciálu spoj se slovem („THe“ → „The“). Vynech číslo strany, živé záhlaví, signaturu a kustodu.
- Slovo rozdělené přes hranici stran patří celé na stranu, kde končí. Pokračující odstavec má `pokracovani: true`.
- Nejednotné psaní jmen (D'alua, D' alua, Parma, Lodowicke) nech podle tisku.

## Struktura
- Úroveň 1 = titul, věnování, předmluva „To all men of warre in generall.“, úvodní věta na str. 1. Úroveň 2 = kurzivní
  mezititulky („How that all Conquests …“, „The difference betwixt …“, „To prooue Musketiers …“). Jiné nadpisy ani
  marginálie kniha nemá. Drobné dřevořezové ozdoby se nevyřezávají.
- „FINIS.“ je samostatný odstavec (cs „Konec.“).

## Překlad
- Věrný a přirozený, plynulost „středně“. Williams píše jako voják: úsečně, v 1. osobě, s vlastními zážitky a často
  s neurovnanou větou (podmět se mění uprostřed věty, sloveso chybí). Souvětí smíš rozdělit, osobní a věcný tón zachovej;
  co musíš doplnit pro smysl, dej do `[hranatých závorek]`.
- „they“ v oddílech o vojsku bývají Španělé, „we“ Angličané; kde by čtenář tápal, doplň podmět v `[]`.
- Falešní přátelé: *lightly / lightlie* = obvykle, zpravidla; *presently* = ihned; *troth* = pravda;
  *let* = překážka/bránit; *without* = mimo, vně i bez; *policie* = lest, důvtip nebo státní správa; *second* =
  podpořit; *quarter* = ubytování vojska, úsek; *straight / streight* = soutěska, úzký průchod; *entertain* =
  vzít do služby; *conduct* = velení; *execution* = provedení, zásah; *murther* = zabíjet; *expert* = zkušený;
  *better cheape* = levněji; *strangers* = cizinci; *champion ground* = rovina, otevřené pole; *score* = dvacet
  [kroků] (30. score = 600 kroků); *discourse of* = pojednávat; *conference* = porada.
- Čísla v `cs` arabsky, tisíce s mezerou (10 000).
- Cizí citáty (španělské, latinské) nech v originále v kurzivě a přelož v `[]` nebo v poznámce.

## Terminologie této knihy
- *Chiefe* = velitel; *great Captaine* o vojevůdcích = vojevůdce (bez `{}`), jinak *Captaine* = kapitán.
- *Master of the Campe / M. del Campo* = maestre de campo (velitel španělského tercia); *Tertia* = tercio;
  *(high) Marshall* = polní maršálek; *Colonell / Coronell* = plukovník; *Quarter master* = kvartýrmistr;
  *Serieant maior* = nejvyšší šikovatel; *Serieant* = šikovatel; *Prouost* = profous.
- *Launtier* = polokopiník (jezdec s kopím ve zbroji, angl. demilance); *men at Armes* = kyrysníci (těžká jízda s kopím a s pěti koňmi,
  ordonanční kumpanie); *Hargulatier* = argoletýr; *Pistoler* = pistolník; *Curaces on horseback* = jezdci v kyrysech;
  *Light horsemen* = lehká jízda / lehcí jezdci; *Speare men / Northerne Speares* = kopiníci (severní), lehcí jezdci
  z pohraničí (vysvětli jednou poznámkou). *Cornet* = kornet (jízdní jednotka i její praporec), *Guydon* = guidon.
- *company / band* = setnina, *Regiment* = pluk, *troupe* = oddíl, *squadron* = šik, *battaile* = bitva, hlavní voj nebo
  šik podle smyslu; *Ensigne* = prapor, praporečník nebo praporec (jednotka) podle smyslu.
- *shot* = střelci (nebo výstřel, střela); *Musket* = mušketa; *Caliuer* = kalivr; *Hargabushe / Hargubuse* = arkebuza;
  *Petronel* = petrinál; *Bow men* = lučištníci; *Holbert* = halapartna; *Bill* = sudlice; *Target / Targetter* =
  štít / štítonoš; *curtilace* = tesák; *Curaces* = kyrys; *Corslet* = půlzbroj; *of the proofe* = odolný proti střele.
- *Vantagers / aduantagers* = vojáci s přídavkem k žoldu (špan. aventajados); *aduenturers* = dobrovolníci bez žoldu;
  *cassed / cashed* = propuštěný ze stavu, rozpuštěný.
- *Rampier* = val; *Bulwarke* = bašta; *Curten* = kurtina; *Counterscarfe* = kontreskarpa; *Casamat* = kasemata;
  *Caualere* = kavalír (vyvýšené dělostřelecké postavení); *flanke* = bok bašty / krýt z boku; *ponton* = ponton;
  *batterie* = baterie nebo ostřelování; *breach* = průlom; *trench* = zákop; *sallie* = výpad; *mount* = násyp.
- `{Termín}` jen u hesel glosáře, tvar přesně podle `de`, při prvním výskytu na straně. Chybějící tvar nebo heslo
  navrhni ve zprávě; glosář needituj.

## Poznámky
Stručné a jen tam, kde pomohou: osoby, bitvy a obléhání (datum, kdo s kým), dobové reálie, sporná místa a významové
rozdíly vydání. Williams píše o dění let 1567–1589, které často sám zažil; datum nebo ztotožnění osoby, kterým si
nejsi jistý, označ „snad“ nebo „patrně“ a uveď ve zprávě. Fakt si nevymýšlej.
Souvislost se Smythem nebo Barwickem smíš zmínit, jen když konkrétní místo najdeš ve stranách těch knih; odkaz
do jiné knihy piš textem (autor, rok, list), ne `[[…]]`. Poznámky s „: “ piš jako blok `|-`.

## Výstup
- Překladatel nastaví `stav: prelozeno`, revizor `zkontrolovano`; `overeno_clovekem` zůstává `false`.
- Pomocné soubory jen ve vlastní podsložce scratchpadu. Ukládej stranu po straně. Cizí strany jen čti. Necommituj.
- Na konci `python -I nastroje/over_strany.py knihy/williams-1590 <id …> --prisne` (0 chyb) a
  `python -I nastroje/over_glosar_odkazy.py knihy/williams-1590` (ve tvé dávce 0 nefunkčních).
- Zpráva `zdroje/kontrola/<preklad|revize>-<dávka>.md`: významové rozdíly obou vydání, nejistá čtení, sporná místa
  (EN + CS + důvod), nejistá fakta v poznámkách, návrhy hesel a tvarů (id, cs, anglické tvary, kategorie, pozn).

| Dávka | Strany | Obsah |
|---|---|---|
| A | ctenari-1–3, 002–014 | předmluva; velitel a zkušení vojáci; de la Noue; španělská armáda, její rozdělení |
| B | 015–030 | důstojníci, jízda a pěchota, pochod, obléhání, útoky, politika Španělů; kopiníci × kyrysníci |
| C | 031–046 | argoletýři, pistolníci, mušketa, píka, krátké zbraně, lučištníci |
| D | 047–062 | lučištníci, opevnění a vodní příkop, obrana Sluis |
