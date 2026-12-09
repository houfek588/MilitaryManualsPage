# Překlad – dávka B01 (kartuse, exlibris, titul, venovani-1 … venovani-15; skeny 7, 8, 9, 11–25)

Stav: všech 18 stran `stav: prelozeno`, `overeno_clovekem: false`.
`over_strany.py … --prisne`: 18 stran, 0 chyb, 0 varování. `over_glosar_odkazy.py`: 0 nefunkčních odkazů.
Přepis paleograficky ze skenů (výřezy ×2 po pásech), OCR neexistuje.

## Obsah
- **kartuse ([1] r)** – kolorovaná věnovací kartuše s latinským elegickým dvojverším (mluví bílá orlice polského erbu, dílo je věnováno „Rex Auguste“); pod nápisem erb s monogramem SA. Verše jako 2 bloky `verse` + `obrazek` sken-0007.jpg s popisem.
- **exlibris ([1] v)** – pozdější malované erbovní exlibris (vlepený list) s přístavní krajinou, erbem braniborských markrabat a vlastnoručním nápisem „Georgius Albertus Marchio Brandenburgensis mppa“; jen blok `obrazek` sken-0008.jpg, nápis přepsán a přeložen v popisu.
- **titul ([2] r)** – rýmovaný titul „Kriegsordenung bin ich genant …“: první verš jako nadpis úrovně 1, zbylých 5 veršů jako `verse`.
- **venovani-1 – venovani-15 ([3] r – [10] r)** – věnovací předmluva Zikmundu II. Augustovi: oslovení (nadpis úrovně 1 „Dem Durchleuchtigen Grosmechtigen Fursten …“), díky Bohu za obnovu Božího slova a svobodných umění; vznik díla (rozhovor s králem, jeho žádost, přepracování s pomocníky, omluva za průtah); antičtí a novější autoři o válce; kritika nynějšího válečnictva (nekázeň, nezkušení mladí velitelé a rádci, přeběhlictví, svévolné války, rozbroje křesťanů proti Turkům); pět umění, jež musí válečník znát: 1. teologie (bázeň Boží), 2. právo (spravedlivá válka; slovní hříčka Regiment = vláda / pluk), 3. aritmetika (rozpočet války, výčet toho, co se musí uvážit o nepříteli i o sobě), 4. geometrie (ležení, vozová hradba, vyměřování), 5. matematika (obrazce šiků od oka); kritika pohrdání vzděláním („bucher kriegsman“), osobní vyznání autora; protestace proti zlému výkladu; závěr, **datování „Dattum Königspergk Den zehenden Augusti … Tausent funffhundert vnd im funffvndfunfftzigsten Jare“ (Královec, 10. 8. 1555)** a podpis „E. K. M. Vndertheniger Furst / Von Gots gnaden Albrecht der elter Marggraf zu Brandenburg in Preussen etc. Hertzog etc.“ (venovani-15, samostatné bloky).

## Formát – rozhodnutí
- ZADANI chce verše jako „odstavec, verše oddělené \n“; validátor ale u `verse` vyžaduje seznamy a čtečka (`app.js`) zalamuje řádky jen u `verse` se seznamem (`<br>`), u `odstavec` by se `\n` ztratilo. Proto **verše jako `typ: verse` se seznamem řádků** (kartuše 2 bloky po dvou verších, titul 1 blok). Doporučuji sjednotit ZADANI pro dávky s rýmovanou předmluvou (verse-1 – 12).
- Latinské dvojverší je v kartuši rozepsáno do 4 řádků na sloku (SVMP-|SERIS) – v edici po metrických verších, uvedeno v poznámce. Kapitála přepsána s V za U a ligaturou Æ podle rukopisu.
- Oslovení „E. Kö. Mt.“ důsledně „Vaše královská Milost“ (ve všech pádech). V podpisu a na [10] r rukopis píše „E. K. Mt.“ / „E. K. M.“ – ponecháno.
- ů (u s obloučkem) přepisováno „u“ (Durchleuchtigen, Fursten, gut), přehlasované o se znaménkem „ö“ (König, mögen) – podle kniha.yaml.
- Slovo přes hranici stran: „erfaren-|heit“ (14 → 15) přesunuto celé na venovani-5; ostatní hranice dělí větu (vždy `pokracovani: true`, cs rozdělena ve stejném místě). Všechny hranice uvnitř dávky navazují; venovani-15 končí podpisem, následuje (po prázdném snímku 26) verse-1.

## Nejistá čtení (de + důvod)
- venovani-3: „ob solchem vertzuge **kein** vngnediges misfallen“ – uprostřed slova díra/mezera v papíře, čteno ze smyslu.
- venovani-3: „vil **zuuormehren**“, venovani-14 „**zuuormelden**“ – písař píše -uor- místo -uer-; ponecháno, jak stojí.
- venovani-3: „**erofnen** kunde“ – první písmeno nejisté.
- venovani-5: „**alleindt** fressen / sauffen / Martern / **kraffen** / huren / buben“ – „alleindt“ = allein (týž tvar na venovani-7 a 11, tedy jisté); „kraffen“ nejisté, výklad Martern/kraffen = klení „Božím umučením a mocí“ (poznámka).
- venovani-5: „So vertridigen in die anderen / **vnd** wirt keines rechtens gestadtet“ – „vnd“ snad přeškrtnuto písařem; ponecháno.
- venovani-7: „Turcken / Persser / vnd Asier / **weinische** / vnd andere nationen“ – čtení w-e-i-n-i-s-c-h-e nejisté, ze smyslu nejspíš „heidnische“; přeloženo „pohanské“ s poznámkou.
- venovani-12: „Also mer aus rechter kunst vnd Judicio **erfur faren**“ – nejspíš „herfür fahren“ (postupovat).
- venovani-15: „**Daro** E. K. Mt. dise hendel zugebrauchen nicht verursacht“ – „Daro“ (= darin/dero?) přeloženo „v němž“.
- venovani-4: „**Aelianus**“ – kapitálu A píše písař jako „d“ (srov. „Arrianus“), čteno Aelianus.
- venovani-2: „in beschehener **vnderredung**“ – první písmeno zakryto skvrnou, čteno ze smyslu (Unterredung).

## Výpočty a čísla
- Žádné rozpočty v dávce. Datum ověřeno dvakrát: „Den zehenden Augusti … Tausent funffhundert vnd im funffvndfunfftzigsten Jare“ = 10. srpna 1555. „bis auff ir alter der zweintzig Jare“ (venovani-12) = 20 let; „etzliche hundert / ein Jar oder zwentzig“ (venovani-4).

## Terminologie
- Oheim → „strýc“ (poznámka o širším významu: Zikmund II. August byl synem Albrechtova bratrance).
- Regiment: na venovani-2 a 8 = vláda/regiment (bez `{}`, aby neodkazovalo na heslo pluk); na venovani-9 „hat eins oder zwey Regiment vnter sich“ = pluky `{Regiment}` – Albrechtova slovní hříčka vysvětlena poznámkou.
- Hertzog (venovani-8, 9, 10) = vévoda ve smyslu vůdce vojska (dux), poznámka; „Obersten oder kriegsfursten“ (venovani-8) přeloženo „vrchním velitelem nebo válečným knížetem“ (bez `{}`), v seznamu „kriegsherr / Hertzog / Oberster“ (venovani-9) „plukovník {Oberster}“ podle glosáře; „Oberster Herfurer oder Hertzog“ (venovani-10) = „nejvyšší vojevůdce neboli vévoda“.
- Hauffen: „bey dem grossern hauffen“ = „u většiny“ (není vojenský houf); „ein hauffen zufuren“ = „vést houf“ bez `{}` – glosář vede Hauffen pod heslem **šik**, což by tu odkazovalo chybně.
- kriegsman / kriegsleuth = válečník / válečníci (heslo válečný lid); Knecht v dvojici „Herr vnd knecht“ = knecht.
- Použité odkazy: Kriegsordenung, schlacht ordnung, schlachtordnung, wach, geschutz, schantzen, leger, lager, kriegsleuth(en), kriegsman, kriegsherr(e/n), zuge, meuterey, Turcken/Turck, oberkeiten, Regiment, oberster/Oberster, knecht, prouiant, entsatz, munition, wagenburgk.

## Návrhy do glosáře (glosář needitován)
- id `houf`: cs „houf“ ← hauffen, Hauffen (v jednoduchém smyslu „oddíl, šik“) – nyní jsou tvary pod heslem šik; pro Albrechta (kniha.yaml: Haufen = houf) by bylo vhodné knižní heslo nebo výjimka. Kategorie: útvary.
- id `kriegsleufte`: cs „válečné běhy“ ← kriegsleufft, Kriegsläufte – válečné události, poměry. Kategorie: obecné.
- id `rechenmeister`: cs „počtář, mistr počtů“ ← Rechenmeister, Aritmeticus – kategorie: osoby/umění.
- id `abtheiler`: cs „vyměřovač“ ← abtheiler – kategorie: osoby.
- id `kundschaft-zpravy`: „zprávy (výzvědy)“ ← kundtschafft – v glosáři nyní „Kundtschafft“ = svědectví a „kundschafft“ = zvěd; v tomto textu jde o zpravodajství (zprávy o nepříteli). Doporučuji rozlišit.
- id `vorteil`: cs „výhoda (taktická)“ ← vortheil, vorteil – kategorie: taktika (častý termín: „vortheil zuersehen“).
- Mezi pojmy k ověření: „Herfurer“ (Heerführer) → vojevůdce (heslo vojevůdce má jen Feldherr).

## Osoby a místa pro rejstřík
- Zikmund II. August, polský král (venovani-1, kartuse „Rex Auguste“, oslovení v celé předmluvě).
- Albrecht starší, markrabě braniborský, vévoda pruský (podpis venovani-15; osobní vyznání venovani-13).
- Jiří Albrecht, markrabě braniborský (exlibris; identita neurčena).
- Gaius Iulius Caesar („Römisch Keyser Julius“, venovani-3).
- Titus Livius, Vegetius, Vitruvius („Victruuius“), Sextus Iulius Frontinus, Ailianos („Aelianus“), Thúkydidés („Tucidides“), Xenofón, Klearchos („Clearchus“), Epameinóndás („Epaminundas“), Hérodotos, Plútarchos, Arriános (venovani-4).
- Šalomoun (implicitně „der weise man“, venovani-8).
- Místa: Královec / Königsberg („Königspergk“, venovani-15); Polsko, Litva, Rus („Reussen“), Prusko, Mazovsko („Masaw“) (venovani-1). Národy: Turci, Peršané, Asijci (venovani-7).

## Místa ověřená ve skenu / vady
- Všechny strany čteny z výřezů ×2 (pásy 20–25 % výšky, sporná slova zvlášť). Vady skenu ani chybějící listy nezjištěny; snímek 10 (verso titulu) a 26 (verso [10]) jsou prázdné strany (nezaloženy).
- Titul: pod verši kaligrafický propletený uzel (jen ornament, bez bloku obrazek; zmíněno v poznámce).
- Exlibris: pod ním drobná tužková poznámka knihovny, nečitelná/nepřepsána.
