# 3. revize – Solms 1559, dávka K3C (`3-027v`–`3-041r`, 28 stran)

Strany: `3-027v 3-028r 3-028v 3-029r 3-029v 3-030r 3-030v 3-031r 3-031v 3-032r 3-032v 3-033r 3-033v 3-034r 3-034v 3-035r 3-035v 3-036r 3-036v 3-037r 3-037v 3-038r 3-038v 3-039r 3-039v 3-040r 3-040v 3-041r`.
Sousedy `3-027r` a `3-041v` jsem jen četl; návaznost vět sedí: „zdlouhavě, | a navíc lze…“ a 3-041r končí uzavřeným receptem.
Pracoval jsem jen s `de` v YAML (bez skenů a OCR). `de`, struktura, `stav` ani `overeno_clovekem` se neměnily (žádná strana dávky nemá `overeno_clovekem: true`).

Kontroly:
- `over_strany.py … --prisne`: 28 stran, 0 chyb, 4 varování (3-027v, 3-034v, 3-037r, 3-038v). Všechna čtyři jsou planý poplach na autentickém *fein*.
- `over_glosar_odkazy.py`: 0 nefunkčních odkazů.

## Přehled změn po stranách

Souhrnně: odstraněno 28 duplicitních nebo homonymních odkazů, doplněno 35 chybějících odkazů. Z poznámek jsem zrušil nebo zkrátil ty, které se týkaly jen chyb BSB OCR, protože čtenáři nic neříkají.

| Strana | Změny |
|---|---|
| `3-027v` | *allweg* doplněno („vždy“). Dvojitý zápor „Nikdy přitom nemůže selhat, že by … nezpůsobily“ → „A nikdy se nestane, aby ty dvě rány nepořídily víc“. Rozpadlá vazba „jak veliké náklady … lze ušetřit, odvrátit a předejít jim“ přepsána. *daneben* „Dále“ → „Vedle toho [musí uvážit]“ (*Dále* zůstává jen pro *Item*). *nit volgen* „nestačí“ → „nestačí [vojsku] následovat“. *anzeigend* → „Poukazují také na to…“. Odkazy: pryč duplicitní `{stuck}` (čeština „kus“ ≠ heslo dělo) a `{geschütz}`, doplněn `{grossen geschütz}` → těžká děla. |
| `3-028r` | *das verschinen 42. jars* „minulého roku [15]42“ → „v roce [15]42“ (tisk 1559, „minulého roku“ by mátlo). Odstraněn `{handtgeschütz}`: heslo dělo, zde jde o ruční palné zbraně. Odstraněn duplicitní `{Falconetlin}`. Doplněn `{scheiben}` → kotouč. Redundantní „kdy jsou levné a za nízkou cenu“ → „kdy se dají pořídit levně“. |
| `3-028v` | `{geschütz}` u „dělostřelectva“ → „znamenitých děl {geschütz}“, aby čeština odpovídala heslu. Odstraněny duplicity `{halb Falconetlein}` a `{Zugpferdt}`. |
| `3-029r` | Odstraněny `{Toppelhacken}` (duplicita), `{stürm}` (heslo útok, zde jde o útočný vůz) a `{stück}` (duplicita). Opraveno „dělostřelectva {Geschütz}“ → „všech děl“. *die Herrn es die leng zu schiessen nit vermögen* → „páni nebudou mít prostředky z nich dlouho střílet“. Doplněny `{Summa summarum}` a `{grossen Geschütz}` → těžká děla. Pozn. 1 zkrácena (vypadla zmínka o OCR *Hermes*). |
| `3-029v` | „takový těžký kus {stück}“ → „takové těžké dělo {stück}“. Doplněny `{Flecken}` a `{Festung}`. |
| `3-030r` | Odstraněn `{hauff}` (heslo šik, zde „houf lidí“) a `{stuck}` (heslo dělo, čeština „kus“; odkaz zůstal u `{Büchsen}`). *zum sturm lauffen* „běžet k útoku“ → „běžet odrážet útok“. *ist wol ein rede* „To se snadno řekne“ → „Na tom něco je“. Opraven tvar „ve vší pořádku“ → „se vším náležitým pořádkem“. **Zrušeny pozn. 1 a 2**: popisovaly jen chybná čtení BSB OCR. |
| `3-030v` | Odstraněn `{Zeug}` (zde střelivo, ne heslo výzbroj/dělostřelectvo). Odstraněny duplicity `{Wagenbürg geschütz}` a `{Büchsen}`. Místo nich doplněny `{Wagenbürg}`, `{Flecken}` a `{schrit}`. *das nit zu wehrn wer* „že se tomu nedá ubránit“ → „že se požáru už nedá zabránit“. |
| `3-031r` | Odstraněny duplicity `{geschütz}` a `{stück}`. Doplněn `{bogenschoß}` → obloukový výstřel. |
| `3-031v` | **Zrušena pozn. 2** (jen chyby OCR *mit angehen*, *in der til*); poznámky přečíslovány. |
| `3-032r` | Odstraněny `{schlagenden Kugeln}` (duplicita koule), `{Möser}` (duplicita; poznámka o překlepu zůstává), `{Feurwerffen}` (heslo ohňostroj, čeština „vrhání ohně“) a `{Rüstung}` (heslo zbroj, zde výzbroj/potřeby). Doplněn `{Flecken}`. |
| `3-032v` | Doplněny `{Flecken}` a `{außfallen}` → výpad. |
| `3-033r` | Odstraněn `{Büchsen}` (zde „hlaveň“, heslo dělo) a duplicitní `{schlagende Kugeln}`. |
| `3-033v` | Odstraněn `{Rüstung}` (heslo zbroj). |
| `3-034r` | Odstraněn `{Feurzeugs}`: heslo ohňostroj, čeština „zápalná hmota“ (viz návrhy do glosáře). |
| `3-034v` | *auff die Büchs oder loch des Mörsers* „na ústí děla {Büchs} čili moždíře“ → „na vývrt čili ústí moždíře“ (*Büchs* zde = vývrt/hlaveň). Odkaz `{Büchs}` odstraněn. Doplněn `{finger}`. |
| `3-035r` | *für die schnallen* „zatluč na rány“ → „zatluč kvůli ráně“. Pozn. 1 upravena. |
| `3-035v` | „Když však chtějí dělat koule“ → „Když se však mají dělat koule“ (neosobní *so mann … wil*). Doplněny `{Flecken}` a `{finger}`. |
| `3-036r` | *der kugeln gleich* „stejně silné jako koule“ → „stejně tlusté“. Doplněn `{finger}`. |
| `3-036v` | Doplněn `{Bech}` → smůla. |
| `3-037r` | Odstraněn `{Rüstung}` v nadpisu. Doplněny `{Schwefel}`, `{gräben}` a `{lücken}`. |
| `3-037v` | Odstraněn `{gedäfft}`: stál u slova „smůle“, heslo je zápalná lázeň. Doplněn `{finger}`. |
| `3-038r` | Doplněny `{Fingers}`, `{Schwefel}` a `{Bech}`. |
| `3-038v` | Doplněny `{spannen}` → píď, `{Fingers}` a `{daumen}` → palec. „aby ti byla vyhovující“ → „aby ti vyhovovala“. |
| `3-039r` | *Schůler künst* „žákovské hříčky“ → „školské kousky“ (jednotně s 3-033v). *zum grossen werck nichts acht* „si jich mnoho nevážím“ → „je nemám za nic“. |
| `3-039v` | Doplněny `{Schwefel}` a `{Zelten}` → stan. Z pozn. 5 odstraněn zbloudilý apostrof. |
| `3-040r` | Doplněn `{Schwefel}`. |
| `3-040v` | Odstraněn duplicitní `{Salpeter}`. Doplněny `{Schwefel}`, `{Bech}` a `{koln}`. *gleich zusamen* „stejně“ → „stejnoměrně“. |
| `3-041r` | Doplněn `{Schwefel}`. Pozn. 2 a 3 zkráceny (vypadly zmínky o OCR *vorn* / „arabské 11“). Pozn. 4 přeformulována. |

## Rozhodnutá stará sporná místa
1. **3-028r *thůn die 72. Züg*** (revize2-kniha3-C č. 1): v textu zůstává 72 podle tisku, správné číslo 26 je v pozn. 3. To odpovídá zadání: chybu tisku nechat, opravu dát do poznámky.
2. **3-029r *mit einem geringen kosten / mit dem grossen Geschütz*** (č. 6): ponechán doslovný překlad „s těžkými děly“ s poznámkou o dvojím výkladu. Poznámku jsem zkrátil.
3. **3-030r *zurichten daruorn*** (č. 4): ponecháno „předem“. Výklad „připravit předem, aby se pak u města jen odpřáhlo“ dává smysl celé větě.
4. **3-037r *hirten teil*** (č. 2) a ***stecklin*** (č. 3): ponecháno „čtvrtým dílem“ a „váček“, obojí s poznámkou.

## Sporná místa k rozhodnutí
1. **3-037r** *mit außwendigen zwingen oder durchgehenden beschloßnen scheiben* – CS „svorkami nebo průchozími uzavřenými deskami“. Technický smysl je nejistý; nejspíš jde o průchozí sevřené příčné desky nebo kotouče se svorníky. Přeneseno z revize2-kniha3-C č. 5.
2. **3-041r** *auß der Materien mach ein Tůch* – CS „zhotov sukno“. Smyslem by spíš sedělo „koláč“ (*Kuchen*) nebo „potři tím plátno“. Bez skenu nelze rozhodnout, ponecháno. Přeneseno z revize2-kniha3-D č. 3.
3. **3-041r** *öle vnd Eyer 15.* – CS „olej a 15 vajec“. Podle stavby řádku (číslo vždy za látkou) může jít i o „olej a vejce 15 [dílů]“. Ponecháno. Přeneseno z revize2-kniha3-D č. 4.
4. **3-028v** *derhalben daß die hacken fürderlich darauff gelegt oder daruon genommen werden* – CS „protože se hákovnice mohou pohotově položit…“. Lze číst i účelově („aby se mohly…“). Ponecháno.
5. **3-028r** *So wil ich nun die 18. Büchsen / Wagen … anschlagen* – CS „18 dělových vozů“. Virgule může oddělovat „18 děl [a] vozů“. Ponecháno.
6. **3-034r** *derselbig sol von disem satz oder die leng sein* – CS „toto složení čili poměr“. Viz podezřelá místa níže.

## Podezřelá místa přepisu (`de` neměněno)
- **3-034r** *von disem satz oder die leng* – smysl „poměr“ vyžaduje spíš *die meng* (množství); *leng* může být chyba tisku nebo přepisu.
- **3-030v** *ob die sollen mit schiessen auß Cartaunen / steinen Büchsen vnd gebrant werden* – vypadlé sloveso (na stránce je pozn. 1).
- **3-031v** *das die mörser sol gebraucht werden* (nadpis) – shoda singuláru s plurálem; asi tisk.
- **3-033r** *vnd so er die menge dasselbig wider gefült* – patrně vypadlé *hat*; výklad je v pozn. 1.
- **3-037r** *zwirnsfadem* (za *-faden*), **3-038r** *strohlams*, **3-040r** *nimpts*, **3-040v** *bedarffts*, **3-041r** *verbernt* – přesmyčky, které jsou okomentovány v poznámkách. Přeloženo podle smyslu.

## Chyby struktury
- **3-037r** nadpis *Volgt ein ander Rüstung von Feurwerck / zu einem Surm gehörig.* má `uroven: 2`. Podle revize2-kniha3-C č. 7 je v tisku sázen jako podnadpisy, takže by měl mít spíš `uroven: 3`. Neměněno, k rozhodnutí.
- Jiné chyby (`pokracovani`, párování) jsem nezjistil.

## Návrhy do glosáře
| id | cs | de | kategorie | pozn |
|---|---|---|---|---|
| zapalna-hmota (nové) | zápalná hmota | Feurzeug, Feurzeugs, brenzeug, fülzeug | delostrelectvo | Pyrotechnická náplň ohnivých koulí, šípů a trubiček. Tvar *Feurzeugs* přesunout z hesla `ohnostroj`, kde se čeština („zápalná hmota“) nekryje s heslem. |
| tristiva-koule (nové, opakovaný návrh) | tříštivá / třaskavá koule | springende kugeln, schlagende Kugeln | delostrelectvo | Dutá koule plněná prachem, vybuchne po dopadu (3-031v–3-036r). Dnes vede na obecné `koule`. |
| zapalovaci-trubicka (opakovaný návrh) | zápalná trubička | Rör, Rörn, Rörlin, plechenrörn | delostrelectvo | Dnes tvary *Rör/Rörn* vedou na `hlaven`, což je v pyrotechnických pasážích 3. knihy homonymum. Doporučuji dát `hlaven` do `bez_odkazu` pro knihu, nebo přidat knižní heslo. |
| delovy-kladkostroj (doplnit de) | dělostřelecký kladkostroj | Züg, züg | delostrelectvo | *züg* dnes vede na `tazeni` (3-028r, 3-029r); proto bez odkazu. |
| soudek / sud | sud | Tonnen, Donnen | — | *Tonnen* vede na `soudek`, v textu je „sud“ (3-033r, 3-037v; *fäßlein* = soudek). Upravit cs hesla nebo přidat heslo „sud“. |
| dělo – hledat | (doplnit tvar) | – | – | Přidat do `hledat` hesla `delo` tvar „kus“ (*Stück* = kus), aby šlo odkazovat i u českého „kus“. |
| homonyma | – | Eysen/Eisen → `okovy`, Rüstung → `zbroj`, hauff → `sik`, Stein → `kamenna-koule` | – | V technických pasážích 3. knihy znamenají materiál, výbavu, dav a kámen; odkazy jsem proto nedoplňoval. |
| Marcus Graecus (osoba) | Marek Řek | Marco Greco | osoby | Legendární autor *Liber ignium* (3-039r); do rejstříku osob. |
| Vergilius (osoba) | Vergilius | Vergilius | osoby | Ve středověké tradici čaroděj a vynálezce zbraní (3-040r). |
