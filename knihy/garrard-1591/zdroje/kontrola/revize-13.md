# Garrard 1591 – revize, dávka 13 (str. 232–252)

Všech 21 stran je `zkontrolovano`. `over_strany.py --prisne`: 0 chyb, 0 varování; `over_glosar_odkazy.py`: 0 nefunkčních odkazů.

## Jak se ověřovalo
- `de` čteno po stranách proti skenu (všechny pruhy) a strojově porovnáno s přepisem TCP. Rozdíly jsou jen dočtená místa, rozepsané zkratky a opravy TCP
  uvedené ve zprávách M a N; `de` se neměnilo. Str. 250 a 251 prosakují: čtení na skenu odpovídá, slabá místa podporuje i shodný text Stywarda.
- `cs` porovnáno s `de` větu po větě; 244–245 také se Stywardem 1581, s. 31–34, a 247–252 se s. 116–123.
- V dávce nejsou obrazce, takže žádné výřezy (obrazec pochodu, tab-06, je odkázán až na str. 253).

## Opravy
| Druh | Počet |
|---|---|
| přepis `de` | 0 |
| význam a přesnost překladu | 7 |
| čeština | 8 |
| termíny podle glosáře a zadání | 8 |
| nové odkazy `{…}` | 18 |
| zrušené chybné nebo opakované odkazy | 6 |
| poznámky zrušené / upravené / nové | 3 / 4 / 1 |

Beze změny zůstaly 244, 245, 247 a 250.

### Důležité
| Str. | Před → po | Důvod |
|---|---|---|
| 233 | „zařídit víc nebo méně tak, … aby se lidé lépe zachovali“ → „ve větší či menší míře upravit tak, … aby se lidé lépe šetřili“ | *ordered more or lesse*, *preseruation of the people* |
| 234 | „nejvyššího maršálka“ → „polního maršálka {Lord High Marshall}“ | sjednocení podle zadání revize |
| 235 | „vykonávala jistá spravedlnost“ → „spolehlivě vykonávala spravedlnost“ | *assured iustice*; „jistá“ znělo jako „jakási“ |
| 239 | „kdo ležení následují“ → „kdo jdou s vojskem“ | *al the camp following* |
| 240 | „generál dělostřelectva“ → „zbrojmistr“; „po dianě“ → „po budíčku“; „zvlášť, nebo hlavně“ → „v dílčí věci, nebo v hlavní míře“ | hesla glosáře; *particularly or principally* |
| 241 | „proviantmistrovi s povozy“ → „proviantmistrovi a vozmistrovi“ + poznámka | *master of the victuals and cariages* |
| 242 | „houfy“ → „oddíly {troopes}“, „úseky“ → „kvartýry {quarters}“; přestavěna věta o generálovi jízdy | glosář, čeština |
| 243 | „rozešli se“, „předčasné rozejití“ → „opustili řady“, „opustí-li řady předčasně“ | *disband* z bojového uspořádání |
| 243 | odkaz na zákony str. 33 → str. 36 | nadpis zákonů je na 036; tak i poznámka na 232 |
| 246 | „musí od nepřítele odpochodovat 9 nebo 10 mil“ → „musí pochodovat 9 nebo 10 mil od nepřítele“ | jde o udržovaný odstup |
| 248 | odkaz {arayes} zrušen, „pochodový šik {aray}“ dán do prvního odstavce | viz níže |
| 252 | „zásobovatelů {purueyours}“ → bez odkazu | odkaz vedl na proviantmistra |

## Místa určená k prověření – výsledek
- **244–252 a Styward 1581:** opravy ze Stywarda na 244 (*behind* → *beyond*), 249 (*expedient* → *expedite*, zkrácená věta *If … be not conducted*) a 250 (tečka za *with the enemie*) souhlasí. Garrardovy odchylky
  jsou v překladu zachovány: 248 kavalíři družstva svatého Jiří a „podle mých dřívějších naučení“, 250 *must* (Styward *maist*), 252 argoletýři místo pistolníků a halapartníci místo sudličníků.
- **242 *knights*:** jsou to čeledíni rejtarů (*troopes of their seruants, whom they cal their knights*), tedy německé *Knecht*. „Knechti“ zůstávají, nově s odkazem {knights}.
- **243 *high Mashal*:** ve zvětšení jasně bez *r*, tisková chyba; `de` ponechává. **248 *Hargabuzies*:** ve zvětšení opravdu bez *r* (na téže straně je i *Hargabuziers*); arkebuzíři.
- **242 *sconts*:** ve zvětšení je zřetelné *n* (shodné s *n* v *and*, *sound*), tedy převrácené *u*; „zvědi“.
- **248 *arayes*:** „v šicích nepřátel“ je správně (Styward má totéž), ale nejde o pochodový šik, proto bez odkazu.
- **Družstvo svatého Jiří:** na 232 i 248 je termín správně; odkaz vede na heslo kavalír (voják).
- **Počty (247, 252):** 10 000 mužů po 7 = 1428 řad po 7 stopách, necelé 2 míle po 5000 stopách; 20 000 + 16 000 + 4000 = 40 000; střelci předvoje 1000 + 2000 + 2000 = 5000.
  14 000 jezdců vyjde jen při 2000 argoletýrech na každé straně (jinak 12 000). Poznámky souhlasí. Na 242 vychází 44–51 čtverečních stop na muže, souhlasí.
- **Seznam tiskových chyb:** 234 a 239 přeloženy opraveně a mají poznámku.

## Sporná místa k rozhodnutí člověkem
| Str. | EN | CS | Důvod |
|---|---|---|---|
| 232 | *vi . shot* | „totiž střelce“ | čteme *viz.*; za *vi* je jen stopa znaku, poznámka |
| 234 | *left sentinels* | „ztracené hlídky“ | čteme jako chybu za *lost*; možné i „ponechané“, poznámka |
| 235 | *in respect of the cause, and casualties of death* | „pokud jde o příčinu a případy smrti“ | smysl odhadnut, poznámka |
| 238 | *which must be betwixt the Corps de gard …* | volná půda leží mezi strážemi a shromaždištěm | rozpadlá vazba, poznámka |
| 239 | *whereupon one partie must attend* | „jedna část [z nich]“ | podmět není jmenován |
| 241 | *master of the victuals and cariages* | „proviantmistrovi a vozmistrovi“ | může jít o jediného důstojníka, poznámka |
| 242 | *Lord Lieutenants tent* | „stanem lorda místodržitele“ | jediný výskyt v knize; výklad v poznámce je úsudek |
| 243 | *as I haue seene the pages, seruants, wiues and women … attend* | „jít [za ním]“ | srovnání s guidonem není v textu jasné, poznámka |
| 243 | *ioyntly vnto them both* | „jim oběma společně“ | patrně kapitánovi a plukovníkovi, poznámka |
| 248 | *cast downe ditches & bridges* | „zasypávali příkopy, kladli mosty“ | výklad podle Stywardovy předlohy, poznámka |

## Nejistá fakta v poznámkách
- 246: tažení Karla V. = rok 1546 u Ingolstadtu, označeno „patrně“. 236 *flibutors* a 243 Marshalsea: z obecné znalosti.

## Glosář a návaznost
- Nová hesla ani tvary nejsou třeba. Tvar *purueyours* (kupci a zásobovatelé na pochodu, 252) nelze oddělit od *Purueyours* = proviantmistr, protože odkazy nerozlišují velikost písmen; proto je bez odkazu.
- 231 (dávka 12): *Lord high marshall* je tam už také „polní maršálek“, švy 231/232 a 252/253 navazují.
- 253 (dávka 14): *by quarter* je tam „po úsecích“ jako u Stywarda; v této dávce je *quarter* v ležení „kvartýr“.
