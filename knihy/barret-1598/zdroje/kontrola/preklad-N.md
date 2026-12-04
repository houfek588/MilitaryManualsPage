# Překlad dávky N – Barret 1598: výklad cizích slov (slovnik-1 až slovnik-6) a erb (znak)

Strany: `slovnik-1` … `slovnik-6` (sken 257–262), `znak` (sken 263). Všechny mají `stav: prelozeno` a `overeno_clovekem: false`.
`over_strany.py … --prisne`: 0 chyb, 1 varování. Varování je posouzené: slovnik-6, blok 1 – zbytek hesla Taladro „Cariage.“ → „lafetu {Cariage}[^1].“ (nepoměr délek u jednoslovného zlomku, v pořádku).

**Zdroj obrazu:** IIIF archive.org po celou dobu práce vracel 503. Přepis jsem proto dělal z PDF v `raw/` (pypdf, vrstva JPX `fzImg1` stránky s indexem = sken, tj. PDF strana sken + 1). Detaily jsem ověřoval ve výřezech z plného rozlišení. Výřezy obrázků (`drevorez-262.jpg`, `znak-263.jpg`) pocházejí z téhož PDF (autokontrast, šířka 1200 px), ne z IIIF.

## Přehled stran
- **slovnik-1 (sken 257):** nadpis úrovně 1 „A Table, shewing the signification of sundry forraine words …“ a úvod autora. Většina vojenských slov pochází z francouzštiny, italštiny, španělštiny a nizozemštiny. Barret je chce užívat v původní podobě, ne zkomoleně (Caporall, ne Corporall; Corps de guard, ne Core de guard; Camisada, ne Canuasada). Následuje začátek písmene A (Abanderado – Alferez). Kustoda „Alguazil,“ je vynechána.
- **slovnik-2 (258):** A (Alguazil – Artillaria), B, C (Cabo de esquadra – Cauaglere). Signatura „Y 4“ je vynechána.
- **slovnik-3 (259):** C (Caualliere à Cauallio – Curtine), prázdné D, E, F. Heslo Forlorne Sentinell přechází na další stranu (kustoda „or“).
- **slovnik-4 (260):** pokračování Forlorne Sentinell (`pokracovani: true`), G, H, I, prázdné K, L, M, prázdné N, O, P (Parapet – Percluis).
- **slovnik-5 (261):** P (Pectron – Posta), Q, R, S, T. Heslo Taladro přechází na další stranu.
- **slovnik-6 (262):** konec hesla Taladro („Cariage.“), dále T, V a W (The Word). Následuje francouzská závěrečná doxologie „Toute Puissance … Dieu eternel“, „FINIS.“ a koncová viněta (`drevorez-262.jpg`).
- **znak (263):** celostránkový dřevořez `znak-263.jpg`. **Pozor: nejde o tiskařský znak, ale o erb autora** (po stranách štítu je nápis BAR – RET). Heslo „Nella fidelta finiro la vita“ („Ve věrnosti dokončím život“) je zapsané dvakrát: nejdřív zkratkami a značkami, pod tím celé. Navrhuji opravit `kniha.yaml` (strany_poznamka, poznamky_k_prekladu: „tiskařský znak“ → „erb autora“) a pole `list: tiskařský znak` ve `znak.yaml`. Pole `list` jsem podle zadání neměnil.

**Členění:** písmena abecedy jsou krátké bloky `odstavec` („A“/„A“, i prázdná D, K, N). Hesla jednoho písmene na stránce tvoří jeden `seznam`. Heslo, které přechází přes hranici strany, je samostatný `odstavec` (konec strany) s pokračováním `pokracovani: true` na další straně. Cizí hesla jsou v `cs` ponechána v podobě tisku a přeložený je jen výklad. `{…}` jsou jen u termínů glosáře ve výkladu.

## Nejistá čtení (ověřená ve skenu)
| Strana | Tisk (přepis) | Pozn. |
|---|---|---|
| slovnik-1 | *Canuasada* | Kurzíva je rozmazaná, možné je i *Cannasada*. Volil jsem *Canuasada* (= angl. *canvasado*, doložené alžbětinské zkomolení). OCR má „Caruaſads“. |
| slovnik-1 | *Al'arma*, *Alferez* | OCR má „Alarma“, „Alterez“, sken jasně ukazuje *Al'arma* a *Alferez*. |
| slovnik-2 | *Alvarado* | Tak v tisku. Míněno je patrně špan. *alborada*. |
| slovnik-2 | *monnt* | Tisková chyba (obrácené u) za *mount*, ponechána s poznámkou. |
| slovnik-3 | *is che Caporall* | Tisková chyba za *the*, ponechána s poznámkou. |
| slovnik-3 | *on after another* | Tak v tisku (= *one after another*). |
| slovnik-4 | *considerations* | Tisk je porušený, vypadá jako „consideratims“ (asi *consideratiōs*). |
| slovnik-4 | *hosebacke* | Tisková chyba za *horsebacke*, ponechána. |
| slovnik-4 | *Harguluttier* | Tak v tisku (OCR „Harguluttier“). |
| slovnik-4 | *5 or 6000 footemen* | Jedna nula je ve skenu poškozená („6:00“), čtu 6000. |
| slovnik-4 | *buckling* | Písmeno je porušené, zdánlivě *backling*. |
| slovnik-4 | *Orecchione* | Tisk má mezeru „Orecch one“ (vypadlé i). |
| slovnik-5 | *Srerée* | Tisková chyba (přehozená písmena) za fr. *Serrée*. Přízvuk nad e je ve skenu nejistý (může být i „Srerće“). |
| slovnik-5 | *march of fight* | Tisková chyba za *or fight*, ponechána. |
| slovnik-5 | *anie loade of haie* | Tisk „ane/anie“ je nejasný. |
| slovnik-6 | *nightly gouerned* | Nejisté, možné je i *rightly*. |
| slovnik-6 | *wich*, *Ennombre*, *Dieu eternel* | Tak v tisku. |
| znak | „Nella ç. ɗ. ç. v. ç. la ϛ.“ | Zkratkové značky prvního řádku hesla jsou přepsané jen přibližně. |

## Sporná místa (EN + CS + důvod)
1. **Campe-maister** (slovnik-2): „Campe-maister, in Spanish Maestro del Campo, is a Colonell: being the chiefe Commander or officer ouer one Regiment or Tertio.“ → „je to plukovník … nad jedním plukem neboli terciem“.
   **Zadání i kniha.yaml ukládají Campe-maister / Maister of the Campe = polní maršálek. Barretův vlastní výklad ale říká, že jde o plukovníka (maestre de campo, velitele tercia).** Polním maršálkem je u něj až *Camp maister Generall* („the high Marshall of the field“). Doporučuji při revizi knihy projít výskyty: kde jde o velitele pluku, překládat „plukovník“ nebo „mistr ležení“ (v glosáři už je `mistr-lezeni` = Maistre de camp, velitel pluku), a jen *Campe-maister Generall* / *Lord Marshall* překládat „(nejvyšší) polní maršálek“. Rozhodnutí je na člověku.
2. **Trench** (slovnik-6): „Trench, a French word, is the ditch about the wall.“ → „příkop kolem hradby“. Zadání má Trench = zákop, Barret ho ale vykládá jako příkop. V textu knihy se slovo patrně užívá v obou významech, rozhodovat podle kontextu.
3. **Corslet** (slovnik-3): „the armour of a foote souldier, complete“ → „úplná zbroj pěšího vojáka“. V knize je zbroj „půlzbroj“, v textu ponecháno doslovně a vysvětleno poznámkou.
4. **Maniple** (slovnik-4): Barretův manipul je pochodový díl čtverce (několik řad vyvedených přes úzký průchod), ne římský manipul. Glosářové heslo `manipul` („díl šiku, na který se pěchota rozdělí při pochodu“) mu vyhovuje.
5. **Rauelline or Tenaza** (slovnik-5): Barret zaměňuje ravelin a tenaillu. Výklad je přeložen doslovně, záměna je vysvětlena v poznámce.
6. **Taladro** (slovnik-5/6): špan. „vrták“. Barret slovo užívá pro zvedací stroj k usazení děla na lafetu. Přeloženo podle Barreta.
7. **Dutch** (slovnik-1, 5): překládám „Nizozemci / nizozemské“ s poznámkou, že jde o souhrnné označení Němců i Nizozemců (Regiment, Skance, Forlorne).
8. **Squadron**: Barretův výklad (velký počet pikenýrů, také oddíl mušketýrů) potvrzuje zadání „squadron = čtverec (šik)“. **company** v glosáři `en.yaml` vede na `kompanie`, zadání ale určuje „setnina“. Proto jsem u *company* nedával `{}`. Doporučuji tvar *company/companie* v `en.yaml` pro Barreta přemapovat (výjimka v `knihy/barret-1598/glosar.yaml`).

## Tabulka všech hesel Barretova slovníčku
Sloupce: cizí tvar (tisk) | Barretův výklad stručně | navržený český termín | id glosáře (existující, nebo **NOVÉ**).

| Heslo (tisk) | Barretův výklad | Český termín | id |
|---|---|---|---|
| Abanderado | voják, který někdy nese prapor místo praporečníka | podpraporečník (abanderado) | `podprapornik` |
| Al'arma (Alarma) | volání při náhlém přiblížení nepřítele, „do zbraně“ | poplach | `poplach` |
| Alferez | praporečník | praporečník | `prapornik` |
| Alguazil | úředník nejvyššího polního maršálka, zatýká a vykonává tresty | vojenský biřic (alguacil) | **NOVÉ `alguacil`** (pravo); příbuzné `biric`, `profousuv-pacholek` |
| Alerta | výzva k bdělosti při podezření na nepřítele | pozor, pohotovost | `poplach` |
| Alvarado | propuštění ranní stráže bubnem | budíček (ranní signál) | `budicek` |
| Ambuscado | skrytý oddíl v úkrytu, past na nepřítele | léčka | `lecka` |
| Aquaducts | vodovody do města či citadely | vodovod (akvadukt) | – (obecné) |
| Armada | válečné loďstvo nebo velká válečná loď | loďstvo | `lodstvo` |
| Artillaria | „great Ordinance“ | dělostřelectvo, těžká děla | `delostrelectvo` |
| Bando | nařízení generála a válečné rady vyhlášené bubnem nebo trubkou | vyhláška (bando) | **NOVÉ `bando`** (pravo) |
| Bisognio / Bisonnio | „syrový“, nevycvičený voják | nováček | `tiro` (doplnit tvary) |
| Burgonet | přilba pro pěší i jezdce kryjící hlavu, část obličeje a líce | burgonet (burgundská přilba) | **NOVÉ `burgonet`** (zbrane) |
| Cabo de esquadra / Caporall / Caporal (Corporall) | velitel squadry (20–25 mužů) pod kapitánem | kaprál | `kapral` |
| Cabo de Camara | voják pod kaprálem, velí 10–12 mužům | velitel světnice | `velitel-svetnice` |
| Camarada | 11–12 vojáků (půl squadry), společný byt, strava a přátelství | světnice (kamarádstvo) | `svetnice` |
| Camisada (Canuasada) | noční přepad v košilích přes zbroj, aby se útočníci poznali | kamisáda (noční přepad) | **NOVÉ `kamisada`** (sluzba) |
| Campania | pole | pole | – |
| Campania Raza | otevřená rovina bez překážek | otevřené pole | – |
| Campe-maister / Maestro del Campo | plukovník, velitel pluku čili tercia | plukovník / mistr ležení (viz sporné místo 1) | `mistr-lezeni` nebo `plukovnik` (zadání: `polni-marsalek`) |
| Camp maister Generall / Maestre del Campo Generall | vysoký velitel, „high Marshall of the field“ | nejvyšší polní maršálek | **NOVÉ `nejvyssi-polni-marsalek`** (velitele); nebo tvar k `polni-marsalek` |
| Castellano | velitel citadely nebo hradu | kastelán | `kastelan` |
| Cannonera | místo pro dělo v baště | dělová střílna | `strilna` |
| Casamatta | „jatka“; nízké místo pod hradbou, vymetá palbou příkop | kasemata | `kasemata` |
| Cauagleria | jízda všeho druhu | jízda | `jizda` |
| Cauaglere / Caualiere | jezdec-šlechtic; v opevnění vysoký násep pro děla | kavalír | `kavalir` |
| Caualliere à Cauallio | velmi vysoký kavalír, střílí přes hradby a bašty | kavalír (na jiném díle) | `kavalir` |
| Centre | střed šiku | střed (šiku) | – (případně NOVÉ `stred-siku`) |
| Centinell (Sentinell) | voják na stanovišti, v budce na hradbách nebo v poli | hlídka | `hlidka` |
| Centuria / Centurio | římská setnina o 100 mužích / její velitel | centurie / setník | **NOVÉ `centurie`**; `setnik` |
| Cohort | desetina legie | kohorta | `kohorta` |
| Chieffront | zbroj na čelo koně | čelní plát koně (šanfrén) | **NOVÉ `sanfren`** (zbrane), podřazené k `barda` |
| Conuoye | ozbrojený doprovod potravin, markytánů, kupců a munice | doprovod | `konvoj` |
| Contra Round | velitelé kontrolující stráže, hlídky i obchůzky | protiobchůzka | **NOVÉ `protiobchuzka`** (sluzba); srov. `hlavni-obchuzka` |
| Colonell / Coronell | velitel pluku (špan. Maestre del Campo) | plukovník | `plukovnik` |
| Contrafront / spurre | vnitřní část zdi bašty | opěrný pilíř | `operny-pilir` |
| Citadella | pevnost k obraně i ovládání města (Antverpy, Milán, Neapol) | citadela | **NOVÉ `citadela`** (opevneni); dnes jen v pozn. `kastel` |
| Cornet | korouhev kopiníků | korouhev (kornet) | `kornet` / `korouhev` |
| Corps de guard (Core de guard, Corpo de guardia) | „tělo stráže“ | hlavní stráž | `hlavni-straz` |
| Corslet | úplná zbroj pěšáka | půlzbroj | `pulzbroj` |
| Criniere | zbroj koňské hřívy a šíje | krční plát koně (krinyér) | **NOVÉ `krinyer`** (zbrane) |
| Cuisset | zbroj stehna ke kolenům | stehenice | `stehenice` |
| Cuyratz (Cuyrasses) | prsní a zádový plát | kyrys | `kyrys` |
| Colours | prapor („barvy“) | prapor | `prapor` |
| Curtine | hradba mezi baštami | kurtina | `kurtina` |
| Enginero | znalec opevnění, strojů a lstí | inženýr | `inzenyr` |
| Escalada / Scalada | zlézání hradby po žebřících | eskaláda (zteč po žebřících) | **NOVÉ `eskalada`** (opevneni); srov. `zebrik` |
| Esquadra / Squadra | část setniny o 20–25 mužích pod kaprálem | družstvo | `druzstvo` |
| Fila | muži za sebou od čela k týlu | zástup | `zastup` |
| Flancque | bok šiku | bok (šiku) | `bok-siku` |
| Fronte | čelo šiku | čelo (šiku) | `celo` |
| Front (hradby) | přední strana hradby nebo bašty | čelo bašty | `celo-basty` |
| Forlorne Sentinell | hlídka u nepřítele bez hesla | ztracená hlídka | `ztracena-straz` |
| Garrita | strážní budka či věžička na hradbách | strážní budka (garita) | **NOVÉ `garita`** (opevneni) |
| Grueues | zbroj nohou od kolen dolů | holenice | `holenice` |
| Guantlet | zbroj ruky, rukavice | plátová rukavice | `platove-rukavice` |
| Guidon | korouhev jízdních střelců | korouhev (guidon) | **NOVÉ `guidon`** (jednotky), příbuzné `korouhev` |
| Hargubuzier | voják s kalivrem nebo arkebuzou | arkebuzír | `arkebuzir` |
| Hargubuz | (zbraň) | arkebuza | `arkebuza` |
| calliuer | (zbraň) | kalivr | **NOVÉ `kalivr`** (zbrane) – lehčí arkebuza jednotné ráže |
| Harguluttier (Argoletier) | jezdec bez zbroje s kalivrem se snaphance | argoletýr | **NOVÉ `argoletyr`** (jednotky); srov. `jizdni-arkebuzir` |
| snap hance / snap-hance / fire-locke | (zámek) | křesadlový zámek | **NOVÉ `kresadlovy-zamek`** (zbrane) |
| Infanteria | pěší vojáci všeho druhu | pěchota | `pechota` |
| Launcier (Launce) | jezdec s kopím, lehčí než kyrysník | kopiník | `kopinik` |
| Demilance | totéž (lehčí kopiník) | polokopiník | tvar k `kopinik` |
| man at armes | (těžký jezdec) | kyrysník | `kyrysnik` |
| Legion | římský útvar, 5–6000 pěších a 300 jezdců | legie | `legie` |
| Maniple | díl řad a zástupů vyvedený přes úžinu | manipul | `manipul` |
| Maestre del Campo | u Španělů plukovník | plukovník (mistr ležení) | `plukovnik` / `mistr-lezeni` |
| Mayordome | správce domu; ve válce správce a strážce munice | správce munice (mayordomo) | **NOVÉ `majordom`** (delostrelectvo); `hofmistr` je dvorský úřad |
| Moderne warre | nový způsob války | novodobá válka | – |
| Miditerraneall | vnitrozemí | vnitrozemí | – |
| Maritime | přímořská krajina | přímoří | – |
| Orecchione | část bašty zvaná „pome, guard, shoulder“ | orillon (ucho bašty) | **NOVÉ `orillon`** (opevneni) |
| Parapet | horní část hradby kryjící vojáky | předprseň | `predprsen` |
| Pendent | sklon předprsně ven | spád (svah) předprsně | `svah-hradba` |
| Pelmell | promíšení mužů v boji muže proti muži | vřava, zmatená seč (pelmel) | – (případně NOVÉ `pelmel`) |
| Percluis | padací mříž v bráně | padací mříž | `padaci-mriz` |
| Serracenesca | padací mříž | padací mříž | `padaci-mriz` |
| Pectron | zbroj koňské hrudi | koňský náprsník | **NOVÉ `konsky-naprsnik`** (zbrane), podřazené k `barda` |
| Place of armes (generall) | místo, kde se vojsko řadí do šiku | shromaždiště | **NOVÉ `shromazdiste`** (sluzba); srov. `poplachove-shromazdiste` |
| Phalanx | řecký šik v jednom velkém čtverci | falanga | `falanga` |
| Pietranelli / Pietranell | jezdci v kyrysu se zbraní s křesadlovým zámkem | petronelista | **NOVÉ `petronelista`** (jednotky) |
| Pistollier | jezdec obrněný jako petronelista, s pistolí | pistolník | **NOVÉ `pistolnik`** (jednotky) – v glosáři chybí |
| Pouldron | zbroj ramene | náramenice | `naramenice` |
| Posta | stanoviště hlídky | stanoviště | `stanoviste` |
| Quarter | část ležení, kde jsou ubytovány setniny | kvartýr | `kvartyr` |
| Quarteret | zdrobnělina | kvartýrek | `kvartyr` |
| Ranke | muži rameno vedle ramene od boku k boku | řada | `rada` |
| Rauelline (or Tenaza) | vnější ohrada hradeb, šance vně hradeb | ravelin | `ravelin` |
| Rampier | zemní hradba | val | `val` |
| Regiment | několik setnin pod plukovníkem | pluk | `pluk` |
| Recoia | svolání vojáků na shromaždiště bubnem | svolání (recogida) | **NOVÉ `svolani`** (sluzba) |
| Ronda (Round) | skupina vojáků a důstojníků kontrolující stráže v noci | obchůzka | `obchuzka` |
| Roupt | rozražení šiku a útěk | rozprášení (porážka) | – (případně NOVÉ `rozpraseni`) |
| Sallie | výpad; tajný východ z hradby | výpad / výpadní branka | `vypad`, `poterna` |
| Srerée (= Serrée) | semknutí čtverce | semknutí (šiku) | – (případně NOVÉ `semknuti`) |
| Skance | malá pevnůstka z drnů a hlíny (Nizozemí) | šance | `sance` |
| Spontone | železný bodec k prohledávání nákladů sena a slámy | bodec (sponton) | **NOVÉ `sponton`** (zbrane) |
| Squadron | velký počet pikenýrů v šiku; také oddíl mušketýrů | čtverec (šik) | `ctverec` / `sik` |
| musketiers | – | mušketýři | `musketyr` |
| Taladro | stroj ke zvednutí děla na lafetu | zvedací koza | `zvedaci-koza` |
| Cariage | – | lafeta | `lafeta` |
| Taisses | stehenní plechy připojené k půlzbroji | stehenní plechy (tasety) | **NOVÉ `tasety`** (zbrane) |
| Terraplene | zemina nasypaná k vnitřní straně hradby | násep | `nasep` |
| Tertio | pluk | pluk (tercio) | `pluk` (případně NOVÉ `tercio`) |
| Tertiare | uchopit píku ve třetině (na rameno nebo k útoku) | držet píku ve třetině | – (případně NOVÉ `tercirovani`) |
| Trauessa | flankující dílo hradby | boční obranná stavba | `bocni-obrana` |
| Tragon | týl čtverce nebo šiku | týl (šiku) | `tyl` |
| Trench | příkop kolem hradby | příkop / zákop (viz sporné místo 2) | `prikop` / `zakop` |
| Tenaza | malá tvrz z jedné kurtiny nebo bašty | kleště | `kleste` |
| Vanbraces | zbroj paže od náramenic k zápěstí | předloketnice (ramenice) | `predloketnice` |
| Vanguard | přední část vojska | předvoj | `predvoj` |
| Vollie | když střelci vypálí najednou | salva | **NOVÉ `salva`** (delostrelectvo) |
| The Word / watch Word / Mot de guet / Ennombre | heslo vydané generálem pro noční stráže | heslo | `heslo` |

### Návrhy tvarů do `glosar/jazyky/en.yaml` (existující id)
`poplach`: Alarma, Al'arma, Alerta · `prapornik`: Ensigne bearer, Ensigne-bearer, Alferez · `podprapornik`: Abanderado · `budicek`: Alvarado · `lecka`: Ambuscado · `tiro`: Bisognio, Bisonnio · `kapral`: Caporall, Corporall, Caporal, Cabo de esquadra · `velitel-svetnice`: Cabo de Camara · `svetnice`: Camarada · `kastelan`: Castellano · `kasemata`: Casamatta · `kavalir`: Caualiere, Cauallier, Caualliere · `hlidka`: Sentinell, Centinell, Sentinel · `hlavni-straz`: Corps de guard, Corps du guard, Core de guard · `kohorta`: Cohort · `konvoj`: Conuoye, Conuoy · `plukovnik`: Colonell, Coronell · `kurtina`: Curtine · `inzenyr`: Enginero · `druzstvo`: Esquadra, Squadra · `zastup`: file, Fila · `celo`: front, Fronte · `ztracena-straz`: Forlorne Sentinell · `holenice`: Grueues · `platove-rukavice`: Guantlet · `arkebuzir`: Hargubuzier, Harquebuzier · `kopinik`: Launce, Launcier, Demilance · `legie`: Legion · `predprsen`: Parapet · `padaci-mriz`: Percluis, Serracenesca · `falanga`: Phalanx · `naramenice`: Pouldron · `stanoviste`: Posta · `kvartyr`: Quarter, Quarteret · `ravelin`: Rauelline · `val`: Rampier, Rampire · `pluk`: Regiment, Tertio · `obchuzka`: Round, Ronda · `vypad`: Sallie · `sance`: Skance · `ctverec`: squadron · `nasep`: Terraplene · `bocni-obrana`: Trauessa, flanker · `kleste`: Tenaza · `predloketnice`: Vanbraces · `heslo`: watch Word, Watchword · `stehenice`: Cuisset · `kyrys`: Cuyratz, Cuyrasse · `lafeta`: Cariage, Carriage · `musketyr`: Musketier, musketiers · `pulzbroj`: Corslet (už je).

### Nová hesla (id, cs, tvary, kategorie, pozn)
- `kalivr` – kalivr – Calliuer, caliuer – zbrane – lehčí arkebuza jednotné ráže (fr. *calibre*), střílená bez vidlice.
- `argoletyr` – argoletýr – Argoletier, Hargulatier, Harguluttier – jednotky – lehký jízdní střelec bez zbroje s kalivrem se snaphance.
- `kresadlovy-zamek` – křesadlový zámek – snap hance, snaphance, fire-locke – zbrane – zámek, v němž kohout s křemenem křísne o ocílku.
- `petronelista` – petronelista – Pietranell, Pietranelli, Petronell – jednotky – jezdec v kyrysu s krátkou zbraní s křesadlovým zámkem.
- `pistolnik` – pistolník – Pistollier, Pistoletier – jednotky – jezdec v kyrysu ozbrojený pistolemi.
- `shromazdiste` – shromaždiště – place of armes – sluzba – místo, kde se vojsko řadí do šiku (u ležení i pevnosti).
- `kamisada` – kamisáda (noční přepad) – Camisada, Canuasada, camisado – sluzba – noční přepad, útočníci v bílých košilích přes zbroj.
- `protiobchuzka` – protiobchůzka – Contra Round, counter round – sluzba – obchůzka vyšších velitelů kontrolující i obchůzky.
- `garita` – strážní budka – Garrita – opevneni – věžička nebo budka pro hlídku na hradbách.
- `orillon` – orillon (ucho bašty) – Orecchione – opevneni – zaoblený výstupek ramene bašty kryjící dělo v boku.
- `citadela` – citadela – Citadella, Citadell – opevneni – pevnost k obraně i ovládání města.
- `eskalada` – eskaláda – Escalada, Scalada, skaling – opevneni – zteč hradby po žebřících.
- `centurie` – centurie – Centuria – jednotky – římská setnina o 100 mužích.
- `burgonet` – burgonet – Burgonet – zbrane – otevřená přilba s hřebenem, štítkem a lícnicemi.
- `tasety` – stehenní plechy (tasety) – Taisses, Tasses – zbrane – lamelové plechy zavěšené na náprsníku.
- `sanfren`, `krinyer`, `konsky-naprsnik` – čelní plát / krční plát / náprsník koňské zbroje – Chieffront, Criniere, Pectron – zbrane – části bardy.
- `majordom` – správce munice (mayordomo) – Mayordome – delostrelectvo – správce a strážce válečné munice.
- `bando` – vyhláška (bando) – Bando – pravo – nařízení vyhlášené bubnem nebo trubkou.
- `alguacil` – vojenský biřic (alguacil) – Alguazil – pravo – výkonný úředník polního maršálka.
- `svolani` – svolání – Recoia – sluzba – svolání vojska bubnem na shromaždiště.
- `sponton` – sponton (bodec) – Spontone – zbrane – železný bodec; později krátká důstojnická píka.
- `salva` – salva – Vollie, volley – delostrelectvo – současný výstřel všech střelců.
- `nejvyssi-polni-marsalek` – nejvyšší polní maršálek – Camp maister Generall, Maestre del Campo Generall, high Marshall of the field – velitele.

## Osoby a místa (rejstřík)
- Místa: Milán (Millan – citadela), Antverpy (Antwerp – citadela vévody z Alby), Mety (Metz), Neapol (Naples), Nizozemí (low countries).
- Národy: Francouzi, Italové, Španělé, Nizozemci/Němci (Dutch), Řekové (Grecians), Římané (Romaines).
- Osoby: žádné. Erb na `znak` patří autorovi Robertu Barretovi.

## Obrázky
- `knihy/barret-1598/obrazky/drevorez-262.jpg` – koncová viněta (slovnik-6), výřez z PDF.
- `knihy/barret-1598/obrazky/znak-263.jpg` – erb Roberta Barreta s heslem (znak), výřez z PDF.
- Ozdobná iniciála G na sken 257 jako samostatný obrázek zpracovaná není (je doplněna do slova „GEntle“).
