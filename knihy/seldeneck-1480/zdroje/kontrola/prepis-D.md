# Přepis – dávka D (fol. 109r–116r, sken 231–245)

Zdroj: Neubauerova edice, tištěné s. 110–122 (`raw/seldeneck-neubauer/n114.jpg` – `n126.jpg`); kontrola hranic stran,
odstavců a sporných míst proti rukopisu BLB (IIIF 2055406–2055420). Všech 15 stran převedeno na `stav: chybi_preklad`,
`overeno_clovekem: false`, pole `cs` nevyplněno. `over_strany.py … --prisne`: 0 chyb, 0 varování.

## Přehled stran

| Strana | Neubauer | Obsah (stručně) | Odst. |
|---|---|---|---|
| 109r | s. 110 z. 24 – s. 111 z. 27 | konec 6. části: hejtman se nemá řadit do houfu; těžké břemeno; druhá (svinutá) korouhev u pána pro případ pádu korouhve; úvod k rychlému šiku malého oddílu | 5 (1. pokračuje) |
| 109v | s. 111 z. 28 – s. 112 z. 15 | rychlé sestavení malého oddílu: střelci a jejich hejtmani, praporec (náhradní znamení), boční řady | 4 |
| 110r | s. 112 z. 16 – s. 113 z. 13 | řazení do řad za praporec, obrat doleva u malého oddílu, doprava u velkého houfu; střelci vpravo před houfem | 4 (poslední pokračuje) |
| 110v | s. 113 z. 14 – s. 114 z. 10 (po „vngeschandt“) | úkol střelců při srážce; rada držet šik i na pochodu | 3 (1. pokračuje) |
| 111r | s. 114 z. 10 („oder vnangefochten“) – z. 37 | šik na pochodu; volání „Jn die ordenung!“; sepsání řádu předem v hospodě | 3 (1. pokračuje) |
| 111v | s. 115 z. 1 – z. 29 („do es“) | **začátek 7. části** (doplněný nadpis); úvod o zřízeních užívaných v Čechách, Polsku, Prusku a Rakousku; „Jtem zum ersten“ | nadpis + 3 |
| 112r | s. 115 z. 29 – s. 116 z. 20 („vff sie“) | ochrana vlastního velkého houfu, rozvrácení nepřátelského; ztracení střelci (začátek) | 5 (1. pokračuje) |
| 112v | s. 116 z. 20 – s. 117 z. 14 („jren gesellenn“) | ztracení střelci (verlornn schuczenn), oddíl kopiníků „pod štít“ | 3 (1. pokračuje) |
| 113r | s. 117 z. 14 – s. 118 z. 7 („vnd“) | „die vnder den schilt gerennt“; ruční pušky; boční oddíly 30–100 mužů | 5 (1. pokračuje) |
| 113v | s. 118 z. 7 – s. 119 z. 4 („vnd ging“) | levé křídlo; „flugel oder flug“ (křídla); protiopatření proti týmž oddílům nepřítele | 5 (1. pokračuje) |
| 114r | s. 119 z. 5 – z. 28 | povzbuzení oddílů; mnoho houfů = vítězství; závěrečná rada synovi | 5 (1. pokračuje) |
| 114v | s. 119 z. 29 – s. 120 z. 20 | řeč hejtmana k houfu (přímá řeč „Liebenn herrenn vnd freundt“); tajná rada sdělená jen bratru Hansovi | 4 |
| 115r | s. 120 z. 21 – s. 121 z. 14 | útok skrytého houfu do týlu nepřítele s pokřikem; zajištění vlastního týlu | 4 |
| 115v | s. 121 z. 15 – s. 122 z. 12 | modlitba před bojem (5 Otčenášů, 5 Zdrávasů, Věřím); zadní řada podle starých; zásoba chleba; žízeň | 6 |
| 116r | s. 122 z. 13 – z. 33 (konec edice) | rady na cestu: chléb v pálenci, muškátový ořech, kubeby, česnek, „berchtrumb“ | 6 |

Bez kreseb: všech 15 stran rukopisu (sken 231–245) obsahuje jen text, žádný blok `obrazek` ani soubor `obrazec-*` nevznikl.

## Hranice stran – soulad s rukopisem
- Všechny začátky a konce stran se shodují s rukopisem (první a poslední slova jsem porovnal na každé straně), **s jednou
  výjimkou:**
- **110v/111r:** Neubauer má marginálii „111r“ u s. 114 z. 10 („am lengsten vngeschandt oder vnangefochten…“) **bez
  značky `//`**. Fol. 110v v rukopisu však končí slovy „…vnd bleipt am lengsten [škrt. vndge] vngeschandt“ a fol. 111r
  začíná „oder vnangefochten, so man weyß…“. Rozhodl rukopis: 110v končí „vngeschandt“, 111r začíná
  „oder vnangefochten“ (`pokracovani: true`).
- Hranice uprostřed věty (`pokracovani: true` na následující straně): 109r („vill//acht“), 110v („hauffen//hinaus“),
  111r (viz výše), 112r („do es//den“), 112v („sie//abschussenn“), 113r („gesellenn//vorgenant“), 113v („vnd//furo“),
  114r („ging//nichttsdesterminder“).

## Odstavce – soulad s rukopisem
Neubauer odděluje odstavce většinou mezerou, ne vždy; jako začátek odstavce beru i nový řádek po nedopsaném řádku.
- **109v** „Vnd schick alwegenn…“: u Neubauera samostatný odstavec, v rukopisu pokračuje na témže řádku za „…oder gar“.
  Ponecháno podle Neubauera.
- **110v** „Vnd gut were…“ (s. 113 z. 27): u Neubauera nový řádek (předchozí nedopsaný), v rukopisu na témže řádku
  za „sig oder flucht“. Ponecháno podle Neubauera jako samostatný odstavec.
- **111v** „Vnd hab auch dofur…“ (s. 115 z. 7): stejný případ, v rukopisu souvisle; ponecháno podle Neubauera.
- **113r** „Aber gar heimlich…“ (s. 117 z. 25): na novém řádku jen proto, že předchozí řádek je plný (bez mezery);
  v rukopisu pokračuje na témže řádku → **sloučeno** s odstavcem „Vnd gar vill besser…“.
- **114r** „Du magst auch…“ (s. 119 z. 21): rovněž jen zalomení plného řádku, souvisle s „Aus dem allen…“ (odpovídá
  rukopisu). „Aus dem allen…“ je v rukopisu i u Neubauera nový odstavec.
- Ostatní odstavce odpovídají rukopisu 1 : 1.

## Nadpisy
- **111v:** 7. část („řád pro velká vojska a bitvy“) začíná v rukopisu i u Neubauera bez nadpisu, prostě odstavcem
  „Nun will jch dich aber eins berichten…“. Podle zadání vložen nadpis úrovně 1 v hranatých závorkách s Neubauerovým
  názvem části: `[Ordnung für große Heere und Schlachten]` (Neubauerův obsah s. 6 a přehled textu s. 65: „'Ordnung für
  große Heere und Schlachten' (111v–116r)“). Pro překladatele: připojit poznámku, že nadpis je doplněný.
- Jiné nadpisy v dávce nejsou.

## Položky aparátu (vlastními slovy, Neubauer) – po stranách
- **109r:** s. 111 z. 23 – „feind“ je Neubauerova oprava, rukopis má „fein“.
- **109v:** s. 111 z. 33 – „dem schuczenhauptman“: rukopis má „den …“ (Neubauer opravil). S. 112 z. 3 – „eins theylß“:
  rukopis „eins theiß“ (opraveno). Z. 12 – Neubauer upozorňuje, že u „vnd bey sich hauffen vnd beyeinanderbleybenn“
  by gramaticky patřil konjunktiv (tj. „a aby se u sebe shromáždili a drželi pohromadě“).
- **110r:** s. 112 z. 16 – „fenlenn“: rukopis „femlenn“ (opraveno). Z. 18 – před „schickt“ je v rukopisu škrtnuté
  „sich“. Z. 24 – k „von stunden ane“ je podle Neubauera nutné domyslet „das jglicher“ (tj. aby každý ihned…).
  S. 113 z. 9 – slovo „du“ v rukopisu chybí, doplnil je Neubauer.
- **110v:** s. 113 z. 16 – „einseczenn“: rukopis měl původně „jnseczenn“, „e“ bylo připsáno. Z. 19 – „vnd den
  deynen“: rukopis má „vnd die deynen“ (Neubauer opravil kvůli smyslu). Z. 16–21 – Neubauerův výklad: střelci mají
  z boku vniknout do nepřátelských řad za korouhví a roztrhnout tak jeho šik; tvým lidem, kteří prorážejí zepředu,
  pak nehrozí škoda od těch, kdo byli od svého houfu odtrženi. Z. 21 – před „deinstheyls“ má rukopis navíc „vnd“
  (Neubauer vypustil). Z. 22 – „ge“ v „durchgebrochen“ je v rukopisu vepsáno dodatečně. S. 114 z. 6 – před „werest“
  škrtnuto „wolst“. Z. 10 – před „vngeschandt“ škrtnuto „vndge“.
- **111r:** bez věcně důležitých položek.
- **111v:** s. 115 z. 16 – před „alles“ je v rukopisu škrtnuté „vnd“.
- **112r:** s. 116 z. 5 – „ehedan“: rukopis původně „ehe er dan“, „er“ škrtnuto. Z. 7 – před „mach“ škrtnuto „nach“.
  Z. 12 – před „vonn“ škrtnuto „vnd“. Z. 19 – „einsprengten“: původně „jnsprengten“, „e“ připsáno dodatečně.
- **112v:** s. 116 z. 28 – před „freundt“ škrtnuto „feind“ (písař se opravil: na záda vpadnou *přátelé*, ne nepřátelé).
  S. 117 z. 5/6 – slova „oder hinder dein baner, neben an den hauffen.“ jsou v rukopisu připsána na okraji (na skenu
  dobře viditelný vpisek s odkazovým křížkem vlevo). Z. 14 – před „eintringen“ škrtnutá zkratka „etc.“.
- **113r:** s. 117 z. 17 – před „gegen“ škrtnuto „woll“.
- **113v:** s. 118 z. 12 – „widertheyls“: rukopis „widertheys“ (opraveno). Z. 20 – před „oder“ škrtnuto „von“.
  Z. 23 an. – Neubauerův výklad: obáváš-li se, že protivník také postavil ztracené střelce, oddíly „pod štít“ nebo
  křídla, postav ještě jednou tolik oddílů téhož druhu; podniknou-li takové oddíly protivníka proti tvému šiku totéž,
  co máš dělat ty, budeš proti nim mít připravený stejný počet, abys jejich útok odvrátil.
- **114r:** s. 119 z. 11 – „honn“: v rukopisu opraveno z počátečního „g“ na „h“.
- **114v:** bez položek aparátu.
- **115r:** s. 121 z. 11 – „allen“ je v rukopisu vepsáno dodatečně (nad řádkem).
- **115v:** s. 121 z. 21 – „Bett vnd opfer“ připsáno dodatečně. Z. 25 – „fenlein“: rukopis „femlein“ (opraveno).
  Z. 28 – „die“ vepsáno dodatečně.
- **116r:** s. 122 z. 19 – „wie vorstott“: rukopis „wie ver stott“ (opraveno). Z. 24 – za „vor“ bylo na začátku řádku
  připsáno „lorn“ a zase škrtnuto. Z. 29 – „knoblach“: rukopis „knolach“ (opraveno).

## Nejistá čtení a drobnosti strojopisu
- **114r** „nichttsdesterminder“: v tomto slově je „t“ přepsané nebo vtěsnané a vypadá jako „tt“ (počet úhozů odpovídá
  vtěsnanému písmenu). Rukopis jasně čte „nichtts dester minder“, proto jsem přepsal `nichttsdesterminder`. Jestli
  Neubauer chtěl `nichtsdesterminder`, je potřeba upravit jen tohle slovo.
- **114r** „venunfftiglichenn“: nejspíš překlep strojopisu (rukopis má zhruba „vernu(n)fftiglichen“, tj.
  „rozumně“). Podle zadání ponecháno, jak to má Neubauer. Překladatel ať překládá „rozumně“; případná poznámka je
  na jeho uvážení.
- **114v** „jnczund“ (= jczund „nyní“): tak to má strojopis i rukopis, ponecháno.
- **110v** „doͤrff“: nadepsané e nad o (U+0364).
- Mezery chybějící ve strojopisu jsem doplnil: „host,das“ (111r), „gehe,ehedan“ (112r), „hongt,vnnd“ (113r).
- Pomlčky ve strojopisu (`-` uprostřed věty, např. „keme - alß offt gescheen jst -, das“) jsem ponechal jako
  spojovník, tak jak je napsal Neubauer.
- Na snímcích s. 115 a 117 je čára nad „hostu“ a „es“ a na s. 120 nahoře tužkou „stott – encouraging“. Jde zřejmě
  o poznámky čtenáře, ne o součást edice. Nepřepisováno.

## Osoby a místa (pro poznámky překladatele)
- **111v:** „zu Behem, zu Bolann vnd Breussenn vnd zuletst jn Osterreych“ – Čechy, Polsko, Prusy (řádové Prusy),
  Rakousy. Autor tvrdí, že tam se tyto „polní zřízení“ za jeho dnů užívala, v jeho kraji ale za padesát let nikdy.
  Pro české čtenáře je to zajímavé: jde o husitskou a středoevropskou praxi, kterou Seldeneck zná jen z vyprávění.
- **114v:** „Hansen, deym bruder, der dirß geschribenn hott“ – Hans, bratr adresáta (tedy syn autora), který text
  zapsal. Adresát je syn Philippa von Seldeneck (podle úvodu válečné knihy Friedrich, viz název PDF v `raw/`).
  Ověř v Neubauerově úvodu nebo v příloze o rodině (s. 230 an.).
- **116r:** „muscotnus“ (muškátový ořech), „kuwebenn“ (kubeby, hřebíčkový pepř), „knoblach“ (česnek), „berchtrumb, die
  wurcz“ (kořen, nejspíš bertram (*Anacyclus pyrethrum*), „Bertramwurz“), „gebranten wein“ (pálenka). Jde o dobové
  rady pro jezdce.
- **115v:** modlitba: „funff paternoster vnd funff ave-maria vnd ein glauben“ (5× Otčenáš, 5× Zdrávas, Věřím
  v Boha); „Bett vnd opfer“ je pozdější přípisek.

## Návrhy hesel glosáře (k posouzení)
- `verlorne-schutzen` – cs „ztracení střelci“ (de: verlornn schuczenn, verlornen schuczenn), kategorie útvar; pozn.:
  předsunutí střelci na koních, kteří vpadnou z boku do nepřátelské špice (112v–113r). Podobné jako pozdější „verlorene
  Haufen“.
- `under-den-schilt` – cs „oddíl pod štít“ (de: die vnder den schilt gerennt / rennten), kategorie útvar; pozn.:
  kopiníci, kteří útočí na levou, štítovou stranu nepřítele, kde se ten nemůže bránit (113r).
- `flugel` – cs „křídlo“ (de: flugel, flug, flugen), kategorie šik; pozn.: boční oddíly na obou stranách houfu (113v).
- `glied` – cs „řada“ (de: glider, glid, glidt, glider-weiß), kategorie šik – jestli už v glosáři není.
- `spitz` – špice (de: spicz, spiczen, spiczenn) – ověř, že tvary se „cz“ glosář zachytí.

## Sporná místa
Žádné zásahy do jiných stran, glosáře ani `cs` nebyly. Sporné body pro člověka: hranice 110v/111r (rozhodl rukopis),
čtení „nichttsdesterminder“ a sloučení odstavce „Aber gar heimlich“ na 113r (viz výše).
