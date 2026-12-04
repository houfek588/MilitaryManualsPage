# Společné zadání pro agenty – Robert Barret, The Theorike and Practike of Moderne Warres (Londýn 1598)

Projekt: `C:\Projects\RT\MilitaryManuals` (Windows; Python spouštěj `python -I`, v Pythonu nastav
`sys.stdout.reconfigure(encoding='utf-8')`; soubory zapisuj v UTF-8). Kniha: `knihy/barret-1598`.
Nejdřív přečti: `PRAVIDLA_PREKLADU.md`, `knihy/barret-1598/kniha.yaml` (hlavně `poznamky_k_prekladu` – zdroj,
struktura, dialog, marginálie, terminologie) a přehled glosáře `python -I nastroje/glosar_io.py knihy/barret-1598`.

## ORIGINÁL JE ANGLICKY
Pole **`de` obsahuje anglický text** (název pole je historický, znamená „originál“), `{Termín}` v `cs` je anglický
tvar z tisku. Německá pravidla OCR (§ 2) a německá výchozí terminologie (§ 3) neplatí – platí terminologie
z `kniha.yaml`. Vzorem anglické knihy je `knihy/cataneo-1574` (smíš se podívat, jak tam vypadají strany, tabulky
jako obrázky a hodnosti).

**Barretův vlastní slovníček:** na konci knihy (sken 257–262, `slovnik-1…6`) autor vykládá cizí vojenská slova,
která v knize používá (Alerta, Alguazil, Caporall, Cauallero, Corps du guard, Garrita, Lanspesado, Petron, Place
of armes, Phalanx, Tasses, Terraplene, Tertio …). Než začneš, přečti si ho z OCR (`zdroje/ocr_ia/0257.txt` …
`0262.txt`) – pomůže ti s výkladem i s terminologií.

## Strany a sken
- Strany jsou kostry (`stav: chybi_original`, `bloky: []`). Pole `id`, `list`, `strana`, `sken` neměň.
  Úvod: `titul` (sken 0), `erb` (1), `venovani-1…4` (2–5), `vojakum` (6), `verse` (7); text: id = strana tisku
  `001` … `247`; strana N = sken N + 7 do str. 156, str. `157`/`158` = sken 165/166 (skládané tabule ležení),
  od str. 159 strana N = sken N + 9. Konec: `slovnik-1…6` (257–262), `znak` (263). Sken stránky najdeš v poli `sken`.
- **Sken je hlavní zdroj.** PDF v `raw/` je příliš velké pro Read – používej IIIF (snímky mají 11505 × 13969 px,
  VŽDY žádej zmenšenou šířku):
  `curl -sL -o <tvoje-podsložka-scratchpadu>/sNNN.jpg "https://iiif.archive.org/iiif/bim_early-english-books-1475-1640_the-theorike-and-practik_barret-robert_1598%24<sken>/full/1600,/0/default.jpg"`
  a otevři ho Readem. Na detail (marginálie, drobná kurziva) stáhni výřez: `…%24<sken>/<x>,<y>,<w>,<h>/1400,/0/default.jpg`
  (x, y, w, h v pixelech plného rozlišení; při náhledu šířky 1600 je měřítko ≈ 7,19). Je to mikrofilm – sazba
  je místy slabá nebo rozmazaná; co nejde přečíst, označ `[…]` a uveď ve zprávě.
- OCR `knihy/barret-1598/zdroje/ocr_ia/NNNN.txt` (NNNN = sken na 4 číslice) je použitelné k orientaci, ale
  vkládá marginálie doprostřed řádků a komolí slova – **text přepisuj ze skenu**, OCR jen kontroluj.
- Přepis: pravopis tisku (u/v, i/j podle tisku: vse, haue, iudgement, Calliuer; koncová -e; velká písmena podle
  tisku), VV/vv → w, ſ → s, zkratky rozepiš (tilda nad samohláskou → n/m, þe → the, & ponech). Kurzívu v `de`
  neznač. Vynech živé záhlaví („THE THEORIKE AND PRACTIKE“ / „OF MODERNE WARRES. Booke N.“), číslo strany,
  signatury (A 3, Bb ij) a kustody. Slovo rozdělené přes hranici stran patří celé na stranu, kde končí. Iniciálu
  doplň do slova.

## Bloky
- **Dialog:** každá replika = jeden `odstavec`; mluvčí v `de` přesně podle tisku („Gent.“, „Capt.“), v `cs` celým
  slovem „Šlechtic:“ / „Kapitán:“. Replika přes hranici stran: na další straně `pokracovani: true`. Delší replika
  rozdělená v tisku na víc odstavců = víc bloků (druhý a další bez jména mluvčího).
- **Nadpisy** (nevymýšlej další): úroveň 1 = titulní list, věnování („TO THE RIGHT HONORABLE …“), „TO ALL MEN OF
  WARRE IN GENERALL“, verše, začátek knihy („THE FIRST BOOKE OF WARRE DISCOVRSES …“ – i když je spojen s „The first
  Dialogue“, rozděl na dva nadpisy), „A Table shewing the signification of sundry forraine words …“; úroveň 2 =
  rozhovor („The first Dialogue“, „The second Dialogue“ …), případně podtitul rozhovoru, pokud ho tisk má (např.
  „Of the …“); úroveň 3 = nadpisy obrazců a tabulek („The first figure“, „The Table of …“).
- **Marginálie** (glosy na okraji): v `de` je NEPIŠ do textu. K místu, k němuž patří (řádek, u kterého na okraji
  stojí), dej v `cs` značku poznámky `[^n]` (za nejbližší slovo nebo konec věty) a do `poznamky` text
  `Marginálie: *<anglické znění>* – <český překlad>` (celé v uvozovkách nebo jako `|-`, protože obsahuje „: “).
  Číslování poznámek na stránce průběžné od 1 (marginálie i věcné poznámky dohromady).
- **Verše** (sken 7 a jinde): blok `verse` (de a cs po řádcích), překlad volný, nerýmovaný, věrný smyslu.
- **Obrazce a tabulky** (šiky, řady pikenýrů, ležení, početní tabulky): blok `obrazek` s výřezem ze skenu
  `soubor: obrazec-<sken>.jpg` (druhý na stránce `obrazec-<sken>b.jpg`), uložený do `knihy/barret-1598/obrazky/`
  (výřez přímo z IIIF regionu, šířka 1200 px: `…%24<sken>/<x>,<y>,<w>,<h>/1200,/0/default.jpg`; zkontroluj Readem,
  že obsahuje celý obrazec a nic z okolního textu). K bloku `popis` česky: co obrazec ukazuje (tvar šiku, počty řad
  a mužů v řadě, rozmístění zbraní, písmena a nápisy s překladem). Číselné tabulky se nepřepisují – celé jako
  obrázek s popisem (co tabulka udává, rozsah čísel, význam sloupců podle textu). Nápis nad obrazcem
  („The first figure …“) jako `nadpis` úrovně 3 před obrázkem. Text, který je v tisku vedle obrazce, normálně
  jako odstavce.
- **Skládané tabule ležení** (str. 157–158): celá sazba jako jeden obrázek (`obrazec-165.jpg`, `obrazec-166.jpg`),
  popis podrobně s překladem všech nápisů a čísel (ulice, kvartýry, místa jednotek).
- Titulní list: řádky titulu sluč do nadpisu (úroveň 1) a odstavců; erb a tiskařský znak (sken 1 a 263) jako
  `obrazek` (`erb-1.jpg`, `znak-263.jpg`) s popisem a přepisem hesla (VNG IE SERVIRAY = „Budu sloužit jedinému“;
  Nella fidelta finiro la vita = „Ve věrnosti dokončím život“).
- Výklad cizích slov (slovnik-1…6): úvodní text jako odstavce, hesla jako odstavce (heslo zvýrazněné jen tak,
  jak je v tisku – kurzívu neznač) nebo `seznam`, podle sazby.

## Překlad
- Věrný, čtivý, živý dialog (plynulost „středně“ – rozděl přetížená souvětí). Kapitán šlechtici vyká („you“ =
  vy, příčestí v jednotném čísle: „měl byste“, „řekl jste“); šlechtic kapitánovi také vyká. Vynechaný podmět nebo
  nutné doplnění do [hranatých závorek].
- Terminologie podle `kniha.yaml` a glosáře (`glosar/jazyky/en.yaml`); `{Termín z tisku}` **jen u termínů
  glosáře** (hodnosti, úřady, útvary, zbraně, zbroj, opevnění, ležení a stráže), při prvním výskytu na stránce,
  tvar přesně podle `de` – NE u obecných slov (souldier, warre, men, people …). Kde glosář chybí, zvol překlad,
  drž ho v celé dávce a navrhni heslo do zprávy (glosář needituj).
- **Závazné sjednocení:** Captaine = kapitán; Lieutenant = poručík; Ensigne / Ancient (osoba) = praporečník,
  (korouhev) = prapor; Sergeant = šikovatel; Sergeant Maior = nejvyšší šikovatel; Corporall / Caporall = kaprál;
  Lanspesado = lancpesáda; Coronell / Colonell = plukovník; Campe-maister / Maister of the Campe = polní maršálek;
  Generall = generál; Lieutenant Generall = generálporučík; Prouost Marshall = profous; Harbinger / Quarter-maister
  = kvartýrmistr; Pike = píka (zbraň) / pikenýr (muž), armed Pike / Corslet = pikenýr v půlzbroji, Corslet (zbroj)
  = půlzbroj; shot = střelci; Harquebuze / hargubuze = arkebuza, Harquebuzier = arkebuzír; Calliuer = kalivr
  (lehčí arkebuza jednotného kalibru – vysvětli při prvním výskytu v dávce); Musket = mušketa, Musketier =
  mušketýr; Halbard = halapartna; Bill = sudlice; Lance (jezdec) = kopiník; Light horse = lehká jízda; men at armes
  = kyrysníci; Argoletiers / Hargulatiers = argoletýři; Pistoletiers = pistolníci; bow / bowman / archer = luk /
  lučištník; band / company = setnina; regiment = pluk; troupe = oddíl; squadron = čtverec (šik); battell = šik,
  ve smyslu části vojska hlavní voj; Vantgard / Vaward = předvoj; Rereward = zadní voj; wing = křídlo; forlorne hope
  = ztracený houf; file = zástup (muži za sebou), rank = řada (muži vedle sebe); Sentinell = hlídka; Corps du guard
  = hlavní stráž; Round = obchůzka; Watchword = heslo; Campe = ležení; Quarter = kvartýr; Trench = zákop;
  Gabion = šancovní koš; Rampire = val; Bulwarke = bašta; Muster = přehlídka; pay = žold; Drum = buben (i bubeník),
  Phife = píšťala (pištec).
- Čísla: v `cs` arabsky; míry: pace = krok, foote = stopa, yard = loket (yard), score = dvacet („twelue score“ =
  240 [kroků/yardů]), mile = míle; mince: pound = libra, shilling = šilink, penie = pence.
- **Poznámky**: osoby (antičtí autoři a vojevůdci, současníci – Parma, Alba, Leicester, Sir John Norris, Sir
  Francis Vere …), místa, bitvy a obléhání (Nizozemí, Francie, Irsko), dobové reálie (výcvik domobrany – trained
  bands, spor luk × palné zbraně), nejasná místa; tiskové chyby v `de` ponech a vysvětli. Stručně, neopakuj glosář.
- Poznámky obsahující „: “ piš v YAML v uvozovkách nebo jako blok `|-`.
- Překladatel nastaví `stav: prelozeno`, kontrolor `stav: zkontrolovano`; `overeno_clovekem` zůstává `false`.

## Výstup
- Edituj jen strany své dávky (a obrázky `obrazky/*-<sken>*.jpg` svých skenů); stranu před a za dávkou jen čti
  (návaznost odstavců – sousední dávka může být ještě nehotová, pak rozhodni podle skenu).
- Pomocné soubory a skeny jen ve **vlastní podsložce scratchpadu**. Ukládej stranu po straně (při přerušení
  limitem se pokračuje od první strany, která ještě nemá stav `prelozeno`).
- Po dokončení: `python -I nastroje/over_strany.py knihy/barret-1598 <id …> --prisne` – 0 chyb.
- Zprávu ulož do `knihy/barret-1598/zdroje/kontrola/<preklad|revize>-<dávka>.md`: přehled stran (u každé knihy
  a rozhovoru, kde začíná), nejistá čtení, sporná místa (EN + CS + důvod), návrhy hesel (id, cs, anglické tvary,
  kategorie, pozn), osoby a místa, seznam obrázků. Do odpovědi vrať shrnutí do 10 řádků.
