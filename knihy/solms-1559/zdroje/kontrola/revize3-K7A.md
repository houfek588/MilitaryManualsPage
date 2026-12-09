# 3. revize – Solms 1559, dávka K7A (Sedmá kniha, skeny 546–565)

Strany: `7-erb-solms`, `7-titul`, `7-001r` – `7-009r` (19 stran). Pracováno jen s `de` v YAML, bez skenů; `de`, struktura bloků
a `stav` beze změny. Sousedé 6-027r a 7-009v jen čteny (žádná věta nepřechází přes hranici dávky).
Kontrola: `over_strany.py … --prisne` → **0 chyb, 1 varování** (7-003r *fein* = „pěkně“, falešný poplach);
`over_glosar_odkazy.py knihy/solms-1559` → 0 nefunkčních odkazů.

## Změny po stranách
| Strana | Věcné opravy / plynulost | Odkazy `{}` | Poznámky |
|---|---|---|---|
| 7-erb-solms | – | – | – |
| 7-titul | – | − `Rüstung` (= výzbroj, ne zbroj) | – |
| 7-001r | – | − `Rüstung` (výzbroj); + `streit Wagen` (bojový vůz) | – |
| 7-001v | – | − `vorwart` (vedl na „předvoj“, jde o přední hlídku), − `Droß` (2. výskyt), − `hauffen` (dupl. hesla šik); + `bestallungs` | – |
| 7-002r | *Item* „Dále: těchto … se nazývá“ → „Dále se těmto 2000 knechtům říká …“; *ist recht daruon geredt* „Správně se na to odpovídá takto“ → „Ptá se právem; rozumět se tomu má takto“ (souvisí s následujícím *das ist auch ein billich frag* „I to je oprávněná otázka“); „ostatní dělostřelectvo“ → „ostatní děla“; „vozy s výzbrojí“ → „výzbrojní vozy“ (heslo); „znalců války“ → „znalců válečnictví“ (heslo) | + `vorzug`; − `rüstung` (výzbroj), − `Büchsen Schlangen` (dupl. kulverina), − `geschütz` (dupl. dělo), − `ordnung` (dupl. šik) | pozn. 1 přepsána: 2000 + 4000 + 4000 už dává všech 10 000 knechtů, 4. odstavec je tedy zdvojená varianta 3. (dosavadní tvrzení, že se součty nekryjí, bylo chybné) |
| 7-002v | *die Krieg vnd Ordnung auch von jnen herkommen* „války i šiky“ → „války i [válečné] řády“ | + `Geschwader` (švadrona); − `rüstung` (výzbroj) | pozn. 1 zkrácena (zmínka o *wanner* zbytečná, `de` má *wann er*) |
| 7-003r | „jaký je pochodový šik … sestaven“ → „jak je …“ (gramatika); dlouhé souvětí rozděleno („Rovněž si má zapsat ty, kdo vedou jezdce…“) | − `Stants` (heslo *stav* = vydržování, zde hodnost/postavení), − `Rüstung` (výzbroj), − `Kriegßuolck` (dupl. válečný lid) | – |
| 7-003v | – | − `zug` (heslo tažení; zde pochod), − `Rüstung` (výzbroj); + `Kriegßleuten`, + `Ampter` (nadpis) | – |
| 7-004r, 7-007v | popis karty 1 „polní plukovník“ → „polní hejtman“ (souhlas s tabulkou a rozhodnutím *Veldoberster* = polní hejtman) | – | – |
| 7-006v | – | − `rohrn` (heslo hlaveň; v textu „ručnice“) | – |
| 7-004v, 7-005r, 7-005v, 7-006r, 7-007r, 7-008r, 7-008v, 7-009r | bez změn (překlad i čísla ověřeny: 7-006v součet 2000+500+1500+500+500 = 5000 koní souhlasí) | – | – |

## Rozhodnutá stará sporná místa
- **7-002r zdvojený odstavec o 4000 knechtech** – z textu: 2000 (ztracený houf) + 4000 (s předvojovou korouhví) + 4000 (u hlavního houfu)
  = 10 000, 4. odstavec je tedy omylem ponechaná varianta 3. odstavce (jiné druhy děl). Překlad doslovný, poznámka opravena.
- **7-001v součet 1970 místo 2000 koní** – přepočteno (100 + 200 + 100 + 1500 + 70 = 1970); poznámka správná, ponechána.
- **7-001v *zwischen jm vnd dem Renfanen vnd vorzug dauorn*** – ponechán neutrální překlad s pozn. 2 (předvojová korouhev jede podle
  dalšího textu za malým předvojem, takže smysl poznámky sedí).
- **7-titul *Veldoberster*** – už „polní hejtman“ podle rozhodnutí 2026-12-03; sjednoceny i popisy karet 7-004r a 7-007v.
- **Droß** – glosář už má *Droß* u hesla `trén`; odkazy vedou správně.
- **7-006r *oberster Artoloreimeister*** = „nejvyšší zbrojmistr“ ponecháno (heslo `zbrojmistr`).

## Sporná místa k rozhodnutí
1. **7-009v (dávka K7B)** – karta 1 *Veldoberser* má stále „polní plukovník“ (✗ podle hesla `polni-hejtman`), popis obrázku
   uvádí „polní plukovník … nejvyšší polní hejtman“; karta 2 *Artoloreimeister* sjednotit se 7-006r („nejvyšší zbrojmistr“/„zbrojmistr“).
2. **7-009r písmena A/B** na kartách pěchoty – význam z textu nelze určit, poznámka ponechána.
3. **Tabulky nápisů karet (7-004r, 7-007v)** – `{…}` jsou v normalizované podobě (*{Veltoberster}*, *{Wagenburg meister}*,
   *{Capitan der Justitien}*), ne verzálkami tisku (*VELTOBERSTER*, *WAGENBVRG MEISTER*, *CAPITAN DER IVSTITIEN*); verzálkové tvary
   s *V* za *U* a *I* za *J* by v glosáři nenašly heslo. Ponecháno – navrhuji to pro karty brát jako přípustnou výjimku.
4. **7-002v *die Spiesser zu fuß*** – přeloženo „pěší kopiníky“ (paralela k jízdním *Spiesser*); alternativa „pikenýry“ (heslo `pikenyr`).

## Podezřelá místa přepisu
Nová nenalezena. Známé tiskové chyby v `de` mají poznámky: *Carnelius* (7-titul), *Knech* (7-001v), *aller zu gehörte gehn* (7-002r),
*verdiessen* (7-002v), *veldhaptman*, *Juiorta* (7-006r), *Ritmeiser*, *fünffhunhert* (7-006v).

## Chyby struktury
Nenalezeny.

## Návrhy do glosáře
| id | cs | de | kategorie | pozn |
|---|---|---|---|---|
| hlavni-houf (úprava) | hlavní houf | gewaltig Hauff, gewaltig hauff | jednotky | tvar *gewaltig hauff* je nyní u hesla `sik`; v 7. knize jde i o hlavní houf jízdy – rozšířit pozn. („hlavní voj pěchoty i jízdy“) a tvar přesunout |
| zbroj (úprava) / vyzbroj (nové) | výzbroj | Rüstung, rüstung (ve smyslu vybavení, vozů, děl) | zbrane | v 7. knize je *Rüstung* všude výzbroj; tvar zatím vede na „zbroj“ – zvážit samostatné heslo nebo `bez_odkazu` |
| hlaven (úprava) / rucnice | ručnice | rohrn, Rohr (u střelců) | zbrane | *Schützen mit langen rohrn* (7-006v) = střelci s dlouhými ručnicemi; tvar vede na „hlaveň“ |
| predni-hlidka (nové) | přední / zadní hlídka | vorwart, nachwart, zu seiten Warten | sluzba | jízdní hlídky malého předvoje a zadního voje (7-001v); *Vorwarth* je nyní u hesla `predvoj` |
| generalni-vachmistr (nové, nebo tvar k `vachmistr`) | generální vachmistr | General Wachtmeister | velitele | 7-001v |
| kapitan-delostrelectva (nové) | kapitán dělostřelectva | Capitan der Artolorey, CAPITAN DER ARTOLOREY | velitele | karty 7-004r, 7-007v |
| kara (nové) | kára | Karn, karn | zbrane | dvoukolý vozík na prach a koule (7-001r, 7-001v) |
| delostrelecky-vuz (nové) | dělostřelecký vůz | Artoloreiwagen | delostrelectvo | 7-titul, 7-001r, 7-003v |
| markytan (tvar) / markytansky-vuz | markytánský vůz | Marcatantenwagen, Macatanten wagen, Marcatanten wagen | zold | 7-titul, 7-001r, 7-003v |
| vozova-hradba (tvar) | vůz vozové hradby | Wagenburgwagen | opevneni | 7-007r |
| munice (nové) | vůz s municí | Monition wagen | delostrelectvo | 7-007r |
| karetni-hra (tvar) | karetní hra | Kriegßkarten | sluzba | 7-001r |
| stav (úprava) | – | Stants | – | *hoch vnd niderst Stants* (7-003r) = hodnost/postavení; tvar by se neměl vázat na heslo „stav“ (vydržování) |
| osoby | Himilkón, Hasdrubal, Syfax, Karthalo, Magón, Filip V. Makedonský, Juba I., Bocchus, Micipsa, Hiempsal, Saburra | Himilco, Astrubal, Syphax, Cartalo, Mago, Philippus Macidonie Rex, Juba, Pochus, Micipsa, Hiemsalem, Sabura | osoby | jména na kartách 7-006r/v; k `jugurtha` doplnit *Juiorta*, ke `scipio` *Carnelius* |
