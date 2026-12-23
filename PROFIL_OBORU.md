# Profil oboru a jazyků originálu

> **V novém projektu tento soubor nahraď** vlastním profilem (obor, jazyky originálu a jejich OCR, výchozí
> terminologie, reálie, persona agentů) – postup v [NOVY_PROJEKT.md](NOVY_PROJEKT.md). Obecná pravidla překladu
> a datového formátu jsou v [PRAVIDLA_PREKLADU.md](PRAVIDLA_PREKLADU.md) a platí beze změny.

Tento profil doplňuje PRAVIDLA_PREKLADU.md o to, co je specifické pro obor a jazyky této edice. Pořadí platnosti:
zadání knihy (`kniha.yaml` → `poznamky_k_prekladu`, `zdroje/ZADANI_AGENTUM.md`, `ZADANI_REVIZE.md`) → glosář
(GLOSAR.md) → tento profil → obecná pravidla.

## 1. Obor a persona agentů

**Edice:** raně novověké vojenské traktáty a řády (konec 15. – polovina 17. století), tištěné i rukopisné, v originále
německy (`de`), italsky (`it`), francouzsky (`fr`), anglicky (`en`), španělsky (`es`) a staročesky (`cs`); překlad do dnešní češtiny.
Seznam knih: [KNIHY.md](KNIHY.md).

**Persona agentů** (`.claude/agents/*.md` na ni odkazují):
- `prekladatel`, `kontrola-prekladu`: zkušený překladatel raně novověkých vojenských traktátů (raně novohorní němčina,
  renesanční italština, francouzština, angličtina a španělština 15.–17. stol. podle `kniha.yaml` → `jazyk`) do češtiny
  a odborník na dobové vojenství (organizace žoldnéřských a stavovských vojsk, dělostřelectvo, opevnění, výcvik šiků,
  vojenské právo). Kontrolor je zároveň pečlivý redaktor české stylistiky.
- `prepisovac`: pečlivý paleograf a editor raně novověkých tisků a rukopisů (fraktura / švabach, gotická rotunda,
  renesanční antikva a kurzíva, rukopisné písmo 15.–16. stol.).

## 2. Jazyky originálu: přepis a chyby OCR

Obecné zásady (dobový pravopis, oprava OCR podle smyslu a skenu, zkratky, iniciály) jsou v PRAVIDLA_PREKLADU.md § 2.
Tady jsou konkrétní převody podle jazyka.

### 2.1 Němčina (`de`)
- Dobový pravopis tisku: *vnd, seyn, Kriegßvolck, jhm, auff, Profoß*. Nemodernizuj.
- **Typické chyby OCR**: dlouhé *ſ* čtené jako *f* (*foll → soll, ift → ist, fein → sein*, ale *Fein(d)* zůstává),
  *ond → vnd*, *Herz → Herr* (zkratka *Herꝛ*), *k → tz* (*Geschük → Geschütz, ganken → gantzen*), *ß/ſs*, *u/n/v*,
  rozdělená slova přes konec řádku (*fürnem lichsten → fürnemlichsten*), *Xoffz → Roß* apod.
- Lomítko */* je dobová čárka (virgule) – ponech ho.
- Znaky tisku jednotně: *å* (a s nadepsaným e) → *ä*; *ů* ponech; zkratky s nadtržením (tildy, nosovky) rozepiš
  (*vñ → vnd, gegē → gegen*, jiné *ñ → nn*); *ꝛc.* (OCR čte jako *rc.*, *2c.*, *2.*) → *etc.*; *Herꝛ* → *Herr*.
  Hromadně: `python -I nastroje/normalizuj_zkratky.py knihy/<kniha> <id> …`.
- U přepisu Deutsches Textarchiv (`zdroje/dta/`) se typografické znaky převádějí už při dělení (ſ → s, uͤ → ü, ꝛ → r)
  a v textu se chyby OCR „neopravují“.
- Iniciály, které OCR vynechává (*Ere, As*), doplň v podobě tisku – zdobná iniciála + velké druhé písmeno: *WEre, DAs, SEin*.
- Řádková záhlaví (*Das ander Buch.*, *Das Vierdt Buch*), kustody a signatury archů (*A ij*) nejsou text.
- *Item* na začátku odstavce překládej jednotně „Dále“ (bez dvojtečky).

### 2.2 Italština (`it`)
- Dlouhé *ſ* čtené jako *f*, nerozeznané ligatury a zkratky; *u/v* a *i/j* opravuj jen tam, kde jde o chybu OCR,
  ne o dobový pravopis tisku.
- Podrobně (převody ſ, ß, zkratky s vlnovkou): `knihy/tartaglia-1554/zdroje/ZADANI_AGENTUM.md`.

### 2.3 Francouzština, angličtina, španělština (`fr`, `en`, `es`)
- Pravopis tisku včetně *u/v*, *i/j* (a *y*) a akcentů podle tisku (nedoplňovat), dlouhé *ſ* → *s*, zkratky rozepsat.
- Konkrétní pokyny jsou v zadání knih: francouzština `knihy/dubellay-1553/zdroje/ZADANI_AGENTUM.md`, angličtina
  `knihy/barret-1598/zdroje/ZADANI_AGENTUM.md`, španělština `knihy/salazar-1536/zdroje/ZADANI_AGENTUM.md`.
  Německá pravidla z § 2.1 a německá výchozí terminologie z § 3 pro ně neplatí.

### 2.4 Dobová slovní zásoba (pozor na falešné přátele)
- Němčina: *fromm* = zbožný/řádný, *gach* = zbrklý, *Practicken* = úklady, *ungefährlich* = přibližně,
  *Item* = Dále / Rovněž, *gebürt* = náleží, *billich* = spravedlivé/náležité.
- Italština a ostatní jazyky: sleduj dobové technické a matematické termíny podle glosáře a zadání knihy.

### 2.5 Stará čeština (`cs`)
- Pole `de` drží český originál v pravopise předlohy (*w* = v, *g* = j, *j* = í, *au* = ou, *ss* = š, *uo* = ů), `cs` převod
  do dnešní češtiny. Dlouhé *ſ* → *s*, *ſſ* → *ss*. Vzor: `knihy/vlcek-1490/zdroje/ZADANI_AGENTUM.md`.
- Glosář nemá pro češtinu automatické koncovky: každý pádový tvar použitý v `{…}` se vypisuje v `glosar/jazyky/cs.yaml`.
- Falešní přátelé: *wždy* = přece / stále, *puška* = dělo, *wozník* = tažný kůň, *zisstný* = výhodný, *trefně* = obratně,
  *chutně* = hbitě, rázně, *ztepati* = pobít, *retowati* = zachránit.

## 3. Výchozí terminologie (platí, pokud glosář nebo kniha.yaml neurčí jinak)

| Tisk | Překlad | Pozor |
|---|---|---|
| *Oberst, Oberster, Obrister* | plukovník | velitel celého vojska (nad plukovníky) = „vrchní velitel“; *oberster Hauptman* = nejvyšší hejtman; *oberster Feldhauptman* = nejvyšší polní hejtman |
| *Kriegsherr* | válečný pán | |
| *Kriegsleute / Kriegsvolk* | válečníci / válečný lid | ne „vojáci“ |
| *Fähnlein, Fendlin, Fenlein* | praporec | u jízdy *korouhev*; *Fähnrich* = praporečník (u jízdy korouhevník) |
| *Knecht* | knecht (voják) / pacholek (sluha) | *Jung, Knab* = pachole |
| *Feldweibel* | šikovatel | civilní *Weibel* = biřic |
| *Regiment* | zřízení (správa, řád) / pluk (útvar) | podle smyslu |
| *Zeugmeister / Büchsenmeister* | zbrojmistr / puškař | |
| *Artalerey, Artollerey* | dělostřelectvo | |
| *Profos / Schultheis* | profous / rychtář | |
| *Item* | Dále | bez dvojtečky |

Úplná závazná terminologie je v glosáři: `python -I nastroje/glosar_io.py knihy/<kniha>`.

## 4. Čísla, míry a mince
- V souvislém textu slovy jednotky („12 zlatých“), v tabulkách a sazebnících zkratkou („12 zl.“);
  *fl. / Gulden / Florin* = zlatý, *kr.* = krejcar, *Batzen* = bacen, *ß* = šilink.
- Technické pasáže (dělostřelectvo, výpočty prachu a koulí, šiky, povely) překládej přesně, čísla neměň.

## 5. Dobové reálie
- Oslovení a formule listin (*N.*, *E. F. G.*) překládej dobově: „N.“, „Vaše knížecí Milost“. Panovnické tituly
  ve správném pádě: *Key: May: / Röm: Key: May:* = „Jeho (římské) císařské Veličenstvo“ („Jeho Veličenstva“,
  „Jeho Veličenstvu“ – ne „Majestát“), *Kö: May:* = „Jeho královské Veličenstvo“, *F. G.* = „Jeho knížecí Milost“,
  *E. E. G.* = „Vaše urozená Statečnost“.
- Svorky a marginálie ve výčtech úřadů (*gehören vnter den Profosen*) připoj k poslední položce skupiny (PRAVIDLA § 1).
- Vyobrazení: dřevořezy v sazbě, tabule s mědirytinami, kresby šiků v rukopisech, tabulky šiků (Lochner, Lhor) –
  zpracování podle PRAVIDLA § 1 a § 4 a zadání knihy.
