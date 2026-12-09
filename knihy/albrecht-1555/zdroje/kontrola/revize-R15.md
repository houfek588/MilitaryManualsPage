# Revize R15 – fol. 147 r – 169 v (skeny 307–341), 31.–42. obrazec šiku

Prošel jsem všech 24 stran (12 textových rect a 12 dvojstran s kresbou). Text jsem četl proti skenu po pásech ve výřezech ×2,
sporná místa ×4–14. Kresby jsem kontroloval celé a počty houfů a děl ve výřezech. Všechny strany mají `stav: zkontrolovano`
a `overeno_clovekem: false`.
`over_strany.py … --prisne`: 24 stran, 0 chyb, 0 varování. `over_glosar_odkazy.py`: albrecht-1555 0 nefunkčních z 2764.

## Opravy přepisu `de` (proti skenu)
| Strana | Bylo | Opraveno | Pozn. |
|---|---|---|---|
| 147r, 149r, 151r, 153r, 155r, 157r, 159r, 161r, 165r | angefehr | **angefahr** | ve výřezu je zřetelně uzavřené a; výjimka je **163r**, kde rukopis opravdu píše „angefehr“ (ponecháno) |
| 147r | in die breitten | in die **breiten** | |
| 147r, 165r | schriftlichen | **schrifftlichen** | |
| 147r | treffen. Es mögen · gelegenheit vnd antzeigung | treffen **/** Es mögen · gelegenheit **/** vnd | virgule podle rukopisu |
| 149r | welche … | **Welche** … | velké W jako na ostatních stranách |
| 149r | des feindes **begegnung** geordenet | des feindes **gegenzug** geordenet | ve výřezu „gegenzůg“, stejná formule je i na 157r a 165r; doplněny virgule za „figuren“ a „abbrechen“ |
| 151r | zusterken | **zustercken** | |
| 155r | derselbig hauff · mit gewalt in · etc. ein hauff | derselbig **hauf** · mit gewalt **/** in · etc. **/** ein hauff | |
| 157r | spitz **weng** | spitz **wertz** | = spitzwärts (hrotem, klínem), zakončení jako „fürwerts“ na 167r; viz Nejistá čtení |
| 157r, 167r | der platz | der **pletz** | 157r opraveno, 167r už „pletz“ mělo |
| 157r | eine oder mer oder | eine oder mer **/** oder | |
| 163r | zu irem · mit irer ordnung | zu **ihrem** · mit **ihrer** ordnung | rukopis zde píše ih- (jako „ihre geschickligkeit“ na téže straně) |
| 167r | in irer wagenburg · schwencken vor · obristen selbst | in **ihrer** · schwencken **/** vor · obristen **/** selbst | |

**Zadaná ověření:**
- **161r „80000“** – číslice ověřena ve výřezu ×14 a porovnána s 8 v „18000“ (161r) a „80000“ (159r) a se šestkami
  v „62000“ (161r), „56000“ (159r) a „16“ (155r). První číslice má uzavřenou horní i dolní smyčku jako 8. Šestka této ruky
  má nahoře otevřený háček („б“). Čtení **80 000** platí a součet 18 000 + 62 000 = 80 000 sedí. Poznámka na 161r je upravená.
- **167r „schicht wagen“** – výřez ×6: po „sch“ následuje krátké i a „cht“, chybí ascender l i písmeno a. Čtení **schicht**
  platí, překlad je „dvě přední řady vozů“. Bez `{}`, protože glosářové heslo Schicht = směna sem nepatří.
- **heupt-/haupt-:** jediný výskyt v dávce je na 147r „verstendiger haupt-|man“ a rukopis tu ve výřezu ×8 zřetelně píše
  **haupt** (uzavřené a, u s obloučkem). Přepis „hauptman“ jsem ponechal, `{hauptman}` funguje.

## Věcné opravy překladu a terminologie
- **„für sich in die leng“** bylo na všech 12 textových stranách přeloženo chybně jako „místo, které je *samo o sobě* N provazů
  dlouhé“. Opraveno na „místo, které má **dopředu na délku** N provazců {Sel} a na šířku M“ (stejně jako na zrevidované 099r).
  Do poznámky 1 jsem doplnil, že leng = hloubka a breit = šířka čela.
- **provaz → provazec** v textu i v poznámkách (všech 12 textových stran) a `{Sel}` při prvním výskytu. Přepočty na stopy jsem
  zkontroloval (× 140) a všechny sedí. **`{hauffen}`** je doplněn při prvním výskytu houfu na všech textových stranách.
- **gegenzug / gegenordnung = protišik** (149r, 157r, 165r, 167r, a v popisech 149v, 157v, 165v). Dřívější „postup nepřítele“
  a „nepřítel, jak táhne proti nám“ jsou nahrazené. Na 147r „im gegen zugk wehr“ = „táhl vstříc v protišiku“.
- **roh šiku:** 147r „dvěma rohy {hornern}“ (odkaz funguje). Poznámka 2 je zkrácená.
- Doplněné odkazy: 147r `{ordnung}`, 149r `{grob geschütz}`, 151r `{groben geschütz}`, 153r `{gros geschütz}`, 159r
  `{geringsten pferden}`, 167r `{geringen Reutter}`, `{geringen pferden}`. Všechny jsou ve výpisu glosáře a kontrola je hlásí jako funkční.
- 153r: „jednou tak široký, než byl předtím“ → „dvakrát tak široký jako předtím“; „má se nepřítel mezi sebou“ → „máme nepřítele
  mezi sebou a můžeme ho bít ze všech stran“. Kalk „se má nechat houfy … udeřit“ je přestavěný.
- 155r: „zwey schichtig“ → „uspořádán dvojitě“ (místo „ve dvou vrstvách“). **„das meiste feldtgeschütz“** → „**většina** polních
  děl“ (dříve „hlavní polní děla“). Doplněno „porazit [nepřítele] děly“ a „nechat udeřit“ je přestavěné. Poznámka 2 je zpřesněná.
- 157r: „hrotem“ podle nového čtení „spitz wertz“. Poznámka 2 je přepsaná a „vnd also die ordnung auff der rechten seitten“
  je přeložena jako „a stejně tak šik na pravé straně“.
- 163r: „kdyby se o vpád pokusil“ (věta neměla podmět) → „kdyby došlo k vpádu, lze … ostřelovat podél [hradby]“.
- 167r: „o 20 000 jezdcích“ → „čítajících 20 000 jezdců“. Poznámka 3 (černí jezdci) je zkrácená.
- 149r, 151r: stylistické úpravy (přepad, „totiž místo“). Nadpisy „Následuje N. obrazec šiku“ (úroveň 2) a 169r
  „42. obrazec šiku atd.“ jsou v pořádku.

## Popisy kreseb (proti skenu)
| Strana | Oprava |
|---|---|
| 147v | Popis je přepsaný. Za předním houfem stojí oblouk **asi 13 děl**, ne „asi dvaceti“. Za velkým houfem je svislá řada 9 děl a pravé řady mají 5 a 6 houfů. Celkem je **24 houfů + malý čtverec** v ústí rohů (B15 uváděla 24 včetně čtverce), text uvádí 23. Vozová hradba má vnější šikmé řady a uvnitř dvě kratší šikmé řady. |
| 149v | Uprostřed nepřítele stojí „menší a dva velké houfy“, ne „tři velké“. Dva velké houfy s praporci stojí **před** vozovou hradbou, ne „za hradbou“. Náš šik má 47 houfů (6 + 6 + 20 + 7 + 2 + 2 + 2 + 2), shoda ověřena. |
| 153v | Řady děl mají **po 15 kusech** (výřez, napočítáno), ne „asi osmnáct“. Opravena věta bez slovesa a doplněn prosvítající nápis. |
| 155v | Za houfy stojí řady **4–6 děl**, ne 4–7. Vypuštěno „mezi oběma šiky je volný prostor“, protože šiky na sebe navazují. |
| 157v | Pět děl nepřítele stojí **mezi dutým houfem a předním svislým houfem**, ne „před“ ním. Svislé řady našeho šiku mají 2, 3, 3, 4 a 4 houfy (celkem 30, ověřeno). |
| 167v | 30 houfů včetně dutého čtverce (11 + 11 + 8). Pestrý tečkovaný houf je popsán jako „snad jezdci“ místo jistého „jezdců“. |
| 169v | Napočítal jsem asi 26 útvarů, výklad uvádí 22 (popis upřesněn). Prosvítající nápis je „nahoře v levé polovině“, ne uprostřed. |
| 151v, 159v, 161v, 163v, 165v | Ověřeno, sedí (17, 10, 10, 15 a 28 houfů; počty děl odpovídají). 165v: „nepřítel“ → „protišik nepřítele“. |

## Sporná místa (k rozhodnutí)
1. **147r a 31. obrazec – počet houfů:** text uvádí 23, na kresbě je 24 samostatných houfů a malý čtverec v ústí rohů.
   V popisu jsou obě čísla a text rukopisu zůstal beze změny.
2. **169v – 42. obrazec:** výklad uvádí 22 houfů, na kresbě jsem napočítal asi 26 útvarů (některé úzké útvary u vozů mohou být
   řady vozíků nebo střelců). Ponecháno „asi 26 útvarů“. Rozdíl 29 → 22 neodpovídá ani slučování po čtyřech (poznámka 1 na 167r).
3. **155r „das meiste feldtgeschütz“** – nově „většina polních děl“. Kdyby se „meiste“ chápalo ve smyslu „největší“, bylo by
   to „největší (nejtěžší) polní děla“. Ponecháno doslovné „většina“.
4. **147r „im gegen zugk wehr“** – přeloženo „táhl vstříc v protišiku“ podle závazného „gegenzug = protišik“. Tady jde spíš
   o pohyb (nepřítel táhne proti nám) než o nakreslený protišik. Návrh pro případ změny: „a nepřítel by mu ve velké síle táhl vstříc“.
5. **157r „ztéci {stürmen}“** – odkaz vede na heslo „útok“. Ponechal jsem ho podle B15; dá se zvážit jeho odstranění.

## Nejistá čtení
- **157r „spitz wertz“** (dříve „spitz weng“): druhé slovo má na konci „-rtz“ se sestupným z jako ve „spitz“. Čtu „wertz“
  (= -wärts, srov. „fürwerts“ na 167r), smysl „spitzwärts“ = hrotem, klínem. Čtení je pravděpodobné a uvádí ho poznámka 2.
- **155r „al-|lererst“** – začátek druhého řádku má smyčku l a „-ererst“. Čtení je pravděpodobné (poznámka 2).
- **159r „eusserst“** – první písmena „eu“ (ne „ü“). Ponecháno.
- **149r „anzal. Ja mit dem feindt“** – za „anzal“ stojí tečka a „Ja“ má zdobné J, ale jde o pokračování věty. Přepis
  „anzal ja“ ponechán.
- **„platz“ × „plaz“** – na několika stranách (147r, 149r, 155r, 159r) je zakončení „-tz“ v „platz“ splývavé („plaz“).
  Ponechal jsem jednotné „platz“. „pletz“ (157r, 167r) a „pletzen“ (163r) mají zřetelné e.

## Hranice dávek
- 145v (B14) → 147r: 147r začíná novým obrazcem, nic nepokračuje.
- 169v → 171r (B16): 171r začíná novým oddílem („Volgen die figuren dardurch …“, úroveň 1), přechod je čistý.
- **Mimo dávku (neupravováno):** 145r (B14) má stejné chyby jako tato dávka: „samo o sobě 18 provazů“, „provaz“ v poznámce,
  bez `{hauffen}`/`{Sel}`, a „angefahr“ je tam ponechané správně. Při revizi R14 je dobré sjednotit se zde zavedeným
  „má dopředu na délku N provazců {Sel}“.

## Návrhy do glosáře
| heslo | tvar / úprava | pozn. |
|---|---|---|
| křídlo | doplnit tvar **flugel** výslovně | odkaz `{flugel}` (151r) teď funguje přes normalizaci, výslovný tvar ho pojistí |
| (nové, bez odkazu) protišik | gegenzug, gegen zugk, gegenordnung | podle ZADANI_REVIZE zatím bez odkazu; pokud by heslo vzniklo: „nepřítel nakreslený nebo postavený proti našemu šiku“ |
| (nové) černí jezdci | schwartzen Reutter | 167r; jezdci v černěné zbroji (schwarze Reiter) |
| hákovnice / střelec z hákovnice | ověřit, že „hackenschützen“ (malé h, jedno slovo) zůstává ve výčtu | 167r, funguje |

Osoby a místa pro rejstřík: v dávce nejsou.
