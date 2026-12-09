# 3. revize – Solms 1559, dávka K2D (042r … 059r)

Rozsah: 27 stran (skeny 171–197): konec kapitoly o proviantu (výpočty ovsa, zásobování při průchodu zeměmi,
podunajská plavba obilí do Budína, tabulka vzdáleností), *Oberster vber alle Reutter*, *Von des Wagenburgmeisters
Ampt*, *Der Reuter Wachtmeister*, *Der Wagenmeister*, *Von der Reutter quartiermeister* a začátek *Von der Reuter
Hauptleuten*. Práce jen s `de` v YAML (bez skenů a OCR), `de` ani struktura bloků se neměnily, `stav` zůstává
`zkontrolovano`, `overeno_clovekem: false`. Sousedé `041v` a `059v` jen čteni; přechody 041v→042r („sedmdesát tisíc |
měřic“) a 059r→059v („bosé | chodit“) sedí.

Kontrola: `over_strany.py … --prisne` → 0 chyb, 1 varování (050v *gegen dem fein* = *Feind*, tiskový tvar, vysvětlen
pozn. 1); `over_glosar_odkazy.py` → 0 nefunkčních odkazů. Přepočteny výpočty na 042r (70 000 měřic = 8 400 centů =
5 833 korců 4 měřice; 300 000 měřic = 36 000 centů = 25 000 korců), 046r (12 × 70 = 840 korců; 8 centů − 1/16 = 750 liber)
a 046v (400 osob/korec/den; 840 : 30 × 400 = 11 200; 30 × 70 = 2 100; 2 100 : 30 × 400 = 28 000) – vše sedí kromě již
poznamenané „jedné libry“ na 046v.

## Změny po stranách

| Strana | Věcné opravy / poznámky | Odkazy `{}` |
|---|---|---|
| 042r | *gespart vnd nit gefürt biß zu der not*: „šetřil a nevezl [k výdeji]“ → „uschoval a nevydával až do nouze“ (rozhodnuto staré sporné místo); „prachem“ → „střelným prachem“ (heslo); pozn. 2 (*mit glauben*) a 3 (*nam*) zkráceny | + `{fůterung}` |
| 042v | *nicht allein … sonder* doplněno „nýbrž i pro případ“ (dříve vypadlé „i“, věta začínala „Kdyby totiž“); *biß zu dem Obersten* „až k plukovníkovi přísahat“ → „až po plukovníka přísahat“ + **nová pozn. 1** (obě čtení); *außrichten* „vyrovnávat“ → „odvádět“ [platbu]; „jako žoldnéři“ → „jako placení žoldnéři“ | – |
| 043r | pozn. 1 (*nicht gerechnet*) zkrácena | – |
| 043v | *billich* „slušné“ → „náležité“; „ujednat s nimi“ → „s ní“ (vrchnost) | + `{Obrigkeit}` |
| 044r | *gebürlich / billich* „slušné“ → „náležité“ (3×) | – |
| 044v | *gebürlich* → „náležité“; *nicht vrsach zunemen* „není důvodu k drancování“ → „nemá nikdo důvod brát“ (shodně s dalším odstavcem); pozn. 1 (*Saluaguarden*) zkrácena, výklad pojmu přenechán heslu `ochranny-list` | − `{Herr des Kriegs}` (duplicitní `valecny-pan`) |
| 045r | beze změny | – |
| 045v | *on sonderliche erforderung* „bez zvláštní újmy“ → „i bez zvláštního vyžádání“; přechodová věta o vorařích zpřirozena; pozn. 4 (*an der vnd*) a 5 (ingolstadtský korec – vypuštěno neověřené „o 4 čtvrtích“) zkráceny | – |
| 046r | *vnuerfürter Schiff* „bez odplouvání lodí“ → „aniž by lodě odplouvaly pryč“ | – |
| 046v | totéž u *on verfürung der Schiff*; pozn. 2 (*Mechausen*) zkrácena | – |
| 048r | – | − `{reissigen zeug}` (duplicitní `jizda`); + `{fůterung}` |
| 048v | „podle svého služebního listu“ → „svých služebních listů“ (*jhrer bestallung*) | − `{ordnung}` (duplicitní `sik`) |
| 049r | – | `{Obersten} jízdy {Reutter}` → `jízdy {Reutter Obersten}` (heslo `plukovnik-jizdy`); − `{pflicht}` (tvar stojí v de 048v, ne v tomto bloku) |
| 050r | *beuelch* „pravomoc“ → „povinnost“ (sjednoceno s 055v) | – |
| 050v | *also kommen sie in einen gebrauch* „stane se z toho zvyk“ → „tak si to osvojí“; pozn. 2 (*gegen den Freunden*, *geriegen*) přeformulována | − `{Rorn}` (heslo `hlaven`, zde ručnice), − `{Büchsen}` (duplicitní `delo`) |
| 052r | pozn. 2 (*kropffung*) zrušena – opakovala heslo `vysunuty-zlom`; poznámky přečíslovány 1–4 | − `{Büchsen}` (duplicita), − `{Ordnung}` (zde „řád“, ne šik) |
| 052v | beze změny | – |
| 053r | – | − `{wächter}` (duplicitní `straz`) |
| 053v | *Fendrich* u jízdy „praporečníci“ → **„korouhevníci“** (2×); *Schiltwacht* „stálá stráž“ → „hlídky“ (heslo); *sonst liegen sie nider* „jinak je přepadnou“ → „jinak je pobijí“ | – |
| 054r | věta o místě, kde mají jezdci čekat na vachmistry, zjednoznačněna | – |
| 054v, 049v | popisy dřevořezů beze změny | – |
| 055r | „jak je kdo seřadí“ → „jak se seřadí“; „kudy průvod vyrazí“ → „kudy pochod vyrazí“ (*zug*) | – |
| 055v | – | − druhý `{wagenmeister}` (duplicita) |
| 057r | „ve 12. článku o polním maršálkovi“ → „ve 12. článku polního maršálka“ (*des Feldmarschalcks 12. Artickel*, shodně s 053r) | − `{Artickel}` (heslo `artikulni-list`, zde článek), − `{quartier}` (duplicita) |
| 057v | – | − `{Quartier}` (duplicita) |
| 059r | *Fendrich* u jízdy „praporečník“ → **„korouhevník“** (2×); pozn. 2 zkrácena (rozhodnuto čtení „jako pěší“) | − `{Hauptman}` (duplicita s nadpisem) |

Plynulost: dávka byla ve 2. revizi už rozdělena do vět; v této revizi jen drobné zpřirození (042v, 045v, 050v, 054r, 055r).

## Rozhodnutá stará sporná místa
1. **042r** *gespart vnd nit gefürt biß zu der not* – rozhodnuto „uschoval a nevydával až do nouze“ (smysl: maso se nespotřebuje, drží se jako rezerva).
2. **042v** *biß zu dem Obersten … annemen vnnd schweren ließ* – překlad „v jednom pluku a řádu až po plukovníka přísahat“, druhé (časové) čtení v nové pozn. 1.
3. **059r** *vnder einem Hauptman zu fůß gemustert* – ponecháno „u hejtmana se přehlížejí a platí jako pěší“, pozn. 2 zkrácena.
4. **Knecht ve významu sluhy** (054r, 055v, 059r) – ponecháno „čeledín {Knecht}“; heslo `knecht` už v pozn. uvádí „jezdecký čeledín“, odkaz je tedy v pořádku.
5. **043r** *nicht gerechnet* – ponechán překlad podle smyslu („započítat“) s pozn. 1; z textu nelze rozhodnout víc, přenášeno níže jen jako podezřelé čtení.

## Sporná místa k rozhodnutí
1. **050v** *so můsten die wagen jhre außrückung vnd wechselung gegen den Freunden thůn / es keme anders das Geschütz
   inwendig der wagenburg gegen den Freunden zustreichen* – CS: „vozy by pak musely vybočovat a přesazovat se směrem
   k vlastním; jinak by děla uvnitř vozové hradby postřelovala směrem k vlastním.“ Při čtení prvního výskytu jako
   *Feinden* dává věta jasnější smysl („vysouvat ven, jinak by děla střílela dovnitř na vlastní“). Návrh: ponechat
   podle tisku, výklad v pozn. 2 (upraveno).
2. **057r** *dann der Oberst soll mit seinem wagen / nicht am ort wie andere ligen* – podle závazného pravidla
   „plukovník {Oberst}“, věcně však jde o nejvyššího polního hejtmana z předchozí věty. Návrh: ponechat, nebo
   výjimkou „vrchní velitel“ (rozhodnutí autora).
3. **046v** *Mechausen* (mezi Pasovem a Lincem) – stále neztotožněno (Neuhaus / Aschach / Ottensheim?).
4. **045v** *vngültig* (o obilí toho roku) – CS „nebylo hojné“ + pozn. 2; možné i „bylo drahé / neprodejné“.
5. **044v** *so dasselbig Landt noch freund ist / einnemen* – CS „obsadit ji“; snad jen „vzít do své správy (zásobování)“.

## Podezřelá místa přepisu (de neměněno)
| Strana | Citace | Navrhované čtení |
|---|---|---|
| 042r | *aucht thůn*; *gefllig* | *auch*; *gefellig* (pozn. 1) |
| 043r | *nicht gerechnet vnd geordnet* | *mit gerechnet* (pozn. 1) |
| 044r | *Prouinatherr* | *Prouiantherr* (pozn. 1) |
| 045v | *die vor Prelaten*; *an der vnd desselben Fleckens*; *abwers*; *böse Zilen* | *von*; vypadlé slovo (*Lände*?); *abwerts*; *bloße*? |
| 046r | *greydt*; *gewich*; *damit kein durchauß abwechselung* | *getreydt*; *gewicht*; *ein* (pozn. 2) |
| 046v | *ein pfundt Brots* (28 000 mužů) | věcně 2 libry (pozn. 1) |
| 050r | *Kriegsstendigen* | *Kriegsverstendigen* |
| 050v | *gegen dem fein*; *geriegen*; *gegen den Freunden* | *Feind*; *gericht*?; *Feinden*? |
| 052r | *Büchen*; *lägeln*; *Wabenburg*; *ber Feldmarschalck* | *Büchsen*; *lägern*; *Wagenburg*; *der* |
| 052v | *ein sollicher Wagenmeister* (závěr kapitoly o mistru vozové hradby) | *Wagenburgmeister* (pozn. 1) |
| 053r | *die nach wachen* | *die nacht* |
| 057r | *Feldmarschack* | *Feldmarschalck* |
| 059r | *der vrsch* | *vrsach* |

## Chyby struktury
Žádné nalezeny (nadpisy 048r, 050r, 053r, 055r, 057r, 059r na úrovni 2 odpovídají kniha.yaml; `pokracovani` sedí).

## Návrhy do glosáře (needitováno)
| id | cs | de | kategorie | pozn |
|---|---|---|---|---|
| `plukovnik-jizdy` | plukovník jízdy | doplnit *Reuter Oberster*, *Oberster vber alle Reutter* | velitele | tvary z 048r (nadpis) a 048v, 048r b4; nyní se odkazuje jen na *Oberster* + *Reutter* zvlášť |
| `rucnice` | ručnice | přesunout *Rorn* z hesla `hlaven` (nebo dát do `bez_odkazu`) | zbrane | *Schützen mit Rorn* (050v) = střelci s ručnicemi; odkaz odstraněn |
| `clanek` | článek | *Artickel*, *Artickels* (ve smyslu odstavce řádu) | pravo | 053r, 057r – vyjmout z `artikulni-list`; nyní bez odkazu |
| `sik` | – | – | – | *Ordnung* ve smyslu „řád, pořadí“ (052r *in der Ordnung des wagenburgmeisters*) – zvážit `bez_odkazu` nebo poznámku o homonymu |
| `glejt` | – | – | – | *Gleidt* na 043v = ozbrojený doprovod transportu (ne průvodní list); bez odkazu |
| `stradiot` | stradiot | Stradioten | jednotky | lehký balkánský jezdec v benátských a císařských službách (054r) |
| `husar` | husar | Hussern | jednotky | uherský lehký jezdec (054r) |
| `soudni-misto` | – | – | – | *malstat* na 043v = místo srazu (ne soudní místo); bez odkazu |
