# Mora 1570 – druhé kolo revize, dávka P5 (strany 099–123)

Hotovo: 099 100 101 102 103 104 105 106 107 108 109 110 111 112 113 114 115 116 117 118 119 120 121 122 123

`over_strany.py --prisne`: 25 stran, 0 chyb, 0 varování. `over_glosar_odkazy.py`: 0 nefunkčních odkazů.

**Co je ověřeno na skenu:** všech 25 stran prohlédnuto na snímcích; každé číslo v textu i na okraji, nadpisy, první a poslední řádek strany a písmena obrazců 101, 102, 107, 121, 121-b, 123.
Celé řádek po řádku čteny 104, 105, 120 a 121: chyba přepisu nenalezena, pole `de` se nikde neměnilo.

## Počty oprav
| Druh | Počet | Strany |
|---|---|---|
| přepis `de` | 0 | |
| význam `cs` | 5 | 100, 119, 120 (2×), 121 |
| čeština, srozumitelnost | 4 | 104, 106, 115, 116 |
| termín | 1 | 122 |
| popisy obrazců | 4 | 107, 121, 121-b, 123 |
| poznámky nové / upravené | 2 / 4 | 115, 120 / 106, 113, 116, 118 |

Beze změny: 099, 101, 102, 103, 105, 108–112, 114, 117.

## Věcné opravy
| Strana | Před → po | Důvod |
|---|---|---|
| 120 | „první se obrátí k **témuž** svému pravému boku“ → „ke svému pravému boku“ | *il medesimo suo* jen zdůrazňuje „svůj vlastní“; o pravém boku předtím řeč nebyla |
| 120 | „pochoduje proti němu“ → „pochoduje v protisměru k němu“ | *all'incontro suo*; druhý díl jde za prvním, ne proti němu do střetu |
| 120 | nová poznámka 2 | vysvětluje celý obrat podle obrazce 121-b (viz níže) |
| 121 | „Příklad šiku postaveného bez **oddílů**“ → „bez **přetnutí**“ | *senza tronchi* odpovídá názvu kapitoly *senza troncare l'ordinanza*; šik na obrazci tři díly (*figure, ò tronchi*) má |
| 121 popisy | doplněno, že celek se vine do tvaru S a kam se obrátí konce dílů; písmena S a L v prvním obrazci jsou patrně prohozena | text s. 120 i druhý obrazec kladou první díl (poručík) vlevo |
| 119 | „aby **jejímu** pánu ukázal“ → „aby **svému** pánu“ | *al suo signore* = pán kapitánův, o pár vět dál *al Principe suo* |
| 100 | „jen zřídka, a to ze dvou **důvodů**: jednak kdyby…“ → „ve dvou **případech**“ | následují dvě podmínky, za nichž to nastane, ne důvody, proč je to vzácné |
| 115 | „Přetíná-li se přesto plný počet“ → „Má-li se však přetínat plný počet“; nová poznámka 3 k „nahoře nebo dole“ | viz sporná místa |
| 116 | „Aby se to napravilo, nezáleží na tom, že…“ → „Při takové opravě nevadí, že na délku budou dvě řady chybět“ | *per tal correttione … nulla importano* |
| 107 popis | čelo „je na straně“ → „podle ostatních obrazců je patrně vpravo“ | nic neříkalo |
| 122 | „řada k řadě“ → „řada proti řadě“ | *à fila contro fila* jako na 098 a 120 |
| 123 popis | „tři řady po dvanácti“ → „tři zástupy“ | čelo je vpravo, jde tedy o zástupy jako v ostatních popisech |

## Výpočty (104–119)
Znovu a nezávisle přepočteno všech 90 sestav (díly × muži v řadě = čelo, × počet řad = součin, zbytek, druh čtverce podle poměru čela a boku), pak porovnáno s textem a okrajem.
- V textu je druh čtverce všude v souladu s rozměry: *di numero* = čelo rovné počtu řad, *di terreno* = čelo širší než počet řad. Jediná výjimka je na s. 116: 94 × 96 (tři sestavy) počítá Mora k *di numero* a sám říká, že dvě řady chybějí.
- Chyby součinu: 106 45 × 50 (má být 51), 108 1964 (2064), 109 3617 (3717), 114 7028 (7020), 117 12 664 (11 664), 118 114 × 120 (126). Víc jich není; všechny mají poznámku a v překladu zůstávají.
- Jiné chyby textu, všechny s poznámkou: 107 *sei uolte* (tři), 110 zbytky 12 a 9 (11 a 10), 113 *à le 58.*, 115 *8000. per ogni uerso*, 116 *1000.* (10 000), 117 *à file 108.* (93), 119 „jediná řada“ = 500 mužů.
- Chybné nebo neúplné okraje, všechny s poznámkou: 107, 108, 110 (2×), 112, 113 (2×), 114, 116 (3×), 117 (3×), 118 (3×).
- Upřesněné poznámky: 113/2 (okraj *1800. di ter. per 3.* zřejmě patří k nedokončenému okraji na s. 112), 116/3 (*num.* a *ter.* prohozena s předchozím okrajem), 118/2 (12 720 je součin, vojáků je 13 000), 106/1 (tisk má *d ter.*, psáno *d[i]*).

## Sporná místa
**Rozhodnutá (lze ze `SPORNA_MISTA.md` vypustit nebo přeformulovat):**
1. **120, obrat dílů.** Text je jednoznačný, čte-li se s obrazcem 121-b. Pochodový šik jde na kresbě dole doprava. První díl se obrátí vlevo a jde středem zpět podél levého boku druhého, u jeho týlu se obrátí vpravo (odtud *suo fianco destro*)
   a jde nahoře znovu doprava. Druhý ho následuje jen prvním obratem a zůstane uprostřed obrácený dozadu, třetí dojde rovně dolním pruhem. Na kresbě jsou vidět oba nedokončené obraty: dva konce arkebuzírů před kapitánem a tři konce pikenýrů před šikovatelem.
   Nesouhlasí jen písmena S a L v prvním obrazci na 121; že jde o záměnu, je úsudek („patrně“).
2. **115** *una sol fila da alto & basso della battaglia* – „nahoře nebo dole“ platí. Týž obrat má s. 97 (*due file alla battaglia per fianco da alto & basso*), kde znamená boky šiku, na kresbě nahoře a dole.

**Zbylá:**
1. **100** *& questi stancandosi con poco soccorso* – kdo se unaví. Ponechán výklad „ti mnozí v širokém čele“, protože jen ten podporuje Morovu tezi; mluvnicky možní jsou i ti nemnozí. Obě možnosti jsou v poznámce.
2. **121** záměna písmen S a L (viz výše).
3. **100** ztotožnění *S. Langiè* s Guillaumem du Bellay a smysl *soprafacimento delle picche* jsou dál úsudek („zřejmě“).

## Termíny
- *troncare* = přetnout, *tronco* = oddíl, *figura* = díl, *raccostare* = sesadit: v celé dávce stálé. *Raggiunte / ragunati / uniti* se překládají „spojené / shromážděni / spojit“, tedy odlišeně od *raccostare*; ponecháno.
- **Přesahuje dávku:** *disciplina militare* je „vojenská kázeň“ (034, 060, 079, 081, 104), jen na 053 „vojenské umění“. Na 053 a 104 by smyslu lépe odpovídalo „umění“; k rozhodnutí pro celou knihu, neměněno.
- **Přesahuje dávku:** popisy obrazců mají pro skupiny za sebou „zástup“, pro mužstvo vedle sebe v čele „řada“; na 123 sjednoceno, popisy na 125–135 (P6) je dobré srovnat stejně.

## Návrhy hesel
Žádné.
