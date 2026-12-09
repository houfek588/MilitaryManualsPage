# 3. revize – Solms 1559, dávka K1A (`1-001v`–`1-013v`, skeny 10–36)

Podle `zdroje/ZADANI_REVIZE3.md`: jen proti přepisu `de` (bez skenů), `de` ani struktura bloků nezměněny, `stav`
a `overeno_clovekem: false` beze změny. Sousední `1-014r` jen čten (návaznost sedí).
Ověření: `over_strany.py … --prisne` → 27 stran, 0 chyb, 0 varování; `over_glosar_odkazy.py` → 0 nefunkčních odkazů.

## Přehled změn podle stran

| Strana | Věcné opravy / plynulost | Odkazy {} | Poznámky |
|---|---|---|---|
| `1-001v`, `1-erb-cisare`, `1-jezdec`, `1-002r`, `1-002v` | bez změn (překlad i popisy v pořádku) | – | – |
| `1-003r` | *mit aller ernstlichsten Rüstung* „nejvážnější“ → „nejdůkladnější výzbrojí“ | + Kriegs ordnung (nadpis), Kriegs Amptern | – |
| `1-003v` | – | + Kriegsamptern, Kriegs Regirung; − Kriegsleut (duplicita) | nová pozn. 2 k *zwei mal thůn kan* (doslovné znění + smysl); *bedach* → pozn. 3 |
| `1-004r` | „římský válečný řád a správa“ → „římská válečná správa a řád“ (pořadí podle *Kriegs regirung vnd Ordnung*) | + Kriegs regirung, Kriegs Ampter | – |
| `1-004v` | – | + Kriegs regierung | – |
| `1-005r` | – | + Kriegßregirung, Kriegßordnung, Reich; − Kriegsrüstung v nadpisu (duplicita k b1) | – |
| `1-005v` | – | **− Büchsen** (vedlo na „dělo“, jde o pušky jízdních střelců); − Kriegßleut, − regiment (= kázeň); + Armbrosten, Kriegßordnung, Pferde, Reich | zrušena pozn. 2 o počítání „koní“ (opakuje heslo `kun`) |
| `1-006r` | *solches Kriegßuolck* „všechen válečný lid“ → „válečný lid“ (přidané „všechen“) | + Reich; − Kriegsleut, Harnisch (duplicity) | – |
| `1-006v` | *Junckern* „zemané“ → „junkři“ (heslo `junkr`); *Buben* „pacholci“ → „pacholata“ (heslo `pacholek` = pachole); *Klepper* „klusáky“ → „klepry“; *etwan zwei Pferdt* „sotva dva“ → „třeba jen dva“; větná oprava „vychovávali se a mívali dobří knechti“; „v cviku“ → „ve cviku“; doplněno „a“ v souvětí *einer jeden zeit jhre gerechtigkeit thet / vnd das nöttigst…* | + Junckern, Pferdt, gewehr, Klepper, Reich | zrušena pozn. o *Junckern* (opakovala glosář), přečíslováno |
| `1-007r` | *jhre eigene Junckern sein* „sama sobě pánem“ → „sama sobě junkrem“ | − Harnisch, − Regiment (= kázeň); + Kriegßordnung, Kriegßampter | – |
| `1-007v` | *gůten verstendigen Kriegßleuten* „zkušenými“ → „rozumnými válečníky“ | + Kriegs Ordnung, Kriegßampter; − Kriegßleuten (duplicita), − Regiment (= kázeň) | – |
| `1-008r` | – | – | pozn. 2 zkrácena (vypuštěna zmínka o OCR) |
| `1-008v` | *billich* „slušné“ → „náležité“ | + hohen Empter | – |
| `1-009r` | – | − Artickel (články, ne artikulní list); + hohen Emptern | – |
| `1-009v` | *finantz* „peněžní machinace“ → „peněžní finty“ (shoda s heslem `finta`) | + Kriegs Ordnung (nadpis); − Regiment (= kázeň) | – |
| `1-010r` | 2. výskyt *Fendlin* (jízda) „praporců“ → „korouhví“ (jednotně se začátkem odstavce) | – | – |
| `1-010v` | – | − bestallung, Harnisch (duplicity); + Küriß, pferden | – |
| `1-011r` | – | + Kriegßordnung; − gemustert (duplicita) | odkaz na `1-015v` převeden na `[[1-015v\|list 1-015v]]` |
| `1-011v` | – | + Kriegßordnung, Pferdt, Junckern; − Musterung, MusterHerr (duplicity) | – |
| `1-012r` | *auff dem platz* „na tržišti“ → „na tom prostranství“; *nach der billichkeit* → „náležitě“ | + Pferdt, Junckern, Kriegßordnungen, Scharmützeln; − Zügen, Reuter (duplicity) | – |
| `1-012v` | *wie die Kriegßuerstendigen* „znalci války“ → „znalci válečnictví“ | + Kriegßordnung, Kriegßuerstendigen, Kriegßregirung; − Feldleger (duplicita) | značky poznámek před čárku |
| `1-013r` | negramatické „usnesly … všech národy“ → „se na této válečné správě a řádu usnesly … všechny národy“ | + Oberkeit | – |
| `1-013v` | „znalci války“ → „znalci válečnictví“; *billich* → „náležité“; *Jstitien* „soudů“ → „justicí“ | {Kriegßherrn} → {Krigßherrn} (tvar nestál v `de`); + Kriegßuerstendigen; − Regimenten, Jstitien (duplicity) | – |

Souhrnně: 15 věcných/terminologických oprav překladu, ~6 stylistických drobností; odkazy: 43 přidaných, 23 odebraných
(duplicity, homonyma *Regiment* = kázeň, *Artickel* = článek, *Büchsen* = pušky), 1 opravený tvar; 3 poznámky zrušeny/zkráceny, 1 nová.

## Rozhodnutá stará sporná místa
- **`1-003v` *zwei mal thůn kan*** – ponechán výklad „tolik jako s dvakrát větším válečným lidem, který je neposlušný…“; doslovné znění
  a smysl doplněny v nové pozn. 2.
- **`1-008r` *mit gůt thun werden*** – ponechán výklad „s dobrým výsledkem vykoná“; alternativa „vlastními statky“ zůstává v pozn. 2.
- **`1-010r` *Fendlin* u jízdy** – podle rozhodnutí autora „korouhev“; sjednocen i druhý výskyt v témže odstavci.

## Sporná místa k rozhodnutí (přenesená, bez skenu nerozhodnutelná)
1. **`1-010v`** *das in alweg bei den schützen die langen Reihen anzunemen / verhüt werden* – CS „zabránit přijímání dlouhých řad[^2]“
   (pozn.: smysl nejistý). Ke zvážení i čtení „dlouhé ručnice“ (*Rohre*?) – u jízdních střelců by dávalo smysl; nutno ověřit ve skenu 23.
2. **`1-006r`** *zwei güter mit rüstung* – CS „dva statky i s výzbrojí“. Kontext (náklad na jednoho koně) by lépe nesl „dva dobré [koně]
   se zbrojí“ (*gůter*); 2. revize se opřela o *ü* v tisku. Doporučuji znovu ověřit ve skenu 21.
3. **`1-002v`** podpis *Müntzenberg* (v tisku snad *Min-tzenberg*) – ověřit ve skenu 14; CS „Münzenberg“ je správně v každém případě.
4. **`1-006v`** *Hern* × *Herꝛn* – ověřit ve skenu 19 (na překlad bez vlivu).

## Podezřelá místa přepisu
Nová nezjištěna. Tiskové tvary už vysvětlené v poznámkách (*nachtheilt*, *ordunng*, *bedach*, *Teuschlandt*, *kreigen*, *allergedigst*,
*aufferganene*, *außtürcklicher*, *auff der vertrawen*, *Krigßregirnng*, *Jstitien*, *Deiner*, *gnaden)*) ponechány.

## Chyby struktury
Žádné nezjištěny.

## Návrhy do glosáře
| id | cs | de | kategorie | pozn |
|---|---|---|---|---|
| `delo` (úprava) / `rucnice` | – | *Büchsen* | zbrane | Tvar *Büchsen* vede vždy na „dělo“; u jízdních a pěších střelců (*Rüstung der Büchsen*, `1-005v`) jde o pušky. Zvážit přidat *Büchsen* do `bez_odkazu` a odkazovat jen složeniny, nebo nové heslo „puška“. |
| `strana-sporu` (doplnění) | strana (sporu) | + Partheien | pravo | *Partheien* nyní vede na `vyprava` (výprava); v soudních pasážích (`1-013r`, `1-013v`) jde o strany sporu – nutno rozlišit (např. `bez_odkazu` pro *Partheien* a ruční odkaz). |
| `artikulni-list` (pozor) | – | *Artickel* | pravo | Samotné *Artickel* = „článek, bod“ (`1-009r`, `1-010r`, `1-011r`, `1-012v`), ne artikulní list; zvážit vyřazení holého tvaru z hesla. |
| `finta` (pozn.) | finta | finantz | zold | Doplnit, že v 1. knize jde o „peněžní finty“, lichvářské machinace velitelů a zásobovatelů. |
| `pluk` (pozn.) | – | Regiment | jednotky | V 1. knize *Regiment halten / leiden* = kázeň – odkazy tam odstraněny; pozn. hesla to již uvádí. |
