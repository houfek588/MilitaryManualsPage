# 3. revize – dávka K4A (Čtvrtá kniha: `4-erb-solms`, `4-titul`, `4-001r` … `4-013r`, 21 stran)

Rozsah: 4-erb-solms 4-titul 4-001r 4-001v 4-002r 4-002v 4-003r 4-003v 4-004r 4-005v 4-006r 4-007r 4-007v
4-008r 4-008v 4-009v 4-010r 4-010v 4-011v 4-012r 4-013r. Soused `3-067r` (konec Třetí knihy) a `4-013v` (obrázek) jen
přečteny, návaznost sedí. Pracováno jen s `de` v YAML; `de` beze změny. Ke kontrole popisů a k rozhodnutí poznámky
na 4-004r byly otevřeny místní dřevořezy `obrazky/drevorez-390, -394, -404.jpg` (ne skeny stran).

Kontrola: `over_strany.py … --prisne` → 21 stran, 0 chyb, 0 varování; `over_glosar_odkazy.py` → 0 nefunkčních odkazů.
Struktura bloků, `id`, `sken`, `pokracovani`, `stav`, `overeno_clovekem: false` beze změny. Konce řádků CRLF zachovány.

## Změny po stranách
| Strana | Změny |
|---|---|
| 4-erb-solms | Pozn. 1 doplněna o identifikaci osoby (shodně s 3-erb-solms); v `popis` doplněno souvislé čtení a překlad nápisu na stuze. |
| 4-titul | „spolu s jejich druhy a způsoby lafet“ → „spolu s druhy a způsoby jejich lafet“; odebrán druhý odkaz na heslo `delo` (`{Geschütz}`, první je `{Büchsen}`); „již dříve mnoho“ → „již výše hojně“ (*hieuorn*). |
| 4-001r | Odebrán duplicitní odkaz `{Ordnung}` (heslo `sik` už má `{hauffen}`); pozn. 1 zkrácena s odkazem na titulní list, pozn. 2 (*zufellen*) zkrácena. |
| 4-001v | `popis`: „dole při okraji kamene destička“ → „ve skalnatém terénu u paty stolice destička“ (podle dřevořezu). |
| 4-002r | „dělovým kladkostrojem {Büchsenzog}“ → „dělostřeleckým kladkostrojem“ (tvar hesla); pozn. 1: kód `4-001v` → odkaz `[[4-001v\|list 1v]]`. |
| 4-003r | Duplicitní odkaz na heslo `hridel`: `{Zogbaum}` → kurzíva (*Zogbaum*), `{wel}` ponechán. |
| 4-003v | **`popis` přepsán**: dřevořez neukazuje „samostatnou hlaveň s dnovým kruhem a provazem přes závoru“, ale ležatou trámovou stolici (bočnice s čepovými ložisky, příčné trámy s klíny) a pod ní moždíř v pohledu do ústí se zasunutou trubicí s kuželovitým zakončením, dvě dlouhé tyčovité hlavně a smotaný provaz. |
| 4-004r | **Pozn. 1 opravena věcně**: dřívější tvrzení, že figura k 19. kusu je až na 4-008v, neplatí – dřevořez na 4-008v patří k 22. kusu (text 4-008v jej přesně popisuje: otevřený moždíř + dvě kamenná dělka, nápisy B/A). Figurou *dise hieuorn figur* je patrně 4-003v (ležatá stolice = *ligenden stul*, moždíř otevřený do ústí se zápalnou trubicí = *Rör*). „zobrazen otevřený v řezu“ → „zobrazen otevřený“ (řez v textu není); doplněn `{Büchsen}`. |
| 4-008r | „největší hlavní kusy“ → „největší hlavní děla {hauptstück}“ (heslo `hlavni-delo`); poslední věta přeformulována („kolik vozů a koní si takové kusy … žádají, a stejně tak ostatní výbavy“). |
| 4-008v | Odebrán `{kern}` (vede na heslo `jadro` = jádrová dráha střely, zde jde o vývrt); pozn. 1 upravena a opatřena odkazem na 4-008r; doplněn `{Büchs}`; v `popis` doplněny překlady nápisů „B – moždíř v řezu“, „A – kamenné dělo v řezu“, „na zdi“ → „na stěně hlavně“. |
| 4-010r | Odebrán `{kern}` (vývrt, ne dráha); **věcně**: *je lenger je neher bei dem bodem ein vnnd zu gezogen* – „čím dál víc stažené“ → „stažené a zúžené, a to tím víc, čím blíž ke dnu“; přidaný výraz „neboli prachová patrona“ (v `de` jen *Sack*) dán do hranatých závorek „[tj. prachová patrona]“; „se má mnoho“ → „se mívá mnoho“; „aby bylo vidět, když jádro…“ → „leží-li jádro…“; doplněn `{stück}`. |
| 4-010v | Odebrán `{Kern}` (vývrt); doplněn `{Büchsen}`. |
| 4-012r | Přidané „obě“ (*vber die Kugeln*) vypuštěno; sjednoceno „jádrovým … výstřelem“ → „jaderný {kern} nebo obloukový výstřel“ (shodně s heslem *kernschoß* = jaderný výstřel); *erkennen lassen* „ať posoudí“ → „ať poznají“; doplněny `{ror}`, `{Büchsen}`; pozn. 1 zpřesněna. |
| 4-013r | Nadpis: `{Hebzeugen}` odebrán (vedl na heslo „kladkostroj“, text i smysl = zvedáky; shodně s K4B na 4-021r) → kurzíva; `{Artoloreimeister}` (druhý odkaz na heslo `zbrojmistr` v téže větě, text „mistr dělostřelectva“) → kurzíva. |
| ostatní (4-002v, 4-005v, 4-006r, 4-007r, 4-007v, 4-009v, 4-011v) | Bez změn; překlad a popisy odpovídají. |

Plynulost: překlad byl po 2. revizi dobrý, měněna jen uvedená místa.

## Rozhodnutá stará sporná místa
1. **4-001r** *daß sich die knecht vorn auff thůn/ vnd in die ander Ordnung gehen lassen/ vnd so bald mit dreffen*
   (revize2 č. 2) – ponechán výklad „knechti se vpředu rozestoupí, nechají [kusy] vypálit do druhého [tj. nepřátelského]
   šiku a hned nato se s ním střetnou“: *gehen lassen* je ustálené „vypálit (dělo)“, podmětem *lassen* jsou knechti,
   předmětem kusy z předchozí věty; výklad „ustoupí do zadního šiku“ by nedával smysl se závěrečným *so bald mit dreffen*.
2. **4-012r** *die dise Figurn verzichten* (revize2 č. 3) – ponecháno doslovné čtení „kdo je pomíjejí“ (ironická pointa:
   kdo figury zanedbá, pozná sám, kolik obsahují); varianta *verrichten* jen v poznámce.
3. **4-004r** pozn. 1 – rozhodnuto, že figura 19. kusu je 4-003v, ne 4-008v (viz tabulka).

## Sporná místa k rozhodnutí
1. **4-013r** `{rüstung}` – *an der Artolorei/ Geschütz vnd rüstung eins grossen Hern Zeughauß* → „výzbroji {rüstung}“;
   odkaz vede na heslo `zbroj` (Harnisch). Pozn. hesla sice povoluje „výzbroj“ pro *Kriegsrüstung*, ale nadpis hesla
   je „zbroj“. Návrh: buď ponechat, nebo zřídit heslo `vyzbroj` (viz návrhy) a odkaz nechat na něj.
2. **4-012r** `{kern}` v *zu vergleichen vom kern oder bogenschoß zu thůn* → „pro jaderný {kern} nebo obloukový výstřel“;
   vede na heslo `jadro` („jádrová dráha“), smyslem jde o jaderný výstřel (*kernschoß*). Ponecháno; po rozdělení hesla
   (viz návrhy) zkontrolovat.
3. **4-002r** *gleich diser hieuorn Mortier steht auch inn einem stůl* – přeloženo „podobný moždíř jako ten výše“;
   lze číst i „stejně jako předchozí stojí i tento moždíř ve stolici“. Figury 15–16 chybějí, rozhodnout nelze.
4. **Přenos z revize2 (mimo dávku, jen pro úplnost)**: 4-017r *bedencken/bedecken*, *Legern* – patří K4B.

## Podezřelá místa přepisu (`de` neměněno)
| Strana | Citace | Navrhované čtení |
|---|---|---|
| 4-001r | *neben vnd für die hauffen zufellen vnd zufüren* | *zustellen* (rozestavit) |
| 4-002r | *ist sein Quadrant damit mann ein sölt* | *einstellt* (nastavuje) – nejasné, ověřit ve skenu |
| 4-008r | *verzeichet*; *zenen mal* | *verzeichnet*; *zehen mal* |
| 4-008v | *augeschein* | *augenschein* |
| 4-010v | *angelegn*, *ponck* | *angelegen*, *punct* (dobový tvar možný) |
| 4-012r | *verzichten* | možná *verrichten* (viz výše) |
| 4-013r | *beschreibnngen*; *noch solchem drachte* | *beschreibungen*; *nach solchem trachte* (o takové usiluje) |

## Chyby struktury
Žádné zjištěny.

## Návrhy do glosáře (glosář needitován)
- **`jadro-vyvrtu`** – cs „jádro (vývrt)“, de *Kern, kern, Kerns*, kategorie `delostrelectvo`, pozn. „Vývrt hlavně a jeho
  osa; podle něj se kontroluje přímost hlavně (4-008v, 4-010r–v, nápisy 4-009v, 4-011v).“ Heslo `jadro` („jádrová
  dráha“) ponechat jen pro dráhu střely / *kernschoß*. (Opakuje návrh revize2; dokud nevznikne, odkazy `{kern}` ve
  smyslu vývrtu jsou odebrány.)
- **`zvedak`** – cs „zvedák“, de *Hebzeug, Hebzeugen, Hepzeug, hebgezeugen*, kategorie `delostrelectvo`; tyto tvary
  vyjmout z hesla `kladkostroj` (nadpis 4-013r staví *Zögen* a *Hebzeugen* vedle sebe). Po zřízení vrátit odkaz na 4-013r.
- **`vyzbroj`** – cs „výzbroj“, de *Rüstung* (ve smyslu výzbroje zbrojnice), *zurüstung*, kategorie `delostrelectvo`/
  `vyzbroj`, pozn. „Výzbroj a vybavení (ne brnění); odlišit od `zbroj` (Harnisch).“
- **`prachova-patrona`** – doplnit tvar *Sack* (pytlík s náloží, 4-010r) nebo do pozn. „u Solmse též *Sack*“.
- **`hridel`** – tvar *Zogbaum* zvážit jako samostatné „tažný hřídel“, nebo ponechat (nyní kurzíva).
- **`zbrojmistr`** – tvar *Artoloreimeister* v dvojici *Zeugmeister oder Artoloreimeister* (4-013r) se překládá
  „mistr dělostřelectva“; do pozn. hesla.
