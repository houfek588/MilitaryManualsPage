# Revize R05 – Albrecht, Kriegsordnung 1555: fol. 19 r – 27 v (skeny 83–100)

Na všech 18 stranách jsem přepis `de` porovnal se skenem řádek po řádku (výřezy ×2, sporná čísla výřezy ×4), zkontroloval jsem překlad, terminologii, poznámky a přepočítal všechny rozpočty. Všechny strany mají `stav: zkontrolovano` a `overeno_clovekem: false`.
`over_strany.py --prisne`: 18 stran, 0 chyb, 0 varování. `over_glosar_odkazy.py`: 0 nefunkčních odkazů v celé knize.

## Opravy přepisu `de` (proti skenu)
| strana | bylo | opraveno |
|---|---|---|
| 019r, 019v, 020r, 021r, 021v, 023r, 023v, 024r, 025r, 026r | „wigt eins an …“ | „wigt **eine** an …“ – písař tu píše zřetelně koncové -e (srov. 020r ×4). „eins“ zůstává na 025v, 026v, 027v, kde je kulaté s. |
| 019r | „an Jrem Ror“, „geuierten“, „auf die pferdt“, „thun zu den pferden zu“, „sampt jren“ | „an Jrem ror“, „geuierdten“, „auf die pferd“, „thun zu den pferden / zu“, „sampt Jren“ |
| 020r | „kugel vnd puluer wagen“ (souhrn) | „puluer wegen“ |
| 022v | „thut zu den pferden“ | „thut zu dem pferden“ (chyba písaře) |
| 024r | „Buchsenmeistern / handlangern“ | „handtlangern“ |
| 025v | „sampt kugel vnd puluer wagen“ | „puluer wegen“ |
| 027r | „Thun die 24 Mortir“ | „Thun die 24 **Martir**“ (ve skenu zřetelné a) |

Všechna čísla jsem ověřil ve skenu, u rozporných hodnot výřezem ×4: 7137 (020r), 1 Seel 9 Rutten (021v), 2433 (022r), 7666 (022v), 2760 a 197½ (026r). Zlomky ½ jsou psané nad sebou. Počty kusů na okraji (8, 8, 8, 10, 4, 8, 12, 20, 16, 20, 16, 20, 24, 50) odpovídají souhrnům. Členění odstavců odpovídá rukopisu. Na 021r je „geschehen aus einem stuck …“ uvnitř prvního odstavce, nejde o nový odstavec, a sloučení je tedy správné. 021v „Thut zu den 10 stucken“ začíná sice malou ozdobnou iniciálou, ale věta pokračuje z předchozí strany, proto `pokracovani: true` ponecháno.

## Opravy překladu a terminologie
- **Provazec:** všechny výskyty „provaz“ jsem nahradil tvarem „provazec“ (1 provazec a 7 prutů …). Na každé straně je při prvním výskytu `{Seel}` nebo `{Sel}` podle `de`, u prutu `{Rutten}` (021r `{rutten}`).
- **Handtlanger:** překládám jako „pomocník u děla“ s odkazem `{Handtlanger}`, `{Handlanger}`, `{Hantlanger}` nebo `{handtlanger}` (tvar podle bloku) při prvním výskytu, dál jen „pomocník“.
- **Doplněné odkazy:** `{Basilisckus}` (019r), `{Feltschlangen}` (023v, 024r), `{Mortir}` (025v, 026r, 026v), `{Martir}` (027r), `{Fackenetlein}` (027v).
- **Fassung:** „lafetování“ jsem nahradil spojením „na své lafetě“, resp. „i s jejich lafetami“. Výklad je v poznámce na 023v a 024r.
- **Plynulost (jednotně na všech stranách):**
  - „Každý z nich váží samotnou hlavní 75 centů“ → „Hlaveň každého z nich váží 75 centů“.
  - „K jednomu dělu to i s hlavní … činí 111 koní“ → „K dopravě jednoho děla i s hlavní … to činí 111 koní“.
  - „Před jeden vůz“ → „Před každý vůz“.
  - „Vždy na 8 koní patří“ → „Na každých 8 koní patří vždy“.
  - „50 liber kamene nebo ohnivou kouli“ místo nepřesného „kámen o 50 librách“.
  - Částky se zlomkem píšu jednotně „832½ zlatého“ (gen. sg.).
  - Na 019v a 024r–025v jsem opravil vazbu „ziehen fur einem stuck“ na „jedno dělo táhne/táhnou“.
- **Poznámky:** jsem zkrátil a sjednotil (měsíc = 30 dní, ort = ¼ zl. = 7½ zl. měsíčně). Smazal jsem samostatnou poznámku o Handtlangerovi (vysvětluje ji heslo glosáře). Doplnil jsem křížové odkazy [[…]] na sousední listy a na [[069r|fol. 69 r]] (soustava měr: 1 prut = 14 stop, 10 prutů = 1 provazec). U chybných dílčích součtů (7137, 2433, 7666) uvádím, že je celkový souhrn na fol. 28 r přebírá.

## Rozpočty – přepočet (všech 15 druhů vč. šarfmecí z 018v)
Většina výpočtů souhlasí. Nesoulady rukopisu jsou v textu ponechané a vysvětlené v poznámkách:

| strana | místo | rukopis | správně |
|---|---|---|---|
| 019r | koule na 1 bazilišek | 10 vozů × 23 = 230 | 240 (souhrn: 84 vozů = 1920 : 23) |
| 019v | koule na 1 slavíka | 7 × 32 = 224 | 240 |
| 020r | pomocníci u 8 slavíků | 24 | 16 |
| 020r | měsíc, 8 slavíků | 7137 zl. | 7302 zl. (ani s 16 pomocníky – 7242 – nesedí) |
| 021r | pacholci u kartouny | 28 | 26,6 (částka 210 sedí s 28) |
| 022r | měsíc, 4 ohnivé moždíře | 2433 zl. | 2333 zl. |
| 022v | měsíc, 8 moždířů | 7666 zl. | 7966 zl. |
| 023r | „zu solchen stucken“ | – | má být „kugeln“ |
| 023v | koule polní kulveriny | 1½ × 200 = 300 | 320 |
| 025r | „zu den 8 stucken 120 knecht“ | 8 / 120 | 20 děl / 102 pacholků (3115 zl. sedí se 102; tužkou podtrženo „!?“) |
| 026r | koule 16 polovičních mortýrů | 2760 | 2560 (80 vozů sedí s 2560) |
| 026r | koně, malý ohnivý moždíř | 197½ zl. | 172½ zl. (197½ = náklad na polní kulverinu z 024r – patrně přenesení). Na 026v z toho plyne 274¾ místo 249¾; souhrn 4935 je správný. |

**Velikost prostranství pro skupinu děl** (podle plochy n × a²). Text strany sám nepočítá, jde o můj odhad, a proto je v poznámkách formulován opatrně:
- souhlasí: 019v (17), 024v (12), 026r (16);
- přibližně: 020r (14,1 → 15), 020v (11,3 → 11), 023v (13,9 → 13), 024r (13,4 → 12), 026v (13,4 → 13);
- výrazně nesedí: 021v (16 × rukopis 19), 022r (8 × 9), 022v (17 × 16), 025v (13,4 × 10), 027r (4,9 × 7, patrně kvůli vozům).

**Celkový souhrn na 028r** (232 kusů, 1660 vozů, 8058 koní, 3546 osob, 87 586 zl.) jsem přepočítal a souhlasí ve všech položkách:
- 87 586 zl. obsahuje chybné dílčí částky 7137, 2433 a 7666;
- osoby: 3040 pacholků + 243 puškařů/střelců + 263 pomocníků;
- vozy: 1526 + 66 × 2 + 2.

## Sporná místa (k rozhodnutí)
1. **028r (jiná dávka, needitováno), poznámka 3:** „včetně chybných dílčích částek na fol. 20 r, 22 r a 26 v“. Částka 7666 je na **fol. 22 v**, ne 26 v. Navrhuji „fol. 20 r, 22 r a 22 v“.
2. **028r, začátek `cs`:** „denně jeden {ort} a na každých 8 {pferdt} [připadají] 3 pacholci … každému měsíčně 8 {gulden}“. Chybí česká slova, v textu zůstaly jen odkazy. Navrhuji: „denně jeden ort {ort} a na každých 8 koní 3 pacholci … každému měsíčně 8 zlatých {gulden}“. Navázání na 027v („Na koně se dává | denně jeden ort …“) je jinak v pořádku.
3. **018v (B04/R04), poznámka 7:** „prut … asi 4,3 m (chełmińská míra)“. Podle fol. 69 r má prut 14 stop autorovy míry a skutečnou délku text neudává. Doporučuji metrický údaj odstranit nebo ho označit jako přibližný a nejistý. Na 018v je také „geuierten“; ve skenu 019r stojí zřetelně „geuierdten“, takže to ověř i tam.
4. **„stet niemandt fur schaden“** – výklad „za škodu na koních nikdo neručí“ (019r, pozn. 4) není jistý. Možný je i opačný smysl („za škodu nikdo nestojí“, tj. škody se zvlášť nehradí). Smysl obou čtení je blízký.

## Nejistá čtení
- Velké a malé R/r u „Ror“ a H/h u „Handtlanger“ písař nerozlišuje zřetelně. Ponechal jsem čtení překladatele, kromě jasných případů (019r „Jrem ror“).
- „geuierten / geuierdten / geuirten“ – písař střídá tvary. Opravil jsem jen 019r, kde je „d“ jisté; jinde ponecháno.
- „plaz“ × „platz“ – ve skenu bývá „plaz“ (snad ligatura tz). Ponechal jsem „platz“ jako dosud.
- 025r: pozdější tužková značka na okraji – „!?“ nebo „|?“.

## Hranice dávky
- 018v → 019r: 018v končí hotovým odstavcem, 019r začíná nadpisem. V pořádku.
- 027v → 028r: věta „vnd man gibt auff ein pferdt | des tags ein ort“ navazuje a 028r má `pokracovani: true`. Problém s českým textem 028r viz sporné místo 2.
- Uvnitř dávky jsem zkontroloval všechny přechody vět přes stranu (019r/v, 021r/v, 023v/024r, 025r/v, 025v/026r, 026v/027r). Na 023v/024r je předěl „Střelci se dává | měsíčně 10 zlatých“.

## Návrhy do glosáře (needitováno)
- **lafeta** ← doplnit tvary `fassung`, `fassungen` (Albrecht: „wirt in Jrer fassung gefurt“ u polních děl).
- **prut** – knižní výjimka v `knihy/albrecht-1555/glosar.yaml` s poznámkou „u Albrechta 1 prut = 14 stop, 10 prutů = 1 provazec (fol. 69 r)“. Základní heslo má poznámku podle Solmse.
- **moždíř** ← doplnit `halbe Mortir`, `Halbe Mortir`. Na začátku revize byl kvůli tomu na 032v nefunkční odkaz `{halbe mortir}` (jiná dávka); při závěrečné kontrole už hlášen nebyl. Případně zvážit samostatné heslo „mortýř“, protože se v knize ustálil překlad „mortýř“ (022r, 025v–027r, 031r–033v), ale odkaz vede na „moždíř“.
- **poloviční kulverina** ← doplnit `halben schlangen` (025r).

Osoby a místa pro rejstřík: žádné.
