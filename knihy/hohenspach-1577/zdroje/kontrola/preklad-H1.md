# Překlad dávky H1 – titul, věnování 1–10, fol. 1 r – 5 v

Strany: `titul`, `venovani-1` … `venovani-10`, `001r` … `005v` (21 stran), stav `prelozeno`, `overeno_clovekem: false`.
Originál přepsán podle skenů (`scratchpad/hoh/pdf/iNNN.jpg`) s pomocí `ocr_sbb.txt`; zkratky s nadtržením rozepsány
(vñ → vnnd, Hauptmañ → Hauptmann, munitiõ → munition, ẽ → en, dz → das, ꝛc. → etc.), živé záhlaví, signatury a kustody
vynechány, iniciály doplněny (GEstrenger, ERstlich). Slova dělená přes hranici stran přesunuta celá (ge|ringsten → v3,
Büch|lein → v6, nach|theil → v7, ge|wesenen → v9, las|sen → v10, gehö|rig → 002r, Der|halben → 002v).
Kontrola: `over_strany.py … --prisne` 0 chyb, 2 varování (003r „fein ordentlich / fein kurtz“ – správné slovo, ne OCR);
`over_glosar_odkazy.py` 0 nefunkčních odkazů.

## Obsah
- **Titul**: Krátká a potřebná zpráva o polním písařství; pro ty, kdo slouží válečným knížatům, vojevůdcům, plukovníkům a hejtmanům; Stanislaus Hohenspach z Kraňska, Heidelberg, Jacob Müller 1577.
- **Věnování** (tiskař Jacob Müller rytíři Clausi von Hattstatt, polnímu hejtmanovi císaře): Fronspergerův válečný řád popisuje písaře jen obecně; na znalých písařích velmi záleží (přehlídka, výdej munice, výplata). Müller knížku dostal do rukou a vydává ji na naléhání přátel; „podvodné kousky“ v ní uvádí jen jako varování. Dedikuje ji Hattstattovi jako zkušenému válečníkovi a na doporučení svého zesnulého příbuzného Moritze Eglingera, Hattstattova úředníka. Datováno v Heidelbergu 23. 3. 1577.
- **1 r – 2 v**: Úřad hejtmanského písaře – umět psát a počítat, zapisovat peníze na najímání, vyžádat si patent; zápis naverbovaných (značky R./H., běžné, zápůjčky), vzor lístku (Paliten) s přehlídkovým místem v Klosterneuburgu; na přehlídkovém místě obejít s furýrem ubytování a zkontrolovat verbíře. Oddíl o vydaných zbrojích a zbraních (seznam „Item…“).
- **3 r – 3 v**: Zkratky výzbroje (G. R., Sch. R., R. R., W. R., H., Sp., St.) a vzor rozdělení; přepis do rejstříku rot a srážky při výplatě; pravidla sestavení přehlídkového rejstříku (pořadí: šlechtici/bývalí velitelé a dvojžoldnéři, střelci, prostí knechti; 10 mužů na list, dva shodné exempláře).
- **4 r – 5 v**: Přední list (stav, Staat) dodávají komisaři a plukovník; příklad z Uher (poručík jako první muž rejstříku); profousův pacholek na konec rejstříku; průběh přehlídky (komisaři, ulička, čtení po 3–4 jménech), značky čárka, přeplatky (½ … vj), Kr. (nemocný), Nota; začátek pasáže o „slepém jménu“ (pokračuje na 006r).

## Sporná čtení a místa ověřená ve skenu
- **titul** „Was einem *rechtem* Feldschreiber“ – kaligrafické červené písmo, čteno „rechtem“ (kniha.yaml má v podtitulu „rechten“). Sken spíš „rechtem“ s ozdobným tahem; ověřit okem.
- **venovani-2** „in *angeben* vnnd werenden Kriegszügen“ – nejspíš tisková chyba za „angehenden“; přeloženo „na začínajících a probíhajících“ (poznámka).
- **venovani-5** „mich ferner *beschemet*“ – tisk jasně (ověřeno výřezem); smysl „bescheinet“; přeloženo „jak se mi dále ukazuje“ (poznámka).
- **venovani-7** „das *diejeuigen*“ (tisk, chyba za diejenigen) a „hab *dem selbigen* vralten brauch“ (tisk) – ponecháno podle tisku.
- **venovani-10** „Jacob Müller / von *Güglingen*“ – sken jasně Güglingen; **kniha.yaml (poznamky_k_prekladu → STRUKTURA) uvádí „z Göppingen“ – navrhuji opravit na Güglingen.**
- **001r** nadpis „Hauptmañs“ (nadtržení) → přepsáno „Hauptmanns“ (kniha.yaml cituje „Hauptmans“).
- **001v** značka před jménem je „R.“ (OCR „N.“) – ověřeno výřezem; vykládáno jako Rüstung. Částky: „1. Kro.“, „2. kr.“, „3. kr.“, „2. kr.“, „30. cr.“ (ověřeno). **Sporné**: „kr.“ je v knize jinak krejcar (srov. 026r), ale běžné 3 kr. a zápůjčky 2 kr. by byly nepřiměřeně malé – možná koruny. V cs ponecháno „kr.“ a vysvětleno poznámkou.
- **001v/002r** „Paliten“ – lístek pro naverbovaného (= Bolleten); přeloženo „lístek“ bez `{}`.
- **003r** pruhovaná zbroj má značku „R. R.“ (ne G. R.) – ověřeno výřezem v textu i ve vzoru; ponecháno.
- **003v** „ins *rot* Register“ – přeloženo „do rotního rejstříku“ (Rott Register), čtení „červený rejstřík“ nelze vyloučit (poznámka). „*ordeutlich*“ – tisková chyba za ordentlich, ponecháno. „doch nicht als 10. Mann“ – chybí „mehr“, přeloženo „ne víc než 10 mužů“.
- **004r** „passiern / *dann* wie“ (OCR „daß“, sken „dañ“). „*meiuunge*“ (tisk, chyba za meinunge) a „*Lentenampt*“ (chyba za Leutenampt) ponechány, vysvětleno. Poslední věta strany pokračuje bez odsazení na 004v („Wils der Commissari …“) → 004v `pokracovani: true`.
- **004v** „des Hauptmanns *Schrelber*“ – tisková chyba, ponecháno (zmíněno v poznámce 2).
- **005r** číslice přeplatků „ʒ. j. iʒ. ij. … vj. ꝛc.“ – zvláštní znak pro ½ přepsán „ʒ“, v cs „½“. **Výpočty ověřeny**: žold 4 zl.; i½ × 4 = 6 → 10 zl. ✓, j × 4 = 4 → 8 zl. ✓. Konec strany „schreibt man auff den strich gut:“ pokračuje bez odsazení na 005v.
- **005v** značka přeškrtnuté čárky přepsána „–+–“ (v tisku čárka s křížkem a háčkem) – přibližné, poznámka.

## Terminologická rozhodnutí
- Feldschreiber / Feldtschreiberey → polní písař / polní písařství (bez `{}`, glosář tvar nezná).
- Hauptmanns schreiber → hejtmanský písař (`{Hauptmanns}` + `{schreiber}`); Muster Register → přehlídkový rejstřík; Musterherr → přehlídkový komisař; Commissari → komisař; forder blat / vorblat → přední list; Staat → stav.
- E. G. (Ewer Gestreng) → Vaše Statečnost; Gestreng, Edel vnd Vest → statečný, urozený a slovutný.
- Feld-Oberster (Hattstatt) → polní hejtman (glosář); Feldherr → vojevůdce (knižní glosář); Kriegsman → válečník `{Kriegsman}` (heslo válečný lid).
- Sturmhut/Sturmhüt → útočná přilba; Schützen Hauben → střelecké přilby (bez `{}`); Fleschen → prachovnice; Achseln → náramenice (bez `{}`).
- „Vnd ob der Herr auff dem Musterplatz …“ (002v) je v tisku vysázeno jako nadpis (větší první řádek, obrácená pyramida) → `nadpis` úroveň 2.
- **Rozpor glosáře a kniha.yaml**: kniha.yaml uvádí Wachtzedel = strážní cedule, Paßport = pas; glosář má strážní lístek (Wachtzedel) a průvodní list (Paßport). Platí glosář – upozornění pro další dávky.

## Návrhy do glosáře (needitováno)
| tvar | český termín | heslo / pozn. |
|---|---|---|
| Feldschreiber, Feldtschreiber | polní písař | nové heslo nebo tvar k „písař“ |
| Feldtschreiberey, Schreiberey | polní písařství / písařství | nové heslo |
| Paliten, Palliten | lístek (verbovní lístek) | k heslu propustka (Bolleten) nebo samostatně |
| Petent | patent (plná moc hejtmana) | nové heslo |
| Raittung, raittung | vyúčtování | nové heslo |
| gewerbsmann | verbíř | nové heslo |
| forder blat, forderen blats, vorblat | přední list (stav) | nové heslo, souvisí se „stav“ (Staat) |
| Sturmhuet | útočná přilba | doplnit tvar |
| Achseln | náramenice | doplnit tvar (glosář má jen Achsseln) |
| Fleschen | prachovnice | doplnit tvar k prachovnička |
| Schützen Hauben | střelecká přilba | nové heslo |
| Commissarij | komisař | doplnit tvar (koncovka -ij se nenormalizuje) |
| HackenSchütz | střelec z hákovnice | doplnit tvar |
| Kriegsübung | válečné cvičení | doplnit tvar (glosář má Kriegsvbung) |
| gut machen, gut gemacht | uznat (při přehlídce) | nové heslo |
| Steckenknecht | profousův pacholek | doplnit `pozn` (nečestná služba) |

## Osoby a místa pro rejstřík
- Osoby: Stanislaus Hohenspach (autor), Jacob Müller z Güglingen (tiskař, Heidelberg), Claus (Nikolaus) von Hattstatt (adresát), Leonhard Fronsperger („von Fronsperg“), Moritz Eglinger (Hattstattův úředník, příbuzný tiskaře); vzorová jména (Hans von Bärch, Leonhart von Koburg, Jacob Mawrer von Lautkirch aj.) do rejstříku nedávat.
- Místa: Kraňsko (Krayn), Heidelberg, Frankfurt nad Mohanem, Hattstatt (Hadtstadt), Güglingen, Klosterneuburg (Closternewburg), Uhry (Vngern), Ulm, Sterzing (Stertzing), Kempten.
