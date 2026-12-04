# Překlad – dávka J (str. 173–190, sken 182–199)

Všechny strany 173–190 mají `stav: prelozeno`, `overeno_clovekem: false`. Kontrola
`python -I nastroje/over_strany.py knihy/barret-1598 173 … 190 --prisne`: 18 stran, 0 chyb, 0 varování.

Zdroj obrazu: IIIF (iiif.archive.org) celou dobu vracelo 503, proto jsem bral snímky přes
`https://archive.org/download/<id>/page/n<sken>_w1600.jpg` (≈1960 px, jen jedna strana) a pro výřezy obrazců
`…/page/n<sken>_w4000.jpg` (plné rozlišení ≈7860 px, výřez zmenšený na šířku 1200 px). Číslo `n<sken>` odpovídá
poli `sken` (ověřeno: n182 = str. 173).

## Přehled stran

- **173–176 (kniha V, 2. rozhovor, pokračování)** – Konec příběhu o podvrženém dopise, kterým Trivulzio
  roku 1516 přiměl Maxmiliána I. odtáhnout od Milána; generál má umět ležení, zeměpis a mapy, má číst dějiny
  (Lukullus, Pescara a Leyva, Pavia). Rozprava o zdržování nepřítele (Fabius) proti rychlosti a překvapení
  (Ravenna, Metaurus, Mühldorf, Mons 1572, Portugalsko 1580, Drake v Indiích, Kanny) a o šetření vojáků
  (Haarlem, Maastricht, Sluis, Numantie). Str. 176: stálost v nebezpečí (hrabě Lodron a Katzianer 1537),
  neřesti a ctnost velitele.
- **177** – dokončení 2. rozhovoru (Sforza, Scipio Aemilianus u Numantie). **Na str. 177 začíná „THE THIRD
  DIALOGVE“ knihy V** (podtitul: o autoritě a štěstí a o radách generála).
- **178–180** – Autorita (urozenost), přísnost a mírnost, Hannibal a včasný žold; štěstí podle stoiků × Boží
  prozřetelnost; válečná rada (generální kapitán jízdy, dělostřelectva, generální polní maršálek, plukovníci
  pěchoty, válečný pokladník). **Str. 180 končí „The end of the fift Booke.“**
- **181 (sken 190) – ZAČÁTEK KNIHY VI**: nadpis „THE SIXT BOOKE OF WARRE DISCOVRSES AND MARTIAL
  DISCIPLINE.“ (úroveň 1), „The first Dialogue:“ a podtitul (úroveň 2). Šlechtic žádá tabulky a obrazce;
  kapitán shrnuje dobré šiky (čtverec co do mužstva/plochy), opasek střelců a oddíly po 30–50 mužích.
- **182–185** – Krátké zbraně mezi střelci, kdy pálit (20–30 kroků), římská pohotovost a výcvik; pravidla
  výpočtu: pochod po 3–17 v řadě, manipuly (podélné pruhy čtverce), obestavění střelci (příklad 1236 střelců),
  orientace v tabulkách; nadpisy „A declaration of the tables …“ (úr. 3), na str. 185 dva číslované výklady
  sloupců (bloky `seznam`) s nadpisy úrovně 3.
- **186** – Obrazec šiku 10000 pikenýrů s opaskem 7 řad a 165 oddíly po 50 (obrázek + začátek popisku).
- **187** – Dokončení popisku; obrazec dělení na 3 bataliony (3249, 3249, 3481).
- **188** – Obrazce dělení na 5 a 7 batalionů.
- **189** – Tabulka šiků v poměru rovnosti 10000–9025 (obrázek, 11 sloupců).
- **190** – Tabulka batalionů týchž šiků (dělení na 3, 5, 7).

## Vady tisku a nejistá místa

- **Str. 176**: věta „… and will by no meanes be reencouraged thereunto: as did“ je v tisku nedokončená
  (zbytek řádku prázdný, příklad vypadl). Další odstavec „And hee is …“ začíná novým řádkem bez odsazení –
  dal jsem jej jako samostatný blok. Poznámka na straně.
- **Str. 186**: v tisku chybně očíslována **„198“** (správně 186). Poznámka na straně.
- **Str. 173**: tisková chyba *therereby* (ponecháno, poznámka). **Str. 178**: *warrre* (ponecháno, poznámka).
- **Str. 174**: „Fran:e“ ve skenu (poškozené c) přepsáno jako *France*.
- **Str. 184**: „as in folio 16 may be seene“ – zřejmě chyba (míněna tabulka na str. 189); „which is, first
  348, &c.“ – zkomolené 3481 (59², největší ze 3 batalionů). Ponecháno, vysvětleno v poznámce.
- **Str. 183, 184**: na okraji vysázené výpočty (dělení galejní metodou 10000 : 3 = 3333 1/3, 100 : 3 = 33 1/3
  *manip.*, dobývání odmocniny z 10000) – nepřepisuji do `de`, popsány v poznámkách.
- **Tabulka str. 189** (ověřeno výpočtem a ve skenu): u 9801 po 9 sloupec 6 „19“ místo 11; sloupec 11 u 9216
  „1180“ (1188) a „2780“ (3780), u 9025 „2756“ (2856).
- **Tabulka str. 190**: „3299“ místo 3249, „2340“ místo 2304, zbytek u 10000/7 „0“ (správně 42), u 9604/7 „17“
  (21); u 9216 a 9409 přesahy bez slova *ouer*, u 9025 prázdný sloupec 4.
- Na str. 185 přepisuji italické *Maniple* (na mikrofilmu místy vypadá jako „Mample“).

## Sporná místa překladu

- „to dislodge the enemy“ (173) – „vypudit nepřítele z jeho postavení“.
- „Camisada“ (173, 175) – „noční přepad (kamisáda)“ bez `{}` (není v glosáři), „Caualgados“ (175) – „jezdecké
  výpady (kavalgády)“; „Ambuscados“ = léčky {Ambuscados} (glosář má jen *imbushment, ambushment*).
- „Captaine Generall“ – „generální kapitán“ (vrchní velitel; text střídá s „Generall“ = generál).
- „Camp-maister Generall, or Lord high Marshall“ (180) – „generální polní maršálek … neboli nejvyšší maršálek“
  (podle Barretova slovníčku: *Camp maister Generall … with vs the high Marshall of the field*).
- „Maister of the Ordinance“ – „mistr dělostřelectva“; „Treasurer of warre“ – „válečný pokladník“.
- „hearst“ (181) – „široký šik (hearst)“ (široká fronta, malá hloubka; jiná dávka má „široké šiky {hearst
  Battels}“).
- „battallions“ – „bataliony“ (jiné dávky mají i „menší šiky“, „prapory“ – nutno sjednotit, viz návrh).
- „girdle / impale / girdling shot“ – „opásat / obestavět / střelci opasku“ (podle jiných dávek).
- „Maniple“ – „manipul“; z textu str. 184 plyne, že jde o podélný pruh čtverce (tolik zástupů, kolik projde
  soutěskou), ne o skupinu řad; vysvětleno v poznámkách 183–184.
- „Countie“ (176) = hrabě; „Castraneo“ = Johann Katzianer (identifikace podle události 1537).
- „Casa noua“ (177) – hrad neurčen.
- „the Stoicke Philosophers“ (179) – Barretovo podání stoického učení o štěstí je nepřesné (poznámka).

## Návrhy do glosáře (`glosar/jazyky/en.yaml` nebo knižní)

| id | cs | en (tvary z tisku) | kategorie | pozn |
|---|---|---|---|---|
| batalion | batalion | battallion, battallions, Battallions | útvar | u Barreta menší šik, díl velkého šiku téhož tvaru; sjednotit (dnes se střídá „batalion / menší šik / prapor“) |
| kamisada | noční přepad (kamisáda) | Camisada, Camisadas, Camisado | boj | noční přepad, útočníci v košilích přes zbroj (Barretův slovníček) |
| kavalgada | jízdní nájezd (kavalgáda) | Caualgados | boj | šp. *cabalgada*, nájezd jízdy za kořistí a potravinami |
| lecka (doplnit tvar) | léčka | Ambuscado, Ambuscados | boj | doplnit tvary k heslu léčka |
| opasek-strelcu | opasek (střelců) | girdling, girdling shot, girdle, girdled | šik | obstoupení šiku pikenýrů řadami střelců |
| obestaveni (doplnit) | obestavění | impale, impaling, impalement | šik | doplnit k heslu „obestavění (šiku)“ |
| ctverec-co-do-muzstva (doplnit) | šik čtvercový co do mužstva | square of men, square battell of men, grand square of men | šik | doplnit tvary „battell“ a „grand square“ |
| kratke-zbrane | krátké zbraně | short weapon, short weapons | zbraně | halapartny, sudlice, meče se štíty, půlpíky |
| pulpika | půlpíka | halfe pikes | zbraně | krátká píka |
| general-kapitan | generální kapitán | Captaine Generall | hodnost | vrchní velitel vojska; též gen. kapitán jízdy / dělostřelectva |
| mistr-delostrelectva | mistr dělostřelectva | Maister of the Ordinance | úřad | = generální kapitán dělostřelectva |
| valecny-pokladnik | válečný pokladník | Treasurer of warre | úřad | člen válečné rady |
| odmocnina (doplnit) | odmocnina | quadrate roote | počty | doplnit tvar |
| kosoctverecny-sik | kosočtverečný šik | Diamant proportion | šik | |
| nuzkovy-sik / pilovy-sik / krizovy-sik | nůžkový / pilový / křížový šik | Sheeres battell / Saw battell / Crosse battell | šik | |

## Osoby a místa (rejstřík)

Osoby: Sinón; Lodovico Sforza; Maxmilián I.; Gian Giacomo Trivulzio; Karel z Bourbonu (implicitně); Lukullus;
markýz de Pescara (Fernando d'Ávalos); Antonio de Leyva; František I.; Quintus Fabius Maximus; Hannibal;
Octavianus Augustus; Alfons V. Aragonský (don Alonso, král neapolský); René z Anjou (vévoda z Anjou);
Ludvík II. Uherský; Sulejman I.; Pál Tomori (Tomeres); Julius Caesar; Gaston de Foix; Gaius Claudius Nero;
Hasdrubal Barca; Ludvík Bavor; Fridrich Sličný; vévoda z Alby; Ludvík Nasavský (Graue Lodwike); Vilém
Oranžský; Álvaro de Bazán, markýz ze Santa Cruz; sir Francis Drake; Christopher Carleill; Scipio Aemilianus;
Jindřich IV.; Ludwig hrabě z Lodronu; Johann Katzianer (Castraneo); císař Ferdinand I.; Alexandr Veliký;
Filip II. Makedonský; Francesco Sforza; Scipio Africanus; Eduard III.; Eduard, Černý princ; Jan II. Francouzský
a jeho syn Filip; Filippo Maria Visconti; Saladin; Dareios III.; Pompeius; Marcus Claudius Marcellus.

Místa a bitvy: Trója; Milán; Pavia (1525); Poitiers (1356); Azincourt (1415); Mauretánie; Neapolsko,
Lombardie, Piemont; Skotsko; Moháč (1526, implicitně); Benátky; Ravenna (1512); Alpy; Metaurus (implicitně);
Mons v Henegavsku (1572); Portugalsko (1580); Santo Domingo, Cartagena, Nombre de Dios; Kanny; Haarlem,
Maastricht, Sluis; Numantie; Uhry (Osijek 1537); Casa Nova; Jeruzalém; Syrakusy; Kartágo; Španělsko,
Francie, Itálie; Flandry.

## Obrázky (knihy/barret-1598/obrazky/)

- `obrazec-195.jpg` – str. 186, šik 10000 pikenýrů s opaskem a 165 oddíly střelců
- `obrazec-196.jpg` – str. 187, 3 bataliony
- `obrazec-197.jpg` – str. 188, 5 batalionů
- `obrazec-197b.jpg` – str. 188, 7 batalionů
- `obrazec-198.jpg` – str. 189, tabulka šiků 10000–9025 (vč. svislých popisků sloupců)
- `obrazec-199.jpg` – str. 190, tabulka batalionů

Ozdobná hlavička (vinjeta) nad nadpisem knihy VI na str. 181 není zařazena jako obrázek.
