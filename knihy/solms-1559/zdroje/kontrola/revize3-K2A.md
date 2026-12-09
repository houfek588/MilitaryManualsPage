# 3. revize – Solms 1559, dávka K2A (titul-svazek, erb-solms, titul, titul-v, 001r–004v, tab-01, 006r–012v)

Podle `zdroje/ZADANI_REVIZE3.md`: jen proti přepisu `de` v YAML, bez skenů a OCR, `de` beze změny, struktura bloků beze změny.
Soused `013r` jen čten (návaznost 012v → 013r sedí). Stránka před `titul-svazek` neexistuje (první sken svazku).

Kontrola: `over_strany.py … --prisne` → **27 stran, 0 chyb, 0 varování**; `over_glosar_odkazy.py` → 0 nefunkčních odkazů.
Všechny strany mají `overeno_clovekem: false`, `stav: zkontrolovano` ponechán.

## Přehled změn po stranách

| strana | změna |
|---|---|
| titul-svazek | odkaz `{Rüstung}` (heslo *zbroj*) odstraněn – zde jde o vyzbrojení a válečné potřeby obecně („výzbroj“); doplněn `{Kriegsregierung}` (válečná správa); *herkomen* „podání“ → „obyčej“; pozn. 1 opravena: edice přináší První až **Devátou** knihu (ne Pátou). |
| titul | věta přestavěna podle `de`: *Bei Keyser Maximiliano zeiten … geordnet vnd gestellt* patří k sepsání, ne ke „zvyku z dob Maxmiliána“ → „…podle starého, zavedeného německého zvyku; za časů císaře Maxmiliána … jej uspořádali a sepsali pan Jörg z Frundsbergu …“; *hergebracht* „osvědčený“ → „zavedený“; jméno *Castel Alter* ponecháno v podobě tisku (dříve skloňováno „Castelem Altem“); doplněn `{Kriegßämpter}`. |
| 002r | *Policei* „veřejný pořádek“ → „veřejný řád“ (heslo `verejny-rad`), „veškerý řád a…“ → „veškeré uspořádání a…“; plynulost věty o neznalém veliteli. |
| 002v | duplicitní odkaz `{oberster Feldherr}` (totéž heslo jako `{Kriegsherrn}` výše) odstraněn; *Es sol auch der Kriegsherr sein Obersten … alle sein ämpter selbst besetzen lassen* – „nechat … obsadit všechny jeho úřady samého“ → „přenechat svému plukovníkovi…, aby všechny své úřady obsadil sám“. |
| 003v | odkaz `{hauffen}` u „převelikými houfy“ (= početná vojska, ne šik) odstraněn. |
| 004r | odkaz `{kundtschafft}` vedl na heslo *svědectví* – zde zpravodajství z rady protivníka → odstraněn; dvojí „Proto … Proto“ → „Dále je tedy popsán“; pozn. 1: *ein erinnert* není chyba, = *einen erinnert* („připomíná člověku“). |
| 006r | *billichen gebrauch* „spravedlivého“ → „náležitého“; účelová věta *Damit … gebracht werd* přeložena jako účel, ne výsledek. |
| 008r | **vynechávka**: *Es können auch die Musterherrn die/ die Knecht erst annemen* – chyběli „přehlídkoví komisaři“ („Také ti, kdo knechty…“ → „Také přehlídkoví komisaři, kteří knechty nejprve přijímají…“); *was billich ist* „slušný“ → „náležitý“; duplicitní `{sold}` odstraněn. |
| 008v | duplicitní `{geuierdte Ordenung}` (heslo šik už u `{Ordnung}`) odstraněn. |
| 009r | duplicitní `{Schlachtordenung}` (heslo šik už u `{hauffen}`) odstraněn. |
| 010r | *vnbillich* „nespravedlivý“ → „nepatřičný“ (2×). |
| 011r | *Policei* → „veřejný řád“. |
| 012r | *dann es wider Gott/ vnd jhm verächtlich ist* – „jemu k opovržení“ (dvojznačné, jako by šlo o Boha) → „jemu samému to přináší opovržení“; *billiche belonung* → „náležitou odměnu“ (2×); odkaz `{zeug}` (heslo *výzbroj a dělostřelectvo*) u *Barschen vnd schweren zeug* = těžká výstroj odstraněn. |
| 012v | duplicitní `{Kriegsleuten}` odstraněn; `{Räth}` (heslo *válečný rada*) u „jejich rady“ odstraněn (viz sporné místo 3); „naposled“ → „naposledy“ (jednotně s 006v, 011v). |

Beze změny (zkontrolováno): erb-solms, titul-v, tab-01, 001r, 001v, 003r, 004v, 006v, 007r, 007v, 009v, 010v, 011v.
Čísla v dávce (dvacet čtyři úřady, 1 měsíc, 2–5 žoldů, rok 1559) sedí.

## Rozhodnutá stará sporná místa (revize2-kniha2-A)

1. **008v *einen einen hauffen mustern lassen*** – ponecháno „aby jeden [muž] přehlížel celý houf, ledaže je to spolehlivá osoba“; navazuje na předchozí větu o přehlídkových komisařích. Pozn. 1 s alternativou ponechána.
4. **012r *die Gestrengen vnd Ehrnuesten*** – ponecháno „stateční a slovutní“ (česká dobová titulatura, pozn. 2).
5. **007v *Geleyt*** – ponecháno „glejt {Geleyt}, tedy bezpečný průvod“; heslo je *glejt / průvodní list* a „glejt“ ve významu průvodu je v dobové češtině běžný.
6. **003v/004r *Regiment, regierung*** – stav po 2. revizi vyhovuje (obecné „řízení, správa, velitelství“ bez odkazu, „pluk {Regiment}“ jen ve smyslu útvaru).

## Sporná místa k rozhodnutí

1. **008r** (přeneseno) *Ist aber der vor jhm durch vngerechtfertiget/ sihet er auch hinnach/ vnd schweiget auch still* –
   CS „Prošel-li však ten před ním bez prověření, jde i on za ním a [hejtman] opět mlčí.“ Podmět *er* a sloveso *sihet*
   (= *sieht*, „přihlíží“?) nejasné; alternativa: „…[hejtman] to dál sleduje a zase mlčí“.
2. **011v** (přeneseno) *so möcht durch dise vil personn … verhalten werden* – CS „bez těchto mnoha osob by mohly být … zamlčeny“
   (pozn. 1). Doslovné „skrze tyto mnohé osoby“ odporuje argumentaci; možná tisková chyba (*on/ohn dise vil personn*).
3. **012v** (nové) *vnd hör Ewer Römische Keyserliche Maiestat jre Räth auch darinnen* – *jre* může odkazovat na Veličenstvo
   („ať vyslechne i své rady“, tj. válečné rady, kteří píší toto dobré zdání) nebo na plukovníky a hejtmany („jejich rady“).
   Ponecháno „i jejich rady“ bez odkazu; při čtení „své rady {Räth}“ lze odkaz na heslo *válečný rada* vrátit.

## Podezřelá místa přepisu (`de` neměněno)

| strana | citace | návrh čtení |
|---|---|---|
| 008r | *sihet er auch hinnach* | snad *gehet er auch hinnach* („jde i on za ním“) – tak je přeloženo |
| 011v | *durch dise vil personn* | snad *on (ohn) dise vil personn* – přeloženo podle smyslu, pozn. 1 |
| 004v | *mit nicht leidlich* | *mit nichten leichtlich* („nikterak lehkomyslně“) – pozn. 1 |
| 008v | *einen einen hauffen* | zdvojení sazečem? – pozn. 1 |
| 010r | *vnd vnd erbarkeit* | zdvojené *vnd* – pozn. 1 |

## Chyby struktury

Nenalezeny.

## Návrhy do glosáře

| id | cs | de | kategorie | pozn. |
|---|---|---|---|---|
| `zpravodajstvi` (nové) | zpravodajství, zprávy o nepříteli | Kundtschafft, kundtschafft (ve smyslu zpráv) | služby / vojsko | dnes tvar *kundtschafft* vede na heslo *svědectví* (004r „gůte kundtschafft … auß des gegentheils Rath“), tvar *kundschafft* na *zvěd* – rozdělit podle smyslu. |
| `bubenik` (nové) | bubeník | Trummenschlager, Trommenschlager, Trummenschlaher | osoby / hudba | dnes vede na souhrnné heslo *hudba*; u parlamentářů (010r, 010v) jde o jednotlivou osobu jako u *trubač*. |
| `zbroj` (pozn.) | – | Rüstung | – | doplnit, že *Rüstung* též „výzbroj, válečné potřeby“ obecně (titul-svazek *Kriegsregierung vnd Rüstung*) – tam bez odkazu. |
| `zeug` (pozn.) | – | zeug | – | *schwerer zeug* u jízdy = těžká výstroj, ne dělostřelectvo (012r) – bez odkazu. |
| `valecne-urady` (de) | – | Kriegßämpter, Kriegsämpter | – | doplnit tvary s *ä* z titulu (odkaz dnes funguje přes normalizaci). |
| `majestat` (nové, opakuji z 2. revize) | Veličenstvo | Maiestat, May., Mai., Mat. | osoby | jednotné „Vaše/Jeho římské císařské Veličenstvo“. |
| `cena-proviantu` (opakuji z 2. revize) | stanovení ceny | Schatzung (der Prouiant), schetzen | žold / proviant | 007r; *schatzung* v 006r = předražování. |
