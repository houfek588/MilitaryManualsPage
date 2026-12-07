# Revize – dávka A (Chantereau 1540): titul, 001v, 002r – 007v (sken 7–20)

Všech 14 stran má `stav: zkontrolovano`, `overeno_clovekem: false`. Kontrola
`python -I nastroje/over_strany.py knihy/chantareau-1540 titul 001v 002r … 007v --prisne` – 0 chyb, 0 varování.
V `over_glosar_odkazy.py` už nemají strany dávky A žádný nefunkční odkaz (před revizí jich bylo 13).
Snímky jsem bral jen z PDF (strana PDF = sken + 2). Každou stranu jsem celou porovnal se snímkem a sporná slova
ověřil na zvětšeném výřezu.

## Přehled oprav podle stran
| strana | změny |
|---|---|
| titul | „Učinil a sepsal“ → „Vytvořil a sepsal“ (Faict et compose). Přepis sedí. |
| 001v | Výřez `kresba-8.jpg` je celý, obsahuje rám, kopí i podium. V popisu je opravené „klečící na pravém koleni na stupni“ na „klečící na koleni před stupněm trůnu“ (které koleno, se z kresby nedá jistě určit) a zpřesněná kolorace (plameny červeně, salamandr zeleně). Nápis na opěradle tvoří jen pseudopísmena a je nečitelný. Popis jinak odpovídá. |
| 002r | Doplněno „[vzdává]“ do hranatých závorek místo přidaného „posílá“. „Povinnou poslušnost“ → „náležitou poslušnost“ (deue). „Ve službách Vašeho Veličenstva“ → „ve Vaší službě“ (en vostre seruice). „Unešeni“ → „uneseni“. V přepisu je „blessé“ s čárkou ověřené (rukopis ji má). |
| 002v | Stylistické úpravy: „k dispozici“ → „po ruce“, závěrečná věta „Račte je přijmout se stejnou přízní, s jakou …“. |
| 003r | Upravené kalky: „výkon těchto zbraní“ → „kdo rádi provozují toto řemeslo zbraní“, „obcovat se zbraněmi“ → „sloužit ve zbrani a provozovat válečné řemeslo“, „zařadit k ctnostným činům a zbraním“ → „vpravit do ctnostných činů a válečných skutků“. Doplněno „každého na jeho místě“ (en son endroict). |
| 003v | Termín „bitevní šikovatelé“ → „šikovatelé bitvy“ (podle zadání). Odstraněny nefunkční odkazy {Sergens de Bendes} a {Capz d'escouadre}. Poznámka k sergent de bataille vypuštěna, protože ji zastoupí heslo glosáře; poznámky přečíslované. „Nejznalejšího umění“ → „nejzběhlejšího v [tomto] umění“. |
| 004r | Přepis: „combien“ → **„commbin“** (tak to rukopis skutečně má; písařská chyba, doplněná nová pozn. 4). Odstraněny nefunkční odkazy na profousy. Odkaz je teď „profousem {Preuost} pro proviant“. Poznámky přečíslované podle pořadí. Upravené věty „lidi, kteří nejsou způsobilí válčit …“ a „i když by jim mohli velmi uškodit“. |
| 004v | Beze změn, jen stav. |
| 005r | Opraven význam: „ta pošlou napřed před šikem“ → „ta nechají jít před šikem“ (pážata jdou před šikem). Odstraněny nefunkční odkazy {appoinctez} a {mourrion} (→ „morionem“, poznámka 4 zůstává). Poznámka k appoinctez zkrácená; je to jediná vysvětlující poznámka k dvojžoldnéřům v dávce. |
| 005v | Přepis: „romprent“ → **„rompront“**. Termín „hlemýždě“ → „šneky {limassons}“. Poznámka 5 vypuštěna, protože ji zastoupí heslo šnek. Odstraněny odkazy {appoinctez} a {mareschaulx des logis}. Opraven smysl věty o poručíkovi vzadu: „aby [sled] mohl být podepřen, kdyby došlo ke střetu z té či oné strany“. |
| 006r | Termíny: „strážní oddíl“ → „hlavní stráž {corps du guet}“, „bitevní šikovatel“ → „šikovatel bitvy“, aduenue = „přístup“ (dříve „přístupové cesty“). Přepis: „coronal“ → **„coronnal“** (rozepsaná vlnovka nad o). Odstraněny odkazy {Embuscade} a {apoinctez} („jimž jste přiznal vyšší žold“). |
| 006v | „armer les deux flans …“: chybné „zajistit ozbrojenci“ → „krýt [střelci] oba boky“ (podle zadání). „Přístupová cesta“ → „přístup“, „dotčený“ → „řečený“, „průsmyky“ → „průchody“ (passaiges). Odstraněny odkazy {embuscades} a {apoinctez}. |
| 007r | „Houf pijanů“ → „tlupa pijanů“ (ať se neplete s termínem). Věta o brodu přestavěná podle pořadí děje. Odstraněn odkaz {apoinctez}. Do pozn. 4 přidána možnost, že „aestres“ je chyba za „aesles“. |
| 007v | Přepis: „quelqu'ung“ → **„quelqueung“** (rukopis bez elize). „Bitevní šikovatelé“ → „šikovatelé bitvy“, „v řádném pořádku“ → „řádně seřazen“. Návaznost na 008r („… kolik | mají lidí v sestavě, stavějí svůj šik dlouho“) jsem ověřil a v FR i CS sedí. |

**Souhrn:** 4 opravy přepisu (commbin, rompront, coronnal, quelqueung), 3 věcné opravy smyslu (005r pážata, 005v
podpora sledu, 006v krytí boků), 10 terminologických sjednocení (šikovatel bitvy 3×, šnek, hlavní stráž, přístup 3×,
krýt, tlupa), 13 odstraněných nefunkčních odkazů, 2 poznámky vypuštěné kvůli heslům glosáře a 1 přidaná, asi 12
stylistických úprav. Párování bloků odpovídá rukopisu, jinde žádné změny.

## Sporná místa k rozhodnutí člověkem
1. **004r „commbin“** – rukopis jasně píše „commbin qu'ilz leur en puissent faire beaucop“. V `de` jsem to ponechal
   jako písařskou chybu (za combien) s poznámkou. Rozhodnout, zda zachovat paleograficky, nebo normalizovat na „combien“.
2. **006r „du corōnal“** – nad druhým o je šikmý tah, který může být čárkou i zkratkovou vlnovkou. Rozepsal jsem ho
   jako „coronnal“ (podle tvaru „Coronnal“ na fol. 9 r a 10 r). Je-li to jen akcent, mělo by tam být „coronal“.
   „Coronnel“ na téže straně (2×) má e překryté kaňkou, takže možná je to i „Coronnal“.
3. **007r „sur les aestres“** – čtení je jisté. CS má „po stranách [brodu]“. Možná jde o chybu za „aesles“ (na
   křídlech), což by sedělo k „afin qu'ilz ne rompent leurs rangs“. Pak by se dalo přeložit „na křídla“.
4. **006r „Lieutenant du roy“** – podle glosáře „generální místodržitel“. V kontextu („je-li v místě, kde budete
   ubytován“) jde spíš o královského místodržitele či velitele místa. Návrh: „královský místodržitel“ a v glosáři
   tvar „lieutenant du roy“ přesunout nebo rozlišit.
5. **003r „et colloquez non a tort es dignitez desquelles pourroyent aussi loingt estre regectez comme …“** –
   výklad překladatele (pozn. 4) jsem ponechal: „… z nichž by jinak mohli být svrženi stejně snadno, jako do nich
   byli dosazeni bez důvodu a nazdařbůh“. Syntax je nejasná.
6. **003r „Le desireroys“** – v rukopisu stojí L s tahem nad e. Smysl by lépe dávalo „Ie desireroys“ (Přál bych si).
   Překlad sedí na obojí, `de` jsem ponechal „Le“.
7. **007r „faictes passer les delinquans par les picques ou harquebuses“** – „dejte provinilce projít píkami nebo
   arkebuzami“ s poznámkou o popravě uličkou. Ponecháno, ale doslovnost stojí za zvážení.

## Návrhy do glosáře (glosar/jazyky/fr.yaml, případně knižní glosář)
| heslo (id) | doplnit tvary | pozn |
|---|---|---|
| dvojzoldner | appoinctez, apoinctez, appoinctement | Norm. tvaru zdvojená písmena slévá, ale koncovka -z se nedoplňuje. Bez toho nefungují odkazy na 005r, 005v, 006r, 006v, 007r, 011v. Zvážit i francouzskou pozn. („appointé – voják s vyšším žoldem“). |
| sikovatel | sergens de bendes, sergens des bendes | 003v, 011v (tvar „bendes“ se na „bandes“ nenormalizuje) |
| velitel-druzstva | capz d'escouadre | 003v |
| kvartyrmistr | mareschaulx des logis | 005v |
| prilba / nové heslo morion | mourrion | 005r |
| zaloha | embuscade, embuscades | 006r, 006v, 008r, 013r |
| profous | preuost des Bandes; nové heslo „profous pro proviant“ ← preuost des ammonitions | 004r |
| plukovnik | coronnal, coronnalle | 006r, 009r, 010r, 011v |
| generalni-mistodrzitel | lieutenantz du Roy (případně viz sporné místo 4) | 009r |

## Osoby a místa pro rejstřík
Beze změny oproti zprávě překladatele: František I., dauphin Jindřich, Kateřina Medicejská, Markéta Francouzská,
Jacques Chantereau, Gaston de Foix (pozn.), J.-B. Colbert (pozn.). Místa: Turín, Lyon, Ravenna, Piemont.

## Obrázky
`knihy/chantareau-1540/obrazky/kresba-8.jpg` jsem zkontroloval proti snímku 8. Výřez je úplný a nenahrazoval jsem ho.
