# 3. revize – dávka K7B (Sedmá kniha, 7-009v … 7-018r)

Datum: 2026-12-09. Podklady: `ZADANI_REVIZE3.md`, `ZADANI_REVIZE2.md`, zprávy `preklad-7-B.md` a `revize2-kniha7-B.md`,
`SPORNA_MISTA.md`, sloučený glosář. Pracováno jen s `de` v YAML (bez skenů), `de` ani strukturu bloků jsem neměnil.
Sousedé 7-009r a 8-erb-solms jsem jen četl.
`over_strany.py --prisne`: 18 stran, 0 chyb, 1 varování (viz níže); `over_glosar_odkazy.py`: 0 nefunkčních odkazů.

## Změny po stranách
| Strana | Věcné opravy / plynulost | Odkazy `{}` | Poznámky |
|---|---|---|---|
| 7-009v | *Veldoberser* „polní plukovník“ → **„polní hejtman“** (rozhodnutí z 2026-12-03, i v popisu obrázku; souhlasí s K7A). *Artoloreimeister* = „zbrojmistr“ ponecháno: 7-006r má v tisku *oberster Artoloreimeister* = „nejvyšší zbrojmistr“, takže obě strany jsou sjednocené. | – | – |
| 7-010r | – | odebráno {rohrn} (vede na heslo „hlaveň“, v textu „ručnice“) | – |
| 7-010v | – | přidáno „Vozy s municí {Monition}“ | – |
| 7-011r | *Knecht / Hütten*: „s boudami knechtů“ → „s knechty, boudami“ (podle virgule tisku, viz rozhodnutá místa); „mladým tovaryšům“ → „mladým druhům“ (*jungen gesellen*); „koše“ → „šancovní koše {Körb}“ | odebráno {Patron} (vedlo na „lodní mistr“) a zdvojené {Leger} | – |
| 7-011v | „Z těch všech byli…“ → „Mezi všemi těmito byli německými rytmistry nad černými jezdci tito:“ | odebráno {Rorn} (hlaveň); přidáno {Schützen Reutter} | – |
| 7-012r | *einen Zug … geordnet*: „tažení, které bylo sestaveno“ → „tažení, jak bylo uspořádáno“; *Ordnungen* „řády“ → „šiky“ (formace velkých i malých houfů, shodně s glosářem); „franský krajský houf“ → „[houf] Franského kraje“ (tisk *der Fränckisch Kreiß*) | odebráno zdvojené {Ordnungen} (šik); přidáno {Reisigen} | – |
| 7-012v | drobná úprava věty o vévodovi Savojském („kam sám chtěl“) | – | – |
| 7-013r | *Hoffgesind* „dvořany“ → „dvorskou čeledí“ (jako 7-006r, 7-011r); *gůt gesellen* „dobří tovaryši“ → „dobří druzi {gůt gesellen}“ | odebráno {Renhauffen} (zdvojený „předvoj“), {gewaltig Hauff} (vede na „šik“ místo „hlavní houf“), zdvojené {Reisigen}, {Nachhut} (vede na „zadní voj“, v textu „zadní stráž“) | – |
| 7-013v | „sloužit volně a jedině polnímu maršálkovi“ → „být … volně a výhradně k dispozici polnímu maršálkovi“ | odebráno zdvojené {Schlangen} | – |
| 7-014r | *mit gedreustem vleis* „s nejvěrnější pílí“ → „s věrnou pílí“ | odebráno zdvojené {vorzug}, {Reutter}, {ordnung}; {Zug} u slova „pochod“ (heslo tažení) | – |
| 7-014v | „střídat mezi jízdou v předvoji a zadním voji“ → „střídat v předvoji a zadním voji, vřazeny mezi jízdu“ | přidáno {Knecht}, {lauffenden hauffen} (běžící houf); odebráno zdvojené {Obersten}, {Reisigen Zeug} | – |
| 7-015r | *gemeynem Kriegs anschlag* „obecného válečného rozpočtu“ → „obvyklého válečného propočtu“ | odebráno {General Obersten} (vede na „nejvyšší polní hejtman“) | nová pozn. 1 (*General Obersten* = velitel vozové hradby) |
| 7-015v | – | odebráno {Büchsen} (vede na „dělo“, v textu hákovnice) | – |
| 7-016r | – | odebráno zdvojené {Reuttern} | – |
| 7-016v | – | odebráno {streichen} (sloveso „ostřelovat z boku“, heslo „boční obranná stavba“), zdvojené a v `de` nepřesné {außkröpffung} (tisk *auß kröpffung*), zdvojené {doppel hacken} | – |
| 7-017r | doplněk v hranatých závorkách: „že [nepřítel] určil oddíl lidu“ (v tisku neosobní *mann*) | odebráno {streichen}, {Volck} (zdvojený „válečný lid“, v textu „oddíl lidu“) | – |
| 7-017v | bod 8: *daß die auff einander warden mögen* – podmětem jsou ležení: „aby ležení na sebe mohla navzájem dávat pozor“ | – | – |
| 7-018r | bod 11: *die sollen vergraben … werden* se vztahuje k dělům, ne ke stanovištím: „ta [děla] se mají obehnat příkopem“ | odebráno {Artickel} (jde o články nálezů, ne o artikulní list) | – |

Varování `over_strany` na 7-009v („nejvyšší polní hejtman“ vedle *Veldoberser*) je falešné: jde o kartu 3, kde tisk má *oberster Veldhauptman* (heslo nejvyšší polní hejtman), takže ponecháno.

## Rozhodnutá stará sporná místa
- **Veldoberser / Veldt Oberster** (7-009v, 7-011r) = „polní hejtman“ (rozhodnutí z 2026-12-03); 7-009v opraveno.
- **Artoloreimeister = zbrojmistr** (r2 bod 6): ponecháno, protože to odpovídá glosáři i 7-006r (*oberster* = nejvyšší).
- **„Knecht / Hütten“** (7-011r, r2 bod 7): tisk odděluje slova virgulí jako ostatní položky výčtu a ve výčtu jsou
  i osoby (*Marcatanten*), proto „knechty, boudy“.
- **des Reichs Oberster** (7-012r, r2 bod 1): podle závazného pravidla zůstává „říšský plukovník“, význam vysvětluje pozn. 1.
- **Nachhut = „zadní stráž“** (7-013r, r2 bod 4): ponecháno, protože jde o oddíl za zadním vojem. Odkaz na heslo „zadní voj“ jsem odebral.
- **General Obersten** (7-015r, r2 bod 2): „generální plukovník“ ponechán, odkaz odebrán a přidána poznámka (věcně jde o velitele vozové hradby).

## Sporná místa k rozhodnutí
1. **„auß dem sinn genommen“** (nadpis 7-012v): nyní „sestavený z paměti“. Text, který následuje, popisuje obvyklou praxi
   v minulém čase, takže „z paměti“ je obhajitelné. Alternativa je „vymyšlený, podle vlastního uvážení“.
2. **„daß der vber die lermenpletz werde vorgenomen“** (7-017v, bod 5): podmět chybí, výklad v pozn. 1 je stále nejistý.
3. **Reißwagen** (7-016v): glosář „cestovní vůz“, v kontextu jde o běžné vozy tažení. Návrh: „vůz tažení / trénní vůz“.
4. **„Eilff halb Falconeten die mann allenthalben wendt“** (7-012v): „které se nasazují všude“. Možné je i „které lze
   obracet na všechny strany“ (*wenden*).
5. **Veldschlange = kulverina** (r2 bod 5): beze změny; pokud glosář zavede „polní kulverina“, upravit 7-010v, 7-013v (a 7-007r).
6. Mimo dávku: na 7-006v (K7A) stojí stejný odkaz {rohrn} → „hlaveň“ u slova „ručnice“. Doporučuji ho odebrat stejně jako na 7-010r.

## Podezřelá místa přepisu (tiskové chyby, `de` ponecháno)
- 7-009v *Veldoberser* (= Veldoberster). 7-012v *vormutel* (= vor, mittel). 7-013r *hat wann allweg* (= mann).
- 7-014r *auffs weist* (= aufweist); *starck gemůt* (snad *gnůg*, smysl „dost silné“).
- 7-016r *vorstrichen* (= verstrichen); 7-016v *zugehorsam warden* (= zu gehorsam werden).
- 7-013v *oder souil guter volgent* – čtení podle předchozích zpráv jisté, smysl nejistý (pozn. 2).

## Návrhy do glosáře
| id | cs | de | kategorie | pozn |
|---|---|---|---|---|
| rucnice (doplnit) | ručnice | rohrn, Rorn, langen rohrn | zbrane | *Rohr* u jízdních střelců = ruční palná zbraň, ne hlaveň (7-006v, 7-010r, 7-011v) |
| hlavni-houf (doplnit) | hlavní houf | gewaltig Hauff, gewaltig Hauffe | jednotky | přesunout ze `sik` (*gewaltig hauff* nyní vede na šik) |
| zadni-straz | zadní stráž | Nachhut (vedle Nachzug), nachwart | sluzba | 7-013r, 7-014r |
| lodni-mistr (oprava) | – | Patron | – | *Patron* = vzor, šablona (7-011r). Zvážit `bez_odkazu` nebo samostatné heslo „vzor“. |
| ostrelovat-z-boku | ostřelovat z boku (boční palba) | streichen, zustreichen | opevneni | oddělit sloveso od hesla „boční obranná stavba“ |
| artikul | artikul (článek) | Artickel (samostatně) | pravo | odlišit od artikulního listu (7-018r) |
| general-oberst (oprava) | generální plukovník | General Obersten (Sedmá kniha) | velitele | ve Sedmé knize velitel vozové hradby, ne nejvyšší polní hejtman |
| ztraceny-houf (doplnit) | ztracený houf | verloren (… oder lauffender hauff) | jednotky | 7-014v |
| bende / banda | banda (ordonanční rota) | Bende, Benden Reutter | jednotky | nizozemské bandes d’ordonnance (7-011v, 7-012v) |
| soumarsky-osel | soumarský osel | Tragesel | zold | 7-018r |
| dvorska-celed | dvorská čeleď | Hoffgesind | osoby | 7-006r, 7-011r, 7-013r |

Osoby pro rejstřík (podle poznámek): Emanuel Filibert Savojský, Vilém Oranžský, Luis de Ávila, Konrad z Bemelbergu,
Maarten van Rossem, Jáchym II. Braniborský, don Carlos (infant).
