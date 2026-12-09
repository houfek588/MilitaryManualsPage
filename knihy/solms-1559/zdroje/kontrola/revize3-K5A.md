# 3. revize – Solms 1559, dávka K5A (`5-titul` – `5-014r`, 27 stran)

Podle `zdroje/ZADANI_REVIZE3.md`: jen proti přepisu `de` v YAML, bez skenů a OCR. `de`, struktura bloků, `stav` a
`overeno_clovekem` beze změny. Hranice: `4-023v` je jiná kniha; `5-014v` jsem jen četl (návaznost `5-014r` → `5-014v` sedí).

Ověření: `over_strany.py … --prisne` → **27 stran, 0 chyb, 0 varování**; `over_glosar_odkazy.py` → 0 nefunkčních odkazů.

Přepočítány všechny součty (1 fl. = 15 bacenů): `5-009v` (100 / 66 + 35 = 101 / 50 + 6 = 56 směn), `5-010r` (22 fl. 6 b.,
4 fl., 5 fl. 3 b., výdaje 13 fl. 2 b. + 32 fl. = 45 fl. 2 b. proti tištěným 45 fl. 5 b., součet 150 fl. 10 b.), `5-010v`
(34 + 7 = 41 směn = 13 fl. 10 b. proti tištěným 51; 31 směn; 17 × 2 = 34 směn = 13 fl. 9 b.; 90 fl.), `5-011r` (111 fl. 6 b. při
1 sluneční koruně = 23 b.; 149 fl.; 299 fl. 10 b.; 165 fl.), `5-013v` (452 000), `5-014r` (4 520 centů, 2 511 / 2 548 achtelů,
226 vozů, 904 koní). Poznámky k nim jsou správné, ponechány.

## Přehled změn po stranách

| Strana | Věcné opravy a plynulost | Odkazy `{}` | Poznámky |
|---|---|---|---|
| `5-titul` | „kdy se před Saint-Dizier léta 1544 kopalo a město se mělo vyhodit“ → „kdy se léta 1544 před Saint-Dizier mělo město podkopat a vyhodit do povětří“; „písařem nad tím“ → „při tom“ | – | – |
| `5-001r` | – | − `{wel}` (vedlo na *hřídel*), − `{Rüstung}` (nářadí ≠ zbroj); + `{Sprengen}` | – |
| `5-001v` | *gesprengt vnd geworffen* „podkopal a vyhodil do povětří“ → „vyhodil do povětří a povalil“; „pravdivým písmem“ → „pravdivým sepsáním“ | − `{Rüstung}` (výbava) | – |
| `5-003v` | – | − `{Büchsen}` u „krátkých pušek“ (vedlo na *dělo*) | – |
| `5-005r` | vypuštěno přidané „před pevností“ (*drücken greben* bez určení) | – | – |
| `5-006r` | „obránci se sevřou“ → „obránci jsou sevřeni“ (*belegt sie*) | − `{wehrn}` (*obersten wehrn* = horní obrany, ne *zbraň*) | pozn. 1 zkrácena (vypuštěna historie OCR) |
| `5-007r` | – | + `{Puluer}`, + `{don}` | – |
| `5-008v` | – | − `{rüstung}` (vybavení) | – |
| `5-009v` | – | − `{Knecht}` (důlní čeledín ≠ voják) | – |
| `5-010v` | – | − `{Knechten}` (čeledíni) | pozn. 1 zkrácena, doplněno „51 je nejspíš tisková chyba za 41“ |
| `5-011r` | „Celkový úhrn“ → „Celkový součet“ (heslo *Summa summarum*) | − `{Knechten}` | – |
| `5-011v` | – | − `{Zeug}` (*lichten vnd Zeug* = nářadí, ne výzbroj/dělostřelectvo) | – |
| `5-012r` | „do Marky“ → „do [Braniborské] marky“ | + `{geringe pferdt}` (lehká jízda), + `{Marck}`; − `{anschlag}` (návrh ≠ *pažba*) | – |
| `5-012v` | „v dobré zbroji“ → „v dobré výzbroji“ (*gůter Röstung*) | + `{Geschütz}` | pozn. 1 zkrácena (vypuštěno čtení OCR) |
| `5-013r` | „obstarávat a střežit svou boční stráž“ → „zastávat boční stráž a mít se na pozoru“; „ubikace“ → „ubytování“ (heslo) | − `{vorwart}` (přední hlídka ≠ předvoj; text je výslovně rozlišuje) | – |
| `5-013v` | – | `{gewaltig hauff}` (vedlo na *šik*) nahrazeno `{gewaltigen hauffen}` → *hlavní houf*; + `{Schützen zu roß}` | – |
| `5-014r` | „k nejbližším sousedům“ → „ke svým sousedům“ (*auff jren nachbaurn*) | `{Prouiant}`, `{Fütterung}` přesunuty na 1. výskyt (blok 1) | – |

Ostatní strany (`5-002v`, `5-003r`, `5-004r`, `5-004v`, `5-005v`, `5-006v`, `5-007v`, `5-008r`, `5-009r`, `5-010r`) bez změny –
překlad věrný a plynulý.

## Rozhodnutá stará sporná místa (revize2-kniha5-A/B)

1. `5-010v` *Jörg Asthauer* – ponecháno podle tisku i v `cs` (tabulka jmen kopíruje tisk); poznámka uvádí vztah k *Aschawer*.
2. `5-011r` *vier Focher … 13. schichten* – ponecháno „[muži u] větrných měchů {Focher}“: měch se platí po směnách (obsluha),
   o řádek níž *einem Focher zubeschlagen* = měch jako zařízení; obojí odpovídá heslu.
3. *Knecht* v hornickém rejstříku = důlní čeledín – odkazy na vojenské heslo `knecht` odstraněny (`5-009v`, `5-010v`, `5-011r`).
4. `5-012v` „100 praporců {Fendlein}“ – už opraveno (praporce).
5. `5-010r` záhlaví *Zuffer leut.*, *Hut leut.* – ponecháno bez `{}` (důlní dozorci jsou odkázáni na `5-011r`, `5-011v`).

## Sporná místa k rozhodnutí (přenesená)

1. `5-010r` *Item vmb ein Ziegel wasser zu heben geben – 2 batzen* → „za okov k vytahování vody“. *Ziegel* (cihla) nedává smysl;
   snad *Zügel* / *Zugel* (lano, tah) nebo *Kübel*. Návrh: ponechat „okov“, případně poznámka „význam *Ziegel* nejistý“.
2. `5-011r` *dem Obersten vber die Knappen* → „plukovníkovi nad horníky“ – podle závazného pravidla (Oberst = plukovník), věcně
   jde o velitele/předáka horníků. Návrh: ponechat, nebo povolit výjimku „vrchnímu nad horníky“.
3. `5-001r`, `5-001v`, `5-008v` *Artolorei Meister*, *General Artolorei* vedou podle glosáře na heslo *zbrojmistr*, v textu stojí
   „mistr / generál dělostřelectva“ (doslovně, vedle synonymního „či zbrojmistr“). Návrh: ponechat.
4. `5-013v` *Kozausca* (tisk spíše *Rozausca*) – bez možnosti ověření skenem ponecháno.
5. `5-003v` pozn. 1 / `5-002v` popis: značka `B` (zeď u věže) – text říká „in diser Figurn hieuor“ (předchozí dřevořez `5-002v`),
   poznámka odkazuje na dolní pole `5-004v`. Ověřit na obrázcích 440 a 444.

## Podezřelá místa přepisu

Žádná nová. Známé tiskové podoby (*Kreig*, *vud*, *verdarressen*, *geschicht*, *bescheibung*, *Krafft*, *Orduung*, *verrachten*,
*ziegen*, *Hilt*, *stcük*, „Summa 51.“, „die Schicht 6. stundt“, „1461. Achtel“) mají poznámky.

## Chyby struktury

Žádné nezjištěny.

## Návrhy do glosáře

| id | cs | de | kategorie | pozn |
|---|---|---|---|---|
| `val` (varianta) | val | + `wel`, `wällen`, `wäl` | opevneni | `wel` nyní vede jen na *hřídel* (`5-001r`) – homonymum, zvážit `bez_odkazu` |
| `sik` / `hlavni-houf` (oprava) | hlavní houf | přesunout `gewaltig hauff` ze `sik` do `hlavni-houf` | jednotky | duplicita/homonymum (`5-013v`) |
| `predvoj` (oprava) + `predni-hlidka` (nové) | přední hlídka | `vorwart`, `Vorwarth` (vyjmout z `predvoj`) | sluzba | Solms rozlišuje *vorwart* × *vorzug* (`5-013r`) |
| `dulni-celedin` (nové) | důlní čeledín | Knecht, Knechten (v hornickém rejstříku) | jednotky | vyváží a čistí lény; jen přes kontext, ne automaticky |
| `pridavac` (nové) | přidavač | Zuffer leut | jednotky | pomocný horník (`5-010r`) |
| `tram-zaver` (nové) | trám (k zahrazení nálože) | drem, Dremlin | opevneni | `5-003r`, `5-005r` |
| `rustung` (pozn. k `zbroj`) | – | Rüstung / Röstung | zbrane | ve smyslu nářadí/výbavy (5. kniha) neodkazovat; *Röstung* vojska = výzbroj |
| `pazba` (oprava) | – | `anschlag` | zbrane | homonymum: *anschlag* = návrh, plán (`5-012r`); zvážit `bez_odkazu` |
| `zbran` (pozn.) | – | `wehrn` | zbrane | *obersten wehrn* = horní obranné stavby (`5-006r`) |
| `vyzbroj-a-delostrelectvo` (pozn.) | – | `Zeug` | delostrelectvo | *lichten vnd Zeug* = nářadí (`5-011v`) |
| `braniborska-marka` (hledat) | – | – | mista | doplnit `hledat: marka`, aby prošel tvar „[Braniborské] marky“ |
| `werkstrevice` (přejmenování) | dílenská stopa | werckschůhe | miry | sjednotit se `stopa` (návrh z 2. revize trvá) |
