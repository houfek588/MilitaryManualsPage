# Revize R1 – titul, věnování 1–10, fol. 1 r – 5 v

Strany: `titul`, `venovani-1` … `venovani-10`, `001r` … `005v` (21 stran). Všechny `stav: zkontrolovano`, `overeno_clovekem: false`.
Přepis `de` ověřen proti skenům (`scratchpad/hoh/pdf/i005–i030.jpg`, sporná místa výřezem): bez chyb přepisu,
iniciály (GEstrenger, ERstlich), kustody a signatury v pořádku, slova přes hranici stran na správné straně.
Kontrola: `over_strany.py … --prisne` 0 chyb, 2 varování (003r „fein ordentlich / fein kurtz“ – správné slovo, ne OCR);
`over_glosar_odkazy.py` 0 nefunkčních odkazů (495).

## Opravy

| strana | změna |
|---|---|
| titul | doplněn odkaz „polnímu písaři {Feldschreiber}“ (podle ZADANI_REVIZE) |
| venovani-4/5 | souvětí „Wann dann dem also … Hab ich … nicht lenger hinderhalten“ uhlazeno: „a protože mě mezitím … žádali“ → „a když mě mezitím“ (souřadné s „Když se tedy věci tak mají“); vložka oddělena pomlčkami; „posloužím“ → „se tím … poslouží“ (*gedienet sein sol*); zdvojené „nýbrž“ a kostrbaté „Neboť protože“ → „ale … Protože totiž“ |
| venovani-6 | „A tak, jak lze předpokládat, nebude nikdo“ → „Také nebude, jak lze předpokládat, nikdo“ (*So wirt auch*) |
| venovani-7 | „podle toho … zvykem“ → „při tom zvykem“ (*solchem nach*); „nechtěl jsem ani neměl tento zvyk opomenout, nýbrž jsem ho chtěl také zachovat“ → „nemohl jsem ani nechtěl tento prastarý zvyk pominout, nýbrž jsem se ho chtěl tímto také držet“ (*nicht vmbgehen sollen noch wöllen*) |
| venovani-8 | „Nemám, nemohu ani nesmím tedy pochybovat“ → „Proto nemám, nemohu ani nechci pochybovat“ (*Also … sol, kan oder mag*) |
| 001r | nadpis: odkaz sjednocen na celé heslo „hejtmanského písaře {Hauptmanns schreiber}“ (dříve dva dílčí odkazy); z pozn. 1 vypuštěna zmínka o iniciále |
| 004r | „vnd setz nun gnug Personen hinzu“ – *nun* = *nur*: „a připiš tam dost osob“ → „a osob tam klidně připiš dost“ (navazuje na 004v: nebude-li je komisař chtít, škrtne je) |
| 004v | „Commissari Musterherren“ jako apozice v pomlčkách; pozn. 3 (*Gassen*) zbavena nedoložené „uličky mezi dvěma řadami velitelů“ |
| 005r | věta o značce střelce: „ke čárce takto: H. – a čtvrtý“ (pomlčka se pletla se značkou) → „a to k čárce takto: H.; a čtvrtý“ |

Výpočty: 005r přeplatky ověřeny (žold 4 zl.; i½ → 4 + 6 = 10 zl., j → 4 + 4 = 8 zl.; vj = 24 zl.) – souhlasí.
Značky podle ZADANI_REVIZE: `ʒ`/`½`, malé římské číslice, „—“ před jménem – v pořádku. Párování 1 : 1 a
`pokracovani` ověřeny podle odsazení na skenu (005v začíná bez odsazení → pokračování 005r správně).

## Sporná místa (k rozhodnutí)
1. **001v – částky běžného „3. kr.“, „2. kr.“ vs. „1. Kro.“ a „30. cr.“** – tisk jasně *kr.*; jako krejcary jsou nepřiměřeně
   malé (běžné bývalo kolem 1 zl.), možná koruny. V cs ponecháno „kr.“ s vysvětlující poznámkou 3. Návrh: ponechat.
2. **003v „ins rot Register“** – přeloženo „rotní rejstřík {Register}“, poznámka uvádí i doslovné „červený rejstřík“.
   Návrh: ponechat; až se v dalších dávkách objeví *Rottregister*, sjednotit odkazem.
3. **titul „rechtem Feldschreiber“** – sken čte *rechtem* (zdobné písmo), `kniha.yaml` → `podtitul` má „rechten“.
   Návrh: v kniha.yaml opravit na „rechtem“ (needitováno, mimo dávku).
4. **venovani-5 „beschemet“, venovani-2 „angeben“** – tiskové chyby za *bescheinet* / *angehenden*, ponecháno v de,
   vysvětleno poznámkou. Bez změny.
5. **004v „dem Commissari Musterherren / oder jhrem Schreiber“** – *Commissari* je italský plurál a *jhrem* plurál,
   ale člen *dem* singulár; v cs singulár „komisaři“ (shodně s „Wils der Commissari“). Možné i „komisařům“.
6. **kniha.yaml** – `poznamky_k_prekladu` stále uvádí Wachtzedel = „strážní cedule“, Paßport = „pas“ a tiskaře
   „z Göppingen“; platí glosář a ZADANI_REVIZE (strážní lístek, průvodní list, Güglingen). Navrhuji kniha.yaml sjednotit.

## Hranice dávky
- Začátek: `titul` je první strana knihy – bez předchůdce.
- 005v → 006r: „…daß er fleissig darauff mercke /“ | „vnd wann man verlißt …“ – 006r má `pokracovani: true`,
  česká věta navazuje („…aby si ho dobře zapamatoval“ | „a až se [to jméno] přečte…“). V pořádku.

## Návrhy do glosáře (needitováno)
| tvar | cs | pozn. |
|---|---|---|
| Kriegsübung | válečné cvičení | doplnit tvar (glosář má jen *Kriegsvbung*; venovani-2) |
| Commissarij | komisař | tvar s -ij se nenormalizuje (004r) |
| HackenSchütz | střelec z hákovnice | doplnit tvar (005r) |
| Paliten | lístek (verbovní) | k heslu propustka (*Bolleten*) nebo samostatně (001v, 002r) |
| Petent, Petenten | patent | nové heslo (001r) |
| Raittung | vyúčtování | nové heslo (001v, 002r) |
| Achseln | náramenice | doplnit tvar (glosář má *Achsseln*; 002v) |
| Fleschen | prachovnice | doplnit tvar (002v) |
| Sturmhuet | útočná přilba | doplnit tvar (003r) |
| Schützen Hauben | střelecká přilba | nové heslo (002v) |
| forder blat, vorblat | přední list (stav) | nové heslo, souvisí se *Staat* (004r, 004v) |
| gut machen | uznat (při přehlídce) | nové heslo (005r, 005v) |
| Gassen (přehlídka) | ulička | pozor: tvar *gassen* teď vede na „právo dlouhých pík“; v přehlídkovém smyslu odkaz nedávat, případně `bez_odkazu` |

Osoby a místa: viz `preklad-H1.md` (beze změny).
