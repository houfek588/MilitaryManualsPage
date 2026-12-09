# 3. revize – Solms 1559, dávka K9A (9-erb-solms – 9-010r)

Podle `zdroje/ZADANI_REVIZE3.md`: jen proti přepisu `de` v YAML, bez skenů a OCR. `de` ani struktura bloků se neměnily.
Na sporná místa jsem použil i francouzskou předlohu (`knihy/cleve-1558/strany`, Filip Klevský, Paříž 1558); odkazy na stránky jsou ve stejném tvaru jako v dosavadních poznámkách.
Sousední strany `8-014v` a `9-010v` jsem jen četl. Návaznost sedí: 8-014v končí „Konec osmé knihy.“ a věta z 9-010r pokračuje na 9-010v slovy „Nemá | také dělat poplach“.
Kontrola: `over_strany.py … --prisne` vyšla na **21 stranách s 0 chybami a 1 varováním**. Varování se týká 9-002v (*fein ordenlich*) a je falešně pozitivní; tisk má skutečně *fein*, viz 2. revize. `over_glosar_odkazy.py` hlásí 0 nefunkčních odkazů.
Všechny strany mají dál `overeno_clovekem: false` a `stav: zkontrolovano`. Konce řádků CRLF jsem zachoval.

## Přehled změn po stranách

| strana | změna |
|---|---|
| 9-001r | *Freundschafften* (příbuzenstvo) „přátel“ → „příbuzných“. |
| 9-001v | „Proto nechávám tohoto … knížete, aby to … sám vznešeně připomenul“ → „Proto rád přenechávám tomuto … knížeti, aby to … sám důrazně připomněl“ (*hohe erinderung thůn*). |
| 9-003r | *ewer freundtschafft* „své přátele“ → „své příbuzné“. *Leutenant* (zástupce panovníka) „poručík {Leutenant}“ → „místodržitel“ (3×, odkaz odstraněn), pozn. 1 doplněna. *nicht vbel darzů rathen*: „neporadí špatně“ → „bude bezpochyby radit opatrně“. Pozn. 2 přepsána podle FR (str. 6: *craindra bien à en dire son opinion*). Slovosled „musíte také vést tak“. |
| 9-004v | Pády ve výčtu: „obsadil úřady …, válečným lidem, děly“ → „opatřil úřady …“. Doplněn odkaz `{Rüstung}` (výzbroj, nové heslo `vyzbroj`). *gesatz vnd bott vber das leben* „i nad životem“ → „i na hrdlo“. Dvojznačné „Nepíšu to proto, že bych věděl“ → „Nepíšu to jako ten, kdo by věděl“. „poručíkovi {Leutenant}“ → „místodržiteli“. Pozn. 1 doplněna o FR (str. 10: *sans le laisser par amytié …*). |
| 9-005r | *das drit theil des Hauptmans des hauffens* „Třetina houfu vrchního hejtmana“ → „Třetina [hlavního] houfu“, pozn. 2 přepsána (FR str. 13 *tiers de vostre armée*). *dann da der Herr … personlich nit ist*: „kromě případů, kdy je osobně přítomen pán…“ → „totiž tam, kde není osobně přítomen pán … ani místodržitel“. „Poručík {Leutenant}“ jako profousův zástupce zůstal. |
| 9-005v | *Auch soll er* „Dále má“ → „Také má“ (aby se nepletlo s *Item*). „poručíkovi {Leutenant}“ → „místodržiteli“ (2×). |
| 9-006r | „poručík {Leutenant}“ → „místodržitel“. |
| 9-006v | „na pochodu {Zug}“ → „na tažení {Zug}“ (heslo *tažení*). |
| 9-008r | Pozn. 1 doplněna o FR (str. 27: *seize ou vingt cheuaucheurs*). |
| 9-008v | „tři nebo čtyři statečné muže“ → „zdatné“ a nová pozn. 2 (FR str. 29–30 *trois ou quatre hommes entendus*). Původní „Puškaři {Buchsenmeister} a knechti maršálkova profousa“ → „Pacholci puškaře {Buchsenmeister} a maršálkova profousa {Prouosen}“, protože jde o genitivní čtení *des Büchsenmeisters vnd Prouosen … Knecht*, které potvrzuje FR (*les gents du maistre de l'artillerie, & du preuost*). Pozn. 1 o vlečení píky nahrazena výkladem podle FR (str. 29 *le fer enuers leurs ennemis*), protože dosavadní výklad („ustupuje pozpátku“) text nepodporoval. |
| 9-009v | Oslovení sjednoceno do jednotného čísla jako v celé dávce („byste si měl“, „Sám máte“, „nejste-li sám přítomen“). „poručíka {Leuttenant}“ → „místodržitele“. Pozn. 1 doplněna o FR (str. 32). Formát pozn. 1 změněn na blok `|-`. |
| 9-010r | Oslovení sjednoceno do jednotného čísla (4×, a to i na začátku strany: „měl čerstvé koně“). *wann jr das felt besichtigt* „zatímco prohlížíte pole“ → „když jste prohlédl pole“ (vynechané pomocné sloveso, FR *apres auoir veu*). *Schützmeister* „mistr střelby“ → „puškař“ s novou pozn. 1 (je to týž úředník jako *Büchsenmeister*, srov. 9-007r). „Hlavní voj {gewaltig hauff}“ → „Hlavní houf“ (shoda s 9-008v). Poznámky přečíslovány. |

Beze změny (zkontrolováno): 9-erb-solms, 9-titul, 9-002r, 9-002v, 9-003v, 9-004r, 9-007r, 9-007v, 9-009r.
Čísla jsem ověřil: 24 hodin, desátý fenik, 8–10 dostřelů z kuše, 16–20 jezdců, 500/6 000, 500/10 000, 1 000/10 000, 100 + 100, 40–50 koní, 5–6 falkonetů, pátý či šestý díl jízdy, 20–30 lehkých koní. Vše sedí s `de`.
*Rüstung* (rozhodnutí 2026-12-09) se v dávce vyskytuje jen na 9-004v a už tam stála „výzbroj“; doplnil jsem jen odkaz.

## Rozhodnutá stará sporná místa (revize2-kniha9-A, SPORNA_MISTA)

1. **„Tři nebo čtyři muže“ (9-008v, snad vypadlo *hundert*)**: rozhodnuto, že nevypadlo. FR má *trois ou quatre hommes entendus, qui facent mener vostre carroy*: jde o několik zkušených mužů, kteří řídí vozy. Ponecháno, „zdatné“, nová poznámka.
2. **9-003r *nicht vbel darzů rathen***: přeloženo „bude radit opatrně“ podle smyslu, který potvrzuje FR. Doslovné znění je v poznámce.
3. **9-004v *weder gab noch zeit***: doslovný překlad ponechán. Poznámka doplněna o FR (*par amytié, ne pour homme qui vous en parle*), německé znění je zřejmě zkomolené.
4. **9-005r *das drit theil des Hauptmans des hauffens***: přeloženo „třetina [hlavního] houfu“ (FR *tiers de vostre armée*). *Trabenten / Sold* (pozn. 4) ponechána, výklad podle FR už v ní je.
5. ***Leutenant* jako zástupce knížete**: v Deváté knize je už „místodržitel“ na 9-009r, 9-011r a 9-030v. Kvůli jednotnosti jsem ho použil i na 9-003r, 9-004v, 9-005r, 9-005v, 9-006r a 9-009v, bez odkazu `{}`. Zástupce profousa na 9-005r zůstává „poručík {Leutenant}“.
6. **Oberst = „vrchní velitel“ (9-004v, 9-005v, 9-007v)**: ponecháno podle výjimky. Odkaz `{Oberst/Oberster}` vede na heslo *plukovník*, jehož poznámka výjimku pro Devátou knihu výslovně uvádí, a proto zůstal.

## Sporná místa k rozhodnutí

1. **Místodržitel místo poručíka (viz výše, bod 5)** – terminologická změna proti glosáři (*Leutenant* = poručík). Navazuje na zapracované opravy podle FR. Pokud ji autor nechce, stačí vrátit „poručík {Leutenant}“ na 6 stranách dávky. Další výskyty mimo dávku jsem neměnil.
2. **9-006v *der oberst Büchsenmeister* „nejvyšší puškař“** – podle FR *maistre de l'artillerie* jde spíš o zbrojmistra (velitele dělostřelectva). Ponecháno podle `de`. Lze zvážit poznámku nebo „nejvyšší zbrojmistr“.
3. **9-007r pozn. 3 *auff die beut*** – výklad „na výzvědy a k případnému výpadu“ je domněnka. FR o kořisti nemluví (*cesdicts gents ainsi enuoyez*). Ponecháno.
4. **9-005v *Teller, Trinckgeschirr*** (FR *tranchis & barrieres*) a **9-005v *des quartirmeisters Prouoß*** (FR *preuost des mareschaulx*) – překlad podle `de`, výklad je v poznámkách. Beze změny.
5. **9-001v pozn. 1 (*wie er desselbigen gnůgsam außfürung zum ersten thůt*)** – výklad ponechán.

## Podezřelá místa přepisu (`de` neměněno)

| strana | citace | navrhované čtení |
|---|---|---|
| 9-002r | *Graue von Marcle* | *Marck* (tisková chyba, má poznámku) |
| 9-002v | *Tresonier* | *Tresorier* (tisková chyba, má poznámku) |
| 9-003r | *möche ym* | *möcht jm* (poznámka) |
| 9-004v | *Feldauptman* | *Feldhauptman* (poznámka) |
| 9-005r | *des Hauptmans des hauffens* | *des Haupthauffens* (poznámka) |
| 9-006r | *ein beschlossens Landt* | snad *Leger* (poznámka) |
| 9-006v | *Cliuier von der Marck* | *Oliuier* (poznámka) |
| 9-007v | *Schlachtordmung*, *Vnb* | *Schlachtordnung*, *Vnd* (poznámka) |
| 9-008r | *etliche auff Wasser* | *auff Fässer* (poznámka) |
| 9-009r | *darpffer* | *dapffer* (poznámka) |
| 9-009v | *daß sie die Feinde zum ersten … nit angriffen werden* | vypadlo *nicht angreiffen* (poznámka) |
| 9-009v | *laß fliehen* | *laß fliegen* (poznámka) |

Vše jsou tiskové chyby, které už 2. revize ověřila ve skenu. Nic nového jsem nenašel.

## Chyby struktury

Žádné.

## Návrhy do glosáře (glosář needitován)

| id | cs | de | kategorie | pozn |
|---|---|---|---|---|
| hlavni-houf | hlavní houf | přesunout *gewaltig hauff* z hesla `sik` sem | jednotky | 9-010r; *gewaltigen hauffen* (9-008v) už vede sem |
| mistodrzitel | místodržitel | (bez tvarů; *Leutenant* zůstává u `porucik`) | velitele | nebo do `porucik` → pozn.: „V Deváté knize (Filip Klevský) zástupce knížete ve velení vojska = místodržitel (franc. *lieutenant général*)“ |
| puskar | – | doplnit pozn.: v Deváté knize *Büchsenmeister / Schützmeister* = franc. *maistre de l'artillerie* | delostrelectvo | 9-006v, 9-007r, 9-008v, 9-009v, 9-010r |
| rentmistr | rentmistr | Rentmeister | zold | správce panovníkových důchodů (9-002v, 9-003r); opakovaný návrh |
| valecny-knize | – | – | – | `{Kriegs Fürsten}` (9-001r) funguje, beze změny |
| lehka-jizda | – | doplnit *ring pferdtlin* | jednotky | 9-009v „lehký koník“ (jen jeden kůň, odkaz zatím nedán) |
