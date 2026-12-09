# 3. revize – Solms 1559, dávka K9B (`9-010v` – `9-020v`, 21 stran)

Pracováno jen s `de` v YAML (bez skenů). `de` ani struktura bloků nezměněny, `stav` zůstává `zkontrolovano`.
Sousedé `9-010r` a `9-021r` jen čteni, návaznost vět přes hranice sedí.
Ověření: `over_strany.py … --prisne` → 21 stran, 0 chyb, 0 varování; `over_glosar_odkazy.py` → 0 nefunkčních odkazů.

Pokyny koordinátora uplatněné v celé dávce:
- **Oslovení knížete v jednotném čísle** (jako K9A): „abyste měl / postavil / byl připraven“, „vy sám“, „byl jste“ atd. Převedeno asi 60 tvarů na 18 stranách. Plurál zůstal tam, kde jde o kníže i s vojskem („je-li vás málo“); v `9-015r` je „jste rozděleni do tolika ležení“ nově „je vaše vojsko rozděleno…“.
- **Leutenant** (zástupce knížete) = „místodržitel“, bez odkazu `{}` (`9-011r`, 3×). Dřívější „poručíkovi“ v bloku 4 je sjednoceno na „místodržiteli“.
- **Rüstung** = výzbroj: v dávce se nevyskytuje (jen slovesa *gerüst*, *zu rüsten*), změna nebyla potřeba.

## Přehled změn po stranách

| strana | věcné opravy / plynulost | odkazy `{}` |
|---|---|---|
| 9-010v | – | + `{Wachtmeister}`, + `{scharwacht}` (velitel obchůzky) |
| 9-011r | *Leutenant* → místodržitel; souvětí o dvou vachmistrech je plynulejší | − `{Zelter}` (vedl na heslo **stan**); − duplicitní `{Leger}` a `{Scharwacht}` |
| 9-011v | *solt sie nicht von jrem platz verrücken*: „nemají se hnout“ → „nemáte je stahovat z jejich místa“ (podmětem je kníže) | − duplicitní `{Reisig Zeucht}` |
| 9-012r | „běží proto a vystoupí ze šiku“ → „proto vybíhá ze šiku“ | − `{Zirckel}` (vedl na heslo **kružidlo**, zde jde o obvod ležení); − duplicitní `{Reutter}` |
| 9-012v | *wo her die Prouiant komme*: odstraněno přidané „aby věděl, odkud proviant přichází“, nově „ať přichází odkudkoli“; *Aussetzigen Weiber*: „malomocné nebo ženy“ → „malomocné ženy“; u *er an einem gefehrlichen ort* odstraněn doplněk „[profous]“ (viz rozhodnutá místa) | + `{Falcken}`, + `{Schlangen}` |
| 9-013r | *was die von der Statt gesagt*: „co lidé z města řekli“ → „co jim ti lidé o městě řekli“ (míní se informátoři); upravena vazba „nedali zmást, a zvláště ne k ničemu…“ | − `{Hauffen}` (zde „vojsko“) |
| 9-013v | – | − duplicitní `{Schantzen}`, `{Stück}` |
| 9-014r | *Wehrn*: „obranná místa“ → „obranné stavby“ (jednotně s 9-015r) | − `{Wehrn}` (vedl na heslo **zbraň**); − duplicitní `{stück}`, `{pasteien}` |
| 9-014v | „aby je zbývalo jen zapálit“ → „aby je stačilo jen zapálit“ | − `{ordnung}` (zde „pořádek“, ne šik); − duplicitní `{Stück}`, `{Pasteien}` |
| 9-015r | – | − `{Wehrn}` (zbraň), − `{Ordnung}` („pořádek“) |
| 9-015v | „všechen čas i práce ztracena“ → „všechen čas i práce pak přijdou nazmar“ | – |
| 9-016r, 9-016v | jen jednotné číslo oslovení | – |
| 9-017r | *wol angethan*: „oblečení“ → „odění“; *auff dem Graben*: „na příkopu“ → „na kraji příkopu“ | − duplicitní `{Hauffen}`, `{Graben}`; − `{wehrn}` (zbraň) |
| 9-017v | *dringen*: „odlákat“ → „odvrátit“; *hinderhut*: „záloha“ → „zadní voj“ (shoda s heslem) | – |
| 9-018r | – | − `{Hauffen}` (zde „vojsko“), − duplicitní `{Veldleger}` |
| 9-018v | – | − `{Ordnung}` v bloku 2 („pořádek“), ponechán v bloku 3 („šik“) |
| 9-019r | – | − duplicitní `{ordnung}` |
| 9-019v | „před svým vojskem {hauffen}“ → „před svým houfem“ | − duplicitní `{hauffen}`, `{Schlachtordnung}` |
| 9-020r | – | − `{Spiesser}` (vede na heslo **kopiník**, v textu „pikenýři“; viz návrhy do glosáře); − duplicitní `{Reisigen Zeug}` |
| 9-020v | „a tím nabudou tím větší odvahy“ → „a nabudou tak tím větší odvahy“ | – |

Poznámky jsem prošel, věcně sedí: Neuss 1474–75, Nancy 5. 1. 1477, Castel dell'Ovo, Arbor militiae i odkazy na francouzskou předlohu. Žádná poznámka se neměnila.
Přepočty: 60–70 stop ≈ 18–21 m (9-011v) sedí. Počty děl ve velké šanci (9-014r: 6 kartoun, 2 hlavní děla, 4 střední, 12 falkonetů) jsou přeložené přesně.

## Rozhodnutá stará sporná místa (revize2-kniha9-B)
- **č. 6, `9-012v`** *wann er an einem gefehrlichen ort ist / soll er jhnen Leut zugeben*: podmět *er* navazuje na předchozí větu (maršálek, který má předejít nedostatku a donutit kupce). Odstraněn doplněk „[profous]“. CS nyní: „Nachází-li se na nebezpečném místě, má jim dát [jako doprovod] lidi…“, podmět tedy plyne ze syntaxe. Závěrečné „To vše má profous obstarat“ ponecháno.
- **č. 8, `9-016v`** *Culffer*: vyřešeno už poznámkou 1 (zkomolené *chasteau de Luffe en Naples* = Castel dell'Ovo). Bez další změny.
- **č. 4, `9-018v`** *wann der Oberst nit streittig ist / vnd die Leut in das Veld tringen will*: zápor *nit* chápu jako společný oběma přísudkům. Kontext to vyžaduje, předchozí odstavec totiž kritizuje nucení lidí do zimního pole. CS „není svéhlavý a nechce lidi nutit [zůstávat] v poli“ ponecháno, místo pokládám za uzavřené.
- **č. 7, `9-014r`** *glück oder sonst ein gůter zufall*: poznámka 3 to vysvětluje francouzskou předlohou (*fortune* = nehoda). Ponecháno.
- **č. 3, `9-014v`** *damit das Puluer nit dareinn komme*: poznámka 3 to vysvětluje francouzskou předlohou. Ponecháno.

## Sporná místa k rozhodnutí
1. **Scharwacht** (`9-010v`, `9-011r`, `9-012r`) – přeneseno z revize 2. Překlad „obchůzka“ s poznámkou na 9-010v ponechán. Jde o nehybnou noční stráž po dvojicích, kterou vachmistři obcházejí. Pro knihu 9 zvážit „noční stráž“.
2. **`9-010v` *dem Obersten vber die scharwacht*** – CS „veliteli obchůzky {scharwacht}“, stejně jako „velitel této stráže“ na 9-010r. Podle závazného pravidla by šlo o „plukovníka“, ale jde o velitele stráže, ne pluku (srov. *Oberster vber die Reutter* = plukovník jízdy). Navrhuji ponechat „velitel“.
3. **`9-010v` *die redt* / `9-015v` *redung*** – CS „pomoc“ (*Rettung*). Poznámky ponechány (přeneseno).
4. **`9-018r` *die jenigen so in der Statt ligen lassen wölle*** – kdo „chce nechat ležet“: kníže, nebo kvartýrmistr? CS „ty, které chce nechat ležet ve městě“ je neutrální. Ponecháno.
5. **`9-020r` *wann sie anfahen anzuziehen sollen sie nicht schiessen*** – podmět *sie* (vaši / nepřítel / děla) je nejasný. CS „[vaši]“ ponecháno.
6. **`9-013v` *nicht mit vil Geschütz*** – CS „bez velkého množství děl“ odpovídá němčině. Poznámka ale uvádí, že francouzská předloha znamená „jen dělostřelectvem“. Text a poznámka si mírně odporují, k posouzení: buď ponechat (němčina je výchozí), nebo CS doplnit „[pouze děly]“.

## Podezřelá místa přepisu (`de` neměněno)
| strana | citace | navrhované čtení |
|---|---|---|
| 9-010v | `wann nu sochs alles gethan` | *solchs* |
| 9-010v | `für mäher entbeut` | *fürmär* (zpráva), čtení v pořádku, jen neobvyklé dělení |
| 9-011r | `nicht abtrettren` | *abtretten* |
| 9-014r | `in der Satt weichen künden` | *Statt … wehren* (už v poznámce 1) |
| 9-015v | `zu zweigen dingen` | *zweien* (podle revize 2 tak stojí v tisku) |
| 9-016r | `hab aber euch vil erdacht` | *auch* (už v poznámce 2) |
| 9-016r | `nichts gündtlichs` | *gründtlichs* |
| 9-016v | `des orts dermassen beschlossen` | *beschossen* (už v poznámce 3) |
| 9-019r | `bergig oder oben` | *eben* (už v poznámce 2) |
| 9-019r | `wann jrh dann sehet` | *jr* |
| 9-019v | `den sig verziehe` | *verleihe* (už v poznámce 1) |
| 9-020v | `volbnbringen` (9-021r, jen pro informaci) | *volnbringen* |

## Chyby struktury
- `9-015v`: nadpis „Alhie soll ein Statt vnd drei Leger darumb gemalt werden“ je pokyn k vyobrazení, ne kapitola, a má `uroven: 3`. Zvážit jiný typ bloku nebo úroveň. Neměněno.

## Návrhy do glosáře
| id | cs | de | kategorie | pozn |
|---|---|---|---|---|
| mimochodnik | mimochodník | Zelter, Zelterlin | sluzba | **naléhavé:** `{Zelter}` se dnes přes koncovku *-er* napojí na heslo *stan* (Zelt). Přidat heslo, nebo *Zelter* do `bez_odkazu` (9-009v, 9-011r) |
| kruzidlo (oprava) | – | Zirckel | – | *Zirckel des Legers* = obvod ležení. Zvážit *Zirckel* v `bez_odkazu` nebo nové heslo „okruh (ležení)“ (9-012r) |
| obranne-stavby | obranné stavby | Wehrn, Wehren, wehrn | opevneni | *Wehrn* dnes vede na heslo *zbraň* (← *Wehr*), v knize 9 jde o obranná zařízení (9-014r, 9-015r, 9-017r) |
| pikenyr (tvar) | pikenýr | Spiesser, spisser | jednotky | přesunout z hesla *kopiník*, podle revize 2 je *Spiesser* = pikenýr (9-020r) |
| leutenant (pozn.) | místodržitel | Leutenant (zástupce knížete) | sluzba | v knize 9 homonymum k *poručík*; doplnit pozn. k heslu *poručík* nebo zařadit tvar do `bez_odkazu` |
| druzina | družina | Gesind, gesind | jednotky | 9-012v, 9-020r (přeneseno z revize 2) |
| mistr-strelby | mistr střelby | Schützmeister, schützenmeister | delostrelectvo | 9-010r, 9-014v (přeneseno) |
| stredni-dela | střední děla | mittel stück, mitteln stücken | delostrelectvo | 9-014r (přeneseno) |
| ostep | oštěp | Scheffelein, Scheffeleinen | zbrane | 9-020r, čtení nejisté (přeneseno) |
| obchuzka (pozn.) | obchůzka | Scharwacht, Scharwach | sluzba | pozn. o burgundské noční stráži po dvojicích (přeneseno) |

Rejstřík osob a míst: Karel Smělý (9-016r, 9-018v), Neuss (9-016r), Neapol / Castel dell'Ovo (9-016v), Francie (9-013v, 9-014r), Španělsko, Itálie (9-018v).
