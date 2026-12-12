# Kirchhof 1602 – revize dávky H: strany 123–141 (skeny 135–153)

Všech 19 stran jsem prošel proti skenu HAB (výřezy 2000 px po pásech, marginálie zvlášť) a zkontroloval věrnost
a češtinu. Všechny mají `stav: zkontrolovano`, `overeno_clovekem: false`.
`over_strany.py 122–142 --prisne`: 0 chyb, 3 varování (127, 129, 134 „fein“ – ve skenu ověřené čtení „fein ordentlich /
fein nach Ordnung / fein zusammen“). `over_glosar_odkazy.py`: v celé knize 0 nefunkčních odkazů.

## Opravy přepisu `de`
| Strana | Oprava |
|---|---|
| 124 | „Alhie ist es mit Wachten“ → „Allhie …“ (ve výřezu dvě l) |
| 134 / 135 | hranice stran: s. 134 končila „… eine sichere Paßport ins“, ve skenu je však „ins Lä-“ kustoda, s. 135 začíná „ins Läger / vnd ausser dem Läger zu geben“. Slovo „ins“ přesunuto na s. 135 (de i cs: „… bezpečný průvodní list“ / „do ležení i z ležení ven“) |

Ostatní přepis odpovídá skenu (ověřena čísla, letopočty a jména: 30 a 20 drabantů, 5–6 rot, 40 Schuch, 6 střelců,
Anno 46 / 27 / 53 / 54 / 48, Thonawerdt, Nordtlingen, Blassenburg, Giengen, S. Steffansberg, Bolonien, Picardey,
„Henrick Metewurst von Quakenbrugge“; „vberhuyen“, „kahticht“, „Küsten“, „Clauditen“, „einen Mummenschantz“
(tisk „einē“) a „Artalarey“ × „Artlarey“ podle tisku). Slova přes hranice stran: Lein|wadt, Pro|viandtplatz,
Fütte|rung, empfan|gene správně; 141→142 „ins Lä-“ je kustoda, s. 142 začíná „ins Läger“ (v pořádku).

## Věcné a terminologické opravy `cs` (výběr)
| Strana | Změna |
|---|---|
| 123 | {Stockhauß} = šatlava, {Züchtiger} = kat (poznámky 1–2 nahrazeny glosářem); „Fähnlein“ jako fyzický prapor sjednoceno na „praporec“; „Gepöch“ = hřmot; „vor die Häuser“ = před domy |
| 124 | odkaz na kap. XXXIV ([[098]]) místo „Druhý díl“; {Feldtherrn}, {Rheysigen}, {Zug}; plynulejší věty |
| 125 | poznámka k chybějícímu plánku knížecího ležení sjednocena podle ZADANI_REVIZE; „Darfür niemandt …“ = „mimo ně nesměl nikdo dovnitř“ (bylo „za ně“) |
| 126 | {Hofffahnen}, {Häuptfahn}, {Hoffleut}; Schützenreuter = jízdní střelci (podle glosáře, bez odkazu); „Hoffleut oder Soldtreuter“ = „dvořané nebo žoldnéřští jezdci“; Vnrath s prádlem = zlé věci (otrávení/očarování) – poznámka; zkráceny poznámky, které vysvětluje glosář |
| 127 | {Artalarey}, {Schantzbawern}, {Hoffleut}; Proviandtplatz = **proviantní tržiště** (glosář), ne „proviantní místo“; „Rüstung“ = zařízení |
| 129 | „frommen Landsknechten“ = „dobrým lancknechtům“ (ne „zbožným“ – falešný přítel); {Feldtmarschall}, {Helmbarten}, {kurtze Wehren}, {Obersten Leutenampt}; marginálie „seines Leutenampts“ = podplukovníka |
| 130 | Proviandtplatz = proviantní tržiště; „kahl … als in einer Handt“ = holo jako dlaň |
| 131 | {Hoffleut}; věta o hrubé píci přestavěna („aby nikdo nebyl zatěžován ničím nad hrubou píci“); „eynbinden“ = zavazují do otýpek |
| 132 | „zween Hauffen“ = **dvě vojska** (bylo „voje“); vokativ žertovného volání |
| 133 | „deß gantzen Hauffens“ = celého **vojska**; {Hoffleut}, {Trommenschläger}, {Feldtmarschall}, {Feldtherrn}; v poznámce „vojevůdce“ → „válečný pán“ |
| 134 | nadpis LI = „Proviantní tržiště“; odkaz na kap. XXXII ([[094]]), Kundtschafft = vyzvědy |
| 135 | „Hauffen oder Regiment“ = houfy nebo pluky |
| 136 | „bey manchem Hauffen“ = u mnohého houfu; poznámka Mumm s odkazem na s. 139 |
| 137 | věta o vyrovnání s pozůstalými zabitého opravena (dříve smysl obrácen); Eysen = okovy; {Clauditen} = žalářníci (poznámka zkrácena) |
| 138 | Kriegsleuten = válečníci; „verbunden“ = obvázán [z raněných] |
| 139 | Kriegsleuten = válečníci; {Trommenschlägern}; poznámka k Boulogne zpřesněna |
| 140 | drobnosti, poznámka 4 ponechána (tvar „Huren vnnd Buben“ glosář nezná) |
| 141 | poznámka k chybějícímu nákresu sjednocena podle ZADANI_REVIZE; {Rheysigen}; „mit Pfälen beschlagen“ = osadit kůly |

Všechny marginálie mají jednotnou podobu „Marginálie: „…“ (překlad)“. Párování a úrovně nadpisů (XLVIII–LV,
úroveň 2) beze změn.

## Sporná místa (k rozhodnutí)
1. **Proviandtplatz.** Glosář má „proviantní tržiště“; překlad měl „proviantní místo“ (i nadpis kap. LI). Sjednotil
   jsem na „proviantní tržiště“ (127, 129–130, 134). Pokud se dává přednost „proviantnímu místu“, je třeba změnit
   glosář.
2. **s. 133 „Die Landtsknecht / Trommenschläger deßgleichen“** – lomítko v tisku; chápu jako „u lancknechtů stejně
   tak bubeníci“ (lancknechtští bubeníci). Alternativa: „lancknechti a bubeníci stejně tak“.
3. **s. 126 „Hoffleut oder Soldtreuter“** – „oder“ může znamenat totožnost („dvořané neboli žoldnéřští jezdci“) i
   alternativu; zvoleno „nebo“.
4. **s. 132 „Henrick Metewurst … / Schweinenbraten sein Knecht“** – ponecháno počeštěné „Jindřichu Metvuršti …,
   Vepřová pečeně, jeho knechte“; lze zvážit ponechání německých podob jmen.
5. **s. 139 „Anno 48.“ u Boulogne** – letopočet je ve skenu zřetelný, obléhání Boulogne ale proběhlo 1549–1550
   (v poznámce). Neopravováno.
6. **Glosář: Brandtmeister** je ve sloučeném glosáři u dvou hesel (požární mistr i výpalný mistr) – v této dávce se
   nevyskytuje, ale je třeba to vyřešit.

## Nejistá čtení
- s. 123 „vberhuyen“ – čtení ve skenu zřetelné, význam nejistý (snad „überhauen“ = ošidit); ponecháno s poznámkou.
- s. 131 „kahticht“ – čtení jisté, význam nejistý (snad blátivý); poznámka.
- s. 131, 132 „Trosſz“ – převedeno jako „Troß“ (jako dosud).
- s. 136 „auff der Kühehaut … reyten“ – úsloví, význam nejistý (poznámka ponechána).
- s. 139 „Landtsknecht“ ve 3. odstavci rozmazané, čtení podle smyslu.

## Hranice dávky
- 122 → 123: s. 122 končí celou větou, s. 123 začíná novým odstavcem „Dem Profosen …“ – v pořádku.
- 141 → 142: české „aby to jeden nebo dva ze stráže … je-li to možné,“ plynule navazuje na „oznámili do ležení …“
  na s. 142 (`pokracovani: true`) – v pořádku.

## Návrhy do glosáře
| id (návrh) | cs | de (tvary) | kategorie | pozn |
|---|---|---|---|---|
| jizdni-strelec (doplnit) | jízdní střelec | Schützenreuter, Schützenfahnen? | jednotky | tvar Schützenreuter dnes nefunguje |
| loket (doplnit) | loket | Ehlen | míry | |
| krátká zbraň (doplnit) | krátká zbraň | kurtzen Wehr | zbraně | |
| nevestky-a-pacholci (doplnit) | nevěstky a pacholci | Huren vnnd Buben | trén | |
| zoldnersky-jezdec | žoldnéřský jezdec | Soldtreuter | jednotky | jezdci najatí za žold |
| dedicny-marsalek | dědičný maršálek | Erbmarschall | úřady | nese hlavní korouhev |
| pridavac (doplnit) | přidavač | Handtreicher | dělostřelectvo | pomocník puškaře |
| kotlar (doplnit) | kotlář | Heerpaucken (der mit den Heerpaucken) | hudba | |
| mumsanc | mumšanc | Mummenschantz, Mumm | ležení | výzva ke hře v kostky o vklad |
| hracske-misto | hráčské místo | Spielplatz | ležení | |
| garda (zvážit) | stráž / garda | Guarden | stráž | s. 125 „sonderliche Guarden“ |

Osoby a místa pro rejstřík: beze změny proti zprávě preklad-H.md (Plassenburg, Giengen, Donauwörth, Nördlingen,
Boulogne, Řím 1527, Francie 1553, Quakenbrück).
