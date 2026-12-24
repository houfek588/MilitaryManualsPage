# Společné zadání pro agenty – William Garrard, The Arte of Warre (Londýn 1591)

Kniha `knihy/garrard-1591`. Nejdřív přečti `PRAVIDLA_PREKLADU.md`, `PROFIL_OBORU.md` § 2, `kniha.yaml`
(`poznamky_k_prekladu`), přehled glosáře `python -I nastroje/glosar_io.py knihy/garrard-1591` a vzorové strany
`strany/001.yaml` a `strany/086.yaml`. Originál je ANGLICKY; pole `de` = anglický text (historický název pole),
`{Termín}` v `cs` = anglický tvar z `de` téže strany. Terminologickým vzorem jsou `knihy/styward-1581` a `knihy/barret-1598`.

## Předloha
- **Text:** `zdroje/tcp/NNNN.txt` (NNNN = pole `sken` na 4 číslice) je spolehlivý ruční přepis TÉHOŽ exempláře. Vycházej z něj,
  ale každou stranu porovnej se skenem: `[…]` je místo, které přepisovatel nepřečetl (**vždy dočti**), a ojedinělé záměny n/u, c/e, f/s, r/t
  a slitá slova oprav. Značky: `# ` nadpis, `[[marginálie: …]]`, `[[obrazec: …]]`, `| … |` řádek tabulky. Písmeno s vodorovnou čárkou
  (cōmon) rozepiš (common), `ye` → the, `yt` → that, `wt` → with, `wc` → which.
- **Skeny jsou připravené, nic nestahuj:** `C:/Users/houfe/AppData/Local/Temp/claude/s/869264491343/scratchpad/gar/pruhy/<id>-1.jpg`, `-2.jpg`, `-3.jpg` (strana ve třech vodorovných pruzích
  s překryvem), celé strany `C:/Users/houfe/AppData/Local/Temp/claude/s/869264491343/scratchpad/gar/hr/p-MMM.jpg` (MMM = sken + 1 na tři číslice). Větší rozlišení jednoho místa:
  `pdftoppm -r 600 -f <sken+1> -l <sken+1> -x … -y … -W … -H … -gray -jpeg raw/bim_early-english-books-1475-1640_the-arte-of-warre_garrard-wm_1591.pdf <výstup>`.
- Pole `id`, `list`, `strana`, `sken` neměň. Strany 79 a 80 neexistují, 78 navazuje na 81.

## Přepis `de`
- Pravopis i interpunkce tisku (u/v, i/j, koncová -e, bee/be). `VV/vv` → W/w, `ſ` → s. `&` ponech. Kurzívu neznač. Iniciálu spoj se slovem
  („THe“ → „The“). Čísla přesně podle tisku („10. or 12.“).
- Vynech číslo strany, záhlaví „The art of Warre.“, signaturu a kustodu. Slovo rozdělené přes hranici stran patří celé na stranu,
  kde končí. Pokračující odstavec má `pokracovani: true`.
- **Tiskové chyby** nech v `de`. Tiskař připojil seznam chyb (`strany/opravy.yaml`, text `zdroje/tcp/0005.txt`): u chyby z tohoto seznamu překládej
  opravené znění a dej poznámku „Podle seznamu tiskových chyb má být *…*“. U ostatních zjevných chyb přelož správný smysl a poznámkou vysvětli jen to,
  co by čtenáře mátlo.

## Struktura
- **Úroveň 1:** titul, věnování, seznam chyb, předmluva, začátky šesti knih (001, 056, 139, 225, 273, 332) a příloha o zásobách (353).
  **Úroveň 2:** „And first …“ za nadpisem knihy, úřady a oddíly (The office of …, The order of …, How to …). **Úroveň 3:** dílčí nadpisy uvnitř oddílu
  (Silence, Obedience, Pykemen …) a nadpisy nad jednotlivými obrazci. Jiné nadpisy nevymýšlej. České nadpisy bez tečky na konci.
- **Marginálie:** nepiš je do textu; `[^n]` v `cs` a poznámka `Marginálie: *<anglicky>* – <česky>` (blok `|-`). Značky ruky (☞) vynech.
- **Vojenské zákony (036–050):** každý článek je samostatný odstavec, číslo na začátku podle tisku.
- **Tabulky** (083, 176 a rozpočty 353–368, jsou-li sázeny jako tabulka) jako `tabulka` s prvním řádkem jako záhlavím (doplněné v `[]`); souvisle sázené výčty
  nech jako odstavce. Součty a násobky ověř výpočtem; početní chybu předlohy nech a řekni ji v poznámce.
- **Obrazce:** blok `obrazek` na místě, kde stojí v tisku, `soubor: obrazec-<id>.jpg` (další na téže straně `-b`, `-c` před příponou), s `popis`. Popis (česky, 2–6 vět):
  co obrazec znázorňuje, uspořádání a počty (spočítej řady × muže, kde to jde), význam písmen a překlad všech nápisů v obrazci. Písmena podle str. 81:
  C kapitán, L poručík, S šikovatel, D buben, F píšťala, dále značky střelců, pikenýrů, halapartníků a lučištníků; na str. 187 je klíč pro větší šiky. Text sázený
  mimo obrazec přepiš jako vlastní blok; nápisy uvnitř patří do popisu. Nesedí-li obrazec s textem, řekni to v poznámce.
- **Výřez obrazce vytvoř sám** z `raw/…pdf` (`pdftoppm -r 300 -gray`): celý obrazec i s nápisy, těsně kolem něj, bez okolního textu, narovnaný, je-li viditelně šikmo, otočený
  tak, aby se dal číst; JPEG ve stupních šedi, kvalita 80, šířka nejvýš 1200 px, do `obrazky/`. Každý výsledek otevři a zkontroluj. Ozdobné lišty a iniciály nevyřezávej.

## Překlad
- Věrný a přirozený, plynulost „středně“. Garrard píše velmi dlouhá, místy rozpadlá souvětí; rozděl je na přehledné věty a nutné doplňky dej do `[ ]`.
  Kde je smysl jen odhad, přelož nejpravděpodobnější výklad a dej poznámku.
- Oslovení čtenáře nebo důstojníka (*thou* i *you*) = **tykání**; vykání jen ve věnování, v předmluvě a při oslovení více lidí.
- Falešní přátelé a dobové významy: *presently, incontinently, out of hand* = ihned; *policie* = lest, důvtip; *let* = překážka; *without* = mimo, bez; *entertaine* = vzít do služby
  nebo zaměstnat [nepřítele]; *quarter* = ubytování, úsek ležení; *straight* = soutěska; *discouer* = odhalit, prozkoumat; *painfull* = pilný; *want* = chybět; *fact* = čin;
  *discrete* = rozvážný; *furniture* = výstroj; *traine* = cvičit; *plat* = plán, půdorys; *approch* = přibližovací zákop / přiblížení; *vnarmed* = bez zbroje; *couch* = sklonit [píku];
  *indifferent* = nestranný, průměrný; *expugne* = dobýt; *accommodate* = uspořádat; *commoditie* = výhoda, pohodlí; *peece* = ručnice nebo dělo; *myre* = bláto; *engine* = stroj, nástroj.
- Čísla v `cs` arabsky, tisíce s mezerou (10 000). Slovník volně: *countergard* (opevnění) = kontregarda; *caualiere* (opevnění) = kavalír.

## Terminologie této knihy
- *Generall* = generál; *Prince* = kníže, u vlastní země vladař; *high Marshall of the field, Maister of the Campe* = polní maršálek; *Collonell* = plukovník; *Lieutenant or Generall of horsemen* = poručík
  čili generál jízdy; *great Master of the Artillarie / Ordenance* = zbrojmistr; *Master Gunner* = vrchní dělostřelec; *fyre Maister* = požární mistr; *Treasurer* = pokladník; *Master of the victualles, Purueyour* = proviantmistr;
  *Muster Master* = přehlídkový komisař; *Master of the intelligences* = správce zpravodajství; *Scout master / Maister of the watch* = velitel zvědů / mistr hlídky; *Harbinger* = kvartýrmistr;
  *Prouost Marshall* = profous; *Pretor* = prétor; *warlike Counseller* = válečný rada.
- *Sergeant Maior* = nejvyšší šikovatel; *Corporals of the field* = polní kaprálové; *Captaine* = kapitán (v obecném smyslu vojevůdce = velitel); *Lieutenant* = poručík; *Alsierus (Alfierus), ensigne bearer* = praporečník; *Sergeant* =
  šikovatel; *Corporall, cape de squadre* = kaprál; *Disnier, chiefe of chamber* = desátník, velitel světnice; *S. George squadron / squadre* = družstvo svatého Jiří; *Lanze-spezzate* = lance spezzate (nesklonné, vybraní vojáci bez stálého útvaru); *Caualliere (of the squadre, of the band)* = kavalír (vybraný voják).
- *band, companie* = setnina; *Regiment* = pluk; *squadre* = družstvo; *squadron* = šik; *battell* = šik, hlavní voj, nebo bitva podle smyslu (*voward* předvoj – *battell* hlavní voj – *rereward* zadní voj); *maniple* = manipul;
  *ranke* = řada (vedle sebe); *file* = zástup (za sebou); *flanke* = bok; *wing* = křídlo; *sleeue* = rukáv; *quadrant* = čtverec, čtvercový šik; *hearse* = široký šik; *twofold battell* = dvojnásobný šik;
  *Ring* = kruh; *S.* = esíčko; *D. or Snaile* = déčko čili šnek; *Bissa* = had; *Crosse* = křížový šik; *Moone, Cressant* = půlměsíc.
- *shot* = střelci (nebo výstřel); *Hargabuzier* = arkebuzír, *Hargabuse* = arkebuza; *Calliuer* = kalivr; *Musket* = mušketa; *Pyke* = píka nebo pikenýr podle smyslu, *armed / vnarmed pikes* = pikenýři ve zbroji / bez zbroje; *Halberd* = halapartna
  (u počtů mužů halapartník); *Bill* = sudlice; *Archer* = lučištník; *target* = štít; *men at armes* = kyrysníci; *Lance, Launce* = kopí, kopiník; *light horsemen* = lehcí jezdci; *Hargolatear* = argoletýr; *Rutter* = rejtar;
  *Corslet* = půlzbroj; *murrion, burgonet* = přilba.
- *campe* = ležení, tábor nebo vojsko podle smyslu; *sentinell* = hlídka; *Corps de gard* = hlavní stráž; *round* = obchůzka; *watch word* = heslo; *forlorne hope, infants perdus* = ztracený houf; *imbuscade, ambush* = léčka; *camisado* = kamisáda;
  *Bulwarke* = bašta; *curtine* = kurtina; *rampire* = val; *parapet* = předprseň; *platforme* = plošina, půdorys; *Counterscarpe* = kontreskarpa; *Trench* = zákop; *Gabion* = šancovní koš; *Pyoner* = zákopník; *myne* = mina.
- `{Termín}` jen u hesel glosáře, tvar přesně podle `de`, při prvním výskytu na straně. Nadpis se počítá jako první výskyt. Chybějící tvar nebo heslo navrhni ve zprávě; glosář needituj.

## Poznámky
Stručné a jen tam, kde pomohou: osoby, bitvy, antické příklady, reálie, míry (nejvýš jednou na straně), sporná místa. Fakt si nevymýšlej; nejisté ztotožnění označ „snad“ nebo „patrně“ a uveď ve zprávě.
Garrard hojně přejímá (Styward 1581 a jeho artikule, Digges, Fourquevaux čili „du Bellay“, italští autoři; str. 130–138 jsou doložený překlad Cicogny 1567, kap. 31–33, z něhož mohou být i další místa); shodu s jinou knihou edice uveď jen tehdy, když konkrétní místo v jejích stranách najdeš, a to
textem (autor, rok, strana), ne `[[…]]`. Odkaz uvnitř této knihy: `[[187|str. 187]]`, skládané tabule `[[tab-01|tabule 1]]` až `[[tab-07|tabule 7]]`. Poznámky s „: “ piš jako blok `|-`.

## Výstup
- Překladatel nastaví `stav: prelozeno`, revizor `zkontrolovano`; `overeno_clovekem` zůstává `false`.
- Pomocné soubory jen ve vlastní podsložce scratchpadu. Ukládej stranu po straně. Cizí strany jen čti. Necommituj.
- Na konci `python -I nastroje/over_strany.py knihy/garrard-1591 <id …> --prisne` (0 chyb) a
  `python -I nastroje/over_glosar_odkazy.py knihy/garrard-1591` (ve tvé dávce jen tvary, které navrhuješ doplnit).
- Zpráva `zdroje/kontrola/<preklad|revize>-<dávka>.md`: dočtená místa, která zůstala nejistá, sporná místa (EN + CS + důvod), nejistá fakta v poznámkách, chyby předlohy v počtech, návrhy hesel a tvarů
  (id, cs, anglické tvary, kategorie, pozn).

| Dávka | Strany | Obsah |
|---|---|---|
| A | titul – ctenari-2, 002–016 | úvod, prostý voják: zbraně, stráž, chování |
| B | 017–036 | voják, kaprál, šest vlastností vojáka, začátek zákonů |
| C | 037–055 | vojenské zákony, menší úřady, nošení pík |
| D | 056–073 | druhá kniha: šikovatel, praporečník, poručík, kavalíři (začátek) |
| E | 074–092 | kavalíři, výcvik, kruh, esíčko, déčko, šiky sta mužů |
| F | 093–107 | šiky dvou až čtyř set mužů |
| G | 108–123 | šiky 400–500 mužů, střelci v šarvátce, řád šarvátky |
| H | 124–141 | naučení pro kavalíra, šikování, had a kruh; třetí kniha: kapitán |
| I | 142–160 | kapitán, plukovník, polní kaprálové, nejvyšší šikovatel |
| J | 161–177 | nejvyšší šikovatel, tabulka řad |
| K | 178–199 | šiky 600–2000 mužů, kříž, půlměsíc, Digges, du Bellay |
| L | 200–221 | nové šiky, pozorování pro velitele, délka pík, odstupy |
| M | 222–241 | skládání šiků; čtvrtá kniha: velitel jízdy, velitel zvědů, polní maršálek |
| N | 242–263 | přísahy, pochod vojska, ležení |
| O | 264–286 | ležení, pátá kniha: zbrojmistr, opevnění |
| P | 287–307 | opevnění, obléhání, útok, obrana |
| Q | 308–331 | obrana, vydání pevnosti, nový způsob opevnění |
| R | 332–352 | šestá kniha: pokladník, proviantmistr, rada, generál |
| S | 353–368, tab-01 – tab-07 | rozpočet zásob posádky, skládané tabule |
