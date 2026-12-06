# Sporná místa – Sir John Smythe, Certain Discourses (Londýn 1590)

Přepis ze skenu (OCR archivu jen pomocně) a překlad: 8 dávek překladatelů (`zdroje/kontrola/preklad-A…H.md`) a 8 dávek
korektury (`zdroje/kontrola/revize-A…H.md`). Níže jsou místa, která korektura nechala k rozhodnutí člověkem, a nejistá
čtení. Všechny strany mají `overeno_clovekem: false`.

## Rozhodnutí přijatá výchozím způsobem (lze změnit)

- **Název edice** „Rozpravy o podobě a účincích rozličných zbraní“ je jen návrh (doslova „Jisté rozpravy … o podobách
  a účincích rozličných druhů zbraní“).
- **Struktura:** titulní list (sken 0; prázdný rub sken 1 vynechán); nefoliovaná předmluva Proeme `u001r`–`u016v`
  (list [N] r = sken 2N – tak listy předmluvy počítají errata), seznam autorů `u017r`, errata `u017v`; rozpravy fol.
  1–50 (fol. N r = sken 2N + 34); poslední snímek (136) prázdný. Mezititulky jen dva: „A briefe comparison …“ (45 v)
  a „An exhortation to the Magistrates …“ (47 v).
- **Errata:** položka „X, for Y“ = X chybné znění tisku, Y správné. `de` je vždy podle tisku, opravy errat jsou
  v poznámce na příslušné straně, překlad sleduje opravené znění.
- **Exemplář je hustě popsaný čtenářem** (přípisky, podtržení, škrty, zčernalá slova). Přípisky nejsou v `de`;
  čitelné a věcné jsou v poznámkách („Rukopisná přípiska čtenáře“). Slova tisku zakrytá inkoustem jsou čtena
  z výřezů vysokého rozlišení, nejistá v `[…]` nebo s poznámkou.
- **Hodnosti:** Captaine = kapitán, u velkých vojevůdců dějin („great Captaines“, Alba, Coligny, antičtí a orientální
  velitelé) = vojevůdce bez odkazu; Chieftaine = velitel; Lieutenant generall = generálporučík; Maestros de Campo =
  plukovníci (tercií); Sergeant Maior = nejvyšší šikovatel.
- **Útvary a zbraně:** company / band = setnina (knižní výjimka jako u Barreta); hearse = široký šik; volee = salva;
  Caliuer = kalivr, Caliuerer = kalivrník; Mosquet / Mosquettier = mušketa / mušketýr; Reister / Rutter = rejtar;
  Launce a Pique ve významu zbraně = kopí / píka bez odkazu (anglické tvary Pike / Launce vedou v glosáři na
  pikenýra / kopiníka); flaske = prachovnice, touchboxe = prachovnička; cartage = prachová patrona; Milicia =
  vojenské zřízení bez odkazu.
- **Glosář:** nová společná hesla rejtar, rapír, šosy, válečná sekera, generálporučík, mrtvé platy, kalivrník,
  janičár, brigantina, petrinál, svazek šípů, karabiník, šipka, kozí noha, tětiva; asi 110 anglických tvarů
  v `glosar/jazyky/en.yaml`; výjimky v `glosar.yaml`.

## Revize – dávka A (titul, u001r–u009r; sken 0, 2–18)

### Sporná místa k rozhodnutí

1. **u009r „dint of sword“** – tištěné slovo zakryto inkoustovou skvrnou, nad ním čtenářovo „dent“. Pod skvrnou je
   vidět „d“ + 3–4 písmena (snad „dint“, možná tisková chyba typu „dunt“). Ponecháno „dint“ s poznámkou; smysl (úder
   meče) je stejný.
2. **„Lieutenants generalls“** (u006v, u008v) = generálporučíci podle zadání; smysl je ale „vrchní velitelé v zastoupení
   panovníka“ (vysvětleno poznámkou na u006v). Zvážit pro celou knihu.
3. **„great Captaines“** = vojevůdci bez `{}` (u001r, u003v, u006r, u006v, u008r, u008v, u009r) – v souladu se
   zadáním; poznámka 4 na u001r to ještě vysvětluje (lze zkrátit/zrušit, pokud to stačí v glosáři).
4. **Tiskař (titul)**: iniciály „T O“ ve znaku → Thomas Orwin (tiskl pro Richarda Johnese) – ponecháno
   „pravděpodobně“; ověřit v ESTC (STC 22883).
5. **u001v „or themselues worthie“** – čtenář opravil na „and“; errata to neuvádějí, ponecháno podle tisku s poznámkou.

## Revize – dávka B: u009v–u017v (sken 19–35)

### Sporná místa k rozhodnutí člověkem

1. **„battery“ (u010r)** – *by the battery and effect of great Ordinaunce … or by battery from the counterscarfe*.
   Glosář má *battery* = baterie (postavení pro děla); zde jde o ostřelování. Přeloženo „ostřelováním“ bez `{}`.
   Návrh: doplnit do hesla `batterie` poznámku „u Angličanů i ostřelování (battery = bombardování)“, nebo nechat bez odkazu.
2. **„Gabo Saballa / Sabada“ (fol. 41 r, mimo dávku):** errata říkají, že tisk má „Saballa“, `041r` má v `de`
   „Gabo Sabada“. Ve výřezu skenu 116 je předposlední část slova přepsána inkoustem (z „ll“ zřejmě udělal čtenář „d“).
   Doporučuji kontrolu `041r`: `de` má být podle tisku („Saballa“?), oprava jen v poznámce.
3. **„bodie of the watch“ (u015r)** – metafora (šlechta jako „hlavní stráž a náprava obce“); dal jsem odkaz na heslo
   *hlavní stráž*. Pokud se odkazy u přenesených významů nemají dávat, stačí odstranit `{…}`.
4. **Adrianus / Historia Imperatorum / Luys de Carauajal (u017r)** – identifikace v poznámkách ponechány jako „nejisté /
   patrně“: Adriani (Istoria de’ suoi tempi, 1583 – líčí sienskou válku a markýze z Marignana, kterého Smythe cituje),
   Pedro Mexía (Historia imperial y cesárea, 1545), Luis del Mármol Carvajal (Descripción general de África, 1573).
   Rozhodnutí vyžaduje ověřit, z čeho Smythe v rozpravách skutečně čerpá (Tataři, Turci, Persie na fol. 40–41).
5. **u010v pozn. 1 / u011v pozn. 2–3** – neidentifikované obléhání „přes řeku“ (před 1585) a výpravy 1589
   (Portugalsko, Francie) ponechány jako pravděpodobné.
6. **„Sesóstrem“ (u013v)** – skloňování jména Sesóstris (instr. „Sesóstrem“ / „Sesóstridem“) – ponecháno, k posouzení.

### Nejistá čtení (beze změny proti překladu)

- u010r „the Caueleeres“ (začerněno), „their Squadrons“ (přeškrtnuto) – čtení odpovídá stopám písmen.
- u016r „cers as haue authoritie ouer them, performe their commande-|ments and directions“ – ve výřezu pod škrtem
  rozeznatelné, přepis potvrzen.
- u012r–u015v přípisky čtenáře ověřeny na skenu, znění v poznámkách odpovídá.

## Revize – dávka C: Smythe 1590, fol. 1 r – 9 v (sken 36–53)

### Sporná místa k rozhodnutí

1. **„Launces“ jako zbraň** (003r „with Launces“, „with Launce, Pique, Sword“) – přeloženo „kopí“ bez `{}`, protože
   heslo kopiník je jezdec. Návrh: v glosáři rozlišit heslo *kopí* (zbraň) – viz návrhy.
2. **„Piques“ jako zbraň** – tvar *Pique/Piques* vede v glosáři na heslo pikenýr; kde jde jasně o zbraň
   (003v „first thrush with their Piques“, 005r), odkaz jsem nedával. Návrh: samostatné heslo *píka* (zbraň).
3. **002v „Ensignes … Colours“** – obě slova mají `{}` a vedou na heslo prapor (Smythe je výslovně staví proti
   sobě); jediná ponechaná duplicita odkazu na stránce. Lze ponechat.
4. **002v „Bands, or Companies“** – „setnin {Bands} či kompanií“: Smythe vyjmenovává synonyma; kniha má heslo
   kompanie vynechané. Alternativa: „setnin či rot“. Ponecháno.
5. **009v „Sergeant Maior Maior“** – „nejvyšší z nejvyšších šikovatelů“ (napodobuje zdvojení v tisku); alternativa
   „vrchní nejvyšší šikovatel“. **„high Marshall of the field“** – „nejvyšší polní maršálek“.
6. **003r „cuirasses, and their backs“** – „kyrysy {cuirasses} a zádové pláty“ (cuirasse = jen náprsní plát),
   vysvětleno poznámkou. Glosář má kyrys ← Cuyrasse, cuirat; tvar *cuirasse* se mapuje také.
7. **Errata fol. 2 r, ř. 18** – exemplář má už znění za „for“ (správné); buď oprava za tisku, nebo jde o položku
   v opačném pořadí. Ponecháno v poznámce 002r.
8. **005v „three or foure scores“** – „60 či 80 [kroků]“; jednotku Smythe neuvádí (poznámka).

### Nejistá čtení

- 008v, ř. 3: začerněné „who“ (čtení podle tahů a smyslu jisté); přípiska *worshippe nor* – čtení nejisté.
- Rukopisné přípisky na 003r, 004r („presse“), 004v („squadrons in“), 009r (3×), 009v (2×) – ověřeny, poznámky ponechány.

## Revize – dávka D (Smythe 1590): fol. 10 r – 18 v (sken 54–71)

### Nejistá čtení (začerněno čtenářem)

- 011v ř. 2: „without […] of horsemen“ – viditelný jen začátek „an…“ (snad „an Armie“); vpisek *a conuenient number*.
- 013v ř. 3–4: „performed […] with ensconcing of Sconces, […] fortifications“ – snad „neither“ a „nor yet with anie small … ordered fortifications“.
- 015v: „aboue […] 20. 30. […] 40. paces“ – patrně „10.“ a „or“.
- 017v: 1,5 řádku po „kill nor hurt,“ – snad „[vn]lesse it be by … chaunces“; „lower by […] boares“ – patrně „a“.
- 017r: „a square or band“ – čtení pravděpodobné (viditelné „ſq…“ a „…band“).

### Sporná místa k rozhodnutí

1. **„lower / smaller by a bore“ (015r, 017v, 018r, 018v)** – vykládám „bore“ jako číslo ráže (gauge, počet kulí z libry): kule
   o jedno číslo menší, než odpovídá hlavni (vůle pro rychlé nabíjení); čtenářovo *4 or 5 / 3 or 4* tomu odpovídá. CS nyní
   „o jedno číslo ráže menší“. Alternativa: neutrální „o ‚bore‘ menší“ s poznámkou.
2. **011r „Trauesses“** – glosář má *Trauesse* = bok (bašty), zde ale stojí vedle *Flanckers*; přeloženo „traverzy“ bez odkazu.
   Navrhuji rozdělit heslo (viz níže).
3. **014r/014v „Lieutenant generall and absolute Gouernour“ (Alba, Parma)** – ponecháno generálporučík `{…}` podle zadání,
   v poznámce vysvětleno jako králův místodržící. Zvážit „místodržitel“ u místodržitelů Nizozemí.
4. **014v „Coronells, and Maestros de Campo“** – oba termíny vedle sebe; přeloženo „plukovníky {Coronells}, plukovníky tercií
   {Maestros de Campo}“. Pokud má zůstat holé „plukovník“, věta bude tautologická.
5. **„Mounts“ (011r opevnění šance, 012v obléhací práce)** – přeloženo podle glosáře „kavalíry“; v 012v jde spíše o obléhací
   náspy pro děla – kavalír je přijatelný.

## Revize – dávka E (Smythe 1590, fol. 19 r – 27 v, sken 72–89)

### Sporná místa (k rozhodnutí člověkem)

1. **020v / 021r / 021v – flaske × touchbox.** Podle Sjednocení: *flaskes* = „prachovnice“, *touch-boxes/towchboxes* =
   „prachovničky“, obojí `{…}` vede na heslo prachovnička. Překladatelova „malá prachovnička“ zrušena.
2. **„poynt and blancke“** – glosář má „přímý výstřel“; použito 020v „nesly dál na přímý výstřel“, 021r „ztratí
   zamíření na přímý výstřel“ (*lost their poynt and blanke*), 022r „poinct & blank“ ponecháno opisem „nemíří přímo
   na cíl“ (tvar „poinct“ se v glosáři neshoduje, proto bez `{}`).
3. **024v „Lieutenant generall“** – generálporučík podle Sjednocení (u Smytha zástupce krále ve velení); věcná
   poznámka odstraněna, vysvětlení je v glosáři.
4. **„armed men“** (024v, 025r, 026r) – překladatel volí „ozbrojenci“; u Smytha jde o muže ve zbroji (pikenýři,
   halapartníci, kyrysníci) na rozdíl od lučištníků a střelců. Zvážit jednotně „obrnění muži / zbrojní lid“.
   EN: *Armed men also Piquers and Halbarders* – CS: „Také ozbrojenci – pikenýři a halapartníci –“.
5. **022v / 024r – zbraň × střelec v tisku** („bullets of Mosquets and Harquebuziers“, „Harquebuziers and Caliuers“) –
   ponecháno s poznámkou.
6. **„volees“** – vždy „salva“ podle glosáře, ač Smythe míní spíše palbu / dávky šípů celé řady.
7. **023r „than the fire of anie shot vnpoysoned“** → „než popálení od kterékoli neotrávené střely“ (dobová představa,
   že střelné rány jsou „spálené“); případně „než rány od kterékoli neotrávené střely“.

### Nejistá čtení

- **026v „all sorts of Magistrates“** – slovo zamazal čtenář inkoustem a nad ně vepsal *diuers*; ve výřezu `_w4000`
  vyčnívají nad skvrnu dva dlouhé dříky („ll“), délka odpovídá „all“. Čteno „all“, vysvětleno v pozn. 4.
- **024r „the weapons of fire“** – „the“ zamazáno čtenářem (stejný typ zásahu jako na 026v); čtení podle obrysu.
- **021r „fissing“** – ponecháno (ſ/f nejisté, smysl „syčící“).
- 023v „squardron“, 024r „dicourse“, „wherof:“ – tiskové chyby, ponechány s poznámkou.

## Revize – dávka F: Smythe 1590, fol. 28 r – 36 v (sken 90–107)

### Nejistá čtení

- **036r** „the Lord **Chamberlaine** aforesaid“ – slovo hustě začerněno, nad ním rukou „of Hunsdon“. Ve výřezu
  `…%24106/3400,8500,2000,500/` je vidět počáteční *C(h)*, vysoký dřík uprostřed (b/l) a koncové *-ine*; délka
  odpovídá 12 písmenům. Spolu se souvislostí (Hunsdon lord komoří od 1585) čtení **Chamberlaine** považuji za
  velmi pravděpodobné; ponecháno v `de` s poznámkou.
- **036v** „at that […] time“ – krátké začerněné slovo, vidět jen vysoký dřík 2. písmene → patrně dittografie *the*
  („at that the time“), kterou čtenář škrtl. Ponecháno `[…]` + poznámka. Návrh: lze zvážit přepis „the“ s poznámkou.

### Sporná místa k rozhodnutí

1. **027v/028r „failing in their points and blancke“** – 027v (dávka E) končí „když nemíří přímo,“ a 028r nyní
   pokračuje „a mimo přímý výstřel nikoho nezabijí…“. Celek je srozumitelný, ale přesnější by bylo na 027v:
   „protože mušketýři a arkebuzíři, mine-li je přímý výstřel,“ → 028r „[tj. střílejí-li za jeho hranici] nikoho
   nezabijí…“. Navrhuji sladit při revizi dávky E.
2. **034r Sir William Olde / Odle** – v cs nyní „Odle“ podle errat (Sjednocení dovoluje sledovat opravu); `de` zůstává
   „Olde“. Historicky patrně Sir William Oldhall – ponecháno jen v poznámce.
3. **028r „Launces“ jako zbraň** („Piques, Halbards, Launces & swords“) – přeloženo „kopí“ bez `{}`, protože heslo
   glosáře je osoba (kopiník). Viz návrh hesla.
4. **„great Captaines“** – rozlišení vojevůdce × kapitán podle Sjednocení: vojevůdci = 028v, 030v, 031r, 032r (2×),
   036v (Coligny 2×); kapitáni (konkrétní velitelé setnin/oddílů) = 032r „his notable Captaines“, 033r Fastolfovi
   druhové, 036r italští a němečtí kapitáni, 036v kapitáni rýnského hraběte.
5. **034r „league“ = „míle“** (poznámka ≈ 3 angl. míle) – ponecháno.

## Revize – dávka G (Smythe 1590), strany 037r–043v (sken 108–121)

### Sporná místa k rozhodnutí člověkem

1. **„Aljauas“** (041r, 2×) – EN: „great numbers of Archers and Aljauas Turkes“; „innumerable numbers of Archers,
   and Aljauas on horsebacke“. Rozhodnutí: španělské *aljava* (dnes *aljaba*, z arab. al-ǧaʿba) = toulec; Smythe
   čerpal ze španělských dějepisů a slovo zřejmě převzal (nebo nepochopil) jako druh bojovníků. CS: „aljavas“
   [mužů s toulci], poznámka 1. Alternativa: přeložit rovnou „toulečníci“ – méně věrné, protože Smythův význam
   není doložen.
2. **„Captaines“ = vojevůdci** (039r, 039v, 040r, 040v, 041v, 043r, 043v) – ponecháno podle ZADANI_REVIZE
   (velcí/orientální/antičtí velitelé bez `{}`); u současných italských a španělských kapitánů (038r, 038v)
   „kapitán {Captaines}“.
3. **„Saul … with the Amalakites“** (043v) – Smythova chyba (Bible: Pelištejci, 1 Sam 31); ponecháno, poznámka.
4. **„wounded and killed forraine Archers“** (043v) – v tisku chybí „with“ (čtenář vsunul); `de` podle tisku,
   překlad podle smyslu.
5. **„Emperour Romanes“** (040r) – patrně za „Emperours“; ponecháno s poznámkou.
6. **Marginálie 038r „Harquebuziers were as maniable …“** – tisk má „Harquebuziers“, míněny arkebuzy; poznámka.

## Revize – dávka H (Smythe 1590, fol. 44 r – 50 v, sken 122–135)

### Sporná místa k rozhodnutí

1. **047v „in their serpentines or cockes“** – zadání: serpentine = kohout. Překlad „v kohoutech {serpentines}“ slučuje
   synonyma, „or cockes“ jen v pozn. Alternativa: „v hadech neboli kohoutech {serpentines}“ (had = dobové české
   jméno esovité páky), pokud chcete zachovat dvojici.
2. **046r „Crossebowes of two pound and a halfe“** – cena, nebo hmotnost? (viz výše). Návrh CS beze změny.
3. **044r jména** – v CS teď ustálené podoby (Jotapata, Orhan, Osman, Mehmed, Konstantin Dragon Palaiologos,
   ale „Colojani“ ponecháno jako přezdívka). Jestli má text zůstat u tvarů tisku (Iorpata, Orcan, Mahomet), vrátit.
4. **047r „charges“** – „odměřené nálože“ (dřevěné pouzdérko na bandalíru) místo dřívějších „nábojnic“; pokud má
   edice pro *charge* ustálený termín (např. „náboj“ u Barreta), sjednotit.
5. **049r „some verie little or nothing“** – chápu jako „sloužili tam jen velmi málo nebo vůbec ne“ (dřív „nějaký nepatrný
   čas“).
6. **044r „Orcan … slaine with arrowes“** – historicky nepravdivé, ponecháno s poznámkou (jak navrhl překladatel).

### Nejistá čtení

- 045v `[tumultuarie]` (viz výše). Ostatní text se skenem souhlasí; „Paleolego“ (044r) a „Crofte“ (045v) jsou skutečné
  tvary tisku.
