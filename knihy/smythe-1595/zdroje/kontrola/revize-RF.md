# Revize RF – Smythe 1595, str. 106–111 a 124–152 (sken 141–146, 147–175)

Všech 35 stran má `stav: zkontrolovano`, `overeno_clovekem: false`. `over_strany.py … --prisne`: 35 stran, 0 chyb,
0 varování. Odkazy do glosáře na stranách dávky jsou všechny funkční (0 nefunkčních). Ověřoval jsem to na kopii knihy
bez str. 156, protože `over_glosar_odkazy.py` na celé knize teď padá (viz Mimo dávku).

Každou stranu jsem porovnal se skenem (IIIF, šířka 1500 a jeden detailní výřez), vždy marginálie, čísla, začátek
a konec strany. Text `de` odpovídá skenu. Jediná oprava `de`: str. 125 „18 bandes“ → „18. bandes“ (podle skenu).

## Návaznost na hranicích
- **105 → 106**: 105 končí „the other halfe of“ / „druhá polovina“ a 106 začíná „the weapons of volee …“ / „střelných
  zbraní …“. Navazuje.
- **106 → 107**: slovo „comperti-|ments“ je rozdělené přes hranici stran, celé proto stojí na 107 (kustoda „ments“).
  V `cs` jsem stejně tak přesunul „oddělení“ na 107: 106 končí „tři přední“, 107 začíná „oddělení {compertiments}“.
- **111 → 124**: kustoda „forme“ se shoduje s prvním slovem str. 124 a signatury P → Q navazují. Poznámka na 124 je
  správná: str. 112–123 v tisku neexistují, text pokračuje bez mezery.
- **129/130** „present-|ly“, **132/133** „stan-|dard“ a **137/138** „discharging and | retiring“: slova stojí celá na
  straně, kde končí. Na 137/138 jsem upravil i hranici v `cs`: 137 končí „po výstřelu a“, 138 začíná „ústupu takových
  malých oddílů {troupes} …“.
- **138 → 139**: „like-|wise“ stojí celé na 139. 138 končí „then they are“ / „pak mají“, 139 začíná „likewise to
  deuide …“ / „rovněž rozdělit …“. Navazuje.
- **152 → 153**: „who by his officers is to make | all the souldiors …“ / „Ten má skrze své důstojníky | uvědomit …“.
  Navazuje.

## Přehled oprav podle typu
| Typ | Počet | Kde |
|---|---|---|
| Doplněné `{}` podle nových hesel a sjednocení (compertiment = oddělení, píka, pištec, standarta, krok) | 24 | {compertiment…} 106–111, 124–127; {piques}/{pique} 106, 130, 144; {phifer} 129; {Standard}/{standard} 128, 131, 132; {paces} 135, 143, 144, 149; {broad square}, {Sergeant Maior}, {Captaines}, {Archers} v nadpisech 145, 150 |
| Odstraněný nebo přesunutý chybný odkaz | 3 | 125 {battles} u „bitevních útvarů“; 145 a 150 přesun na první výskyt (nadpis) |
| Věcné opravy překladu | 7 | 146 „this last Summer 1588“ = **minulého** léta (ne „letošního“); 146 „order oblique“ = šikmé *řazení* (ne „šik“), „sockets“ = pouzdra (ne „toulce“); 152 „Lord Marshall“ = polní maršálek (ne „lord maršál“), „General of the field“ = generál v poli; 132 „leave his horse“ = sesednout z koně, „dislodging“ = odchod z ubytování (ne „z tábora“); 137 „throughout the field“ = v celém vojsku v poli, „bullets for the field“ = koule pro polní službu |
| Terminologie a sjednocení | 8 | „táhne vzhůru“ (march vp) → „táhne kupředu“ (106–109); „bitevní útvar“ → „bitevní šik“ (107); „kompanie“ vypuštěno (130); „kulky“ → „koule“ (143); „sled řad“ → „pořadí řad“ (152); v marginálii 126 „oddílů“ → „oddělení“ |
| Score (dvacítky) | 5 stran | Jednotně číslo z tisku a přepočet v závorce v textu: 144 „10, 12 nebo 14 dvacítek [kroků] (200, 240 nebo 280 kroků)“, 148, 149 (4×). Přepočty z poznámek jsem vypustil. |
| Povely | 4 | 142 „Na výhodné místo, vojáci, na výhodné místo!“ (dřív „K výhodě…“); 147 „Palte, vojáci, a na kolena, a znovu nabíjejte, salvu za salvou!“; 148 „Palte, ustupte a postupte!“ (dřív smíšené číslo „Pal … vojáci“) |
| Plynulost a stylistika | 6 | 107 rozdělené souvětí; 126 „aby se s nimi spojilo bokem a jejich oddělení tak mělo…“; 133 „ať je kterýkoli z nich poblíž…, nebo ne“; 140 přeformulovaná věta o dvou druzích skupinek (dřív nejasné „první 2 skupinky o 3 a o 4 … a ta druhá“); 131 „o rameno“; 149 „délka ječného zrna“ |
| Poznámky | 9 | 128 nová poznámka **generálporučík** (vysvětlení jednou za dávku) a přečíslování; 131 zkrácená poznámka o standartě; 108 L. Marshal; 129 marginálie (čtení v hřbetu), Midsummer Watch „tradičně“; 134 errata „double/doubt“ a přesnější výklad „point at blank“; 135 krok; 144, 148, 149 vypuštěné přepočty score; 149 „length of a Corne“ |

Párování bloků (1 : 1 s odstavci tisku), nadpisy (úroveň 2: 128, 133, 145, 146, 147, 150) a marginálie jsou
v pořádku, bez změn. Errata 106, 111, 126, 134, 143, 148, 150 jsou na správných stranách a řádcích (ověřil jsem počet
řádků na skenu 106, 111 a 126). „Caliuer“ ve smyslu ráže (137, 143, 148) je bez `{}`, „Caliuers“ jako zbraň (143,
144) má `{Caliuers}`.

## Sporná místa k rozhodnutí člověkem
1. **134, ř. 3 „double / doubt“**: v tisku stojí *„incase they double the charge of horsmen“*, v tomto exempláři je
   „l“ inkoustem přepsané na „t“ (TCP „doubte“) a errata opravují na „doubt“. V `de` jsem ponechal tištěné
   „double“, `cs` sleduje opravu: „obávají-li se útoku jízdy“. Prosím o potvrzení tohoto čtení.
2. **137 „bores lower“**: *„not be aboue two bores lower then the heigth of their peeces“* → „o víc než dvě čísla
   [ráže] menší“. Výklad v poznámce (číslo ráže podle počtu koulí na libru) je věrohodný, ale neověřený.
3. **127, marginálie** *„of the like different sortes of weapons“*: na skenu stojí spíš „sorres“ (možná tisková
   chyba), TCP je tu nečitelný. Nechal jsem „sortes“. Doporučuji ověřit ve výřezu.
4. **129, marginálie** *„Where Ensig[ne]bearers footm[en] are to be lodged“*: konce řádků jsou v hřbetu. Původní
   doplněné „[of]“ na skenu není vidět, proto jsem ho nahradil doplněním podle smyslu bez „of“.
5. **142, povel „To your aduantage souldiors to your aduantage“**: nově „Na výhodné místo, vojáci, na výhodné
   místo!“. Ostatní povely jsem ponechal: „Na křídlo, na křídlo, vojáci, doprava!“, „Do oddílů, do oddílů, a kryjte si
   boky, vojáci!“, „Ustupte, ustupte, čelem k nepříteli, vojáci!“, „Do nich, do nich, a bijte, vojáci!“.
6. **128 „the aforesaid Lieutenant Generall“** míří k vojevůdci z příkladu na str. 104 n., kde stojí jen „a generall“.
   Poznámka to uvádí. Zda chce redakce u Smytha překládat „Lieutenant Generall“ jinak než „generálporučík“, je na
   rozhodnutí; zatím platí ZADANI_REVIZE.
7. **108 „Sallie, turnpique, or barriers of the camp“**: překlad „brána, závora nebo závory ležení“. Heslo glosáře
   *výpad* (sallie) zde nesedí (jde o průchod či branku), proto je bez `{}`.
8. **140 „Why Puttocke away“** = „Luňáku, pryč!“ (dětská hra) a **141 „hubbledeshuffe“** = „páté přes deváté“:
   ponecháno podle překladatele.
9. **Glosář × ZADANI_REVIZE**: glosář mapuje „Maister of the Campe“ na **polní maršálek**, kdežto ZADANI_REVIZE
   předepisuje „maister of the Campe = tábormistr (bez {})“. V této dávce se tvar nevyskytuje, ale hrozí nejednotnost.
10. **105 (mimo dávku)** má „jednoduchého pořadu řad“, dávka všude „pořadí řad“. Doporučuji sjednotit na „pořadí“.

## Návrhy do glosáře (needitováno)
| id | cs | tvary (en) | kategorie | pozn |
|---|---|---|---|---|
| standartonos | standartonoš | Standard bearer, Standardbearer, standardbearer, Standerbearer | hodnost | šlechtic či rytíř nesoucí standartu panovníka (128–133) |
| polni-marsalek (doplnit) | polní maršálek | Lord Marshall, L. Marshal, Lord Marshal | hodnost | dnes chybí; 108, 152 |
| generalporucik (doplnit) | generálporučík | Lieutenant Generall, Lord Lieutenant Generall, Lieutennant generall | hodnost | u Smytha vrchní velitel pod panovníkem |
| prime-vystrel (doplnit) | přímý výstřel | point at blank(e), pointe at blanke, pointe and blanke, points and blankes | střelba | tvary s „at“ dnes neodkazují (134, 135, 147, 148) |
| volny-strelec | volní střelci | loose shot, lose shot, loose shott | útvar | dnes u hesla *střelec*; rozptýlená šarvátka |
| skupinka-strelcu | skupinka (střelců) | society, societies | útvar | trojice / čtveřice střídající se v palbě (134–141) |
| sikme-rozestupy | šikmé rozestupy, šikmé řazení | distances oblique, order oblique, hearse oblique | šikování | šachovnicové postavení řad (145–147) |
| valecne-broky | válečné broky | haile shot of warre, haileshot, hailshot of warre | střelivo | 5 pistolových kulek v náloži muškety (148–149) |
| cislo-raze | číslo ráže | bore, bores | střelba | počet koulí na libru (137, 150) |
| vudce (doplnit) | vůdce | Conductor, Conductors, leaders | hodnost | vůdci oddělení a oddílů (106–108, 140) |
| hajduk | hajduk | Heydukes | reálie | uherská pěchota, střelci (146) |
| husar | husar | Vssarons | reálie | uherská lehká jízda (146) |
| zagaya | zagaja | zagayas, punching staues, double headed Launces | zbraň | maurské oboustranné kopí (146) |
| valecna-sekera (doplnit) | válečná sekera | battleaxers | zbraň/muž | nefunkční odkaz na str. 012 (mimo dávku) |

## Osoby, místa a události pro rejstřík
- Osoby: Maxmilián II., císař (145); v poznámkách Robert Dudley, hrabě z Leicesteru (127, 128), Eduard III., Černý
  princ, Jindřich V. (150).
- Místa: Essex (127, 146), Tilbury (pozn. 127), Londýn (129), Anglie (137), Uhry (145–146), Persie (146).
- Národy: Turci, Tataři, Peršané, Maurové (146); Italové, Španělé, Valoni (140, 149).
- Události: anglické ležení proti Armadě 1588 (127, 146); bitvy u Kresčaku 1346, Poitiers 1356, Azincourtu 1415
  (pozn. 150); tažení v Uhrách 1566 (pozn. 145).
- Dílo: Smythe, Certain Discourses (1590) (135, 149, 150).

## Mimo dávku (needitováno)
- **`strany/156.yaml` je teď neplatný YAML** (ř. 25, sl. 80: poznámka s „: “ bez bloku `|-`). Stranu zřejmě právě
  upravuje jiný agent. Kvůli tomu `over_glosar_odkazy.py` na celé knize padá.
- **Str. 012**: nefunkční odkaz `{battleaxers}`.
