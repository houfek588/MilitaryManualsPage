# Společné zadání pro agenty – Sir John Smythe, Certain Discourses (Londýn 1590)

Projekt: `C:\Projects\RT\MilitaryManuals` (Windows; Python spouštěj `python -I`, v Pythonu nastav
`sys.stdout.reconfigure(encoding='utf-8')`; soubory zapisuj v UTF-8). Kniha: `knihy/smythe-1590`.
Nejdřív přečti: `PRAVIDLA_PREKLADU.md`, `knihy/smythe-1590/kniha.yaml` (hlavně `poznamky_k_prekladu` – zdroj,
struktura, marginálie, terminologie) a přehled glosáře `python -I nastroje/glosar_io.py knihy/smythe-1590`.

## ORIGINÁL JE ANGLICKY
Pole **`de` obsahuje anglický text** (název pole je historický, znamená „originál“), `{Termín}` v `cs` je anglický
tvar z tisku. Německá pravidla OCR (§ 2) a německá výchozí terminologie (§ 3) neplatí – platí terminologie
z `kniha.yaml`. Vzorem je anglická kniha `knihy/barret-1598` (o 8 let mladší, stejné prostředí anglických
válečníků v Nizozemí): smíš se podívat, jak tam vypadají strany, marginálie a poznámky, a drž se jejích termínů.

## Strany a sken
- Strany jsou kostry (`stav: chybi_original`, `bloky: []`). Pole `id`, `list`, `strana`, `sken` neměň.
  `titul` (sken 0); Proeme `u001r` … `u016v` (list [N] r = sken 2N); `u017r` seznam autorů (sken 34), `u017v`
  errata (sken 35); rozpravy `001r` … `050v` (list N r = sken 2N + 34). Sken stránky najdeš v poli `sken`.
- **Sken je hlavní zdroj.** PDF v `raw/` je příliš velké pro Read – používej IIIF (snímky mají 7449 × 11088 px,
  VŽDY žádej zmenšenou šířku):
  `curl -sL -o <tvoje-podsložka-scratchpadu>/sNNN.jpg "https://iiif.archive.org/iiif/bim_early-english-books-1641-1700_certain-discourses-c_smythe-sir-john_1590%24<sken>/full/1600,/0/default.jpg"`
  a otevři ho Readem. Na detail (marginálie, drobná kurziva) stáhni výřez: `…%24<sken>/<x>,<y>,<w>,<h>/1400,/0/default.jpg`
  (x, y, w, h v pixelech plného rozlišení; při náhledu šířky 1600 je měřítko ≈ 4,66). Když IIIF vrací 503,
  použij `https://archive.org/download/bim_early-english-books-1641-1700_certain-discourses-c_smythe-sir-john_1590/page/n<sken>_w1600.jpg`
  (detail `_w4000`). Je to mikrofilm – sazba je místy slabá nebo rozmazaná; co nejde přečíst, označ `[…]`
  a uveď ve zprávě.
- **Disk C: je skoro plný** – stahuj jen to, co potřebuješ, a dočasné obrázky po použití mazej (jen ve své
  podsložce scratchpadu). Nespouštěj `pdftoppm` na celé PDF.
- OCR `knihy/smythe-1590/zdroje/ocr_ia/NNNN.txt` (NNNN = sken na 4 číslice) je slabé, vkládá marginálie doprostřed
  řádků a komolí slova – **text přepisuj ze skenu**, OCR jen kontroluj.
- Přepis: pravopis tisku (u/v, i/j podle tisku: vse, haue, iudgement, Caliuer; koncová -e; velká písmena podle
  tisku; Smythe píše „-lie“: verie, chieflie), VV/vv → w, ſ → s, zkratky rozepiš (tilda nad samohláskou → n/m,
  þe → the, & ponech). Kurzívu v `de` neznač. Vynech živé záhlaví („Sir Iohn Smythe, Knight, / to the Nobilitie
  of England.“; „Certen Discourses, written / by Sir Iohn Smythe, Knight.“), číslo listu, signatury (B 3) a kustody.
  Slovo rozdělené přes hranici stran patří celé na stranu, kde končí. Iniciálu doplň do slova.
- **Rukopisné přípisky** (inkoust čtenáře na okraji, podtržení, škrty a připsaná čísla v seznamu autorů) do `de`
  nepatří. Pokud je přípiska čitelná a věcná, smíš ji uvést v poznámce „Rukopisná přípiska čtenáře: *znění* –
  překlad“ (se značkou `[^n]` u místa); nečitelné vynech.

## Bloky
- **Odstavce** podle tisku (nový odstavec = odsazený řádek). Odstavec přes hranici stran: na další straně
  `pokracovani: true`. Velmi dlouhý odstavec tisku smíš v `cs` nechat jako jeden blok – nerozděluj bloky jinak než
  tisk.
- **Nadpisy** (nevymýšlej další): úroveň 1 = titulní list, oslovení Proeme („To the Right Honorable and most noble
  Lordes“), „Authorum nomina …“, „Faults escaped in the Printing …“, titul rozprav na fol. 1 r („Certen Discourses
  concerning the formes and effects …“, i s podtitulem jako jeden nadpis + případně odstavec); úroveň 2 = vytištěné
  mezititulky uvnitř rozprav (např. „A briefe comparison betwixt …“), pokud tisk nějaké má.
- **Marginálie** (tištěné kurzivní glosy na okraji, např. „No honorable nor worthie minded men …“): v `de` je
  NEPIŠ do textu. K místu, k němuž patří (řádek, u kterého na okraji stojí), dej v `cs` značku poznámky `[^n]`
  (za nejbližší slovo nebo konec věty) a do `poznamky` text `Marginálie: *<anglické znění>* – <český překlad>`
  (jako blok `|-`, protože obsahuje „: “). Číslování poznámek na stránce průběžné od 1 (marginálie i věcné
  poznámky dohromady).
- **Seznam autorů** (u017r): blok `seznam` (de = jména jak v tisku, cs = česká podoba jména, např. „Biblia
  Sacra“ → „Bible“, „Vegetius de re militari“ → „Vegetius, O vojenství“); **errata** (u017v): úvodní nadpis,
  podnadpisy „In the Proeme“ / „In the Discourse“ jako nadpis úrovně 2 a položky jako `seznam` (cs: „Fol. 3,
  str. 1, ř. 35: má být *attained* místo *retained*; v položce „X, for Y“ je X chybné znění tisku a Y správné“) a závěrečná věta jako odstavec. Opravy z errat NEPROVÁDĚJ v `de` –
  na příslušné straně je jen zmiň poznámkou („Errata opravují na …“).
- Titulní list: řádky titulu sluč do nadpisu (úroveň 1) a odstavců; tiskařský znak jako `obrazek`
  (`znak-0.jpg`, výřez z IIIF regionu, šířka nejvýš 1200 px, uložit do `knihy/smythe-1590/obrazky/`) s popisem.
  Ozdobné lišty a iniciály nevyřezávej.
- Verše nebo citáty (latinské, Bible) ponech v `de` jak jsou, v `cs` přelož a v poznámce uveď pramen, je-li znám.

## Překlad
- Věrný, čtivý (plynulost „středně“ – Smythe píše velmi dlouhá souvětí se vsuvkami; rozděl je na víc vět, ale
  zachovej jeho argumentaci, první osobu a polemický tón). Oslovení šlechty „your Lordships“ = „Vaše Milosti“.
  Vynechaný podmět nebo nutné doplnění do [hranatých závorek].
- Terminologie podle `kniha.yaml` a glosáře (`glosar/jazyky/en.yaml`); `{Termín z tisku}` **jen u termínů
  glosáře** (hodnosti, úřady, útvary, zbraně, zbroj, opevnění, ležení a stráže; ověř ve výpisu `glosar_io.py`),
  při prvním výskytu na stránce, tvar přesně podle `de` – NE u obecných slov (souldier, warre, men, people,
  enemie …). Kde glosář chybí, zvol překlad, drž ho v celé dávce a navrhni heslo do zprávy (glosář needituj).
- **Závazné sjednocení:** Captaine = kapitán; Lieutenant = poručík; Ensigne / Ancient (osoba) = praporečník,
  (korouhev) = prapor; Sergeant = šikovatel; Sergeant maior = nejvyšší šikovatel; Corporall = kaprál; Coronell /
  Colonell = plukovník; Campe-maister = polní maršálek (pokud z kontextu nevyplývá velitel pluku – pak do zprávy);
  Generall = generál; Lieutenant generall = generálporučík; Prouost Marshall = profous; Muster-maister =
  přehlídkový komisař; Pike / Pique = píka (zbraň) / pikenýr (muž), Piquer = pikenýr, armed Pike / Corslet =
  pikenýr v půlzbroji; shot = střelci; Harquebuz = arkebuza, Harquebuzier = arkebuzír; Caliuer = kalivr (lehčí
  arkebuza jednotného kalibru – vysvětli při prvním výskytu v dávce); Mosquet = mušketa, Mosquettier = mušketýr;
  Halbard = halapartna; Bill = sudlice; Long-bow / bow = dlouhý luk / luk; Archer = lučištník; arrowe = šíp,
  sheafe of arrowes = svazek šípů; Launce (jezdec) = kopiník; Stradiots = stradioti; Argolettiers = argoletýři;
  Carabins = karabiníci; men at armes = kyrysníci; light horse = lehká jízda; band / company = setnina; Regiment =
  pluk; troupe = oddíl; squadron = šik; battell / battaile = šik, jako část vojska hlavní voj, jako boj bitva;
  vaward = předvoj; rereward = zadní voj; wing = křídlo; forlorne hope = ztracený houf; file = zástup (muži za
  sebou), rank = řada (muži vedle sebe); Sentinell = hlídka; Corps du guard = hlavní stráž; Campe = ležení;
  Sconce = šance; Trench = zákop; Rampire = val; Bulwarke = bašta; Muster = přehlídka; pay = žold; dead payes =
  mrtvé platy; Prouand = proviant (Smythova kritika „nově vymyšleného proviantu“ – dávek v naturáliích místo
  žoldu); zbroj podle `kniha.yaml` (burgonet = přilba, collar = nákrčník, cuirasse = kyrys, pouldrons = náramenice,
  vambraces = předloketnice, gauntlets = plátové rukavice, tasses = šosy, cuisses = stehenice, greues = holenice).
- Čísla: v `cs` arabsky; míry: pace = krok, foote = stopa, yard = yard, score = dvacet („twelue score“ = 240
  [kroků]), mile = míle; mince: pound = libra, shilling = šilink, penie = pence.
- **Poznámky**: osoby (antičtí autoři a vojevůdci, středověcí a současní – Eduard III., Černý princ, Jindřich V.,
  Parma, Alba, Leicester, Sir John Norris, Sir Philip Sidney …), místa, bitvy a obléhání (Kresčak, Poitiers,
  Azincourt, Nizozemí, Francie), dobové reálie (spor luk × palné zbraně, Tilbury 1588, zneužívání žoldu
  a proviantu v Nizozemí), nejasná místa; tiskové chyby v `de` ponech a vysvětli. Stručně, neopakuj glosář.
- Poznámky obsahující „: “ piš v YAML jako blok `|-` (nebo v uvozovkách).
- Překladatel nastaví `stav: prelozeno`, kontrolor `stav: zkontrolovano`; `overeno_clovekem` zůstává `false`.

## Výstup
- Edituj jen strany své dávky (a obrázky `obrazky/*-<sken>*.jpg` svých skenů); stranu před a za dávkou jen čti
  (návaznost odstavců – sousední dávka může být ještě nehotová, pak rozhodni podle skenu).
- Pomocné soubory a skeny jen ve **vlastní podsložce scratchpadu**. Ukládej stranu po straně (při přerušení
  limitem se pokračuje od první strany, která ještě nemá stav `prelozeno`).
- Po dokončení: `python -I nastroje/over_strany.py knihy/smythe-1590 <id …> --prisne` – 0 chyb.
- Zprávu ulož do `knihy/smythe-1590/zdroje/kontrola/<preklad|revize>-<dávka>.md`: přehled stran (obsah stručně,
  kde začínají mezititulky), nejistá čtení, sporná místa (EN + CS + důvod), návrhy hesel (id, cs, anglické tvary,
  kategorie, pozn), osoby a místa, seznam obrázků. Do odpovědi vrať shrnutí do 10 řádků.
