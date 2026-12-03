# Ryff 1558 – překlad dávky D (036r … 048v, skeny 283–308)

Všech 26 stran má `stav: prelozeno`, `overeno_clovekem: false`. Kontrola `over_strany.py … --prisne`: **0 chyb, 0 varování**.
Originál: OCR BSB (`zdroje/ocr_bsb/`), každá strana porovnaná se skenem (BSB IIIF, sporná místa ve výřezu v plném rozlišení).
Doplněny ozdobné iniciály (`AVß`, `DJe`, `VNder`, `IN`, `FVr`, `ES` …), rozepsány nosovky (`vñ` → `vnd`), vynechána záhlaví, foliace, kustody a signatury.
U nadpisu každé kapitoly je poznámka s paralelou „Srov. Tartaglia, Quesiti …, list …“.

**Návaznost na 035v:** strana 035v (jiná dávka) byla v době práce prázdná kostra. 036r začíná `pokracovani: true` slovy „eingeladen werde …“ / CS „nabit.“. Až se bude 035v překládat, je třeba sladit konec věty (kap. XII o vlivu ucpání/nabití).

## Přehled stran
| Strany | Obsah |
|---|---|
| 036r | Konec kap. XII (III. kniha). **Kap. XIII**: proč terčovnice / lovecká puška střílí příměji než hákovnice, ale hákovnice zasáhne prudčeji – tíže koule působí víc než rychlost. |
| 036v | **Kap. XIV**: výstřel do lodi na vodě zasahuje slaběji než do zdi (poddajný cíl). **Kap. XV**: jak otevřít zatlučenou zátravku. |
| 037r | Konec kap. XV (vrtání nové zátravky, nahřátí). **Kap. XVI**: proč výstřel nablízko zasahuje slaběji než v dálce (útvar hnaného vzduchu). |
| 037v–038r | Kap. XVI dokončení. **Kap. XVII**: jak najít vzdálenost, na niž dělo zasahuje nejmocněji (průsečík čáry výstřelu s vodorovnou). |
| 038r–038v | **Kap. XVIII**: proč se do hlavně zasouvají ucpávky (Ryffův doplněk z Vitruvia o praxi a teorii). |
| 038v | **Kap. XIX**: přitažlivá síla rozpálené hlavně (pes vtažený k ústí; přirovnání k lékařským baňkám). Nadpis **kap. XX**. |
| 039r–039v | **Kap. XX**: proč se děla trhají vzadu nebo u ústí, a ne uprostřed (výpar ledku, nálož, ucpávka). Nadpis **kap. XXI**. |
| 040r–041r | **Kap. XXI**: zkouška nově osazené hlavně dvěma latěmi (měření tloušťky kovu kolem vývrtu); dva dřevořezy (292, 293). |
| 041v–042r | **Kap. XXII–XXIII**: proč mířidla seřízená na terč chybují při střelbě vzhůru a dolů (zorná čára × čára koule). |
| 042r | **Kap. XXIV**: mířidla, která trefují příliš vysoko, trefují na větší dálku ještě výš. |
| 042v–043r | **Kap. XXV**: mířidla, která trefují příliš nízko (dvojí protnutí zorné čáry s dráhou koule). |
| 043v–044v | **Kap. XXVI**: proč se nablízko střílí jistěji než do dálky a jak to napravit (dech, tep, chvění, vítr). |
| 044v–045r | **Kap. XXVII**: rozptyl ran z terčovnice / ručnice na stejný cíl. Konec třetí knihy. |
| 045v | Titul a nadpis **IV. knihy** (porovnání výstřelů podle hmoty koule a nálože, kalibrová měrka). **Kap. I**: která koule doletí nejdál – olověná, železná, kamenná. |
| 046r–046v | Kap. I pokračování (poměry dostřelů, vlašský kvadrant, body 1–6). **Kap. II**: účinek olověné × železné × kamenné koule na stejnou vzdálenost. |
| 047r | Šestá otázka (železná × kamenná koule). **Kap. III**: proč koule sviští. **Kap. IV**: doletí dál těžká, nebo lehká koule. |
| 047v | Kap. IV dokončení (dřevěná × olověná koule). **Kap. V**: zhotovení kalibrové měrky (Hartmann, Tartaglia, norimberské míry), výpočet průměru přes třetí mocninu. |
| 048r | Kap. V dokončení: třetí odmocnina, odkazy na Ryffovu knihu o uměních, přesnost vzorové koule, poměry hustot olovo / železo / kámen. |
| 048v | Vyobrazení kalibrové měrky (dřevořez 308) s výkladem čtyř stupnic; **„End des vierdten Buchs“** – konec dělostřelecké části. |

## Nejistá čtení a vady tisku (ověřeno ve skenu)
- **043r**: tištěná foliace „XLVII“ místo XLIII (poznámka 1 na 043r).
- **048v**: „von 5 pfund auff **1000 lb.**“ – ve skenu zřetelně 1000, stupnice ve vyobrazení však končí 100 (pozn. 3).
- **048v**: horní konec vyobrazení měrky zakrývá přilepený proužek / přeložený okraj; kamenná stupnice je vidět jen do 30 (text: do 40), stupnice stopy jen do 10 (text: 12 palců).
- Tiskové chyby **ponechané v `de`** (vysvětleny v poznámkách, kde mění smysl): theichs (045v), merden (045v), frg (046r), scher (046r), angsam (046r), eusseren (046r), kulgel, ferembder, volgel, vilfetige, weig, andes, „vnd vnd“, „die die“ (046v), proporiton (048r), Dieameter, dasselibg (048r), Cubus 225 (047v), spaciums (048v).
- **Tiše normalizováno**: „solch-cher“ → „solcher“ (036v, zdvojená slabika na konci řádku); zdvojené závorky v tisku (037v, 041r).
- Hranice stran: všechny ověřeny proti OCR a kustodám. Rozdělená slova jsou přesunuta celá na stranu, kde končí („sol-ches“ → 044r, „glei-cher“ → 044v, „ku-gel“ → 046v: 046r končí „so ein yede“, 046v začíná „kugel wigt“). Kustoda „Augen“ na 048r je vynechána, nadpis 048v začíná celým slovem „Augenscheinliche“.

## Sporná místa
| Strana | Originál | Překlad | Proč sporné |
|---|---|---|---|
| 036r | kap. XIII: Hacken zasáhne „harter“, Zilror střílí „gerader“ | přeloženo podle Ryffa | Ryff vyznívá opačně než Tartaglia I, 15 (u něj ručnice s menší náloží…); pozn. 4. Ryff navíc dosazuje terčovnici / hákovnici za Tartagliovo schioppo / archibuso. |
| 038v | „in obgesetzten Capitel einen“ | „v jedné z výše uvedených kapitol“ | patrně zkomolené číslo kapitoly; pozn. 3. |
| 040v | výstřel se odchýlí „auff die lincken seiten“ × dále „rechten“ | podle tisku | Ryff si stranu odchylky protiřečí (Tartaglia I, 23: k silnějšímu kovu); pozn. 1. |
| 041r | „am vntersten theil dicker“ | „dole silnější“ | podle pravidla na 040v (větší vzdálenost F > E = tenčí kov) by měl být kov dole tenčí; pozn. 1. |
| 045r | „ein halber zwerch finger“ | „na půl prstu napříč“ | v kap. XXVI i u Tartaglii (I, 30) je to „na šířku prstu“. |
| 046r | „ein wenig minder dann in der proportion sesquiquinta“ | „o něco méně než v poměru sesquiquinta“ | odporuje „ein wenig weiter … als auff 3600“; Tartaglia: „o málo víc“. |
| 046r | „die eusseren kugelen“ | „železné koule“ | zřejmě za „eiseren“. |
| 046v | „ye nidriger gehen werd die eisen kugel gegen der pleyen“ | „poměrně proti olověné“ | kapitola srovnává železo × kámen, mělo by být „gegen der steinen“; Tartaglia II, 4 navíc vyznívá opačně. |
| 046v | „oder weiter in die ferne geen“ | „čili doletí dál do dálky“ | u Tartaglii (II, 5) jen účinek / průraz („passata“); Ryffův doplněk nedává v otázce smysl. |
| 047r | „mit halber ladung“ | „s poloviční náloží“ | u Tartaglii stejná nálož (2/3 váhy železné koule), tj. pro kamennou kouli dvojnásobná. |
| 047v | „Cubus 225“ | „třetí mocnina 225“ | správně 125 (5³); následné 250 počítá se 125. |
| 047v | „die im Diameter noch also groß wer“ | „v průměru dvakrát tak velká“ | výpočet ³√(2·5³) dává kouli dvakrát těžší, ne s dvojnásobným průměrem (Tartaglia II, 10: koule „dvojnásobná“). |
| 048v | „von 5 pfund auff 1000 lb.“ | „do 1000 liber“ + pozn. | stupnice končí 100. |

## Obrázky
| Soubor | Strana | Obsah |
|---|---|---|
| `obrazky/drevorez-292.jpg` | 040v | Zkouška vývrtu nového děla dvěma latěmi (A–D, E); krajina s městem, puškař, přihlížející. Odstavec je kolem dřevořezu rozdělen na dva bloky. |
| `obrazky/drevorez-293.jpg` | 041r | Druhý pohled na měření latěmi (body E, F) – tloušťka kovu nahoře a dole. |
| `obrazky/drevorez-308.jpg` | 048v | Kalibrová měrka: čtyři stupnice (stopa 1–10[–12], olovo 5–100, kámen 5–30[–40], železo 5–100); horní konec zakrytý přilepeným proužkem. Výřez celé výšky pruhu (500 × 2783 px). |

Všechny výřezy jsem po uložení otevřel a zkontroloval (nic neuříznuto, bez sousedního textu).

## Paralely s Tartagliem (Quesiti et inventioni diverse, 1554)
| Ryff | Tartaglia | Poznámka |
|---|---|---|
| III, 13 (036r) | I, 15 (21 v – 22 r) | Ryff obrací závěr; jiné zbraně (terčovnice/hákovnice). |
| III, 14 (036v) | I, 16 (22 r) | věrně |
| III, 15 (036v–037r) | I, 17 (22 v) | zkrácen kontext (nepřítel zatlouká děla) |
| III, 16 (037r–037v) | I, 18 (23 r – 23 v) | |
| III, 17 (037v–038r) | I, 19 (23 v) | |
| III, 18 (038r–038v) | I, 20 (24 r) | + Ryffův exkurz o Vitruviovi |
| III, 19 (038v) | I, 21 (24 r – 24 v) | + přirovnání k baňkám |
| III, 20 (038v–039v) | I, 22 (24 v – 25 r) | |
| III, 21 (039v–041r) | I, 23 (25 v – 26 v) | **Tartaglia I, 24 Ryff vynechává.** |
| III, 22 (041v) | I, 25 (27 r – 27 v) | vynechány osobní údaje střelce (2000 ptáků) |
| III, 23 (041v–042r) | I, 26 (27 v) | |
| III, 24 (042r) | I, 27 (27 v – 28 r) | |
| III, 25 (042v–043r) | I, 28 (28 r – 29 r) | + Ryffův doplněk o dvojím protnutí |
| III, 26 (043v–044v) | I, 29 (29 r – 30 v) | Tartaglia už uvádí dech, tep a chvění, Ryff přidává vítr |
| III, 27 (044v–045r) | I, 30 (30 v – 31 r) | poslední dotaz Tartagliovy I. knihy |
| IV, 1 (045v–046v) | II, 1–4 (31 v – 32 v) | čtyři dotazy spojeny do jedné kapitoly |
| IV, 2 (046v–047r) | II, 5 + II, 6 (32 v – 33 r) | Ryff ponechává pořadí „pátá / šestá otázka“ |
| IV, 3 (047r) | II, 7 (33 r – 33 v) | vynechán příběh z obléhání Rhodu |
| IV, 4 (047r–047v) | II, 8 (33 v) | |
| IV, 5 (047v–048v) | II, 9–12 (34 r – 36 v) | samotná měrka, Hartmann, norimberské míry, odkazy na Ryffovu knihu o uměních a vyobrazení měrky jsou Ryffovy |

**Ryffovy vlastní doplňky:** Vitruvius (038r), baňky (038v), dvojí protnutí zorné čáry (042v), vítr (044v), Georg Hartmann a norimberská stopa a libra (047v), odkazy na „Kunstbuch“ a početnici (048r), vyobrazení měrky (048v).

## Terminologie (Ryff DE ↔ Tartaglia IT ↔ CS)
| Ryff | Tartaglia | CS (zde) | Pozn. |
|---|---|---|---|
| Absehen (vorder/hinder) | mira | mířidlo (přední/zadní) | |
| auglini, lini des augs | linea visuale | zorná čára | |
| lini des schuß / der kugel | transito | čára výstřelu / čára koule | Tartagliovy strany mají „dráha“ |
| Zilror, Zilbüchse | schioppo | terčovnice | |
| Birßbüchse | – | lovecká puška | |
| Hack(en), halber Hack | archibuso | hákovnice | glosář |
| Handror / Handbüchse | schioppo | ručnice / ruční puška | |
| Scheibe | – | terč | **bez závorek** – glosář mapuje Scheibe → kotouč |
| Plat, Blat | brocca | střed terče | |
| Wisch, Wüsch | stroppaioni | ucpávka | **bez závorek** – glosář mapuje wüsch → vytěrák |
| dunst (des Salniters) | ventosità | výpar | Tartagliovy strany: větrnost |
| zündloch | focone | zátravka | glosář; Tartagliovy strany: zápal |
| verschlagen, vernagelt | inchiodato | zatlučený | |
| form des getribnen luffts | – | útvar hnaného vzduchu | podle Tartagliových českých stran („vzdušný útvar“) |
| puluer sack | – | prachová komora | |
| Welscher Quadrant | squadra | vlašský kvadrant | |
| punct | punto | bod | |
| Visierstab, Meßstab | – | kalibrová měrka, měřicí hůl | |
| Stadtschuch, Zol, Minuten | – | městská stopa, palec, minuta (= ¼ palce) | |
| mauren brecherin | – | bořič hradeb | |
| Ventosen, Schrepffköpffe | – | baňky | |
| radix Cuba / Cubus | radice cuba / cubo | třetí odmocnina / třetí mocnina | |

## Návrhy do glosáře
| id | cs | de | kategorie | pozn |
|---|---|---|---|---|
| miridlo | mířidlo | Absehen, absehen, abgesehen | zbrane | přední a zadní mířidlo ručnice; Tartaglia „mira“ |
| zorna_cara | zorná čára | auglini, Augenlini, lini des augs | mereni | Tartaglia „linea visuale“ |
| tercovnice | terčovnice | Zilror, Zilbüchse, Zilbüchsen | zbrane | přesná terčová puška |
| lovecka_puska | lovecká puška | Birßbüchse, Birßbüchsen | zbrane | puška k pirši (lovu) |
| ucpavka | ucpávka | Wisch, Wüsch (ve smyslu nálože) | delostrelectvo | **konflikt**: glosář má „wüsch“ → vytěrák; u Ryffa (Tartaglia stroppaioni) jde o chomáč sena/koudele na prach – rozlišit podle kontextu, nebo „wüsch“ z vytěráku pro tuto knihu vyjmout |
| terc | terč | Scheibe, Scheiben (střelecký terč) | zbrane | **konflikt**: glosář mapuje Scheibe → kotouč (nízké kolo); pro ryff-1558 výjimka |
| stred_terce | střed terče | Plat, Blat | zbrane | Tartaglia „brocca“ |
| kalibrova_merka | kalibrová měrka | Visierstab, Meßstab | delostrelectvo | Hartmannův Kaliberstab |
| vypar | výpar | dunst | delostrelectvo | výpar zapáleného ledku |
| vlassky_kvadrant | vlašský kvadrant | Welscher Quadrant | delostrelectvo | Tartagliova squadra, 12 bodů |
| prachova_komora | prachová komora | puluer sack | delostrelectvo | |
| zatlouci | zatlučení (zátravky) | verschlagen, vernageln | delostrelectvo | |
| borič_hradeb | bořič hradeb | mauren brecherin | delostrelectvo | ověřit proti stávajícímu „Mauerbrecher“ v glosáři |
| mestska_stopa | městská stopa | Stadtschuch | miry | norimberská asi 30,4 cm |

**Problematické mapování v glosáři** (pro ryff-1558 jsem u nich vynechal `{…}`): Fewrbüchsen (glosář: ohnivý moždíř; zde obecně „palné pušky“), Ladung (glosář: odměrka nálože; zde „nálož“), Leger (ležení), Eisen (železo píky; zde kov/železná koule), Zeug (zde „materiál“).

## Osoby a místa pro rejstřík
- **Georg Hartmann** (1489–1564), norimberský matematik a výrobce přístrojů (047v).
- **Niccolò Tartaglia** (1499/1500–1557), v tisku „Nicolaus Tartalea von Brixen“ – Brixen = Brescia (047v).
- **Vitruvius**, De architectura (038r).
- **Norimberk** (Nürmberg) – míry a váhy (047v, 048v); **Benátky** (Venedig) (047v).
