# Junghans 1611 – dávka I (strany 101–114; skeny 125–138)

Všech 14 stran je ve stavu `prelozeno`. Každá strana byla přečtena ze skenu ve třech pruzích, vybraná sporná místa
ve zvětšení. Přepis byl strojově porovnán s OCR (rozdíly: záhlaví, kustody, signatury a chyby OCR).
`over_strany.py --prisne`: 1 chyba (chybí `drevorez-131.jpg`, čeká na výřez), 0 varování. Odkazy do glosáře fungují.

## Obsah
- **S. 101:** konec oddílu o komorním právu (přímluvy, rovnost před právem), „Konec císařských práv“.
- **Oddíl 12 (s. 101–106):** proč švadrona jezdců s pistolemi porazí kopiníky: zbraně, těsný šik, příliš dlouhý rozjezd
  kopiníků, chybný obrat na dvacet kroků, střelba až zblízka.
- **Oddíl 13 (s. 106–111):** 2500 dvojžoldnéřů a 1500 střelců ustoupí před 2000 kopiníky ve dvou šicích; nákres, rozpis řad.
- **Oddíl 14 (s. 111–114):** čtvercové šiky pro 100 až 10000 mužů (60 položek). Položka 1021 mužů je na s. 115 (sken 139).

## Zvlášť prověřeno
- **Druhy jízdy.** *Reuter* = jezdec se dvěma pistolemi (*Pistoliers*, *Schwartze Reuter*). *Sperreuter*, *Lancier*,
  *Landtzier*, *Lantzier* i *Kürisser* označují v textu téhož soupeře, obrněného jezdce s kopím; překlad ponechává „kopiník“,
  „lancier“ a „kyrysník“ podle tisku a poznámka na s. 101 to vysvětluje. *Reisige* (oddíly 13–14) = jízda.
- **Bitvy a vojevůdci.** Text oddílů 12–14 žádnou bitvu ani vojevůdce nejmenuje, jen národy (Španělé, Italové, Francouzi,
  Němci, Římané).
- **La Noue.** Text pramen neuvádí. Pravděpodobný původ je v jedné poznámce na s. 101 (z paměti, s dílem neporovnáno);
  poznámka na s. 106 na ni odkazuje kvůli slovům *vnser Fußvolck*.
- **Rozpis šiku (s. 107–109) sedí:** 13 řad × 50 = 650; 10 řad × 50 = 500 střelců; s řadou praporečníka 24 řad;
  650 + 2 × 300 = 1250; 500 + 250 = 750; dva šiky = 2500 + 1500. Že 300 mužů platí pro každý bok, plyne z výpočtu, tisk to neříká.
- **Tabulky přepočteny skriptem** (řada × řada + zbytek), chyby ověřeny ve zvětšení:

| Strana | Počet | Tisk | Správně |
|---|---|---|---|
| 112 | 400 | 19 v řadě, zbude 39 | součet sedí, ale 20 × 20 vyjde beze zbytku |
| 112 | 550 | 23 v řadě, zbude 22 | zbude 21 |
| 112 | 650 | 28 v řadě, zbude 25 | 25 v řadě |
| 114 | 8000 | 87 v řadě, zbude 79 | 89 v řadě |

  U 2500 mužů tisk zbytek neuvádí (50 × 50 vychází přesně). OCR má u položky 3500 chybně 3400. Ostatní položky sedí.

## Výřez obrázku
- `drevorez-131.jpg`, sken 131: x 100, y 845, šířka 1310, výška 1240 (oba čtverce, písmena A–D, číslice 1–4 a obě stupnice
  80 a 60 kroků; bez nadpisu „Figur der zwo geuierten Schlachtordnungen“ a bez kustody).

## Nejistá čtení a sporný výklad
| Strana | Tisk | Překlad | Důvod |
|---|---|---|---|
| 101 | *wie die Krähen auß Aß* | jako vrány do mršiny | patrně *auffs*; poznámka |
| 101 | *vnd wesens seyn* | a k tomu stavu náležejí | nejasná vazba; poznámka |
| 102 | *gewältiger Männer* | mocné muže | písmeno *g* v tisku poškozené |
| 102 | *an den Reyen* | v čele tance | *Reyen* jako tanec, ne zástup; poznámka |
| 102 | *in dem zur beschützung dienende / einen Vortheil* | výhodu v ochraně | odporuje předchozímu výkladu, členy asi zaměněny; poznámka |
| 103 | *Dem Kürissen* | kyrysníka | tiskový tvar místo *Kürisser* |
| 104 | *etwas zu grappen haben* | mít co urvat | kořistnost je výklad; poznámka |
| 104 | *vorstendtliche gewonheiten* | prospěšné zvyklosti | smysl podle souvislosti; poznámka |
| 104 | *vornemblich der Frantzosen* | hlavně Francouz | dál pokračuje jednotné číslo |
| 105 | *Die erste ist* | První z nich | druhý špatný zvyk text nejmenuje; poznámka |
| 105 | *zum Barrlauffen* | ke hře na honěnou | míní se *jeu de barres*; poznámka |
| 108 | *(A)* | (A) | litera připomíná X (tak OCR); čtení A potvrzuje nákres |
| 108 | *nicht zu beyden seiten* | ne z obou stran | souvislost žádá „jen ze dvou stran“; poznámka |
| 108 | *vorstendiger* | vydatnější | smysl podle souvislosti; poznámka |
| 109 | *der lenge nach jhnen* | zaujímaly na délku | *jhnen* chápáno jako *innen haben* |
| 109 | *verstehe der Spiesser* | rozuměj pík | tisk říká „pikenýrů“; poznámka |
| 110 | *zum schütz ersehen kan* | k výstřelu vyhlédnout | patrně *zum schuß*; závorka neuzavřena; poznámka |

Tiskové chyby ponechané v `de`: *Festling* (102), *anspregt* (103), *Effects* (105), *vmbscheiff*, *nocht* (109),
*fernes* (110), *Schlachtordnug*, *Schlachtornung* (112), *ein ein* (113), *Oordnung*, *brinbringen*, *zu men* (114).
Velké I/J tisk nerozlišuje; v dávce je psáno *Item*, *Ich*, *In* (jako ve většině hotových stran), na s. 100 stojí *Jtem*.

## Návrhy do glosáře
- **Kolize:** *Spiesser* vede v glosáři na „kopiník“, v oddílu 13 však znamená pikenýra (pěšího dvojžoldnéře). Proto je zde bez `{}`.
- pistole ← *Feustling, Feustlinge, Feustlingen, Festling* (zbrane; nové heslo) – krátká jezdecká střelná zbraň; v textu bez `{}`.
- pistolník ← *Pistoliers* (jednotky; nové heslo).
- kopiník ← přidat *Landtzier, Landtziers, Lantziers*.
- kopí ← přidat *Speer, Spers*.
- řada ← přidat *Gliedt*.
- mušketýr ← přidat *Mußquetierer, Mußqueten Schützen*.
- jízda ← přidat *Reisige Zug, Reisigen Zug*.
- tesák ← přidat *Cortelassen*.
