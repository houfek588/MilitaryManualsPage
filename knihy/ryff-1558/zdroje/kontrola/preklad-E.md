# Ryff 1558 – překlad dávky E (o-001r … o-011v, skeny 309–330)

Všech 22 stran má `stav: prelozeno`, `overeno_clovekem: false`. Kontrola `over_strany.py … --prisne`: **0 chyb, 0 varování**.
Originál: OCR BSB (`zdroje/ocr_bsb/0309–0330.txt`), každá strana porovnaná se skenem (BSB IIIF); sporná místa jsem ověřil ve výřezu v plném rozlišení.
Doplnil jsem ozdobné iniciály (`GVnstiger`, `DEin`, `NV`, `ES`, `DIeweil`, `DAs`, `DV`, `ICh`, `GEdenckt` …). Rozepsal jsem nosovky a „dz“ → „das“, opravil OCR „Büren/Bür“ → „Büxen/Büx“ a vynechal záhlaví, foliaci, kustody a signatury.
Rozhovor **Architectus / Bawmeister**: každá replika je samostatný blok. V `cs` stojí mluvčí tučně (**Architekt.** / **Stavitel.**). V `de` je mluvčí bez formátování, jak je v tisku („Bawmeister. GVnstiger …“), aby validátor nehlásil `*`.

**Návaznost:** o-001r otevírá novou foliaci (druhá řada, za 048v). o-011v končí „dann es vil“ / „neboť je mnohem“ a o-012r (jiná dávka, už přeložená) navazuje „besser ist …“ / „lepší …“, takže věta je souvislá.

## Přehled stran
| Strany | Obsah |
|---|---|
| o-001r | Titul části **„Von der grundlegung, erbawung vnd befestigung der Stedt, Schlösser vnd Flecken“** (úroveň 2), výčet staveb (bašty, bolverky, příkopy, valy …). Nadpis „První díl první knihy o opevňovacích stavbách“ (úroveň 3), úvod o vitruviánském architektovi. Stavitel prosí architekta o poučení. |
| o-001v–o-002r | Architekt chválí stavitelovu snahu (Vitruvius I,1). Stavitel vypráví o cestách po Itálii: Milán, Ferrara, „Bern“ (= Verona). Popis milánského zámku (Castello Sforzesco) a jeho tří nádvoří. |
| o-002v | Nadpis „Věrné vyobrazení … milánského zámku“ a celostránkový **dřevořez** (`obrazky/drevorez-312.jpg`). |
| o-003r–o-004r | Věže a střílny: kasematové komory ve věžích, tělo věže (Kegel), boční palba, lafety, kouř v komorách, palba z postavení obléhatele. |
| o-004v–o-005r | Ferrara (Pád, Addizione Erculea), nízké a široké valy proti dělům. Architekt odkazuje na svou dosud nevydanou knížku o pevnostech. |
| o-005v–o-006v | Boční obrana, převaha vnitřního dělostřelectva nad vnějším. Rozdíl mezi navrhovatelem stavby (Angeber), stavitelem a řemeslníky. Úloha plukovníka a hejtmana při obraně. |
| o-007r–o-008r | Skrytá boční obranná místa („zwerch were“), zabarikádování (verlegen). Stavitelova stížnost na nevděk vlasti a na „šípy špičatých rýmů“ (autobiografická narážka Ryffa). |
| o-008v–o-009v | Modely, vzory a nákresy (Vitruvius I,2,2; X,16,5). Přísloví „Wer am Weg baut“, staveniště (Malstatt). Spor, zda má smysl stavba, kde děla nelze rozvinout: přirovnání obranného místa k obrněnci, který ustoupí do úkrytu. Požadavek skrytých bočních obranných míst. |
| o-010r–o-011r | Architekt sepíše stavitelovi **dvacet otázek (fragstuck)**, každá je samostatný odstavec „I. Item … / I. Dále …“: voda, převýšení okolními výšinami, palba do zad a z boku, zemina a stavební materiál, základy a piloty, brána, retranšementy na valu, citadela (zámek proti městu), kouř ve střílnách, náčiní proti zteči, posádka. |
| o-011r–o-011v | Úřad architekta, navrhovatele a stavitele. Vyměřování staveniště (odkaz na Ryffovu knihu o geometrickém měření), zmenšování měřítka a nákresy (Vitruvius I,2,2), aritmetika (výklad k Vitruviovi I,1). Odhad zemních prací v prutech (Ruten), nářadí. Varování před špatně položenou nebo z šetrnosti zmrzačenou stavbou. |

## Dřevořez
- **o-002v / `obrazky/drevorez-312.jpg`**: výřez IIIF `bsb00087691_00312`, region 285,905,2030,2140, šířka 1200 px, 468 kB (pod limitem 500 kB). Zobrazuje milánský zámek v ptačí perspektivě: hradby s věžemi, tři nádvoří, ghirlanda, okolní obléhací ležení, erb s orlicí a biscionem. Popis je v bloku `obrazek`.

## Nejistá čtení a vady tisku (ověřeno ve skenu)
Ponechané tiskové chyby jsem tam, kde mění smysl, vysvětlil v poznámkách:
- **o-001v**: mluvčí vytištěn jako „Architechtus.“.
- **o-004r**: „kleinerley“ (ve skenu zřetelně; smysl je „keinerley“).
- **o-004v**: „frü dich“ (= „früh dich“?); „Schirmrecht“ (ve skenu zřetelně, smysl nejasný, možná „schnurrecht“ = přímo podle šňůry); „beider sitten ableg“ (= „beider seiten ablege“).
- **o-004v → o-005r**: mluvčí „Architectus.“ je vytištěn na konci o-004v, jeho replika začíná až na o-005r. V `de` jsem mluvčího přesunul k replice (vysvětleno v poznámce).
- **o-005r**: „also das wir“ – smysl vyžaduje „dir“.
- **o-007v → o-008r**: totéž s mluvčím „Bawmeister.“ na konci o-007v.
- **o-008v**: „bracht“ = Pracht.
- **o-009v**: „fürnemebst“, „vberdrungt“ (= überdrängt).
- **o-010v**: „Walstadt“ – zřejmě M/W záměna za „Malstadt“ (staveniště), pozn. 2.
- **o-011v**: „wie sich behört“ = gehört.
- Další drobné překlepy tisku nebo OCR, opravené po kontrole ve skenu: „Bůxen“, „juuger“ (= junger), „füruemens“, „erbawnng“, „antwoten“, chybně umístěná závorka „wie man spricht(“. Překlepy tisku jsou v `de` ponechané.

## Sporná místa
| Strana | Originál | Překlad | Proč sporné |
|---|---|---|---|
| o-003r/v | „Kegel“ (věže) | tělo věže | Může jít o válcové tělo i o kuželovitou (zkosenou) spodní část věže. Zvolil jsem obecnější výraz, alternativa je v poznámce. |
| o-007r/v | „verlegen“ | zatarasit / zabarikádovat | Může znamenat i „obsadit“ nebo „přeložit“ (děla); vybral jsem podle kontextu. |
| o-008r | „scharpffe pfeyle der spitzigen reimen“ | šípy špičatých rýmů | Metafora pro posměšné veršovánky; pravděpodobně narážka na Ryffovy spory s lékaři a tiskaři (plagiátorství). |
| o-011r | „Sturm zeug“ | náčiní proti zteči | Obecný pojem pro střelivo a ohňostroje k odražení útoku; u otázky XVIII nejisté, zda jde o zvláštní typ děla. |
| o-011v | „hinein geteding“ | uveden (do pevnosti) | „geteding“ (teidingen = vyjednat) může znamenat i „vyjednáním vlákán“; zvolil jsem neutrální výraz. |
| o-004v | „Schirmrecht“ | viz poznámka | Nejasné slovo, ve skenu čitelné, smysl nejistý. |
| o-010v | „Walstadt“ | staveniště | Viz výše; obvyklý význam „bojiště“ do kontextu nezapadá. |

## Paralely (Tartaglia, Vitruvius, Dürer)
| Ryff | Paralela | Charakter |
|---|---|---|
| o-001r (titul, výčet staveb) | Dürer, *Etliche vnderricht zu befestigung der Stett, Schlosz vnd flecken*, Norimberk 1527 | Titul téměř doslova přebírá Dürerův; poznámka 1 na o-001r. |
| o-001r–o-001v, o-010r, o-011r | Vitruvius, *De architectura* I,1 (vzdělání architekta, fabrica/ratiocinatio) | Výslovné odkazy na Vitruvia, také na Ryffův *Vitruvius Teutsch* (1548). |
| o-008v, o-011v | Vitruvius I,2,2 (ichnographia, orthographia); X,16,5 (modely) | Půdorys, nárys, modely. |
| o-005v, o-006v, o-009v | Tartaglia, *Quesiti* VI, 3 a násl. (od listu 65 r) | Jen tematicky: boční palba, převaha vnitřního dělostřelectva, kryté boky. Přímý převod Tartaglia v této pasáži **není**. Tartagliovy Quesiti VI,1–8 jsou rozhovor s G. Tadinem o Turínu; ten se u Ryffa zřejmě objeví až kolem o-024r. |
| o-010r–o-011r (20 otázek) | – | Výčet je Ryffův vlastní. Odpovídá obecným zásadám italské fortifikace 30.–40. let 16. století (citadela – srov. Fortezza da Basso 1534). |

## Terminologie a návrhy do glosáře
Konflikty se sloučeným glosářem (navrhuji výjimky v `knihy/ryff-1558/glosar.yaml`):
| Tvar | Glosář | Význam v této části | Návrh |
|---|---|---|---|
| Wehr / Wehren | zbraň | obranné místo (část opevnění) | výjimka `obranne_misto` ← Wehr (fortifikační kontext) |
| Model | licí forma | model stavby | výjimka „model“ |
| Muster | přehlídka | vzor, předloha | výjimka „vzor“ |
| Malstatt / Malstadt / Walstadt | soudní místo | staveniště | výjimka „staveniště“ |
| Gesell | rotní druh | mladý muž; „gut Gesell“ = dobrý druh | pozn. ke kontextu |
| Stadt | stav | město | ověřit heslo (patrně omyl ve tvarech) |
| Artelareymeister | zbrojmistr | dělostřelecký mistr (užil jsem tento výraz) | rozhodnout jednotně |
| Bollwerck | bašta | v titulu „bolverk“ (vedle Pastey = bašta), s poznámkou; jinde „Bolwerck“ = bašta | pozn. |

Nová hesla (id – cs ← de – kategorie):
- `stavitel` – stavitel ← Bawmeister – osoby/úřady
- `stavebnik` – stavebník ← Bawherr – osoby
- `architekt` – architekt ← Architectus, Architecto, Architecti – osoby
- `navrhovatel_stavby` – navrhovatel stavby ← Angeber (eins Baws) – osoby; Ryff jej ztotožňuje s architektem
- `stavebni_mistr` – stavební mistr ← Werckmeister – osoby
- `vez` – věž ← Thurn – opevnění
- `strilna` – střílna ← Schießloch – opevnění
- `komora` – komora (kasemata ve věži) ← Kamer – opevnění
- `nasep` – násep ← Schütte – opevnění
- `parkan` – parkán ← Zwinger – opevnění
- `boční_obrana` – boční obranné místo / boční obrana ← zwerch were, Streich, strich wehr – opevnění
- `mestecko` – městečko ← Fleck, Flecken – místa
- `vyobrazeni` – vyobrazení ← Contrafactur – obecné
- `sancmistr` – šancmistr ← Schantzmeister – úřady
- `nacini_proti_zteci` – náčiní proti zteči ← Sturmzeug, Sturm zeug – dělostřelectvo
- `zmensit` – zmenšit (v měřítku) ← verjüngen, verjungen – geometrie
- `otazky` – otázky (články) ← fragstuck – obecné
- `nakres` – nákres ← Visierung, auffreissung – geometrie

## Osoby a místa pro rejstřík
- **Osoby:** Vitruvius (o-001r, o-001v, o-008v, o-010r, o-011r, o-011v); Platón (o-001r, Ep. IX; přes Cicerona, Off. I,22); Kristus (zmínka v replice); Albrecht Dürer (jen v poznámce, o-001r); W. H. Ryff (autobiografické narážky o-001r, o-008r).
- **Místa:** Itálie / Welschland (o-001r, o-001v); Milán – Castello Sforzesco (o-001v–o-002v); Ferrara (o-001v, o-004v); Verona („Bern“, o-001v); Pád (Padus, „Pfadt“, o-004v).
