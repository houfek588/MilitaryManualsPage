# Ryff 1558 – revize dávky B (012r–023v; skeny 235–258)

Všech 24 stran má `stav: zkontrolovano` a `overeno_clovekem: false`.
Kontroly:
- `python -I nastroje/over_strany.py knihy/ryff-1558 012r … 023v --prisne`: 0 chyb, 0 varování.
- `python -I nastroje/over_glosar_odkazy.py knihy/ryff-1558`: 0 nefunkčních odkazů.

Každou stranu jsem porovnal se skenem (1400 px).

**Přepis.** Přepis `de` odpovídá tisku a ani jednou nebylo nutné ho opravit. Sedí i hranice stran, slova rozdělená přes hranici stran jsou přesunuta správně:
- 013r/013v „ye-|der“
- 016r/016v „wer-|den“
- 016v/017r „Eucli-|dis)“
- 019r/019v „mi-|nuten“
- 020r/020v „entschei-|den“
- 022r/022v „leichtlich-|en“
- 022v/023r „erwei-|sen“
- 023v/024r „gera-|den“ (věta na 024r navazuje: „… dříve než výstřel z | přímé čáry přejde do oblouku“)

**Párování.** Bloky odpovídají tisku, párování jsem neměnil.

## Sjednocení terminologie (celá dávka)
Dávka B se proti dávkám A a C a proti `ZADANI_REVIZE.md` lišila v několika termínech. Sjednotil jsem je takto:

| tisk | dříve v B | nyní | důvod |
|---|---|---|---|
| *trib* (… *der von gewalt beschicht*) | násilný pohyb | hnaní (…, které se děje násilím); *gewaltiger trib* = násilné hnaní | ZADANI_REVIZE, glosář `hnani`, dávka A |
| *gleichlich schwer Corpus* | stejnorodě těžké těleso | rovnoměrně těžké těleso | ZADANI_REVIZE, glosář; v poznámce na 012r je uvedeno, že Tartagliův překlad má „stejnorodě“ |
| *lini* (geometrie) | přímka | čára; *gerade lini* = přímá čára; *in gerader lini* = po přímce (podle Tartaglii) | dávky A a C, Tartaglia: „čára směru“ |
| *richtung* (děla) | náměr | namíření | dávka C (024r–): namíření/směr |
| *auffrichtung* | zdvih | zdvižení | |
| *von gewalt* | silou | násilím | |
| *satzung* (samostatně) | ustanovení | předpoklad | ZADANI_REVIZE |
| *satzung oder supposition* (dvojice) | ustanovení čili předpoklad | beze změny | stejně jako dávka A na 010r |
| *Proportion* s `{}` | poměr | proporce; dál bez závorky „poměr“ | ZADANI_REVIZE |
| *Ladung* | nálož {ladung} | nálož bez `{}` | ZADANI_REVIZE |
| *fürhaben* | teze | záměr | jako 011v |

Nadpisy vět, definic, předpokladů a Corollarií mají nyní tečku na konci, stejně jako v dávce A.

**Odstraněné závorky `{…}`, které vedly na nesprávné heslo:**
- `{distantz}` / `{distantzen}` vede na heslo „odstup“ (rozestup v šiku). Odstraněno na 014r, 014v, 016r, 017r, 020v, 022v, 023r a 023v.
- `{perpendicular}` u slova olovnice vede na heslo „kolmice“. Odstraněno na 018v a 019r.

## Tabulka stran

| strana | věcné opravy a změny |
|---|---|
| 012r | terminologie; „hnáno přímo **nad** rovinou obzoru“ (dříve „podél“); poznámka 5 přepsána (paralela a terminologie s Tartagliem) |
| 012v | terminologie; „oder in die ronde zogen“ = „podle něhož se zakřivuje do kola“ (dříve nepřesně „do jehož kruhu se doplní“); *natürlich trib* = přirozené hnaní |
| 013r | terminologie, „záměr“ místo „teze“ |
| 013v | terminologie |
| 014r | terminologie (gramatika: „Všechna hnaní … jsou si podobná“) |
| 014v | „A to je náš záměr“; namíření; proporce |
| 015r | **věcná oprava**: ve druhém příkladu o úhlu úseče byla v překladu prohozena „větší/menší úseč“. Tisk má: úhel menší než pravý ↔ *das kleiner theil*. Opraveno a doplněna poznámka 4. Dále: „univocus“ = téhož pojmenování; „největší částí půlkruhu je sám půlkruh“ (odstraněn nesprávný doplněk „[menší]“); *gerade linien* = přímé čáry |
| 015v | terminologie: hnaní, namíření, zdvižení. Výstřel „přímo po rovině nad obzorem“ |
| 016r | terminologie; „do bílého středu {weiß}“ (glosář střed cíle) |
| 016v | logická spojka: „neboť celý úhel HAM … je pravý“ (dříve „takže“, tisk má *dieweil*) |
| 017r | terminologie; výpočet podle Coß přepočítán: x² + 20x = 100, x = √200 − 10 ≈ 4,142 ≈ 4 1/7. Sedí, poznámky 2–4 jsou správné |
| 017v | bez změny; popis obrazu ověřen |
| 018r | terminologie v nadpisu (rovnoměrně těžká tělesa, hnaní, namíření, proporce) |
| 018v | namíření; „vodorovně čili podle šňůry“ |
| 019r | namíření; olovnice bez `{perpendicular}` |
| 019v | namíření (shoda rodu) |
| 020r | namíření, proporce; „vodorovně čili podle šňůry“ |
| 020v | „dálku čili vzdálenost“ (*die weite der distantz*); odstraněn přídavek „odkud se střílí“ (nahrazeno „[děla]“) |
| 021r | namíření, proporce; nálož bez `{}` |
| 021v | nadpisy: „Následují předpoklady.“ / „První ustanovení čili předpoklad.“ / „Druhá definice.“; čára směru (podle Tartaglii) |
| 022r | „Druhý předpoklad.“; čáry; NO, L[M], IK (písmeno M v tisku chybí, viz poznámka 1) |
| 022v | předpoklad; čára směru; namíření; hnaní |
| 023r | terminologie; poznámka 3 opravena (Ryffova kniha II = listy 8 r – 17 r, ne 7 r) a doplněn odkaz [[010r|list 10 r]] na druhý předpoklad |
| 023v | hnaní, namíření; „než z přímé čáry přejde v oblouk“ (stejně jako na 024r) |

Obrázky jsem ověřil ve skenu (výřezy 235–256 a celostránkové 244 a 246). Popisy odpovídají písmenům i výjevům, a proto jsem je neměnil.

Aritmetiku jsem přepočítal a sedí: 200 − 130 = 70, 800 − 760 = 40, 800 − 600 = 200, 200 − 150 = 50, plocha ALO = 100 a AL = √200.

## Rozhodnutá sporná místa ze zprávy překladatele
- Body 1–8, 10–13: řešení překladatele ponechávám. Jde o tyto body:
  - „gleich“ = podobný;
  - chyby písmen v důkazech ponechané v `de` s poznámkou;
  - Campanovo číslování Eukleida;
  - aequivoca;
  - „zu gleicher zeit“;
  - „stracken“;
  - Coß;
  - pořadí 10./11. bodu;
  - „der weg“;
  - „3 puncten“;
  - Geschoß = dělo;
  - neúplná věta na 023v.
- Bod 14 (Leger): přeloženo „postavení“ bez `{}`. Postup je správný, protože glosář mapuje *Leger* na „ležení“. Viz návrhy.
- Bod 15 (Wag): bez `{}` ponecháno.

## Sporná místa k rozhodnutí člověkem
1. **„in gerader lini“: „po přímce“ (B, podle Tartaglii „per linea retta“), nebo „po přímé čáře“ (C, 024r a dál)?** Na hranici 023v/024r tak vedle sebe stojí „po přímce“ (023v) a „po přímé čáře“ (024r). Navrhuji sjednotit na „po přímce“ (kvůli srovnání s Tartagliem) a „přímá čára“ ponechat jen pro geometrickou *gerade lini* v důkazech.
2. **richtung = „namíření“, nebo „elevace“?** Tartaglia má na odpovídajících místech „elevatione“ (v českém překladu „elevace“). Ryff ale píše *richtung* (namíření), *erhöhung* používá jen místy. Zvolil jsem „namíření“ (jako dávka C). Pokud má být srovnání s Tartagliem doslovné, šlo by tam, kde jde o úhel zdvihu („namíření na 6. bod“), psát „elevace“.
3. **020v „60 schuch“ a 023v „70 schuch“, 024r „140 schuch“.** Tisk střídá *schrit* a *schuch*, Tartaglia má vždy „passa“. Podle zadání je ponecháno „stop“ s poznámkou. Je třeba rozhodnout, zda v `cs` nepsat „kroků“ s poznámkou „v tisku schuch“.
4. **013v „gleichlich schweren Cörpers“, 015v a jinde:** odkaz funguje díky normalizaci tvarů, ale doporučuji tvar do glosáře doplnit (viz níže).
5. **015v Corollarium („schwecheren effect … dann in aller andrer richtung“):** výstřel na 45° má na rovině obzoru *slabší* účinek. Odpovídá to Tartagliově logice (dopadá na samém konci dráhy), přeloženo doslova s poznámkou 2. Prosím jen potvrdit.
6. **022r/022v znaky „& ꝯ ꝝ“:** ve skenu má druhý znak tvar obráceného c (ↄ). Kvůli shodě s překladem Tartaglii (list 9 r) ponecháno „ꝯ“.

## Paralely s Tartagliem (ověřeno proti knihy/tartaglia-1554/strany)

| Ryff | obsah | Tartaglia |
|---|---|---|
| 012r–017r | kniha II, věty 3–9 a Corollaria (vodorovný výstřel = 1/4 kruhu, 45° nejdál, poměr přímých částí 1 : 4) | Nova scientia II (v knihovně není); 9. věta citována v Quesiti I, 2, list 9 v („poslední věta druhé knihy Nové vědy“) |
| 017v | puškař s moždířem a čtvercovým nástrojem | Ryffův vlastní obraz |
| 018r–019v | nástroj (kvadrant), 12 bodů po 12 minutách, olovnice, namíření na 1.–6. bod, moždíře až po 12. bod | Quesiti I, 1, list 5 r–7 r |
| 020r | tabulka všech dostřelů z jediného výstřelu; lékárníci; smysly a rozum | Quesiti I, 1, list 7 r |
| 020r–021r | pevnost na pahorku, 60 a 100 kroků; nezkušení puškaři | Quesiti I, 2, list 7 v–8 r |
| 021r–022v | váha, definice 1–2, předpoklady 1–2, věta o vychýleném závaží (& ꝯ ꝝ) | Quesiti I, 2, list 8 r–9 r |
| 022v–023r | vodorovně namířená koule je „nejtěžší“; nestejné vzdálenosti; 200 a 800 kroků; body 1–12 | Quesiti I, 2, list 9 v–10 r |
| 023v | 760/130 → 70/40; 600/150 → 200/50 | Quesiti I, 2, list 10 r–10 v |

## Terminologické rozdíly (Ryff DE ↔ Tartaglia IT ↔ zvolený CS)

| Ryff | Tartaglia | CS (po revizi) |
|---|---|---|
| trib (der von gewalt beschicht) | moto violente | hnaní, které se děje násilím (Tartaglia CS: násilný pohyb) |
| natürlicher trib / natürliche bewegung | moto naturale | přirozené hnaní / přirozený pohyb |
| gleichlich schwer Corpus | corpo egualmente grave | rovnoměrně těžké těleso (Tartaglia CS: stejnorodě těžké) |
| richtung / auffrichtung | elleuatione | namíření / zdvižení (Tartaglia CS: elevace) |
| in die wag, nach der richtschnur | aliuello | vodorovně, podle šňůry |
| gleichlich instandent / wagrecht insteen | sito della equalita | poloha rovnosti / vodorovné stání |
| lini der direction / des geraden instands | linea della direttione | čára směru / čára přímého stání |
| satzung / supposition | suppositione | předpoklad (dvojice: ustanovení čili předpoklad) |
| descension / absteigen | decenso | klesání |
| Instrument, quadrant | squadra, quadrante | nástroj, kvadrant |
| punct, minut | ponto, minuto | bod, minuta |
| perpendicular (nit s olůvkem) | perpendicolo | olovnice |
| in gerader lini | per linea retta, de mira | po přímce |
| Leger | luoco | postavení |
| schrit / schuch | passa | kroky / stopy (s poznámkou) |
| Wag, Wagbalcken | bilanza, libra | váha, vahadlo |

## Návrhy do glosáře (glosář jsem neměnil)

| id | cs | de (tvary) | kategorie | pozn |
|---|---|---|---|---|
| vzdalenost | vzdálenost | distantz, distantzen (jen ryff-1558) | mereni | Výjimka pro Ryffa: *Distantz* je vzdálenost dostřelu, ne odstup v šiku (heslo `odstup`). Bez ní nelze `{distantz}` používat. |
| postaveni-dela | postavení | Leger, leger, legers, Legers (jen ryff-1558) | delostrelectvo | Stanoviště děla (Tartaglia „luoco“), ne „ležení“ |
| namireni | namíření | richtung, richtungen, auffrichtung | delostrelectvo | Úhel zdvihu hlavně, Tartaglia „elleuatione“ = elevace; měří se v bodech a minutách kvadrantu |
| cara-smeru | čára směru | lini der direction, lini des geraden instands | mereni | Svislice středem vah (Tartaglia „linea della direttione“) |
| poloha-rovnosti | poloha rovnosti | gleichlich instandent, wagrecht insteen, wagrecht inston | mereni | Tartaglia „sito della equalita“: vodorovná poloha vahadla i děla |
| bod-kvadrantu | bod | punct, puncten, punckten | delostrelectvo | 1/12 kvadrantu (7,5°), dělí se na 12 minut; 6. bod = 45° |
| minuta-kvadrantu | minuta | minut, minuten | delostrelectvo | 1/144 kvadrantu |
| olovnice | olovnice | doplnit tvar *perpendicular* jen ve smyslu nit s olůvkem? (spíš ne – kolize s kolmicí) | nastroje | Raději ponechat bez odkazu |
| hnani | (doplnit tvary) | gewaltigen trib, natürlichen tribs, tryb | delostrelectvo | Tvary z 012v–023v |
| rovnomerne-tezke-teleso | (doplnit tvary) | gleichlich schweren Cörpers, gleichlich schwer Corpus, gleichlich schwerer Cörper | | Tvary z 013v, 014r, 015v, 018r |
| predpoklad | předpoklad | satzung, supposition, Suppositiones | mereni | Dvojice „satzung oder supposition“ = ustanovení čili předpoklad |
| obecny-pojem | obecný pojem | conception, Conception | mereni | Eukleidův axiom (communis conceptio) |
| vaha-pristroj | váha | Wag, wagen (přístroj) | nastroje | Odlišit od „vahadlo“ a od *in die wag* = vodorovně |
| coss | neznámá (Coß) | Coß, Cenß | mereni | Dobová algebra: Coß = x, Cenß = x² |
| vystrel | výstřel | schuß, Schüß (jen ryff-1558) | delostrelectvo | Teď vede na „dostřel“. Glosářová poznámka „výstřel i dráha“ je přijatelná, ale samostatné heslo by bylo přesnější. |

## Osoby a místa pro rejstřík
- **Eukleidés**: 012r–017r (Základy, Campanovo číslování).
- **Campanus z Novary** („Commentator Euclidis“): 015r.
- **Archimédés** (kniha „vom Centro der schwere“): 021v.
- **Jordanus de Nemore** a **Niccolò Tartaglia**: jen v poznámkách.
- Místa žádná (pevnost v příkladu je fiktivní).
