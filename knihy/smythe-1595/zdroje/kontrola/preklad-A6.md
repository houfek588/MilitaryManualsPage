# Překlad – dávka A6 (str. 106–111, 124–138; sken 141–146, 147–161)

Text `de` podle přepisu EEBO-TCP (`zdroje/tcp/`), každá strana zkontrolovaná proti skenu IIIF (šířka 1500, sporná místa ve výřezech).
Všechny strany mají `stav: prelozeno`, `overeno_clovekem: false`. `over_strany.py --prisne`: 21 stran, 0 chyb, 0 varování.

## Přehled stran
- **106–111** – pokračuje oddíl „That great bands of 500 …“. Smythe na příkladu pluku o 3000 mužích (3/5 pikenýrů, 2/5 střelců) popisuje, jak se 6 velkých setnin po 500 sestaví do šiku 60 × 30 = 1800 pikenýrů s rukávy a křídly střelců (dva postupy: postupné přitahování oddělení podél boků, str. 106–107; kratší způsob s předem sestavenými odděleními, str. 107–109). Pak ukazuje, že pluk z 20 malých setnin po 150 potřebuje 3–4krát víc času (oddělení 30 × 3 = 90 pikenýrů, str. 109–111).
- **124** – stránkování přeskakuje 111 → 124 (str. 112–123 neexistují; text, kustoda „forme“ i signatury P → Q navazují; poznámka na 124). Šik 90 × 40 (3600) z 12 velkých setnin, a 108 × 50 (5400) z 60 malých setnin – „kusy a záplaty“.
- **125–127** – týž šik 108 × 50 z 18 velkých setnin (oddělení 300 = 50 řad po 6) bez látání; u malých setnin nutné půjčování řad (výpočet 2 × 90 + 90 + 30 = 300). Zkušenost z Essexu 1588 (ležení u Tilbury) – setniny nestejné velikosti, zmatek.
- **128** – závěr: velké setniny po 500 jsou lepší. **Nadpis (úr. 2)** „Concerning Ensignes and Ensignebearers of priuate bandes of footmen, as also concerning the Standard, and Standard bearer of an Emperour, or of a King.“
- **129–133** – praporečníci: ubytování u kapitána s bubeníkem a pištcem; nošení praporu (žádné „florishes“ jako londýnští praporečníci o svatojánské noci); svinutý/rozvinutý prapor v řadě praporů, jeden rozvinutý uprostřed; pozdrav praporem při míjení panovníka; standarta panovníka a standartonoš (šlechtic či rytíř, zástupci-zemané, uložení standarty v příbytku generálporučíka).
- **133** – **nadpis (úr. 2)** „Certen orders, directions and briefe speeches to be vsed vnto Harquebuziers, Piquers, and battleaxes, when they are in skirmish …“. Čtyři způsoby šarvátky arkebuzírů.
- **134–138** – 1. způsob: volní střelci ve skupinkách po 3 (str. 134) a lépe po 4 (135–136); tři podmínky účinku (dobré nabití, klidná střelba, vzdálenost nejvýš 20–40 kroků); jak nabíjet (ucpávka z papíru či konců doutnáků), jednotná ráže, koule nejvýš o 2 „bores“ menší (136–137); 2. způsob – skupinky pálí téměř zároveň a střídají se se sousedními (137–138); 3. způsob – oddíly 6–21 mužů ve 3 salvách (138, pokračuje na 139).

## Errata (sken 35) na stranách dávky
- **106, ř. 27** „flankes“ → „flanke“: v tomto exempláři na ř. 27 už stojí „flanke of the piquers“, „flankes“ na straně vůbec není → poznámka (oprava provedena v sazbě, nebo se errata týkají jiného místa).
- **111, ř. 14** „18000.“ → „1800.“: sken skutečně má „.18000.“ (poslední nula poškozená); TCP „1800▪“. V `de` podle skenu „18000“, překlad sleduje opravu (1800).
- **126, ř. 35** „like“ → „little“: tištěné „like“ je v exempláři přeškrtnuto inkoustem a na okraji rukou „litle“; TCP má „[…]“. `de` = „like“, překlad „malá“.
- **134, ř. 3** „double“ → „doubt“: na skenu „doub?e“ – „l“ zřejmě inkoustem přepsáno na „t“; TCP „doubte“. V `de` jsem dal tištěné „double“ (potvrzeno erraty), překlad „obávají-li se“. **Nejisté čtení** – rozhodnutí na člověku.

## Rozdíly TCP × sken (platí sken)
- 107: TCP „to […] the frunt“ → sken „arme“.
- 111: TCP „1800▪“ → sken „18000“ (viz errata).
- 126: TCP „all the […] compertiments“ → sken „like“ (přeškrtnuto).
- 127 (marginálie): nečitelná místa doplněna („100.“, „sortes“).
- 129: TCP „phiser“ → sken „phifer“ (obě místa); TCP „ought […] carrie“ → „ought to carrie“.
- 132: TCP „valot“ → sken „valor“.
- 136 (marginálie): TCP „Now harquebuzes …“ → sken „How harquebuzes …“; TCP „quan…“ → „quantitie“.
- Kompendiové tvary rozepsány: y• → the/that, ye → the, yt → that, cō-/ē/ā/ō/ū → plné tvary.
- Marginálie částečně v hřbetu (129 „Where Ensig[ne]bearers [of] footm[en] …“, 152 sken) doplněny podle smyslu.
- Tiskové chyby ponechány a vysvětleny: „Amie“ (111), „being“ = bring (124), „it it“ (129), „ough“ (132), „Standeardbearer/Emperpr/Standardbeaerr/Standdardbearer/differrnt“ (marginálie 132–133), „skimish“ (marg. 135).

## Sporná místa / terminologie
- **compertiment = „oddělení“ (bez {})** – podle pokynu koordinátora. Původně jsem stránky přeložil s „oddíl“ (podle kniha.yaml), pak převedl celé dávky na „oddělení“; „oddíl“ zůstává jen pro troupe {troups/troupes}. **Doporučuji upravit kniha.yaml** (`compertiment = oddíl (kompartiment)` → `oddělení`), aby se ostatní dávky nesjednocovaly opačně – jiné dávky (např. str. 002, 085–087) mají „oddíl (kompartiment)“.
- **„Standard“ (128–133)** = „standarta“, **„Standard bearer“** = „standartonoš“, bez {}. Glosář mapuje tvar `standard` na heslo **prapor** – u Smytha je to ale panovníkova standarta odlišená od praporů setnin („Ensignes“). Návrh: knižní výjimka nebo nové heslo (viz níže).
- **„Caliuer“ (137)** = ráže (calibre), ne zbraň kalivr – záměrně bez {} (tvar je v glosáři u hesla kalivr!). Doporučuji pozor při kontrole.
- **„bores lower“ (137)** přeloženo „o … čísel menší“ (číslo ráže podle počtu koulí na libru) – výklad v poznámce, ověřit.
- **„weapons of volee“** = „střelné zbraně“ (i o mužích) – souhlasí s ostatními dávkami.
- **„trauessing his ground“** = „kličkovat (po terénu)“ – vlastní volba, poznámka na 134.
- **„point and blanke / point at blanke“** = „přímý výstřel“; {point and blanke} jen tam, kde tvar zní přesně tak (135, 137).
- **„Sallie, turnpique, or barriers of the camp“** (108) = „brána, závora nebo závory ležení“ – {Sallie} nedáno (glosář: výpad).
- **„from frunt to backe“** u počtu mužů v řadě (107, 108, 110, 124–126) Smythe užívá i tam, kde jde o šíři řady; překládám doslovně „v každé řadě od čela až k týlu“ (= v každé z řad od první po poslední).
- **108, „all those 5. compertiments“** – logicky ostatních 5 oddělení kromě prvního; ponecháno.

## Návrhy do glosáře
| id | cs | tvary (en) | kategorie | pozn |
|---|---|---|---|---|
| oddeleni | oddělení (kompartiment) | compertiment, compertiments, compertimentes, Compertiment | útvar | část setniny z jednoho druhu zbraně seřazená v řadách; definice v marginálii str. 2 |
| standarta | standarta | Standard (panovníka) | prapor | hlavní prapor císaře/krále; odlišit od tvaru `standard` u hesla prapor (knižní výjimka) |
| standartonos | standartonoš | Standard bearer, Standardbearer, Standerbearer | hodnost | šlechtic či rytíř se zástupci-zemany |
| pistec (doplnit) | pištec | phifer | hudebník | u hesla pištec chybí tvar „phifer“ |
| strelne-zbrane | střelné zbraně | weapons of volee | zbraň | souhrn lučištníků, mušketýrů, arkebuzírů (zatím bez {}) |
| volny-strelec | volní střelci | loose shot, lose shot | (nyní u hesla střelec) | případně vlastní heslo: rozptýlení střelci v šarvátce |
| prima-strela (doplnit) | přímý výstřel | point at blanke, points and blankes | – | doplnit tvary |
| vudce | vůdce | Conductor, Conductors | hodnost | heslo vůdce zatím nemá anglické tvary |

## Mimo dávku
- `over_glosar_odkazy.py` hlásí 1 nefunkční odkaz mimo moji dávku: **str. 102** `{Sergeantes Maiors}` (jiná dávka) – opravit tvar nebo doplnit glosář. V mé dávce 0 nefunkčních odkazů.

## Osoby a místa pro rejstřík
- Místa: Essex (ležení 1588, str. 127), Londýn (svatojánská noc, str. 129), Anglie (str. 137).
- Události: obrana proti Armadě 1588 (str. 127).
- Osoby: v textu žádná jména; v poznámce hrabě z Leicesteru (Robert Dudley), velitel ležení u Tilbury.
- Smythovo dílo: Certain Discourses (1590) – odkaz na str. 135.
