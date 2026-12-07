# Přepis – dávka C (022r – 031v), Valdés 1589

Režim: přepis ze skenu (`chybi_original` → `chybi_preklad`), `cs` nevyplněno, `overeno_clovekem: false`.
Text čten ze skenů `obrazky/sken-0024` … `sken-0034` (výřezy ×2–×3), OCR BNE jen orientačně (velmi slabé).
`over_strany.py … --prisne`: 20 stran, 0 chyb, 20 varování (jen „poznámka bez odkazu“ = marginálie čekající na překlad).

## Přehled stran (obsah stručně)
| strana | sken | obsah |
|---|---|---|
| 022r | 24 vpravo | (Lond.) trest pro důstojníky, kteří předávají heslo; V.: zastávky na pochodu, arkebuzíři vs. coselete, „dlouhý provaz“ tercia |
| 022v | 25 vlevo | V.: odpovědnost nejvyššího šikovatele za pořádek; L.: totéž; V.: otázka rozdělení tercia na pochodu |
| 023r | 25 vpravo | L.: pořadí pochodu (rukáv a garnizona arkebuzírů pravé ruky, píky, prapory uprostřed, levá ruka, zadní rukáv); V.: proč pravá napřed |
| 023v | 26 vlevo | L.: pravá ruka nejvznešenější; V.: kam zavazadla; L.: zavazadla podle polohy nepřítele, eskorty, jinak vpředu |
| 024r | 26 vpravo | výhody zavazadel vpředu; V. souhlasí; L.: v Berberii zavazadla doprostřed šiku |
| 024v | 27 vlevo | Caesar u Alexandrie (Suetonius); obětování zavazadel jako lest; V.: koně a pacholci; L.: jezdit až míli za ležením |
| 025r | 27 vpravo | místo jezdců a pacholků s píkami v šiku; kritika pacholků u praporů |
| 025v | 28 vlevo | sesednutí před ležením, příprava ležení, plaça de armas, hlavní stráž 25 mužů |
| 026r | 28 vpravo | explanady, gastadores, mistr ležení generál rozděluje stráže, dohoda šikovatelů |
| 026v | 29 vlevo | heslo od generála, nasazení stráží za soumraku, obchůzky, trestání nedbalosti |
| 027r | 29 vpravo | V.: vzdálenosti stráží a hlídek; L.: zákopy, 70–80 kroků, hlídky 30 kroků |
| 027v | 30 vlevo | dvojité a jednoduché („ztracené“) hlídky, poplach jen s jistotou |
| 028r | 30 vpravo | šikovatel obchází stráže, ticho ve strážnici; V.: proč „perdidas“; L.: pravá centinela perdida |
| 028v | 31 vlevo | kontraseño; V.: mají se hlídky stáhnout při poplachu? L.: ne; setniny na stráži tvoří šik u hlavní stráže |
| 029r | 31 vpravo | postup šikovatele při poplachu, návrat jen s rozkazem generála; nedbalé dávání hesla |
| 029v | 32 vlevo | jak hlídka žádá heslo (doutnák v kohoutu, píka nastavená), „Moto“ = el nombre; V.: pochybnost |
| 030r | 32 vpravo | L.: povinnosti hlídky, cizinec z venku; V.: malé strážnice; L.: jejich účel |
| 030v | 33 vlevo | V.: stahování stráží ráno; L.: jen rozkazem šikovatele; rozkazy jen přes šikovatele, munice |
| 031r | 33 vpravo | šikovatel „procurador“ vojáků, nástroje (capitan de campaña, furiel mayor, atambor mayor), pobočník |
| 031v | 34 vlevo | krátké otázky o přebírání hesla; Karel V. a Villandrando u Düren |

## Hranice stran a pokračování
- **021v → 022r:** 021v (sken 24 vlevo, dávka B) končí řádkem „… en los solda-“ s kustodou „dos“; slovo **„soldados“ je celé na 022r**, 022r má `pokracovani: true` (mluví dál Londoño, V. nastupuje uprostřed strany). **Dávka B: 021v má končit „… en los“** (021v zatím `chybi_original`).
- Slova rozdělená přes hranici přesunuta na následující stranu: vanguar-|dia (022r→022v), ma-|no (023r→023v), procu-|rar (025r→025v), guar-|dia (027v→028r), orde-|nes (026v→027r), esqua-|dron (028v→029r).
- 029v končí celou promluvou V.; 030r začíná novou promluvou „L. Sabed …“ (bez `pokracovani`). 031r končí celou větou, 031v začíná „V. A muchas …“.
- 031v → 032r: kustoda „pues“, 032r (dávka D) začíná „pues los capitanes …“ s `pokracovani: true` – navazuje.
- Kustody s interpunkcí („llegue,“, „despojo.“, „seria:“) jsou jen kustody, text pokračuje na další straně.
- 025v nemá kustodu (text navazuje „y este cuerpo“ → „de guardia“ na 026r).

## Zásady použité při přepisu
- Tildy rozepsány (cõ → con, quãdo → quando, bãderas → banderas, Villandrãdo → Villandrando, q̃ → que); ñ ve „eñsto“, „eñl“ = „en esto“, „en el“.
- Slitá slova rozdělena (alos → a los, delos → de los, enel → en el, defuera → de fuera, aver → a ver, deprimero → de primero, dezisvos → dezis vos); tiskové mezery uvnitř slov ponechány (des hecho, de masiada, a vn que, a lojar, a compañarle).
- Každá promluva (V. / L.) = samostatný odstavec; uvnitř promluvy tisk odstavce nevyznačuje (např. „Pero aduertid…“, „Y quando…“, „En alojando…“ ponechány v bloku).
- Rukopisné přípisky čtenáře (opravy „es“, „a“, „se“, podtržení, svorky) nepřepsány.

## Tiskové chyby ponechané v `de` (vysvětleno v `poznamky` dotčené strany)
- 023r „Que **el** la causa“ (= es; čtenář připsal „es“), „camino“ (= camine?), „mano siniestro“, „arcubuzeros“; tisk snad „auangnardia“ (obrácené u, přepsáno „auanguardia“ – nejisté).
- 024r „su **ropd**“ (= ropa; čtenář připsal „a“).
- 024v „dechar“, „debacho“, „**lo** victoria“.
- 025v „placa de armas“ (bez cedilly), „des dicho alojamiento“.
- 026v / 026r marginálie „campana“ bez tildy (= campaña).
- 027v „sireño“ (= sueño), „no se consiguir“.
- 028v „deue **llenar** differente contraseño“ (= lleuar), „los officiales pero platicos“ (= poco?).
- 029r „ciertos **põder lo**“ (rozepsáno „ponder lo“, = poder lo), „quero“.
- 029v „se llegua“, „lleue à el“ (= llegue?), „nuestra campo“, „jo … ojdo“.
- 022v „a ostro ninguno“, 023r „occasio“ (bez viditelné tildy), 031r „recando“, „bene merita“ ponechány bez poznámky.

## Nejistá čtení / [nečitelné]
- Místa `[nečitelné]` nejsou.
- 027r marginálie 5: konec slova „guardia“ zakryt skvrnou (čteno ze souvislosti).
- 029v marginálie 3: drobné písmo „Facil cosa **en el** enganarse la vista **vel** oydo“ – přepsáno „es el … vista y el oydo“ (nejisté).
- 024v marginálie 1: „Mucho **sea de** trabajar“ ponecháno (= se ha de).
- 023v marginálie 2: „mas comodidades lleuar“ (= comodidad es?).

## Marginálie
Všechny tištěné marginálie (69) jsou v `poznamky` stran ve tvaru „Marginálie: *…* [k bloku N, u slov „…“]“. Kde marginálie začíná u jiného řádku, než ke kterému obsahem patří (023r/3, 024r/1, 024v/4, 028v/1, 030r/2, 030v/1, 031v/2), je to v hranaté závorce uvedeno. Zkratka „Al Sargen. mayor“ (022v) rozepsána.
Kromě marginálií mají strany 023r, 024r, 024v, 025v, 027v, 028v, 029r, 029v poznámku o tiskových chybách (bez značky – překladatel ji přečísluje / zapracuje).

## Dřevořezy a vyobrazení
Žádné (jen text a marginálie).

## Osoby, místa, reálie pro překladatele
- Iulio Cesar a Suetonius (Divus Iulius 64: plavání u Alexandrie s rukopisy, plášť v zubech) – 024v, marginálie s latinskou citací.
- Berberia (severní Afrika) – 024r.
- Emperador Carlos Quinto, „jornada de Dura“ = tažení proti Düren (Jülich) 1543; Villandrando, sargento mayor – 031v.
- Italové „Moto“ (motto = heslo) – 029v.
- Pojmy: manga / guarnicion de arcabuzeria, plaça de armas, explanadas, gastadores, general del artilleria, cuerpo de guardia, centinelas dobles / senzillas / perdidas, nombre / contraseño, ronda, furiel mayor, commissario, capitan de campaña, atambor mayor, ayudante (pobočník šikovatele), bagaje / bagaye / carruaje, serpentina (kohout arkebuzy), terciar la pica.

## Návrhy hesel glosáře (k ověření, glosář neměněn)
- contraseño – heslo / znamení (vedle „nombre“), kategorie služba.
- serpentina – kohout (doutnákový zámek), kategorie zbraně.
- explanada – (vyrovnaná) prostranství / průsek, kategorie ležení.
- capitan de campaña – polní kapitán (policejní a ubytovací úřad v poli), kategorie hodnosti.
