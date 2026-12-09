# 3. revize – Solms 1559, dávka K3A (`3-erb-solms`, `3-titul`, `3-titul-v`, `3-001r`–`3-013r`)

Revize podle `zdroje/ZADANI_REVIZE3.md`: jen proti přepisu `de` v YAML, bez skenů a OCR. `de`, struktura bloků, `id`, `sken`,
`pokracovani`, `stav` a `overeno_clovekem` jsou beze změny. Sousedy `087v` a `3-013v` jsem jen četl. Návaznost `3-013r` → `3-013v` sedí.

Ověření: `over_strany.py … --prisne` → **28 stran, 0 chyb, 0 varování**; `over_glosar_odkazy.py` → **0 nefunkčních odkazů**.

## 1. Změny po stranách

**Věcné opravy překladu**
- `3-004r`: *so ein Zeugmeister ein Rathschlag weiß*: „zná válečnou radu“ → „ví o usnesení rady“, slovo „válečnou“ bylo přidané; stejně dále „usnesení rady udržet v tajnosti“.
- `3-009r`, odst. 1: *ist jnen zubeuelhen*: „jim má být veleno“ (obrácený smysl) → „se jim mají [děla] přidělovat“.
- `3-009r`, odst. 2: *so steht doch grösser gefahr darauff, dann auff keinem menschen*: „je ve větším nebezpečí než kdokoli jiný“ → „spočívá na něm větší nebezpečí než na kterémkoli jiném člověku“.
- `3-009v`: *so hat mann derselbigen ein oder zwen mit jrem geschütz darzů zuuerordnen*: „má po ruce jednoho či dva takové muže, aby je tam … vyslal“ → „lze k tomu přidělit jednoho či dva z nich i s jejich děly“.
- `3-008r`: *verlegen* „zaopatřit“ → „vydržovat“ (jako na `3-007r`); *laut seiner pflicht* „podle své povinnosti“ → „podle svého závazku {pflicht}“, aby text odpovídal heslu.
- `3-006v`: *sein beuelch … außgerich*: „jeho velení“ → „jeho povinnosti“ (sjednoceno s 2. revizí).
- `3-005r`: *zu der Arcolorei oder Monition*: „neboli munici“ → „či k munici“.
- `3-002r`: *es ist etwas das jhm gleich lauttet*: „zní to podobně“ → „zní to věrohodně“.
- Výzbroj: *Kriegßrüstung / rüstung* „výstroj“ → „výzbroj“ podle poznámky hesla `zbroj` (`3-titul`, `3-003v`, `3-008r`).
- `3-010v`, nadpisy: „podřízeny pod něj“ → „mu mají být podřízeny“; „úřad, pravomoc a povinnosti“ → „úřad, povinnosti a úkoly“ (*Ampt / Beuelch vnd außrichtung*, jako `3-008r`).

**Plynulost** (souhrnně): drobné úpravy v `3-004v` (12. bod, rozbitá vazba „takže by“), `3-006r` (27. bod: „pracovat napřed pro celý válečný lid“) a `3-009v`.

**Odkazy `{}`**
- Odebrány duplicity (totéž heslo na stránce): `3-001v` {Kriegsuolck}, `3-006r` {quastitores}, `3-010v` {Schantz}, `3-011r` {Quastitores}, `3-012r` {büchsen}, `3-012v` {büchsen}, `3-013r` {Regiments Obersten}.
- Odebrány odkazy, které vedly na heslo s jiným významem (homonyma):
  - `3-002r` {kuntschafft} vedl na `svedectvi`, v textu jde o výzvědy;
  - `3-007v` {Salpeter} vedl na `ledek`, v textu jde o ledkaře;
  - `3-009v` {Zeug} vedl na `zeug` (výzbroj a dělostřelectvo), v textu jde o nářadí.
- Odkazy přesunuté nebo upravené:
  - `3-001r` {Geschütz} přesunut z „velké dělostřelectvo“ na „děla“;
  - `3-008v` „ve zbrojnici mohutného dělostřelectva {geschütz}“ → „ve zbrojnici s mohutnými děly {geschütz}“;
  - `3-011v` {losiern}: „tábořit“ → „ubytovat“ (heslo `losament`).
- Doplněné odkazy:
  - `3-titul`: {Wehren}, {Schwefel};
  - `3-001r`: {friden}, {Flecken}, {Ampts}, {Schwefel}, {Kolen} („dřevěné uhlí“);
  - `3-001v`: {Ämptern};
  - `3-004r`: {friedens}, {ampt};
  - `3-006v`: {Ampt}, {Instruction};
  - `3-007r`, `3-008r`: {Instruction} (místo „poučení“ nyní „instrukce“);
  - `3-007v`: {Landtschafft}, {Ritterschafft};
  - `3-008r`: {Landtschafft};
  - `3-008v`: {Oberkeit};
  - `3-009v`: {Flecken};
  - `3-010v`: {Ampter}, {Flecken};
  - `3-012v`: {ampt}.

**Poznámky**
- Zkráceny a zbaveny technických poznámek o značkách v `de`: `3-003r` pozn. 1, `3-004v` pozn. 1 a 2, `3-011r` pozn. 1 a 2 (pozn. 2 nyní odkazuje na [[3-006r]]).
- Přepsány: `3-010r` pozn. 2 (obě možná čtení *die müssen vnderhalten*) a `3-011v` pozn. 1 (zpřesněna podle textu `050r`, s citací *stehet den Zeugmeistern zů*).
- Zrušena `3-012v` pozn. 1, protože opakovala heslo `stitovy-vuz`.

Beze změny: `3-erb-solms`, `3-titul-v`, `3-002v`, `3-003r` (kromě poznámky), `3-005v`, `3-010r` (kromě poznámky), `3-012r` (kromě odkazu).

## 2. Rozhodnutá stará sporná místa (z `revize2-kniha3-A.md`)
1. **`3-009r`**, *Oberster* nad oddílem děl: ponecháno „plukovník“. Podle závazného rozhodnutí v ZADANI_REVIZE3 platí výjimka jen pro Devátou knihu.
2. **`3-006v`**, *er wol aber in dem vngefahrt sein* → „za to však ručit nemůže“ s pozn. 1: ponecháno. Výklad podle formule *on gefärde* odpovídá kontextu, protože ručit může jen za poctivost a píli.
3. **`3-006r` / `3-011r`**, 500 osob *in 5. theil* po 20: chyba tisku, zůstává s poznámkami. Poznámka na `3-011r` nyní jen odkazuje na `3-006r`.
4. **`3-004v`**, 9. bod *des Feurwerck*: ponechán věrný překlad s poznámkou, která je nyní zkrácená. Překlad podle domnělého *Fuhrwerck* by byl spekulace.
5. **`3-003r`**, *mit gelt vberhalten*: ponecháno „držet jen penězi“. Kontext (tyran nemá ochotné lidi, musí je udržet penězi) podporuje toto čtení víc než „přeplácet“.
6. **`3-011v`**, pozn. 1 o rozporu s `050r`: ověřeno v textu `050r` (*stehet den Zeugmeistern zů*; vozy s děly se předávají *dem wagenburgmeister*). Rozpor je skutečný, poznámka je zpřesněna.

## 3. Sporná místa k rozhodnutí
- **`3-001v` / `3-003r`**, *gemein Man* → „prostý muž {gemein Man}“ (`3-003r`) vede na heslo `obec`, jehož poznámka mluví o samosprávném mužstvu praporce. Tady jde o „prostého člověka“ obecně. Návrh: odkaz ponechat jen tam, kde jde o vojenskou obec, a tady ho zrušit. Zatím jsem ho ponechal, protože tvar v hesle je.
- **`3-010r`**, *daß ein Herr sein Geschütz wol spandt / damit er fürderlich von den Feinden vnd weg komen mag* → „aby se mohl rychle dostat od nepřátel pryč“. Smysl by mohl být „k nepřátelům i od nich“ (viz Podezřelá místa). Pokud to sken nepotvrdí, nechat.
- **Geschütz = „dělostřelectvo“**: kolektivní *Geschütz* se v knize běžně překládá „dělostřelectvo“, ale heslo `delo` má jen tvary „dělo“. Na svých stranách jsem odkazy přesunul na „děla“. Je potřeba rozhodnout, zda do `hledat` hesla `delo` povolit i „dělostřelectvo“ (viz návrhy).

## 4. Podezřelá místa přepisu (`de` neměněno)
- **Značky poznámek uvnitř `de`**: `3-002r` *vngesichlichkeit[^1]*, `3-002v` *weiteterm[^1]*, *berathschlag[^2]*, `3-003r` *geschlicklicheit[^1]*, `3-003v` *gerodnet[^1]*, `3-004v` *sein.[^1]*, `3-006r` *Zeugmeisten[^4]*, `3-006v` *außgerich[^3]*, `3-008v` *kein[^1]*, `3-009r` *persein[^1]*. Je to formální vada a značky z `de` by asi měly zmizet. Rozhodne správce.
- `3-010r`: *von den Feinden vnd weg komen* – možná *zu den Feinden vnd weg* nebo vypadlé slovo.
- `3-010v`: *zuschansen* (za *zuschantzen*), dále stažené tvary *wanner*, *danner* (= *wann er*, *dann er*). Pravděpodobně jde o tisk.
- `3-007r`: *Landtsschafft* (vložené *-s-*), tvar chybí v glosáři.
- `3-011r`: *so deck sie wol* (za *decken*); `3-012r`: *dücken* (za *decken*). Obojí má poznámku.

## 5. Chyby struktury
Žádné jsem nenašel. Formální nejednotnost virgulí (`wirt/ er` vs. `wirt / er` od `3-010r`) trvá, viz 2. revize.

## 6. Návrhy do glosáře

| id | cs | de | kategorie | pozn |
|---|---|---|---|---|
| `zemske-stavy` (doplnění) | zemské stavy | + Landtsschafft | osoby | tvar z `3-007r` |
| `zved` / `svedectvi` | zvěd / výzvědy | kuntschafft | – | Tvar *kuntschafft* (`3-002r`, výzvědy) se normalizuje na `svedectvi`. Navrhuji ho přiřadit k `zved` nebo dát do `bez_odkazu`. |
| `vyzbroj` (nové, nebo rozdělit `zbroj`) | výzbroj | Kriegsrüstung, Kriegßrüstungen, rüstung, zurüstung | zbrane | Ve 3. knize jde vždy o výzbroj a vybavení děl, ne o brnění. České „výzbroj“ teď vede na heslo „zbroj“. |
| `delo` (hledat) | dělo | Geschütz | delostrelectvo | Povolit „dělostřelectvo“ pro kolektivní *Geschütz* (*ein groß / gewaltig Geschütz*), nebo to aspoň uvést v poznámce. |
| `zeug` (pozn.) | výzbroj a dělostřelectvo | Zeug | – | Doplnit význam „nářadí, materiál, postroj“ (*Zeug vnd rüstung*, *allen Zeug zu den Pferden*, `3-005v`, `3-009v`), který se neodkazuje. |
| `ledkar` (nové) | ledkař | Salpetersieder (*Salpeter* ve výčtu řemesel) | osoby | `3-007v`: *giesser/ puluermacher Salpeter/ Wagner…* |
| `obec` (pozn.) | obec | gemein Man | jednotky | Rozlišit *gemein Man* ve smyslu „prostý člověk / prostý voják“ (`3-001v`, `3-003r`) od vojenské obce. |
| `vozovy-pacholek` (nové, trvá z 2. revize) | vozový pacholek | wagen Knecht | osoby | `3-005r` |
| `urad-vojensky` (pozn., trvá z 2. revize) | úřad | Ampt, Ampter | – | Doplnit význam „územní správní okrsek“ (`3-005v`, `3-007r`, `3-008r`). Tam jsem odkaz záměrně nedával. |
| `pflege` (nové, trvá) | správa (pflega) | Pflegen | mista | `3-007r` |
| `instrukce` (pozn.) | instrukce | Instruction | sluzba | Poznámka „zde k přehlídce“ je příliš úzká. Obecně jde o písemný pokyn pána (u Solmse i zbrojmistrovi a šlechticům u dělostřelectva, `3-006v`–`3-008r`). |
