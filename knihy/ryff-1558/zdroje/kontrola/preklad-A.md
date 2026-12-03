# Ryff 1558 – překlad dávky A (titul, 001r–011v; skeny 5, 213–234)

Stav: všech 23 stran má `stav: prelozeno`, `overeno_clovekem: false`.
Kontrola: `python -I nastroje/over_strany.py knihy/ryff-1558 titul 001r … 011v --prisne` → 0 chyb, 0 varování.
Originál: OCR BSB, každá strana porovnána se skenem (1600 px + výřezy 2000 px). Pravopis tisku zachován, zkratky
rozepsány (vñ, dañ, võ, ē → vnd, dann, von, -en), ozdobné iniciály doplněny (WIr, EIn, DIe, ZV, ALso …), živé záhlaví
(„Die new Büchsenmeisterey“ / „auß Geometrischem grund“), čísla listů, signatury (Aa ij, Bb, Cc ij …) a kustody vynechány.

## Struktura nadpisů (návrh pro celou knihu)

| úroveň | co | příklad |
|---|---|---|
| 1 | hlavní titul svazku (`titul`, sken 5); titulní list knihy II (`001r`, sken 213) | „Der Architectur fürnembsten …“; „Das ander buch … Der Geometrischen Büxenmeisterey“ |
| 2 | nadpis dělostřelecké části („Eigentliche vnterrichtung, wie ein yedes Geschoß …“, 002r) a jednotlivé „Bücher“ dělostřelecké části | „Das I. Buch Geometrischer Büxenmeisterey“ (002r), „Das II. Buch …“ (008r); III. a IV. Buch dále. Protějšek: „Von der grundlegung … der Stedt“ (o-001r) |
| 3 | definice, předpoklady (suppositiones / satzungen), obecné zásady (gemein sententz), věty (propositiones), důsledky (corollaria) | „Die Erste diffinition oder Regel der außlegung“, „Die erst Supposition oder satzung“, „Der erst gemein sententz“, „Die erst Proposition / oder auffgab des ersten Buchs“, „Das erst Corollarium“ |

- Na 008r tisk opakuje celý nadpis části („Eygentliche vnterrichtung …“); dal jsem ho jako `odstavec` (s poznámkou), aby v obsahu nebyl dvakrát úroveň 2. Úroveň 2 tam má jen „Das II. Buch …“.
- Závěrečné formule („Ende des ersten Buchs der Geometrischen Buchsenmeisterey“, 007v; „Ende der definition des andern Buchs …“, 009v) jsou `odstavec`, ne nadpis.
- Nadpis vysázený na konci strany, jehož text začíná až na další straně, zůstává na straně, kde je vytištěn (009r: „Die zehendt definition“).
- Vedlejší překladové konvence: definice = „definice … čili pravidlo výkladu“, Supposition/satzung = „předpoklad čili ustanovení“, gemein sententz = „obecná zásada“, Proposition/auffgab = „věta čili úloha“, Corollarium = „důsledek“.

## Obsah stran

- **titul (sken 5)** – Hlavní titulní list celé „Architektury“ (tři knihy: perspektiva, geometrické puškařství, geometrické měření), věnování řemeslníkům, impresum Gabriel Heyn, Norimberk 1558, císařské privilegium na 6 let. Bez obrázku (titulní list je čistě typografický, červenočerný tisk).
- **001r (213)** – Titulní list knihy II: obsahový přehled celé knihy (pohyb těles, kvadrant, kalibrová měrka, zbrojnice, opevnění, šiky); malá vinětka (norimberský znak) → `drevorez-213.jpg`.
- **001v (214)** – Bez textu; dva dřevořezy: obléhání města s děly a moždíři (`drevorez-214.jpg`) a schematický řez/půdorys opevnění (`drevorez-214b.jpg`).
- **002r–004r** – Kniha I: 14 definic (rovnoměrně těžké těleso, okamžik, čas, pohyb přirozený a násilný, překážka, účinek, vrhač), 5 předpokladů, 3 obecné zásady; Ryff přidává výklady o živlech (Avicenna, Averroes), o času a o Aristotelových druzích změny.
- **004v–007v** – Kniha I, věty 1–6 s důsledky (zrychlování volného pádu, zpomalování násilného pohybu, nemožnost současného přirozeného a násilného pohybu, nejslabší účinek v bodě přechodu); 5 dřevořezů (věže s padajícími koulemi, dráhy dělových a moždířových střel).
- **008r–009v** – Kniha II: 14 definic (přímé a zakřivené hnaní, obzor, poloměr, kolmice, vodorovný a zvýšený výstřel, 45°, výstřel pod obzor, stejně zvýšené / šikmé výstřely, měření dostřelu); 3 dřevořezy.
- **010r–010v** – Kniha II, 4 předpoklady (rovnoběžnost svislic, dráha = přímka + kruhový oblouk, přechod v přirozený pohyb, nejdelší dostřel na rovině).
- **011r–011v** – Pokračování 4. předpokladu (dřevořez svazku drah s čarami AFL, ADC, AKN) a pomocné geometrické věty 1–3 knihy II (úhly čtyřúhelníku, poměr oblouku a středového úhlu); věta 3 pokračuje na 012r.

## Paralely s Tartagliem

Celá dávka (002r–011v) je převod **Nova scientia (Benátky 1537), kniha I a začátek knihy II** – tedy spisu, který
v knihovně není. Tartagliovy Quesiti (knihy/tartaglia-1554) obsahují jen odkazy na tyto pasáže.

| Ryff | Obsah | Tartaglia |
|---|---|---|
| 002r–004r | definice, předpoklady, obecné zásady knihy I | Nova scientia I (definice, suppositioni, comune sententie); Quesiti se na ně odvolávají v I, 16 (list 22 r) |
| 004v–005r | věta 1 a 2 (zrychlení volného pádu) | Nova scientia I, prop. 1–2 |
| 005v–006r | věta 3 (zpomalování násilného pohybu) | Nova scientia I, prop. 3; Quesiti I, 16 (list 22 r: koule působí nablízko víc) |
| 006v–007r | věty 4–5 | Nova scientia I, prop. 4–5 |
| 007v | věta 6 (nejslabší účinek v bodě přechodu) | Nova scientia I, prop. 6 |
| 008r–009v | definice knihy II (obzor, elevace, 45°) | Nova scientia II, definice; 45° = 6. bod kvadrantu, Quesiti I, 1 (list 5 r) |
| 010r–010v | předpoklady knihy II (tvar dráhy, nejdelší dostřel) | Nova scientia II, suppositioni |
| 011r–011v | pomocné geometrické věty (Eukleidés) | Nova scientia II, první věty |

Vlastní Ryffovy přídavky (zřejmě nejsou u Tartaglii – nelze ověřit, Nova scientia v knihovně chybí): výklad o pěti
prostých tělesech, Avicenna a Averroes (002r), přehled definic času a metrologie prut/stopa/unce (002v), Aristotelovy
druhy změny (003r), přirovnání k člověku spěchajícímu domů (004v) a k člověku vedenému proti vůli (006r).

### Terminologické rozdíly (Ryff DE ↔ Tartaglia IT ↔ zvolený český termín)

| Ryff | Tartaglia | český termín v dávce | pozn. |
|---|---|---|---|
| gleichlich schwer Corpus / gleich gewichtig Corpus | corpo egualmente grave | rovnoměrně těžké těleso | převzato z poznámky Quesiti 22 r |
| natürliche bewegung / natürlicher trib | moto naturale | přirozený pohyb / přirozené hnaní | glosář Tartaglia: přirozený pohyb |
| bewegung durch gewalt / trib von gewalt | moto violente | pohyb násilím / hnaní násilím | glosář Tartaglia: násilný pohyb |
| trib, tryb | moto, tiro | hnaní | Ryffovo slovo pro pohyb vrženého tělesa |
| gewaltiger trib (13. def. kn. I) | proiciente violente | násilný vrhač | zařízení, které těleso vrhá |
| Instantz, Instantzien | instante | okamžik | |
| spacium | spatio | úsek | |
| anstoß / widerstand | ostacolo / obietto | překážka, náraz / odpor | |
| effect | effetto | účinek | |
| Horizont | orizonte | obzor | srov. „vodorovná poloha“ a „poloha rovnosti“ v Quesiti |
| halber Diameter | semidiametro | poloměr | |
| Perpendicular lini / Pleyrechte lini, bleyschnur | perpendicolare / piombino | kolmice / olovná čára, olovnice | glosář Tartaglia: olovnice ← piombino |
| erhöhung, erhöhet | elevatione, elevato | zvýšení / zvýšený (elevace) | glosář: elevace ← elevatione; v textu jsem nechal doslovnější „zvýšení“ |
| gerader schuß vber den Horizonten | tiro perpendicolare | výstřel přímo vzhůru | NEzaměňovat s „přímý výstřel“ (punto in bianco) |
| schlimme schüß | tiri obliqui | šikmé výstřely | |
| gerader trib / krummer trib | moto retto / curvo | přímé / zakřivené hnaní | Quesiti: „přímá dráha“ (retto tramite) |
| Geschoß, Ror, stuck Büchsen, Geschütz | pezzo, artiglieria | zbraň / hlaveň / kus děla / dělo | „Geschoß“ = střelná zbraň, ne střela |
| Lod | balla di piombo | olověná kulka | ne váhový „lot“ (glosář lot = míra) |
| Büxenkugel, Büchsenkugel | balla | dělová koule | |
| dunst des puluers | essalatione / ventosita | výpar prachu | |
| vierung | quadrilatero | čtyřúhelník | |
| Proposition / auffgab | propositione | věta čili úloha | |
| Supposition / satzung | suppositione | předpoklad čili ustanovení | |
| gemein sententz | comune sententia | obecná zásada | |
| Corollarium | correlario | důsledek | |

## Sporná místa (DE + CS + důvod)

1. **002r, odst. 2** – „… nicht scheinbarlichen oder mercklichen in seinem trieb oder beweglichen materi gleicher schwere …“ – věta je v tisku porušená (zřejmě vypadl kus textu). Přeloženo s doplňkem „[nepřekáží; to jest těleso z] pohyblivé látky…“; vysvětleno poznámkou.
2. **004v** – pravý okraj sazby rozmazán dvojitým otiskem; čtení „DE“, „Thurns“, „wie dir“, „in solcher“ doplněna podle smyslu. „wann solcher widerstandt bey C / oder B herauß wer“ → „kdyby byl tento odpor u C, [než] kdyby byl výše u B“.
3. **005r** – „als AB / vnnd CB“ – podle dalšího textu má být „CD“; ponecháno, poznámka.
4. **005v** – „nach außweisung der dritten gemeinen Regel“ – věcně spíše 2. zásada; ponecháno, poznámka.
5. **005v / 006r** – Ryff se odvolává na „vierdten gemeinen sententz“, ale na 004r jsou jen tři obecné zásady – čtvrtá (o násilném hnaní) v převodu chybí. Poznámka na 006r. Doporučuji ověřit proti Nova scientia.
6. **006r** – „auff den widerstand C / dann wo solches im D gesetzet wer“ – má být zřejmě B; dále se zdvojeně srovnává „GF … FE“ a „GF … EF“. Ponecháno, poznámky.
7. **007r** – „von C zu B“ místo „von C zu D“; „außgeschlossen“ za „außgeschossen“. Ponecháno, poznámka.
8. **007v / 010v** – týž dřevořez (shodná štočka) použit dvakrát; jeho písmena (B, C, D, G, E, F) neodpovídají textu ani na jednom místě. Popsáno v `popis`.
9. **008v** – „vom A außgieng“ (na obrazci E) a „die lini EGF“ (má být EFG); „ein krümme inn ein Eck geben wirdt“ přeloženo „dávají zakřivení [a ne] roh“ – doplněk podle smyslu následující věty.
10. **009v, 12. def.** – „schlimme schüß“ přeloženo „šikmé výstřely“ (schlimm = schief); věta je neobratná, doplňky v závorkách.
11. **010r** – „nach außweisung der letzten proposition Euclidis im ersten Buch“ (sbíhání svislic ve středu Země) – odkaz nesedí (I, 47–48 = Pythagorova věta); ponecháno.
12. **010v–011r** – označení bodů ve 4. předpokladu je zmatené (B je jednou koule, jednou bod; ACD, AEDB, ADC); přeloženo doslova, s poznámkou. Smysl ověřen podle dřevořezu na 011r.
13. **011v** – „als de winckel A I D“ čteno „der winckel ABD“ (poškozené písmo); Eukleidés I, 14 by měl být I, 13. Poznámky.
14. **001r** – „Rüxenmeistern“ (tisková chyba za Büxenmeistern) ponecháno; „Pasteyen / Bolwerck“ rozlišeno jako „bašty / bolverky“, ač glosář obojí vede jako „bašta“ (poznámka).

## Místa ověřená ve skenu

Všechny strany byly čteny přímo ze skenu (OCR švabachu bylo místy velmi chybné: Bürenmeisterey, Roz/Ror, Cozper, Dorizonten, fpacium apod.). Zvětšeným výřezem ověřeno: titul (sken 5, dolní polovina – „Werckmeistern … Durch“, impresum), 213 (celý text), 220 (pravý okraj s dvojitým otiskem), 222 (horní odstavec, Euklidův odkaz), 223 (výčet úseků), 224 (text nad obrázkem, „plchs“ = solchs), 226 (6. věta), dále obrazce 220, 222, 223, 224, 226, 227, 228, 232, 233, 234 kvůli písmenům.

Hranice stran: slovo/věta přes hranici rozdělena 005v/006r („vierdten | gemeinen sententz“ – celé „gemeinen“ přesunuto na 006r), 006v/007r, 010v/011r („vil | neher“), 011r/011v, 011v/012r (kustoda „schliessen“ – na 012r tisk slovo opakuje). Vady skenu nezjištěny (žádný chybějící ani zdvojený list); sken 214 je rub titulu bez textu, s dřevořezy.

## Obrázky (vyříznuty do `knihy/ryff-1558/obrazky/`, zkontrolovány)

drevorez-213 (vinětka), 214, 214b, 220, 222, 223, 224, 226, 227, 228, 228b, 232, 233, 233b, 234 – 15 souborů, všechny < 400 kB.
Pozn.: na hlavním titulu (sken 5) prosvítá rubový dřevořez, ale sám titul obrázek nemá – blok `obrazek` nezaložen.

## Návrhy hesel do glosáře (knihy/ryff-1558/glosar.yaml, případně jazyky/de.yaml)

| id | cs | de (tvary) | kategorie | pozn |
|---|---|---|---|---|
| rovnomerne-tezke-teleso | rovnoměrně těžké těleso | gleichlich schwer Corpus, gleichlich schweren Cörper, gleich gewichtig Corpus, Corpus gleichlicher schwere | pojmy | Tartaglia „corpo egualmente grave“: těleso, jemuž vzduch pro tíhu a tvar znatelně nepřekáží (dělová koule) |
| hnani | hnaní | trib, tryb, trieb, triebs, tribs | pojmy | pohyb vrženého tělesa; „natürlicher trib“ = přirozené, „trib von gewalt“ = násilné hnaní |
| prirozeny-pohyb | přirozený pohyb | natürliche bewegung, natürlicher trib | pojmy | volný pád svisle dolů; Tartaglia moto naturale |
| nasilny-pohyb | násilný pohyb | bewegung durch gewalt, trib von gewalt, gewaltiger trib | pojmy | Tartaglia moto violente |
| okamzik | okamžik | Instantz, Instantzien | pojmy | lat. instans; krajní bod úseku pohybu |
| obzor | obzor | Horizont, Horizonten | pojmy | kruh se středem v tělese; vodorovná rovina výstřelu |
| kolmice | kolmice | Perpendicular lini, Perpendicular, pleyrechte lini, pleyrichtig | pojmy | |
| olovnice | olovnice | bleyschnur, pleyschnur | nastroje | jako u Tartaglii (piombino) |
| zvyseni | zvýšení (elevace) | erhöhung, erhöhet | pojmy | Tartaglia elevatione; zvážit sjednocení s heslem „elevace“ |
| ucinek | účinek | effect, endliche wirckung | pojmy | |
| definice | definice | definition, diffinition, Regel der außlegung | pojmy | |
| predpoklad | předpoklad | Supposition, satzung | pojmy | |
| obecna-zasada | obecná zásada | gemein sententz | pojmy | axióm |
| veta | věta | Proposition, auffgab | pojmy | |
| dusledek | důsledek | Corollarium, Corallarium | pojmy | |
| kalibrova-merka | kalibrová měrka | Visierstab | nastroje | (už v kniha.yaml; zatím v glosáři chybí – výskyt 001r) |
| parkan | parkán | Zwinger | opevneni | 001r; v glosáři chybí |
| bolverk | bolverk | Bolwerck, Bollwerck | opevneni | glosář je slučuje s „bašta“; u Ryffa stojí vedle „Pasteyen“ – zvážit samostatné heslo |
| olovena-kulka | olověná kulka | Lod (ve smyslu střely) | strelivo | odlišit od míry „lot“ |

## Osoby a místa pro rejstřík

- Vitruvius (Vitruuij) – titul
- Gualtherus Hermenius Rivius = Walther Hermann Ryff – titul, 001r
- Gabriel Heyn, norimberský tiskař – titul
- Avicenna (Auicenne), Averroes (Auerrois) – 002r
- Aristotelés (Aristotele, Aristotiles; Physica) – 002v, 003r
- Eukleidés (Euclidis) – 005v, 010r, 011r, 011v
- Norimberk (Nürmberg) – titul
