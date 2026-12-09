# Revize R04 – Albrecht, Kriegsordnung 1555, fol. 10 r – 18 v (skeny 65–82)

Všech 18 stran jsem prošel proti skenu (výřezy ×2, u sporných slov ×3–4). Mají `stav: zkontrolovano`, `overeno_clovekem: false`.
`over_strany.py --prisne`: 0 chyb, 1 varování. Varování se týká 014v, blok 3: závěrečný řádek „Ende der besatzung“ má v CS doplněk v závorce, je to v pořádku.
`over_glosar_odkazy.py`: ve stranách dávky nezůstal žádný nefunkční odkaz.

## Opravy přepisu `de`
| Strana | Oprava | Důvod |
|---|---|---|
| 011r, 011v, 013v, 015r, 015v, 016r, 017r | `hauptman / hauptleuth(en) / veldthauptman / vnderhauptleuthen` → **`heuptman / heuptleuth(en) / veldtheuptman / vnderheuptleuthen`** (celkem 16×) | Rukopis má všude zřetelně *heupt-* (e, ne uzavřené a; ověřeno zvětšením na skenech 68, 72, 75, 76). Podobu *heupt-* používají i ostatní dávky. |
| 012v | `einen tromen schlagen` → **`einen lermen schlagen`** | Na skenu je jasně *lermen* (stejné *l* jako *lerman* o řádek výš). Bubeník tedy „bubnuje poplach“, CS je upravena. |
| 012v | `im feldt` → `im felt` | podle rukopisu |
| 012r | `das ienig` → `das Ienig` | velké J v rukopisu |
| 011r, 014v | `poswicht / boswicht` → `pöswicht / böswicht` | nad o je přehláska |
| 013v | `sturmglock` → `Sturmglock` | velké S v rukopisu |
| 016r | druhý výskyt `malafiz` → `malafitz` | Rukopis tu píše *malafitz*. Na začátku odstavce 4 zůstává *malafiz*. |
| 016v | `Das solchs` → `Das solches` | podle rukopisu |
| 017v | `Wie wol die arclarey` → `Wiewol …` | psáno dohromady |

Zbytek přepisu (všechna čísla a částky na 018r–018v, iniciály, hranice stran) jsem ověřil a odpovídá skenu.

## Opravy překladu `cs` (výběr)
- **011v → 012r**: „zdanit výkupným“ (pro *schetzen*) se změnilo na „vyměřit výkupné / odhadnout“, např. „nemá nikdo nikoho … odhadnout výše než na třetinu jeho jmění“. Věta pokračuje přes hranici stran a navazuje plynule („nemá být týž nad tisíc zlatých | odhadnut“).
- **012v**: *anlauff / anleuffen* se nyní překládá „stopina“ (podle glosáře) místo „prachové stopy“. Pokřik doprovází „bubnovat poplach“ místo „udeřit na buben“, viz oprava čtení *lermen*.
- **013v**: *sunst soll der oberst das fendlein … nit nemen* – nejde o plukovníka, ale o nejvyššího hejtmana ze stejné věty, proto „nejvyšší [hejtman]“. Pasáž *so man in ordnung zeugt zu gan vnd stan* je nově „když se v šiku táhne nebo stojí“.
- **014v**: „není to ten nejmenší válečný kus“ se změnilo na „není to nejmenší z válečných umění“. *Regiment* ve významu vlády se nyní překládá „vláda“, ne „zřízení“.
- **010r**: Nejasné „[vhozené] zapálí“ je nyní „[obruče] zapálí [a vhodí na otýpky]“. Místo „rozbíhajícím se ohněm“ je „ohněm běžícím po prachové stopě“.
- **010v**: „jak tahá protivník“ → „podle protitahů nepřítele“.
- **012r**: „za šelmu“ → „za lotra“ (poznámka je zkrácená). „S dobrou radou se zajistit“ → „opatřit se dobrou radou“.
- **016r**: Zdvojené „herolda, jemuž se říká herold“ je nyní „herolda {Ernholt} neboli herolta“. „Hrdelní zločiny a jiné trestné věci“ → „hrdelní a jiné trestné věci“.
- **018v**: Poznámky k prutu a provazci jsou zkrácené. Údaj „chełmińská míra, 4,3 m“ jsem nahradil odkazem na údaj rukopisu [[069r]] (1 prut = 14 stop, 10 prutů = 1 provazec). Výpočty jsem přepočítal a všechny souhlasí (1697 zl., 13 576 zl., 1272 koní, 1920 koulí, 400 : 392 čtverečních prutů).

## Nadpisy
- 018r „Folgen die ersten acht geschlecht der mauerbrecherin“: úroveň **3 → 2**, souběžně s „Nun folget das feldtgeschutz vnd das neunte geschlecht“ (023v, úroveň 2). „Das erste geschlecht“ zůstává na úrovni 3, stejně jako „Volget das ander geschlecht“ (019r).
- Ostatní úrovně odpovídají zadání: 015r úroveň 1, kapitoly 010v, 011r, 013r, 017r, 018r úroveň 2.

## Vrácené / doplněné odkazy `{}`
Doplnil jsem asi 40 odkazů: schloss (hrad, 6 stran), arclarey (dělostřelectvo, 6 stran), Stadthalter, peuth (012v, 013r), articelbrieff, besazung, kriegsleuth (013r), Ritterschafft (015v, 016r), Veldt marschalch / veldt marschalch / feldtmarschalch, kriegs Reth / kriegsrethe, Veldtwundtarzt, schanzpauren, geschirmeister, zeugkschreibers, malafiz, vrtheil, Ernholt, Trumeter, veldtzugk, reysigen zeugk, mauerbrecherin, Scharffe metzen / scharffe metzen, handtlanger, Rutten, Sel, anleuffen, trumenschlager, sturm, heuptleuth(en), veldtheuptman.
Kvůli opravě čtení *heupt-* jsem změnil i stávající odkazy: {heuptman}, {oberst heuptman}, {heuptleuth}, {obersten Veldtheuptman}, {veldtheuptman}. Všechny fungují.
Odkaz {veldthauptleuthen} (013v) jsem odstranil: tvar *veldtheuptleuthen* glosář nezná (viz návrhy).
Bez odkazu zůstávají:
- *kriegsrecht* (válečný obyčej, nikoli soud),
- *knecht* jako pacholek (011v, 018v),
- *schafft* praporce (žerď),
- *gemein hauff* (obecný lid),
- *peuth* v 016r (*die handt peuth* = podává ruku, nikoli kořist),
- *doppelsöldt* a *welholz / Reiffen* (glosář je nezná).

## Sporná místa (k rozhodnutí)
1. **Ježek (010r, {Igel})**: Odkaz funguje, ale heslo „ježek“ v glosáři vysvětluje obrannou sestavu šiku s píkami. Tady jde o překážku v jámě či příkopu (prkno nebo trám s hroty). Poznámku 6 jsem proto ponechal. Návrh: do hesla doplnit druhý význam, nebo založit samostatné heslo (viz níže).
2. **Trumenschlager (012v)**: Odkaz vede na heslo „buben“, kam tvar patří podle glosáře. Pro osobu by bylo vhodnější heslo „bubeník“ (návrh níže).
3. **„Plukovník posádky“ (013v, *Der oberst der besatzung*)**: Podle glosáře (*Obersten einer Besatzung* = plukovník) jsem ponechal „plukovník“. U velitele hradní posádky by bylo přirozenější „velitel posádky“; je třeba rozhodnout v celé knize.
4. **Regiment v 015v–017r**: Tři „Regiment“ (jízda, dělostřelectvo, pěchota) překládám jako „zřízení“ bez odkazu, v souladu s „stav a zřízení“. Jde o samostatné velitelské a správní složky vojska, nikoli o pluky. Alternativou je „velení“ či „správa“.
5. **016v blok 2**: Profousové dělí vozy s proviantem jen „do zřízení jízdy“ a „do zřízení dělostřelectva“, pěchota chybí. V rukopisu je text úplný (ověřeno), jde tedy patrně o opomenutí pisatele. Případnou poznámku nechávám na rozhodnutí.

## Nejistá čtení
- 013r nadpis **„proint [?]“**: Na skenu je zřetelně *proint* (snad zkomolené *privilegia*). Ponechávám „[?]“ a poznámku.
- 016r **„strauss [?] der Ritterschafft“**: Rukopis má zřetelně *strauss*. Podle 015v jde o profousa rytířstva, ponechávám „[?]“ a poznámku.
- 010r **„hengt sich“**: Rukopis lze číst i *heugt*. Zvolil jsem *hengt* (= hängt sich aneinander).
- 010r **„gestriffelten seilern“**: čtení odpovídá skenu, význam je nejistý (poznámka 3).
- 011v **„nit verdeidingen“**: čtení potvrzuji jako pravděpodobné.
- 015v **„erblich“**: Čtení potvrzuji, na skenu je *erblich*.
- 015r **„Veldtwundtarzt“**: Snad *Veldtwundtartzt*, písmeno t před z je nejasné. Ponechal jsem původní čtení.

## Hranice dávek
- 009v → 010r: 009v končí celým odstavcem, 010r začíná iniciálou S. V pořádku.
- 018v → 019r: 018v končí celým odstavcem, 019r začíná nadpisem „Volget das ander geschlecht“ (úroveň 3). V pořádku.
- Na cizí straně **019r (B05)** stojí v poznámce 7 „Seil (provaz)“. Podle závazného sjednocení má být „provazec“; stranu jsem needitoval.
- Cizí strana 019r má navíc v de „Handtlanger“ a „Basilisckus“ bez odkazu, odkazy lze doplnit při revizi R05.

## Návrhy do glosáře
| id | cs | tvary (de) | kategorie | pozn |
|---|---|---|---|---|
| polni-hejtman (doplnit tvar) | polní hejtman | veldtheuptleuthen, veldtheuptleuth | osoby | Tvar z 013v. Pozor: *veldtheuptman* je v knižním glosáři „nejvyšší polní hejtman“, *veldthauptleuthen* „polní hejtman“; je třeba sjednotit. |
| podrizeny-hejtman (doplnit tvar) | podřízený hejtman | vnder heuptleuth, vndern heuptleuthen | osoby | *vnderheuptleuthen* teď vede na „podhejtman“; je třeba sjednotit s „podřízený hejtman“. |
| dvojity-zold (doplnit tvar) | dvojitý žold | doppelsöldt | žold | 017v |
| stopina (doplnit tvar) | stopina | anlauff, anleuffen | dělostřelectvo | prachová stopa k náloži (012v, 010r) |
| bubenik (nové) | bubeník | trumenschlager, tromenschlager, Trommenschlager | osoby | Přesunout z hesel „buben“ a „hudba“. |
| jezek-prekazka (nové) nebo 2. význam hesla ježek | ježek (překážka) | Igel, igel | opevnění | prkno či trám s hroty v jámě nebo slepém příkopu (010r) |
| smolna-obruc (nové) | smolná obruč | Reiffen, Ring | zbraně (zápalné) | obruč ovinutá koudelí a hadry napuštěnými smůlou a sírou (010r; srov. smolný věnec, 009v *schwebel ring*) |
| otypka (nové) | otýpka | welholz, wellholz | opevnění | svazek klestí k zasypání příkopu (010r) |
| slepy-prikop (nové) | slepý příkop | blindt graben, blinden graben | opevnění | skrytý příkop za průlomem (010r) |

Osoby a místa pro rejstřík: v dávce nejsou žádná jména.
