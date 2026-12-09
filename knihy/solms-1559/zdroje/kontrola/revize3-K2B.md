# 3. revize – dávka K2B (013r … 026r)

Rozsah: 27 stran (skeny 117–143): závěr „Odpovědi“ císaři o rouhání a justici (013r–014r), dřevořez nejvyššího
polního hejtmana (014v), kapitola o nejvyšším polním hejtmanovi (015r–024r), dřevořez polního maršálka (024v)
a začátek úřadu polního maršálka (025r–026r). Sousedé `012v` a `026v` jen čteny; návaznost přes hranice stran sedí
(012v → 013r, 026r „Frankové, Švábové a také Štýřané“ → 026v „vedou předvojovou korouhev“).
Pracováno jen s `de` v YAML (bez skenů a OCR), `de` ani struktura bloků nezměněny, `stav` a `overeno_clovekem: false`
beze změny. Žádná strana dávky nemá `overeno_clovekem: true`.

Kontrola: `over_strany.py … --prisne` → **27 stran, 0 chyb, 0 varování**; `over_glosar_odkazy.py` → **0 nefunkčních
odkazů**.

## Přehled změn po stranách

| strana | věcné opravy | odkazy `{}` | poznámky |
|---|---|---|---|
| 013r | *ämptern* „úředníci“ → „úřady“ (pro něž se kaplani vydržují); souvětí rozděleno | + {gezelten}, {Justitie} | – |
| 013v | doplněno chybějící sloveso („kdo si počínal …, **byl** za to chválen“); *hat sich keiner … zubeklagen mit recht* = „nikdo si nemůže právem stěžovat“ | + {Justitie}, {Policei} („veřejný řád“) | – |
| 014r | *zuuersehen vnnd zubesetzen* „zastávat a obsazovat“ → „obsazovat a svěřovat“ (úřady uděluje císař); tečka v nadpisu | + {Kriegsämptern} | – |
| 015r | *billich* „po právu“ → „náležitě“ | + {Instructionen}, {Flecken}, {schantzen}; {Leutenant} → {Obersten Leutenant} (heslo nejvyšší poručík) | **nová pozn. 1**: *Oberst* v kapitole 015r–024r = nejvyšší polní hejtman, překládáno „plukovník“ (řeší staré sporné místo 2-B/5) |
| 015v | *im zug* „na tažení“ → „na pochodu“; *die züg im Krieg* „válečná tažení“ → „válečné pochody“; *im anzug* „při nástupu“ → „při postupu“; „zmínit rozdílně“ → „pojednat o každém zvlášť“; souvětí o mistrech vozové hradby rozděleno; „války znalí muži“ → „znalci válečnictví“ | − {zug}, {züg} (homonymum – tažení = výprava), − dup. {obersten}; + {Instruction}, {kriegsuerstendigen} | – |
| 016r | souvětí rozděleno | {Futerung} přesunuto na první výskyt {futerung}; + {paß}, {Flecken}, {Kriegsuerstendigen}; − dup. {Kriegsuolck} | – |
| 016v | *Schiltwacht* „stálá stráž“ → „hlídka“ (heslo); souvětí rozděleno | – | – |
| 017r | *darinn er ziehen möchte* „stáhnout“ → „přesunout“ | {Kriegsherrn} → {Kriegsherren} (tvar z `de`); + {Füterung}, {Kriegsuerstendigen}; − dup. {Kriegsleut} | – |
| 017v | „každý prostý válečný lid“ → „všechen prostý válečný lid“ | − dup. {Kriegsuolck}, {ordenungen} | – |
| 018r | *daß sein volck auff jhn weichen* „aby se k němu lid mohl stáhnout“ → „takže by jeho lid musel ustupovat k němu“; *rath halten* „poradit“ → „postarat se“ | + {Beute}, {Kriegsuerstendigen}; − dup. {Kriegsleut} | – |
| 018v | gramatika věty o přepadu („a větší část lidí by … vyjela“ → „a zda … nevyjela“); „tam má druhá strana“ → „ta druhá má“ | − {kundtschafft} (vedl na *svědectví*, zde „zprávy“); + {paß}, {beut}, {füterung}, {Flecken}, {gegentheil} | – |
| 019r | *den obersten Hauptman* „vrchního hejtmana“ → „nejvyššího hejtmana“ (jednotně s 024r) | {Hauptman} → {obersten Hauptman}; + {Flecken} | – |
| 019v | *hinzu rücken* „přirazit“ → „přitáhnout“ (přiražení vyhrazeno pro *berennen*); *feste Gräben* „hluboké“ → „pevné příkopy“; *Schütten* „valy“ → „náspy“; *Bolwerck* „bolverky“ → „bašty“ (heslo) | − {kundtschafft}; + {Kriegsuerstendigen}, {Flecken}, {Scharmützel}, {Feldgeschütz}, {Schütten} | – |
| 020r | *Polwerck* „bolverky“ → „bašty“; odkaz {Kriegsleuten} přesunut z „zkušených válečníků“ (*Kriegserfarnen*) na „starými zkušenými válečníky“ (*Kriegsleuten*) | + {Kriegsuerstendigen}, {Wassergräben}; − dup. {Polwerck} | pozn. 1 (Darras) zkrácena, vypuštěna zmínka o OCR |
| 020v | věta o pořadí útočných houfů přestavěna; *Schütten* → „náspy“, *Polwercken* → „bašty“; *billich* „po právu“ → „náležitě“ | + {Fleck}, {Kriegsuerstendigen}, {sturmleydtern}, {Schütten}; − dup. {Kriegsleut}, {Kriegsman} | – |
| 021r | „Mistři kořisti“ (✗) → „Správci kořisti“; *Fendrichen* (podíl jízdy i pěchoty) → „korouhevníkům a praporečníkům“; *vor nottürfftiger plünderung* → „dříve, než městečko náležitě vyplení“; *billich* → „náležité“ | − dup. {Reutter}, {Kriegsleut} | – |
| 021v | 1. blok přestavěn (podmět „plukovník má strpět“); středník před vztažnou větou opraven | − {ringe Pferde} (zde koně jako kořist, heslo = lehká jízda; řeší 2-B/7); − dup. {Kriegsleuten}; + {Kriegsuerstendigen} | – |
| 022r | věta o *abgeschafft … heimgestelt* zpřesněna (obě části „ponechány na plukovníkovi a znalcích“); *in mangel oder bezalung* „při nedostatku či zpoždění platu“ → „při nedostatku peněz či při výplatě“; *recht vnd billich* → „správné a náležité“ | + {Kriegsuerstendigen}, {Feldhauptman}; − dup. {rüstung}, {Kriegsuolck} | pozn. 1 doplněna o vazbu na *heimgestelt* |
| 022v | – | + {Kriegsuerstendigen}, {leibstraff}; − dup. {Kriegsleuten}, {Hauptman} | – |
| 023r | – | + {Obrigkeit}, {leib Artzt}; − dup. {Kriegsuolck}, {Kriegsman} | – |
| 023v | *nicht ab dann mit gewalt* „neustupujeme jinak než násilím“ → „neodtáhneme jinak než s bojem“; *billich* → „náležitě“; *verstendigen* „zkušených mužích“ → „znalcích“ | + {feld geschütz}, {Kriegsuerstendigen}; − dup. {Kriegsleuten} | – |
| 024r | *Fendrich* u korouhve sv. Jiří (= předvojová korouhev jízdy, viz 025r) → „korouhevník“; „z výzvědných zpráv … jiný důvod a věrohodné zprávy“ → „skrze zvědy … věrohodnou zprávu o jiném důvodu“ | + {Flecken}; − dup. {Kriegsleut} | – |
| 025r | *Fendrichen* předvojové korouhve sv. Jiří → „korouhevníky“, „v hejtmanovi a korouhevníkovi“ | – | – |
| 025v | *alle zů roß vnd fuß* „všichni na koni i pěšky“ → „všichni jak od jízdy, tak od pěchoty“ (vachmistři a kvartýrmistři obou složek) | + {Quartier meister}; − dup. {oberst Feldhauptman}, {Kriegsuolck} | – |
| 026r | *an stat des Kriegsherren* „místo válečného pána“ → „jménem válečného pána“ | + {Beutten}, {Futerung}, {Wachtmeistern} | – |
| 014v, 024v | popisy dřevořezů beze změny | – | – |

Souhrnně: plynulost upravena střídmě (asi 15 souvětí rozděleno či přestavěno), jinde text ponechán. Sjednoceno v dávce:
*Kriegsuerstendigen* = „znalci válečnictví“ (dříve 12× „války znalí muži“ / „váleční znalci“), *Polwerck / Bolwerck* =
„bašta“ (heslo glosáře; dříve „bolverk“), *Schütten* = „násep“, *Beutmeister* = „správce kořisti“, *billich* = „náležitě“
tam, kde „po právu“ mátlo. Odstraněno 22 duplicitních odkazů (totéž heslo na stránce) a 5 odkazů na nesprávné heslo
(homonyma *zug/züg*, *kundtschafft*, *ringe Pferde*), doplněno asi 45 chybějících odkazů.

## Rozhodnutá stará sporná místa (z `revize2-kniha2-B.md`, `revize2-kniha2-C.md`)

1. **019v *brennen*** (2-B/1) – ponecháno „přiražení“ s poznámkou: kontext (*berennen lassen* před, *berent vnd
   besichtiget* po) a „schadt empfangen“ to podporují. Proto na 019v *hinzu rücken* nově „přitáhnout“, aby „přirazit“
   zůstalo jen pro *berennen*.
2. **022r *abgeschafft*** (2-B/2) – ponecháno „rozhoduje se o nich pokaždé podle okolností“; větu jsem přestavěl tak,
   aby *heimgestelt* platilo pro obě části (způsob vydání i zásobení, obsazení a zboření městeček).
3. **022v *der Oberst Brantmeister*** (2-B/3) – ponecháno „plukovníkův výpalný mistr“: předchozí článek výslovně
   říká *Der Oberst soll einen Brantmeister haben*. Poznámka zůstává.
4. **Oberst = nejvyšší polní hejtman v kapitole** (2-B/5) – nová poznámka na 015r.
5. **021v *ringe Pferde*** (2-B/7) – odkaz na „lehkou jízdu“ odstraněn: jde o koně jako kořist.
6. **Fendrich u korouhve sv. Jiří** – na 024r a 025r „korouhevník“ (předvojová korouhev jízdy, pravidlo z
   `ZADANI_REVIZE3.md`). Na 021r je dělení kořisti společné pro jízdu i pěchotu, proto „korouhevníkům a praporečníkům“.

## Sporná místa k rozhodnutí

1. **015v *so die wagen vff beuelch der obersten ordnen*** (2-B/4) – CS: „kteří vozy na rozkaz plukovníků seřadí“.
   Plurál může znamenat obecně „představených“, nebo i „plukovníka“ (jednotné číslo, tisk *der* jako gen. pl.?). Návrh:
   ponechat, případně „na rozkaz představených“.
2. **022v *Brenfanen*** (2-B/6) – CS „paličský praporec“ (heslo). Text 022v říká *Vnder dem Brenfanen sein gewonlich
   nichts dann Schützen*, kdežto `pozn` hesla `brenfanen` mluví o „oddílu jezdců“. Je potřeba sjednotit: buď upravit
   `pozn` (střelci, tedy praporec), nebo cs hesla na „paličská korouhev“.
3. **025v *mehr leut / dann dem Obersten vber die Knecht / oder andere sampt dem Zeugmeister*** (2-C/1) – CS „více lidí
   než plukovníkovi nad knechty…“ (s pozn. 1). Kontext (výčet prohlídkové skupiny ležení v předchozím bloku) spíš
   ukazuje na čtení „přidělit maršálkovi více lidí, totiž plukovníka nad knechty nebo jiné spolu se zbrojmistrem“.
   Dativ *dem Obersten* ale ukazuje na „než“. Návrh: zvážit přechod na druhé čtení. Poznámka uvádí obě.
4. **016r *wann er … den feinden gemeß gewest ist*** – CS „jakmile se … vyrovná nepřátelům“. Možné je i „dostane se
   do jejich blízkosti“ (*gemeß* = přiměřený, na dosah). Návrh: ponechat.
5. **017r–018r *zdánlivě prchají*** (018r) – „zdánlivě“ doplňuje smysl *zu jrem vortheil pflegen zu fliehen*.
   Ponecháno jako výklad. Lze vypustit.
6. **019r *in gemeyn / oder in Gnad vnd vngnad*** – CS „na obecné podmínky, anebo na milost a nemilost“. *in gemeyn*
   může znamenat i „vůbec, prostě“ (vyzvat obecně ke vzdání). Návrh: ponechat.
7. **024r / 025r *Fendrich* sv. Jiří** – nově „korouhevník“ (viz výše). Poslední věta 024r (*mag ein jeder Hauptman
   seinem Fendrich den Fanen beuelhen*) je obecná formule, kterou znají i lancknechti. Pokud se má vztahovat i na
   pěchotu, bylo by správnější „korouhevníkovi či praporečníkovi“.
8. **Bašta × bolverk** – `kniha.yaml → poznamky_k_prekladu` stále uvádí *Polwerck / Bollwerck → bolverk*, glosář
   (heslo `basta`) má „bašta“. V dávce sjednoceno na „bašta“ podle glosáře. V knize zůstává „bolverk“ např. na 028v,
   083v–085v, 3-018r, 3-027v, 9-014r–9-026v. Je potřeba rozhodnout jednotně a opravit `kniha.yaml`.

## Podezřelá místa přepisu

Nová nezjištěna. Známé tiskové tvary (*der Ober* 016r, *Feldhaupt* 021v, *zum abzucht* 017r, *Wahtmeister* 026r,
*abkommmen* 014r, *auh* 018v) mají poznámky nebo jsou v `SPORNA_MISTA.md`. Pro úplnost uvádím:
- 018r *wann sich die Feind … in einen vortheil zusamen thetten / daß sein volck auff jhn weichen* – za *weichen*
  chybí sloveso (*müste*?); přeloženo podle smyslu („takže by … musel ustupovat“).
- 020r *Ertzknappen zum sprengen vnd fußuolck* – snad *für fußuolck*; přeloženo doslova („i pěchotu“).
- 025v *in des Obersten 18. Artickels* – genitiv místo *Artickel*; číslo článku nelze bez číslování ověřit.

## Chyby struktury

Nezjištěny. Nadpisy 014r a 025r mají úroveň 2, přechody `pokracovani: true` sedí.

## Návrhy do glosáře

| id | cs | de | kategorie | pozn. |
|---|---|---|---|---|
| pochod (nové) | pochod | im zug, am zug, am zuge, züg (im Krieg) | jednotky / taktika | *Zug* ve smyslu pohybu vojska na pochodu; heslo `tazeni` ponechat pro výpravu (*Feldzug*, *den ersten zug*, *Zug wider die Türcken*) |
| zpravy / vyzvedy (nové), nebo rozšířit `zved` | zprávy, výzvědy | kundtschafft (machen, haben), kundschafft | osoby / taktika | 018v, 019r, 019v, 024r: „zprávy o nepříteli“. Nyní tvar *kundtschafft* vede na `svedectvi`, takže odkaz u zpráv vede na špatné heslo |
| nejvyssi-porucik | (doplnit tvar) | Oberster Leutenant | velitele | 019v – tvar zatím nefunkční, proto odkaz {Leutenant} |
| horník | (doplnit tvar) | Ertzknappen | osoby | 020r |
| polni-lekar | (doplnit tvar) | Feld vnd leib Artzt | osoby | 023r |
| korouhevnik (nové) nebo `cs_tvary` u `prapornik` | korouhevník | Fendrich (u korouhve jízdy) | velitele | dnes „korouhevník“ v textu odkazuje na heslo „praporečník“; asi 30 výskytů v edici |
| brenfanen | sjednotit `pozn` | Brenfanen | jednotky | `pozn` říká „oddíl jezdců“, text 022v „nichts dann Schützen“ |
| taras (nové) | taras | Darras, Tarras | opevneni | 020r. Dřevozemní val kryjící obránce a děla (opakuji návrh z 2-B) |
| kniha.yaml | – | Polwerck / Bollwerck | – | sladit `poznamky_k_prekladu` (bolverk) s heslem `basta` |
