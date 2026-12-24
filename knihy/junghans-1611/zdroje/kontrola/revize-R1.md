# Revize R1 – titul, venovani, predmluva-tiskare-1 až 6, predmluva-1 až 7 (skeny 5–19)

Všech 15 stran `zkontrolovano`. Každá strana byla přečtena ze skenu po třech pruzích a porovnána s `de`, přepis pak ještě
strojově porovnán s OCR (nechybí řádek ani slovo). `over_strany.py --prisne`: 0 chyb, 2 varování, obě planá:
predmluva-1 „fein“ (tak v tisku), predmluva-tiskare-6 poměr délek (rozvedená zkratka *E. E. D.*).
`over_glosar_odkazy.py`: v dávce žádný nefunkční odkaz.

## Opravy
| Strana | Před → po | Důvod |
|---|---|---|
| titul | „jak se při výcviku cvičit se zbraněmi“ → „o válečném cvičení {Trillin}, jak se vycvičit ve zbraních“ | tautologie, termín glosáře |
| titul | pozn. 1 zkrácena (vypuštěn nedoložený nizozemský původ slova), pozn. 3 doplněna o mír 1606 | opatrnost, shoda datace |
| titul | popis dřevořezu | pod věží leze muž s halapartnou; druhý žebřík je opřen o věž zprava, voják se štítem stojí za ním |
| venovani | `de`: *Wolgebornen Gestrengen* → *Wolgebornen / Gestrengen* | slabě otištěné lomítko, ověřeno ve zvětšení |
| venovani | „polním velitelům“ → „válečným pánům {Feldtherrn}“ | závazné sjednocení |
| venovani | verš 16 „hned zpočátku“ → „hned napřed“; nová pozn. k „dosud vede“ | *zuuorn*; válka skončila 1606 |
| predmluva-tiskare-1 | věta o neřestech přestavěna; „zaříkání“ → „zapřísahání“ | *schweren*; srozumitelnost |
| predmluva-tiskare-2 | Tannhäuser: „[a pak se uvidí], kam je Bůh pošle“ → „než jim Bůh ukáže, kam mají jít“ | zbytečný doplněk |
| predmluva-tiskare-2 | násilný kníže: „bylo také jemu … zabráněno a čeleno“ → „aby byl … zastaven a odražen“; „než je úřad lancknechta“ | gramatika a smysl |
| predmluva-tiskare-3 | jméno lancknecht: „neboť neslouží“ → „totiž ten, kdo neslouží jen jednomu pánu“ | výklad jména, ne důvod |
| predmluva-tiskare-4 | „obrátit obranu a zbraně“ → „užít zbroje a zbraní“ | *Wehr vnd Wapffen* |
| predmluva-tiskare-5 | „početní knihy“ → „počtářské knihy“; doplněno {Trillen} | *Rechenbücher* = učebnice počtů |
| predmluva-tiskare-6 | „Vám, ctihodným, k službám“ → „[Vaší Ctihodnosti ochotný služebník]“; „poctili je tím“ | rozvedení je odhad, proto závorky a poznámka |
| predmluva-1 | „které si šlechta před císaři … váží“ → „vysoce vážená … u šlechty a rytířstva i u císařů, králů …“ | obrácený vztah |
| predmluva-1, -2 | „polní velitel“ → „válečný pán“ {Feldherrn}, {Feldtherr} | závazné sjednocení |
| predmluva-2 | „udrželi vítězství i pole“ → „dobyli vítězství a udrželi pole“; „na zdar i nezdar“ | čeština |
| predmluva-3 | „válka … jsou těžký stav“ → „s válkou … je to těžká věc“ | vazba *es ist ein … Standt vmb* |
| predmluva-4 | „tuhá kázeň“ → „přísné zřízení“; pozn. 1 zmírněna | závazné sjednocení *Regiment* |
| predmluva-5 | nadávky, viz níže; doplněno {Marckatenner} | |
| predmluva-6 | `de`: *Bäume* → *Bäüme*; pozn. k *Wagenbech* | tisk; výklad |
| predmluva-7 | vypuštěna poznámka ke gartovnímu bratru, doplněno {Gartbruder}; pozn. k 24 letům | vysvětluje glosář; shoda se s. 180 |

## Rozhodnutá místa
- **Hanenreisser** (čtení jisté): „chvastouni“ → „trhači kohoutů“ s poznámkou. Domněnka *Hauenreisser* vypuštěna, nemá oporu.
- **Marterhauß** (čtení jisté, *-ß*): patrně *Marterhanß*, posměšek pro klejícího chvastouna; přeloženo „knecht od „božích ran“
  a „božího umučení““. Podoba *Marterhans* je uvedena ze znalosti, slovník jsem neotevíral.
- **Bärenstecher:** „píchači medvědů“ → „medvědobijci“.
- **Wachtelstrich:** „křepelčí pruh“ zůstává; smysl „šrám přes tvář“ podporuje *schram vber einen Backen* na predmluva-8.
- **Wagenbech:** „hromotluci“ zůstává; obraz osekávání třísek ukazuje spíš na dřevo než na kolomaz.
- **Argumentace tiskaře** sedí: námitka (válečníci hřeší, Lucanus) → bajka o nebi a pekle → dvojí význam slova *Krieg* → právo
  vrchnosti bránit se → obhajoba stavu → Caesar → občanské války a Turci → proč výtah z Fronspergera.
- **Datace:** poznámky (titul, venovani, predmluva-tiskare-4, predmluva-7) říkají totéž: mír 1606, text patrně převzat ze staršího
  vydání, předmluva autora kolem roku 1590 (24 let od 1566–1568). Je to úsudek z textu, starší vydání jsem neviděl.

## Dál sporná místa
| Strana | Tisk | Nyní | Otázka |
|---|---|---|---|
| venovani | *Der ersten treffen schlag vnd schertz* | rány a hra prvních střetnutí | smysl *schertz* |
| venovani | *Obristen / Feldtherrn / Leutenampten* | válečným pánům | ve výčtu velitelů by sedělo i „polním velitelům“; ponechán závazný termín |
| predmluva-tiskare-1 | Lucanus X, 407; Hans Sachs | v poznámkách | z obecné znalosti, neověřeno v edici |
| predmluva-tiskare-3 | *keinen vnder seinem Regiment … leiten solte* | vést | možná *leiden* = trpět („neměl trpět nikoho, kdo…“) |
| predmluva-tiskare-5 | *der Knecht in seinem dienst* | knecht | možná obecně „služebník“ (protějšek *Herr*) |
| predmluva-tiskare-6 | *E. E. D.* | [Vaší Ctihodnosti ochotný služebník] | rozvedení je odhad |
| predmluva-4 | *gehen die Feinde* | proti nepřátelům | patrně *gegen* |
| predmluva-7 | *sonderlich auß / länder* | zvláště cizince | na konci řádku chybí dělítko, možné i „v cizích zemích“ |
| predmluva-7 | *Breune* | hlavnička | ztotožnění nemoci pravděpodobné |

## Návrhy do glosáře
- dobrý druh ← *gute Gesellen* (predmluva-2, -5, -6); gartování ← *garttet* (predmluva-6); vzpoura ← *Meytmacher* případně jako „buřič“.
