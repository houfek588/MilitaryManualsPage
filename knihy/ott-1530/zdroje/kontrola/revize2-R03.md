# Revize 2. kola – dávka R03 (Ott, Kriegsordnung): 018r–025v (skeny 35–50)

Všech 16 stran jsem porovnal se skenem BSB bsb00089558 po pásech (5 výřezů na stranu, sporná slova užším výřezem).
Všechny mají `stav: zkontrolovano` a `overeno_clovekem: false`. Žádná strana dávky nebyla ověřená člověkem.
- `python -I nastroje/over_strany.py knihy/ott-1530 018r … 025v --prisne` → 16 stran, 0 chyb, 0 varování.
- `python -I nastroje/over_glosar_odkazy.py knihy/ott-1530` → 0 nefunkčních odkazů.

Odkazy `{…}` jsem u každé strany prošel pomocným skriptem. Ten ke každému odkazu vypíše heslo, na které vede, a ověří, že tvar je v `de`. Odkazy na homonymní heslo jsem zrušil, stejně jako opakované odkazy na totéž heslo na jedné stránce.

## Přehled změn podle stran

### Oprava přepisu `de` (podle skenu)
Obecná pravidla:
- Zkratky s nadtržením jsem rozepsal podle tvaru. *aiñ* je **ainen/ainem** a v tisku se odlišuje od prostého *ain*. *Persoñ* je **Personen**. *Quartañ* je **Quartanen** (slabé skloňování, srov. plné *Quartanen* na 018v).
- Na 021v–025v jsem sjednotil virgule na „/ “ s mezerou, jako je to ve zbytku knihy. Přepis 1. kola je tam měl bez mezery.

| Strana | Opravy `de` |
|---|---|
| 018r | *ain Quartan* → *ain Quartanen* |
| 018v | *ainem ain Monat 8 florin* → *ainem ainen Monat* |
| 019r | *vier Quartan* → *Quartanen*; *machen ain tag 170* → *ainen tag* |
| 020r | *vier Quartan* → *Quartanen*; *ye 8 ain Zentner* → *ainen Zentner* |
| 020v | *person/Person* → *personen/Personen* (3 osoby, 162 osob, 79 osob, „Personen vnd Ross“) |
| 021v | *werdn* → *werden*; *Pulverfäßlin/Pulverfässern* → *Puluer-* (tisk má u); *über ain Zentner* → *ainen Zentner* |
| 022r | *ain Zentner zündpulfer* → *ainen Zentner* |
| 022v | *person* → *personen*; *500 stirn* → *stirnen*; *auch ain wagen* → *ainen wagen*; *Pulver* → *Puluer* |
| 023r | *Person* → *Personen* (5×); *Roß* → *Ross* (tisk *Roſs*, jako na 020v); **zdvojenou virguli „soll//“ jsem vrátil podle tisku** (1. kolo ji tiše sjednotilo) |
| 023v | *sein leyb* → *seinen leyb*; *ain Caplan/Tolmätschen* → *ainen*; *Artelarey Person* → *Personen* |
| 024r | *Artelarey person* → *personen*; *Veldtzug* → *VeldtZug* (tak ve skenu) |
| 024v | *VeldtZug*; *ain Ayd* → *ainen Ayd*; *soll jn* → *soll jnen* |
| 025r | *Schloß* → *Schloss*; druhé *Prugken* → *Brugken* (ve skenu B s r rotunda, první výskyt má P) |
| 025v | jen virgule |

### Věcné opravy překladu a poznámek
| Strana | Změna |
|---|---|
| 018r | „pomáhat druhému“ (*ainem andern helffen* – dříve vypuštěno) |
| 018v | *klepperlin* = **klepry** (glosář); *Jungen* = **pachole** (zadání); „na čtyři kartouny připadá osm puškařů“ (dříve kalk „dělají“) |
| 019r | *so fürderlich geschossen wirt* = „když se střílí rychle za sebou“ (dříve „bez prodlení“) |
| 019v | ohnivé moždíře: „větší vrhá kouli o váze půl centu, menší 25 liber“ (jsou jen dva; dříve „největší“) |
| 020r | pozn. 6 doplněna o váhu koulí ohnivých moždířů: 72 × ½ + 72 × ¼ centu = 54, tisk 50 |
| 020v | **pozn. 6 – opraven výpočet**: (212 + 79) × 15 kr × 30 dní = 130 950 kr = **2182½** zl. (dříve chybně 2182¾); „45 vozů a 1 kůň“ (dříve „1 koně“) |
| 021r | pozn. 2 přepsána podle Fronspergerovy paralely (viz Rozhodnutá sporná místa) |
| 021v | pozn. 5 zkrácena |
| 022r | pozn. 6 (nyní 5) k *des obersten Zeldt* podložena Fronspergerem; „větrné svíce {windtliechter}“ podle glosáře, poznámka opakující glosář zrušena |
| 022v | **96 vozů = jen ostatní muniční vozy**: CS „vozů s municí [vedle] vozů s koulemi a s prachem je celkem 96“, nová pozn. 5 s výpočtem 108½ + 54 + 96 = 258½ |
| 023r | věta o pěti součtech („pět [předchozích] součtů před zřízením zbrojmistra a osobami, které následují, činí na nákladech na žold celkem“) |
| 023v | ranhojič léčí ty, „které budou zraněny nebo poraněny v boji s nepřítelem či jeho rukou“ (*vor den Veinden oder von den Veinden*; dříve nejasné) |
| 025r | pozn. 1: *Metzen* = šarfmece, nezaměňovat s měřicí |
| 025v | *Hauffen* = **houf** (zadání; dříve „voj“); *ergegen buwen* = „postavit proti tomu“ |

### Odkazy do glosáře
Zrušil jsem odkazy, které vedly na **homonymní** heslo:

| Strana | Tvar | Vedl na | Význam v textu |
|---|---|---|---|
| 021r | *Zeüg* | výzbroj | zvedací náčiní |
| 021v | *Eysen* | okovy | hrot píky |
| 021v | *schafft* | lafeta | ratiště |
| 021v | *scheyben* | kotouč (nízké kolo) | chránič ruky na kopí |
| 022r, 023r, 024r | *obersten/Obersten* | plukovník | v textu „vrchní velitel“ |
| 023v | *knecht* | knecht | ranhojičův pacholek |
| 025r | *Metzen* | měřice | šarfmece |

Opakované odkazy na totéž heslo na téže stránce jsem odstranil na všech stranách dávky (např. *besoldung*, *Geschütz*, *Leytinger*, *Veld Zewgmaister*, *Soldt*, *Zalmaister*, *verschantzen*, *Kriegß Rat*, *Veld Leger*). Nové odkazy: {Quartanen}, {VeldtZug}, {klepperlin} (nyní „klepry“), {windtliechter} („větrné svíce“).

## Rozhodnutá stará sporná místa
1. **„vor des obersten Zeldt“ (022r)** = **vrchní velitel**. Fronsperger má v paralelním místě (fronsberger [20] v) „vor deß Obersten/ auch deß Zeugmeysters Zellt“, takže vrchního velitele a zbrojmistra jasně rozlišuje. Odkaz na „plukovník“ jsem zrušil a poznámku přepsal.
2. **„45 wägen vnd 1 Ross“ (020v)** = přesmyk za **54**. Potvrzuje to Ottův vlastní součet na 022v: 108½ vozu s koulemi + 54 s prachem + 96 muničních = **258½**. Se 45 by vyšlo 249½. V `de` je číslo ponecháno podle tisku. Na 022v je o tom nová poznámka, pozn. 5 na 020v platí.
3. **„Len vnd lon negel“, „LenSaylen“, „Lenstanngen“ (021r)**: Fronsperger má v paralelním soupisu „Lunnen/ Lannagel“ (fronsberger [19] v). *Len* je tedy *Lanne* (ojnice), *lon* je *Lunne* (zákolník). Překlad „hřeby do ojí a zákolníky“ potvrzen, poznámka přepsána bez „nejisté“.
4. **2710 zl. (023r)**: ponecháno podle tisku jako chyba Ottova výpočtu (správně 528 × 15 kr × 30 = 3960 zl.). Ott s číslem dál počítá: 5280 + 998 + 3416 + 2186¼ + 2710 = 14 590¼ (ověřeno).
5. **686 / 680 koulí (019r/020r), 964 / 864 (020r), 1728 / 864 (020r), 577 / 576 centů, 8 × 16 = 64 (018v), součet 998 (019r)**: všechny výpočty jsem přepočítal a poznámky souhlasí. Výjimkou byla 020v (2182¾ → 2182½, opraveno).
6. **„die Ringisten Gefäß wegen“ (021v)**: výklad 1. kola („nejméně naložené vozy s lafetami“) ponechán.
7. **„scheyben“ (021v)**: ve skenu jisté *ſcheyben*, výklad „kotouče (chrániče ruky)“ ponechán, odkaz na homonymum zrušen.
8. **„Ergegen“ (018v)**: ve skenu bez iniciály, ponecháno s poznámkou (= hergegen).

## Sporná místa (k rozhodnutí)
1. **022v „Item der Mundicey Wägen vnd Kuglen/ Pulfer Wägen/ seind in jrer Summ 96“**
   - Doslova „vozů s municí a s koulemi, vozů s prachem je 96“. Podle součtu 258½ i podle soupisu 020v–022v (asi 100 vozů) jde ale jen o ostatní muniční vozy.
   - Zvolené CS: „Dále vozů s municí {Mundicey} [vedle] vozů s koulemi a s prachem je celkem 96.“ + pozn. 5.
   - Alternativa: překládat doslova a vše vyložit jen v poznámce.
2. **Oberst v dělostřelecké části**
   - Na 022r („vor des obersten Zeldt“), 023r („mit dem Obersten vnd all andern Kriegß Räten“) a 024r („nach Rat … des Obersten“) překládám **vrchní velitel**: jde o velitele celého vojska, kterému je nadřízen i nejvyšší polní zbrojmistr.
   - Glosář tvar *Obersten* váže jen na „plukovník“. Proto jsem na těchto místech nechal CS bez `{}` (viz návrh hesla níže).
   - Pro sjednocení knihy: v části o dělostřelectvu (od 012v) je *der Oberst* bez přívlastku vždy vrchní velitel. *Obersten Veldt Hauptman* (023r, 024r) = nejvyšší polní hejtman, *Oberst(er) Veld Zeügmaister* = nejvyšší polní zbrojmistr.
3. **„Liuer“ (020v, nadpis „Fürleüt vnd Liuer darbey“)**: čtení je jisté, význam ne. Ponecháno „výplata“ s poznámkou (Lieferung). U Fronspergera jsem paralelní nadpis nenašel. Přenáším.
4. **„übersauff“ (020v)**: ve skenu jisté *ſ*, smysl „přebytek, rezerva“. Ponecháno. Přenáším.
5. **„Bellaziera oder hofiern“ (020v)**: výklad z ital. *far bella cera* ponechán. Přenáším.
6. **„halber gefäß … Achterlay groß“ (021v)**: „poloviční lafety osmi velikostí“, význam nejistý (zadní díly lafet?). Přenáším.
7. **„erblich“ (023r)**: „z moci úřadu stálým třetím válečným radou“. Přenáším (souvisí s 013r/014r).
8. **„Becken“ u hákovnic (022r)**: výklad „kozlíky“ (Böcke) ponechán. Alternativa „pánvičky“ (zápalové)? Přenáším.
9. **„wa der Veind wörinen hin dienen oder nit“ (025r)**: „kam nepřátelské obranné stavby dosáhnou a kam ne“, výklad nejistý. Přenáším.
10. **„Füßrüstung“ (023v)**: ve skenu nelze s jistotou rozlišit *Füß-* a *Fůß-*. Výklad „pěší zbroj“ ponechán.

## Nejistá čtení
- *Quartañ* (018r, 019r, 020r) jsem rozepsal jako *Quartanen*, protože 018v má plné *Quartanen*. U singuláru (018r „ain Quartanen scheüßt“) jde o slabou deklinaci.
- *aiñ* před podstatným jménem rodu mužského ve 4. pádě jsem rozepsal jako *ainen* (018v „ainen Monat“, 019r „ainen tag“, 023v „ainen Caplan“, 024v „ainen Ayd“).
- *Thuñ* (022r), *Herrñ* (020v, 023r, 024r/v), *tragperñ* (022v): ponecháno *Thunn*, *Herrn*, *tragpern*.
- 021r *gehörig* (… so ins Veldt gehörig): ve skenu „gehöꝛg“, *i* je nečitelné nebo vypadlé. Ponecháno *gehörig*.
- 024r *Schaden warnen*: ve výřezu jisté *warnen*.
- 020v a 025r *Brugken* / *Prugken*: tisk střídá B a P, přepsáno podle skenu.

## Hranice dávky
- **017v → 018r**: 017v končí uzavřenou větou, 018r začíná novým odstavcem „Es wär dann sach …“ (bez `pokracovani`). CS „Leda by …“ na předchozí odstavec věcně navazuje. Je to v pořádku.
- **025v → 026r**: 025v končí uzavřeným odstavcem, 026r začíná „Item es söllen allwegen 12 Bauren …“. Je to v pořádku.
- Uvnitř dávky: 021r (pokračování „Schlüssel …“), 022v („Empter …“), 024v (*gegenwürti-|gen* celé na 024v) a 025v („vnd das Geschütz …“) mají `pokracovani: true` a české věty navazují.

## Rozdíly proti Fronspergerovi (jen pro informaci, Fronspergerův text needitován)
- [20] v: Fronsperger přidává ke stanu vrchního velitele i stan zbrojmistra a místo Ottových „Schwebel Ringen“ (sirné věnce) má „Bechringen“ (smolné věnce). Ott zmiňuje jen stan vrchního velitele.
- [19] v: Fronsperger „Lunnen/ Lannagel“ odpovídá Ottovu „Len vnd lon negeln“ v opačném pořadí.

## Návrhy do glosáře
| id | cs | de | kategorie | pozn |
|---|---|---|---|---|
| vrchni-velitel | vrchní velitel | (Ott) der Oberst, des Obersten – jen ve smyslu velitele celého vojska | velitele | Nyní *Obersten* vede vždy na „plukovník“; u Otta v dělostřelecké části (022r, 023r, 024r) jde o velitele celého vojska. Alternativa: tvar do `bez_odkazu`. |
| most (oprava) | most | Brugken, Prugken (Ott) | delostrelectvo | Tvar *Brugken* je teď u hesla „dělová podlaha“; u Otta (020v, 025r, 025v) jde o mosty. Homonymum – rozlišit nebo dát do `bez_odkazu`. |
| meric (pozn.) | – | Metzen | miry | U Otta (025r, 019v „Metzenkuglen“) *Metzen* = šarfmece; tvar vede na „měřice“. Doplnit *Metzen* k šarfmeci nebo do `bez_odkazu`. |
| okovy (pozn.) | – | Eysen | – | *Eysen* u píky/kopí = železný hrot (021v); nyní vede na „okovy“. |
| lafeta (pozn.) | – | schafft | – | *schafft* = ratiště (021v); nyní vede na „lafeta“. |
| kotouc-kopi | kotouč (chránič ruky) | scheyben | zbrane | Kotoučový chránič ruky na jezdeckém kopí (021v); tvar teď vede na „kotouč (nízké kolo)“. |
| predek | předek | brotzen, Protzen | delostrelectvo | Dvoukolový podvozek, na který se zavěšuje konec lafety (021v „6 brotzen Reder“). |
| polovicni-lafeta | poloviční lafeta | halber gefäß | delostrelectvo | 021v, význam nejistý (náhradní zadní díly lafet). |
| ojnice | ojnice | Len, Lanne, Lenstanngen, LenSaylen, Lannagel | delostrelectvo | Svory jednokoňského vozu; Ott 021r, Fronsperger [19] v. |
| zakolnik | zákolník | lon negel, Lunnen | delostrelectvo | Čep držící kolo na nápravě. |
| zbrojni-vuz (doplnit de) | zbrojní vůz | Zewgwägen | delostrelectvo | Ottův tvar (021r). |
| kartouna (doplnit de) | kartouna | Quartanen (už je), Quartañ | delostrelectvo | Jen ověřit, že je *Quartanen* u hesla. |

## Osoby a místa pro rejstřík
- Vlašská knížata (*Welschen Fürsten*, 023r) – nejmenovaná.
- Jinak „N.“ – kníže a pán ve formulářích přísah (024r, 024v).
