# Kontrola podle exempláře BNCF – dávka K05 (043r – 052v)

Snímky `obrazky/bncf-0094.jpg` – `bncf-0113.jpg`. Každou stranu jsem četl po pruzích zvětšených 2,9–3×, sporná místa ve výřezech zvětšených 5–14×. U nejistých míst jsem porovnal i náhled RAH (`raw/machiavelli-1521/rah/sken-NNNN.jpg`). Po pokynu koordinátora jsem všechny strany prošel ještě jednou a hledal slova, která tisk píše dohromady.

Validátory: `over_strany.py … --prisne` hlásí 20 stran, 0 chyb a 0 varování. `over_glosar_odkazy.py knihy/machiavelli-1521` hlásí OK (1344 odkazů, 0 nefunkčních). První běh spadl na nevalidním YAML 092v, což je strana jiné dávky. Při opakovaném běhu už byla opravená.

`stav` ani `overeno_*` jsem neměnil. Glosář, kniha.yaml ani SPORNA_MISTA.md jsem needitoval.

## 1. Opravy `de`

| strana | řádek | původně | nově | druh |
|---|---|---|---|---|
| 043r | 15 | ò ne erano cacciati | ò ne erano**,** cacciati | chyba přepisu (interpunkce) |
| 043r | 25 | Talmente | **Tal mente** | chyba přepisu (rozdělení podle tisku; RAH totéž) |
| 044r | 10 | gl'habbia | **glihabbia** | chyba přepisu (bez apostrofu, spojeno) |
| 044r | 12 | la importanza | **laimportanza** | spojení podle tisku |
| 044v | 2 | farà | **fara** | akcent (tisk bez akcentu) |
| 044v | 6 | .cl. huomini | **cl.** huomini | interpunkce: číslo na začátku řádku je bez úvodní tečky |
| 044v | 8 | .xv. capidieci | **xv.** capidieci | totéž |
| 044v | 19–20 | può; mostrerà | **puo**; **mostrera** | akcenty (tisk je nemá) |
| 044v | 25–26 | il quale fussi | **ilquale** fussi | spojení podle tisku (il-\|quale) |
| 045v | 19 | Adunque tocca | Adunque **e** tocca | chyba přepisu (vynechané zájmeno „e“; tisk „Adũq; e tocca“) |
| 045v | 15 | il costume | **ilcostume** | spojení podle tisku |
| 046r | 4 | perfettione | **perfectione** | chyba přepisu (ligatura ct) |
| 046r | 22 | gli altri armati | **glialtri** armati | spojení podle tisku |
| 046r | 25 | (il che occorreua | (**ilche** occorreua | spojení podle tisku |
| 046v | 4 | radità degli | **radita** degli | akcent (BNCF i RAH bez akcentu; o dva řádky níže tisk „radità“ má) |
| 046v | 20 | in questo modo | **i** questo modo | tisk „i que-\|sto“, vlnovka není znatelná (BNCF ani RAH) → doplněna pozn. 1 |
| 047r | 1, 2 | nel luogo (2×) | **nel'luogo** (2×) | podle tisku → doplněna pozn. 1 |
| 047r | 7 | la fila ultima | **lafila** ultima | spojení podle tisku |
| 047r | 8 | in modo che | **In** modo che | velké písmeno podle tisku |
| 047r | 10 | queste Phalange | **questa** Phalange | chyba přepisu → pozn. 1 |
| 047r | 19 | l'uno à fianchi | l'uno **a** fianchi | akcent |
| 047r | 26 | il terzo | **Il** terzo | velké písmeno podle tisku |
| 048r | 5, 7 | l'ufitio (2×) | **l'uficio** (2×) | chyba přepisu |
| 048v | 8 | in mezzo | in **mezo** | jedno z (jako jinde v knize) |
| 048v | 10 | unita, come | unita**.** come | interpunkce podle tisku |
| 048v | 11 | ui si mostrera | **uisimostrera** | spojení podle tisku |
| 048v | 25 | io ui ricordi | io **uiricordi** | spojení podle tisku |
| 049r | 3 | ui ricordai | **uiricordai** | spojení podle tisku |
| 049r | 7 | che le dieci | **chele** dieci | spojení podle tisku |
| 049r | 11 | .cxli. braccio di terreno | **cxli.** braccio | číslo na začátku řádku je bez úvodní tečky |
| 049r | 15 | di mezzo | di **mezo** | z |
| 049r | 30 | file a .vii. | file **.a.vii.** | interpunkce podle tisku |
| 049v | 1 | il lato | **illato** | spojení podle tisku |
| 049v | 6–7 | nel mezzo; l'ufitio | nel **mezo**; **l'uficio** | chyba přepisu |
| 049v | 12 | .ccccc. Et | **ccccc.** Et | číslo na začátku řádku |
| 049v | 29 | in mezzo del suono | in **mezo** | z |
| 050r | 25 | dal nimico | **d'al** nimico | apostrof podle tisku |
| 051r | 6 | gli altri soldati | **glialtri** soldati | spojení podle tisku |
| 051r | 17 | il luogo | **illuogo** | spojení podle tisku |
| 051v | 3 | l'ufitio suo | **l'uficio** suo | chyba přepisu |
| 051v | 8–9 | l'aduersario | **l'aduersasario** | tisková chyba (aduersa-\|sario, zdvojená slabika; RAH totéž) → pozn. 2 |
| 051v | 11 | i ueliti. Vedete | i ueliti**,** Vedete | interpunkce podle tisku |
| 051v | 20 | non si spicchino | non **sispicchino** | spojení podle tisku |
| 051v | 23 | gli hanno soccorsi | **glihanno** soccorsi | spojení podle tisku |
| 052r | 21 | se mi fusse | se **mifusse** | spojení podle tisku |
| 052r | 26 | ui nasce | **uinasce** | spojení podle tisku |
| 052v | 18 | ha bisogno, perch'ella | ha bisogno**;** perch'ella | interpunkce |
| 052v | 25 | ò dietro ad uno argine | **o** dietro | akcent |
| 052v | 28 | che si riducono | che **siriducono** | spojení podle tisku |

Rozdíly exemplářů (BNCF × RAH) jsem nenašel. Všude, kde šlo náhled RAH porovnat (043r „Tal mente“, 046v „radita“ a „i questo“, 050r „bastono“, 051v „aduersa-|sario“, 052v „percuotano“), mají oba exempláře stejnou sazbu. V BNCF je na 045v jméno autora v nadpisu přeškrtané inkoustem. Jde o cenzuru vlastníka exempláře a `de` ponechává jméno podle RAH.

**Spojování slov (pokyn koordinátora):** spojil jsem jen místa, kde je ve zvětšení zřetelně vidět, že mezera chybí. Kurzíva tisku sází slova velmi hustě a při rozlišení asi 450 px nejde u řady míst rozlišit úzkou mezeru od spojení (např. „unatesta“, „dellaprima“, „inmodo“, „lazuffa“, „tuttoil“, „nefusse“, „si possa / sipossa“, „lefile“ na 50 v). Tato místa zůstala rozdělená. Úplné sjednocení by chtělo snímky ve vyšším rozlišení.

## 2. Opravy `cs`

- **043r**: „protože se snadno vykoupí“ → „protože se snadno dostanou na svobodu“ (si liberano; o výkupném text nemluví).
- **046r**: „vydávají je jedinému náporu a jedinému vrtkavému štěstí“ → „odkazují je na jediný nápor a jediné štěstí“. Slovo „vrtkavému“ v originále nestojí.
- **049v**: doplněn odkaz „tergiduktora {tergiduttore}“ při prvním výskytu na straně.
- **050r**: „na pravém křídle“ → „na pravé straně“ (sopra'l destro canto). Termín „křídlo“ je v glosáři vyhrazen pro corno/ala.
- **052r**: „na pravém křídle … na levém“ → „na pravé straně … na levé“ (dal destro canto). Důvod je stejný.
- Opravy v `de` smysl nemění, s výjimkou 047r „questa Phalange“ (překlad „tyto falangy“ zůstává kvůli slovesu v množném čísle).

## 3. Poznámky

- **046v pozn. 1**: doplněno „faceuano i questo modo“ (= in questo modo; vlnovka není znatelná).
- **047r pozn. 1**: přepsána. Tisk má „questa Phalange“ (zájmeno v jednotném čísle, sloveso v množném) a Errata opravují „Phalange“ → „Falangi“ (ř. 11, ověřeno). Doplněno dvojí „nel'luogo“.
- **051v pozn. 2**: doplněno „l'aduersa-|sario“ (zdvojená slabika, v Errata neopraveno).
- Poznámky odkazující na „náhled“ nebo „sken N“ se v dávce nevyskytují.
- Čísla řádků v Errata jsem ověřil, souhlasí: 043v ř. 35, 046v ř. 47, 047r ř. 11, 047v ř. 55, 048r ř. 16, 049r ř. 22 a ř. 30, 049v ř. 48, 051v ř. 47 (u Errat „lxvij“).

## 4. Zůstává nejisté

- **044r**, ř. 24 „utilissimi“: konec slova vypadá na BNCF i RAH jako „utilissimẽ“ (znaménko nad posledním písmenem). Gramaticky se čeká „utilissimi“, `de` jsem ponechal.
- **043v**, ř. 24 „& non con la uirtu loro“: za „con“ i za „loro“ jsou drobné značky podobné apostrofu („con' la“, „loro'.“). Nejspíš jde o skvrny, `de` beze změny.
- **045v**, ř. 4 „presuntuoso“: tisk má zkratku p̃/ꝓ, kterou při tomto rozlišení nejde odlišit. Ponecháno „presuntuoso“ (alternativa „prosuntuoso“).
- **049v**, ř. 6 „conestaboli ne metterei“: tisk má na začátku řádku snad „boline“ (spojené „conestaboline“). Ponecháno rozdělené.
- **049v**, ř. 21 a **046v** „metterei in / faceuano i“: na 46 v jsem „i“ přepsal podle tisku. Na 49 v („metterei ĩ quello“) vlnovku tuším, proto zůstává „in“.
- **050r**, ř. 17 „bastono“: tisk „baſt?no“ se čte jako „bastano“ nebo „bastono“ (BNCF i RAH). Ponecháno „bastono“.
- **050v**, ř. 12 „& quella ha anchora“: koncovka „quella/quello“ není jistá, ponecháno „quella“.
- **052v**, ř. 5–6 „percuotano“: tisk má zkratku „ꝑcuo-|tano“ (na BNCF spíš „pato“). Ponecháno „percuotano“.
- **052v**, ř. 25 „ritenga..“: za slovem jsou dvě tečky, patrně vada otisku. Ponechána jedna.
- Akcenty (à/a, ò/o) jsou na BNCF jen místy rozeznatelné. Měnil jsem je jen tam, kde je chybění akcentu zřetelné.

## 5. Návrhy

- **Glosář**: žádné nové heslo. Na 049v se jako `{tergiduttore}` odkazuje na existující heslo „tergiduktor“.
- **kniha.yaml / ZADANI**: doplnit zásadu pro čísla na začátku řádku, která tisk sází bez úvodní tečky („cl.“, „xv.“, „cxli.“, „ccccc.“). V dávce jsem je přepsal podle tisku. Jinde v knize se možná normalizovala na „.cl.“, takže by šlo o sjednocení.
- **SPORNA_MISTA.md**: doplnit k oddílu o přepisu, že spojování slov typu „uisimostrera“, „sispicchino“ nebo „mifusse“ (spojené příklonky se slovesem) se v dávce řídí tiskem. V knize jinak dosud nebylo použito, užívala se jen spojení se členem („illuogo“, „laquale“).
