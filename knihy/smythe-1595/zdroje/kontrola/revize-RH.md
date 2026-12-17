# Revize – dávka RH (str. 188–220, sken 211–243)

Smythe, *Instructions, Obseruations, and Orders Mylitarie* (1595). Revidoval jsem všech 33 stran. Každou stranu jsem porovnal se skenem (IIIF, šířka 1100–1500): úplně, nebo aspoň začátek a konec strany, marginálie, čísla a errata. Text `de` jsem strojově porovnal s TCP slovo po slovu a všechny rozdíly jsem ověřil. Na všech stranách je teď `stav: zkontrolovano`, `overeno_clovekem` zůstává `false`.

Kontroly:
- `over_strany.py 188 … 220 --prisne` skončil s 0 chybami a 0 varováními.
- Na stranách dávky není žádný nefunkční odkaz do glosáře (ověřeno stejnou mapou tvarů, jakou používá build).
- `over_glosar_odkazy.py` pro celou knihu teď spadne na chybě YAML ve **str. 156**, která do mé dávky nepatří. V `poznamky`, n: 4, stojí jednořádkový `text:` s „: “ (není to blok `|-`). Soubor byl změněn v průběhu mé práce, nejspíš ho upravuje jiný agent. Je potřeba ho opravit.

Návaznost 200 → 201 sedí. Konec 200 „that incase one or two should faile, they“ navazuje na začátek 201 „may presentlie betake themselues…“. V `cs` jsem opravil chybné zvratné „se“: „aby v případě, že by jedna nebo dvě selhaly, | mohli ihned sáhnout po jiných“. Návaznost 187 → 188 a 220 (konec knihy, „Honor et gloria … Amen.“) je také v pořádku.

## Přehled oprav podle typu
| Typ | Počet | Strany |
|---|---|---|
| Doplněné `{}` podle nových hesel glosáře | 16 | `{piques}` 193, 194, 218; `{foote}`/`{foot}` 193, 195, 198; `{light horsmen}` 198, 199; `{Reistres}` 199, 200; `{dimilaunces}`/`{dimilaunce}` 201, 202, 206; `{paces}` 208 |
| Odstraněné nadbytečné `{}` (druhý výskyt hesla na stránce nebo chybné heslo) | 9 | 190 `{flaskes}`, 197 `{battles}` (bitvy, ne šik), 199 `{Stradiots}`, 200 `{pistoll}` a `{horseman}`, 205 `{bands}` a `{Captaines}`, 209 `{horsmen}`/`{footmen}`, 210 `{captains}` |
| Věcné opravy překladu | 12 | 196: „módy Francouzů a Vlámů, kteří … sotva rok vydrželi“ (bylo „módy, které … nevydržely sotva“ – dvojí zápor, posunutý podmět); 199/200: *headstalles* = uzdečka (bylo „ohlávka“); 200: *single pistolles* = „po jedné pistoli“ (sjednoceno s 201); 205: *yeomens seruants* = služebníci svobodných sedláků (bylo „zemanů“); 205: začátek věty „leda by chtěli pětkrát minout“ (bylo „chtějí-li“); 207: *broken winded* = dušný (bylo „neztratil dech nebo neochromil“); 198: *of good life* = čilé (bylo „dobré výdrže“); 193: *backes* = zádové pláty, „italští a španělští obrnění pikenýři“; 213: „stálo to životy velké části šlechty“; 219: kaprálství po 50 mužích je **dvakrát** (ne čtyřikrát) větší než družstvo o 25; 219: shoda „uchovávány“; 195: *hand to hand* = muž proti muži |
| Terminologie podle Sjednocení | 10 | *common wealth* = stát (211, 214, 215, 216 – bylo „obec“); *Prince(s)* = panovník/panovníci (215, 216 + marginálie); *score* = dvacítka s přepočtem v závorce (204, 208 – bylo „skóre“); *patrels* = náprsník (202, 208 – bylo „poprsník“) |
| Stylistické úpravy | asi 8 | 188, 190, 191, 194, 196, 198, 204/208 (*galloping vpon the hand* = shromážděný cval) |
| Opravy `de` podle skenu | 2 | 190 „ought to doo: But“ (dvojtečka, bylo „.“); 194 „breasthigh“ (jedno slovo) |
| Poznámky nové / upravené / zrušené | 4 / 6 / 1 | nové: 191 n. 2 (*euerie waies apparelled*), 212 n. 1 (tiskové chyby *rebllion*, *througout*), 218 n. 2 (*dexeritie*, *horbacke*); upravené: 191 *currier*, 199 *headstalles*, 204 n. 5 a 8, 208 n. 1, 213 n. 4; zrušená: 201 n. 2 o polokopiníkovi (duplikovala glosář), poznámky přečíslovány |
| Umístění značek marginálií podle skenu | 2 | 191 (marginálie u „Then I would wish that all their mosquets“), 201 (u „Dimilaunces are …“) |

Párování bloků odpovídá odstavcům tisku a TCP (počet bloků se na každé straně rovná počtu odstavců). Na 191 a 196 začíná nový odstavec, na ostatních stranách je `pokracovani: true` správně. Slova rozdělená přes hranici strany (touch-|boxes, for-|ward, imperfec-|tion, wea-|pons, oc-|casions, assem-|bly, peo-|ple) stojí na stranách, kde končí.

**Errata (sken 35) na stranách dávky** – všech pět položek má poznámku na správné straně a sedí i číslo řádku, které jsem ověřil na skenu:
- 189/25 *stocks → cocks*: v exempláři je „C“ vepsané rukou;
- 194/10 *piques → points*;
- 197/29 *septrionall → septentrionall*;
- 203/16 *into their bands → into bands*: „their“ je přeškrtnuto;
- 218/3 *at a great But discharge → at a great white in the midst of a great But*: oprava je vepsaná rukou.

## Sporná místa k rozhodnutí
1. **203** – „Crosbowes of two pound and a halfe of the best sort“ → „kuše nejlepšího druhu o dvou a půl librách“. Poznámka nabízí dva výklady: hmotnost (asi 1,1 kg) nebo cenu (2,5 libry šterlinků). Na lehkou jezdeckou kuši s kozí nohou je 1,1 kg málo a na cenu je to hodně. Rozhodnutí nechávám otevřené, doporučuji porovnat s *Certain Discourses* 1590, odkud Smythe pasáž přebírá.
2. **204, 208** – „galloping vpon the hand“: změnil jsem „ve cvalu na otěži“ na **„ve shromážděném cvalu“**, protože výraz chápu jako cval s koněm „na ruce“, tedy na přitažené otěži. Druhá možnost je cval „na jednu ruku“, v kruhu. Prosím o potvrzení jezdeckým odborníkem.
3. **204** – „2. or 3. skores of, and rouing 6. 7. or 8. skores“ → „na 2 nebo 3 dvacítky (40–60) a při střelbě na dálku na 6, 7 nebo 8 dvacítek (120–160)“. Smythe neuvádí jednotku. Do závorky jsem ji nedoplnil a v poznámce uvádím „kroky či yardy“. Má se doplnit „[kroků]“?
4. **191** – marginálie „mosquets curriers of warre“. Podle OED je *currier* lehká ručnice (kalibru arkebuzy či kalivru), Smythe ji ale řadí k těžkým zbraním střílejícím z vidlice. Poznámku jsem přepsal opatrně. Poznámka 4 na str. 156 (jiná dávka) to vykládá stejně podle OED, sjednotit.
5. **191** – „And I would wish that they should be euerie waies apparelled“ – věta v tisku působí neúplně. Překládám „byli ve všem oblečeni … jako výše zmínění arkebuzíři“ a připojil jsem poznámku.
6. **194–198** – *battleaxes* jako označení mužů překládám metonymicky „válečné sekery“ (podle glosáře), jinde „muži s válečnou sekerou“. Ve čtení to občas působí toporně, např. 191 „na válečné sekery čili halapartníky“. Je otázka, zda u mužů nepsat důsledně „halapartníci {battleaxes}“.
7. **199** – „in stead of Launces or speares“ → „místo kopí {Launces} či oštěpů“. Tvar *Launces* vede v glosáři na **kopiníka** (muže), tady ale jde o zbraň. Ponechal jsem to jednotně se str. 160–177, viz návrh do glosáře.
8. **198** – „for the defence of the Crowne and Realme, as also for any forren inuasion“ → „i pro jakoukoli výpravu do ciziny“. Výraz chápu jako útočnou výpravu do ciziny, ne jako obranu proti vpádu. Výklad je možný oběma směry.

## Nejistá čtení
Žádná nová. Čtení skenu, která už překladatelé zapsali („Cockes“ 189, „breasthigh“ 194, „an well nocked“ 204, „shoot in game“ 217, marginálie 219–220), jsem ověřil.

## Návrhy do glosáře (needitováno)
| id | cs | tvary (en) | kategorie | pozn |
|---|---|---|---|---|
| kopi (doplnit tvary) | kopí | Launce, Launces, launces, staffe (jako zbraň) | zbraně | Nyní *Launce* vede na **kopiník**. Doporučuji přesunout tvary zbraně ke kopí a u kopiníka nechat jen „launce“ ve smyslu muže (např. 207 „if he be a launce“), případně vyřešit přes `bez_odkazu`. Týká se i str. 160–177 a obsahu. |
| estok | estok | tock, tocks, Tocks, tuck | zbraně | dlouhý tuhý bodný meč u sedla pod stehnem (201) |
| lancegay | lancegay | Launcegaie, Launcezagayas | zbraně | lehké kopí s hroty na obou koncích, stradioti (199, 207) |
| barda | barda | barbe, barbes, barbed | zbroj | koňská zbroj (202) |
| dvacitka | dvacítka (míra) | score, scores, skores | míry | „score“ = 20; číslo z tisku a přepočet v závorce (204, 208) |
| kapralstvi | kaprálství | corporolate, corporolates, Corporalates | organizace | domobranecké družstvo pod kaprálem, u Smytha 50 mužů (211, 219) |
| hundred | hundred (okrsek) | hundred | správa | správní okrsek hrabství (210) |
| prehlidkovy-seznam | přehlídkový seznam | muster roll, muster Rolles | správa | 206, 209, 219 |
| poplach (doplnit tvar) | poplach | alarum, Alarmes | – | 216 „alarum“ se nyní nepáruje |
| naprsnik (doplnit tvar) | náprsník (koňský) | Patrells, patrels, pattrels | jezdecká výstroj | 199, 200, 202, 208 |
| uzdecka | uzdečka | headstall, headstalles | jezdecká výstroj | ne „ohlávka“ |
| prilba (doplnit tvar) | přilba | helmet, helmettes, sculle | zbroj | 201, 204 |
| kabatec (doplnit tvar) | kabátec | Ierkins of buffe | oděv | 195 |

**Osoby a místa pro rejstřík:**
- Osoby (str. 188–200): Vegetius („Vigetius“, 197).
- Osoby (str. 201–220): Spartakus (213), Vergilius (213), Eduard VI. (213), Robert Kett (213), Filip II. Španělský (214), Leopold III. Habsburský (215).
- Místa: Francie a Nizozemí (196, 197, 202), Konstantinopol a Trapezunt (197), Sasko (200), Uhry (201, 213), Granada (214), Benátky (215), Švýcarsko (215), Rakousko („Austridge“, 215), Norfolk (213).
