# Revize – dávka H (081v–092v, skeny 163–185)

Všech 23 stran jsem porovnal s plnými skeny IA (`full/max`). Sporná čtení jsem ověřil výřezy. Každý blok `cs` jsem
prošel proti `de`. Všechny strany mají `stav: zkontrolovano` a `overeno_clovekem: false`.
Výsledek `over_strany.py --prisne`: 0 chyb, 14 varování. Všechna varování jsou falešná hlášení „ſ/f“ u tvaru „fe“
(= fece), ověřeno ve skenu. Kontrola odkazů do glosáře (funkce z `over_glosar_odkazy.py` spuštěné jen na
stranách dávky) hlásí 0 nefunkčních odkazů.
Celý `over_glosar_odkazy.py` teď na knize spadne kvůli chybě YAML v cizích stranách: 107v, 116v, 119r, 122r,
163r, 163v, 166v (jiné dávky, needitoval jsem je).

Členění (jedna tercína na blok), hranice stran ani nadpisy jsem kromě sjednocení podle zadání neměnil.
Strany navazují: 081r/081v i 092v/093r mají hranici mezi tercínami, takže `pokracovani` není potřeba.
Na 092v končí věta čárkou a 093r začíná „neboť“.

## Přehled změn

| Strana | Přepis (`de`) | Překlad a poznámky |
|---|---|---|
| 081v | – | „bassa fera“ = i malé zvíře; doplněn odkaz {campo} |
| 082r | – | „Basta chel porti“ = stačilo, aby [kmen] unesl [muže]; časy sjednoceny; {campo} |
| 082v | – | tercína o Slovanovi přeformulována; „dir non si po quanto gioua“ = pomáhá víc, než se dá vypovědět |
| 083r | – | „torgli il porto“ = vzít *městu* přístav; „inchiauato“; {campo}, {correria} |
| 083v | – | „non porse la uista a linsidie di fuor“; „squadrandol“ = proud rozrazit oddíly [jezdců] (souvisí s pozn. 6); {campo} |
| 084r | – | „nulla lassero che non sia scritto“ = nic nenechám nezapsáno; „largumento hebreo ua con fallatia“ = židovské podání klamně vykládá [jako zázrak]; {campo} místo {exercito} (exercito není tvar hesla) |
| 084v | **glinduttia → glindutia** (sken) | nadpis „Kapitola pátá.“, poznámka „V obsahu (Tabula): …“ s textem Tabuly; {duce} |
| 085r | – | „El di passo dissimulatamente“ = přes den se přetvařoval; {campo} |
| 085v | – | {duce}, {lhoste}, {steccato} |
| 086r | – | „jiným uměním“ → „jinou lstí“; nová pozn. 4: „fossaro“ je tisková chyba za „fossato“ (rým lato – serrato), ponecháno; {campo} |
| 086v | – | „fe sonar le trombette“ = dal trubačům troubit; „nel suo piantar lhoste“ = když potají opouštěl nepřítele; spie = zvědové {spie}; {hoste} |
| 087r | – | {campo} |
| 087v | – | nadpis „Kapitola šestá.“, Tabula; „maschare infingarde“ = nehybné strašáky; {uallo}, {steccato} |
| 088r | **apparecchia → apparechia** (sken) | {duce} |
| 088v | – | „Che pero al contro“ – nejspíš *Poro* (Pórós): „kde mu [Pórós] … postavil záštity“, rozšířena pozn. 1; {campo}, {steccato}, {squadre} |
| 089r | – | {duci}, {steccati} |
| 089v | – | „luscir per forza à lor defensi“ = vyjít silou *na jejich ochranu* (ne „proti jejich obranám“); „per fortuna“ = náhodou; {steccato} |
| 090r | – | „su la ripa sua“ = obsadili [protější] břeh řeky; „per lo migliore“; „acqua piu bassa“ = mělčí voda (ne „níže položená“); {campo} |
| 090v | – | {lhoste}, {steccato}, {terra}, {balestrieri} |
| 091r | – | „Kniha pátá.“, „Kapitola první.“ + Tabula; „trasciesi“ = trascelsi (vybral jsem), upravena pozn. 1; {campo}, {duce}, {uallo}, {caualier} |
| 091v | – | „casse“ = opuštěny; {campo}, {uallo}, {steccato} |
| 092r | – | „el quarto de la gente“ = [nepřítel] se čtvrtinou lidí; „scorte“ = doprovody (glosář: doprovod), ne průvodci; spie = zvědové; {campo}, {pallancato}, {spie}, {scorte} |
| 092v | – | „E pascendo i cauai“ = zvláště když se koně pasou (ne „i když“); pukléř → puklíř (glosář); {uallo}, {campo}, {Lhoste} |

Shrnutí: 2 opravy přepisu, asi 20 věcných oprav překladu, 4 nadpisy sjednoceny (2× kapitola slovem, kniha s tečkou,
Tabula v poznámce), 1 nová poznámka, 2 rozšířené nebo upravené poznámky a asi 55 doplněných odkazů `{…}`.
Rozhodnutí z preklad-H: `squadre` a `steccato` teď vedou na správná hesla (oddíl, palisáda), proto jsou odkazy
doplněné. `squadrone` (088r), `duello` a `lite` (089r) a `ponte` (087r, hroty) zůstávají bez odkazu.

## Sporná místa (k rozhodnutí)
- **084r „Gonfia el sasso che è grosso“** – čtení je jisté, smysl ne. Možná je to tisková chyba za „el basso“.
  Ponecháno s poznámkou.
- **085r „Ma se tornasse io fuggerei con ello“** – v CS je „uprchl bych s ním“. Mohlo by to znamenat i „šel bych
  s ním i na útěk“ (obdiv), nebo naopak „utekl bych [před ním]“.
- **086v tercína 1–2** – podmět „Vnaltra uolta aggionse“ navazuje na Sullu a Archeláa z 086r. Lest s trubači,
  kteří troubí noční hlídky, neumím v Frontinovi 1,5 přiřadit. „nel suo piantar lhoste“ jsem přeložil jako „když
  potají opouštěl nepřítele“. Alternativa je „když opouštěl ležení“.
- **087r „subdito à le ponte De Decio“** – ponte = hroty, nebo = punte, vrcholy (Decius držel návrší)? Navrhuji
  ponechat „vydaný [shora] Deciovým hrotům“.
- **087v „sole esser de sei … è doppio“** – smysl nejasný (srovnání se šestkou v kostkách?).
- **088v „Che pero al contro hauea poste i ripari“** – navrhuji číst „Poro“ (Pórós). CS teď zní „kde mu [Pórós] na
  protějším břehu postavil záštity“. Je-li to „però“, pak „neboť [nepřítel] … postavil záštity“.
- **088v „Cosi fu Lindo pur da glihosti excluso“** – „Ind (Pórós) byl oklamán“, ponecháno.
- **090v „Et eran tutti suoi per farli male“** – CS „všichni jeho lidé už se chystali jim ublížit [aby je donutili]“.
  Lze to číst i jako „a [sloni] byli všichni jeho [zbraní], jak nepříteli škodit“.
- **091r „Per una donna che ha testa di bronzo“** – narážku neumím určit. Možná jde o Fortunu nebo o sochu.
- **091v „Ma qui fu uno argento & altroue oro“, „Coraze … in su le stanghe“** – smysl nejistý, poznámky jsou ponechány.
- **091v „el ruppe“** – v tisku je r ve tvaru ɾ (vypadá jako „tuppe“), čtení je jisté.
- **092r „Ma in quel che un fermo sei“** – snad tisková chyba „un“ za „in“. Přeloženo podle smyslu.
- **092v „Aglihosti ardirsi da chi ne fa stima“** – syntax nejasná, ponecháno s poznámkou.
- 088r „trenta miglia“ = 30 000 [mužů] a Hanno jako „bratr“ – Cornazzanova záměna, je vysvětlená v poznámce.

## Návrhy do glosáře
| id | cs | it tvary (doplnit) | kategorie | pozn |
|---|---|---|---|---|
| vojsko | (beze změny) | exercito → už je; doplnit **lexercito** | – | 084r „lexercito“ (sloučený člen) |
| korek | korek | doplnit **suberi** | materiál | 082r „Suberi larghi“ |
| mech | měch (kožený) | **utre, utri, lutre** | výstroj | kožený vak k plavání (082r–082v); odlišit od hesla měch ← mantice (dmychadlo) |
| puklir | puklíř | doplnit **broccoliero** | zbroj | 092v |
| stan | stan | doplnit **padiglon, tende, tenda** | ležení | 085r, 091v |
| lecka | léčka | doplnit **guati** (= agguati) | lest | 087r |
| zved | zvěd | doplnit **explorator, exploratori** | zpravodajství | 085r |
| nasep | násep | doplnit **argin, aggere** | opevnění | 089r, 092v |
| zatarasy | zátaras | **sbarra, sbarrame, sbarramento** (v knize kolize s kolbiště) | opevnění | 091v, 092r, 092v: zátaras ležení (u Kimbrů z vozů, u Scipiona ze soumarských nákladů); kolbiště z knižního glosáře sem nepatří, proto je odkaz vynechán |

## Osoby a místa pro rejstřík (doplněk k preklad-H)
Pórós (088v, pravděpodobně „pero“), Gnaeus Cornelius Scipio Calvus (091v–092r), Mago, Hannibalův bratr (081v, 092r), Camillus, Volskové, Lanuvium (092r). Ostatní seznam je v preklad-H.
