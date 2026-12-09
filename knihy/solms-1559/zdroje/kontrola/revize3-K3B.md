# 3. revize – Solms 1559, dávka K3B (`3-013v`–`3-027r`, 28 stran)

Strany: `3-013v 3-014r 3-014v 3-015r 3-015v 3-016r 3-016v 3-017r 3-017v 3-018r 3-018v 3-019r 3-019v 3-020r 3-020v 3-021r 3-021v 3-022r 3-022v 3-023r 3-023v 3-024r 3-024v 3-025r 3-025v 3-026r 3-026v 3-027r`.
Sousedé `3-013r` a `3-027v` jen čteny; návaznost `3-013r → 3-013v` („nechají | vozy jet vedle šiku“) a `3-027r → 3-027v`
(„zachází se s nimi zdlouhavě, | a navíc lze…“) sedí. Pracováno jen s `de` v YAML (bez skenů a OCR). `de`, struktura, `stav`
ani `overeno_clovekem` se neměnily.

Kontrola: `over_strany.py … --prisne` → 28 stran, 0 chyb, 0 varování; `over_glosar_odkazy.py` → 0 nefunkčních odkazů.
Všechny odkazy `{}` v dávce jsem prošel skriptem, který je rozřeší stejně jako `build.py`: po úpravách žádný odkaz nevede
na nesprávné heslo, žádný se na stránce neopakuje a každý tvar stojí v `de` téhož bloku.

## Přehled změn po stranách

Většina zásahů se týká odkazů: hlavně ruším zdvojené odkazy na totéž heslo (*Büchsen / geschütz / stück* → dělo,
*Gefäß / Lade* → lafeta, *Cent.* → cent, *Plechbüchsen* → plechová nádoba) a odkazy na nesprávné homonymum.

| Strana | Změny |
|---|---|
| `3-013v` | *Ampt vnd befelch* „úřad a pravomoc“ → „úřad {Ampt} a povinnost“. *zug* (vozový průvod) „je-li tažení jen trochu velké“ → „je-li vojsko na pochodu {zug} …“; „v poli tažení zkrátit“ → „pochod zkrátit“. Zdvojený `{geschütz}` zrušen; „Mezi tím jdou šancíři“ → „Mezi nimi“ (*Darzwischen*). |
| `3-014r` | **`{gewaltig hauff}` vedl na heslo šik** → `{gewaltigen hauffen}` (hlavní houf). `{rüstung}` (heslo zbroj, zde výzbroj zbrojnice) zrušen. Zrušeny zdvojené `{stück}`, `{büchsen}`. Doplněny `{Instruction}`, `{Ampt}`, `{roß}`. „úřadu a pravomoci“ → „úřadu a povinnosti“. „musí přípřeží zapřáhnout více koní“ → „musí zapřahat více koní“. |
| `3-014v` | Zrušeny `{pferden}` (zdvojený kůň), `{rüstung}` (homonymum), `{geschütz}` (zdvojený). Doplněn `{Brücken}`. |
| `3-015r` | Zrušen `{hauffen}` (vede na šik, česky „houfy“). Doplněny `{stein}`, `{ampter}`. „po kapitolách s jeho články“ → „po kapitolách a článcích“. |
| `3-015v` | beze změny (text i odkazy v pořádku) |
| `3-016r` | *beuelch vnd versehung* „pravomoc a správu“ → „svěřené velení a povinnosti“. Zrušeny zdvojené `{Büchs}`, `{Mörsern}`, `{geschütz}`. Doplněny `{Flecken}`, `{sprengen}`, `{stein}`. |
| `3-016v` | Zrušen zdvojený `{Büchs}`. |
| `3-017r` | Zrušen zdvojený `{büchsen}`. „v puškařském umění“ → „v puškařství {Büchsenmeisterei}“ (heslo). |
| `3-017v` | *vnderscheidt vnd theilung* „rozdíl a rozvržení“ → „rozdíl a [správné] poměry {theilung}“ (jako na `3-016r`–`3-017r`). Zrušen zdvojený `{Büchsen}`. |
| `3-018r` | **`{anschlag}` vedl na heslo pažba** (zde návrh, plán) → zrušen. Zrušeny zdvojené `{Polwerck}` (bašta, už je `{Pastei}`) a `{geschütz}`. |
| `3-018v` | beze změny |
| `3-019r` | doplněn `{Ampt}` |
| `3-019v` | doplněny `{schweffel}` (síra) a `{koln}` (dřevěné uhlí) |
| `3-020r` | doplněny `{Schwefel}`, `{koln}` |
| `3-020v` | Nadpis „O ledku, síře {Schwefel} a uhlí {Koln}“. Zrušen zdvojený `{büchsen}`. |
| `3-021r` | „24 článků, na něž se má puškař vyptávat“ (dvojznačné) → „na něž se má puškaře ptát“. Zrušen zdvojený `{Geschütz}`. |
| `3-021v` | Zrušeny `{Kriegßrüstungen}` (heslo zbroj, zde obecně válečná výzbroj) a `{Handtgeschütz}` (vede na dělo, česky „ruční palné zbraně“). Zrušeny zdvojené `{Prechgeschütz}`, `{stück}`, `{Büchsen}`. Doplněn `{Summasummarum}`. |
| `3-022r` | Zrušeny `{Kriegßrüstungen}`, `{Kriegßrüstung}` (vedle *Harnisch* jde o jinou věc než zbroj), `{Handtgeschütz}` a zdvojené `{Büchsen}`, `{Prechgeschütz}`. Doplněny `{Landtschafft}`, `{Gezelt}`. |
| `3-022v` | Zrušeny zdvojené `{laden}`, `{Cen.}`, `{Ziehpferden}`, `{Gefäß}`, `{Lade}`. |
| `3-023r`–`3-027r` | **Rozpočty sjednoceny** podle 2. revize C: „potřebují samy pro sebe na kovu X centů“ → „samy o sobě potřebují X centů kovu“; „váží na železe X centů“ → „váží X centů železa“; „Tolikéž prachu činí“ → „Stejně tolik prachu činí“ (`3-023r`, `3-023v`, `3-024r`, `3-024v`, `3-025r`). Zrušeny zdvojené odkazy (`{Blechen Büchsen}`, `{Zugpferdt}`, `{gefäß}`, `{Cent.}`, `{lade}`, `{Blechenbüchen}`, `{Lade}`, `{Büchs}`, `{Feldschlangen}`, `{Geschütz}`, `{Plechbüchsen}`, `{Laden}`, `{Plechenbüchsen}`, `{cent.}`, `{vierteil Schlangen}`, `{geschütz}`, `{Büchsen}`). |
| `3-023v` | „přísluší zapřáhnout 40 tažných koní“ → „přísluší před každé z nich zapřáhnout 40 …“ (bez toho text nedával součet 160). |
| `3-024r` | „má na váze držet 50 centů“ (kalk) → „má vážit 50 centů“; „Příslušných kladkostrojů … musí být celkem: kladkostrojů 3“ → „Ke všem těmto 4 kusům tedy musí být celkem: …“. |
| `3-024v` | Věta o zápřahu kartoun přestavěna („počítá-li se jednomu koni půltřetího centu, je třeba před každý vůz zapřáhnout 20 koní“). Doplněn `{Summa summarum}`. Pozn. 2 doplněna: 12 vozů na 360 centů znamená 30 centů na vůz místo obvyklých 24. |
| `3-025v` | Zrušen `{Geschütz}` (zdvojený, a *schweren Geschütz* nemá tvar v glosáři). „těžkého dělostřelectva“ → „těžkých děl“. |
| `3-026r` | beze změny (výpočty sedí s `de`) |
| `3-027r` | **`{schweiben}` vedl na otočný kotouč** (zde *hölzen schweiben* = dřevěné kotouče, nízká kola), proto zrušen. Pozn. 4 doplněna: tištěné *130* nesouhlasí ani se součtem tištěných mezisoučtů (54 + 40 = 94). |

**Kontrola čísel**: všechny rozpočty `3-022r`–`3-027r` jsem přepočítal (váhy, koule, vozy, koně, kladkostroje, lopatky, nádoby).
Stávající poznámky o chybách tisku (93 místo 132, 25 místo 35 vozů, 104, 915, 479, 1800 místo 1008, *20. Centner*, *133*,
12 koní u polovičních kartoun, 190 koní u šarfmec) odpovídají. Ostatní součty sedí: 1214, 874, 2222, 1256, 151, 72, 1394, 26.

## Rozhodnutá stará sporná místa (revize2-kniha3-B)
1. **`3-016v` *geust er die so dick vber die recht theilung …*** (bod 2): ponechal jsem oznamovací znění. Navazuje na
   námitku puškaře („vždyť on ji musí vyzkoušet a ručit za ni“) a zbrojmistr ji přijímá („Ano, to je pravda. On ji ale odlije …“).
   Podmínkové čtení kontext nepodporuje.
2. **`3-017v` *Fewer* = „ohňostroje“** (bod 6): ponecháno podle glosáře. Dobové „ohňostroj“ znamená i válečné zápalné náboje
   a v témže článku stojí *mit fewer vnd stein*. Odkaz `{Fewer}` vede na heslo `ohnostroj` správně.
3. **`3-014v` *hebzeug* bez odkazu** (bod 5): zůstává bez odkazu. Kolize *züg* (tažení) a *Hebzeug* (kladkostroj) v témže
   výčtu trvá, návrh na řešení je níže v glosáři.

## Sporná místa k rozhodnutí (přenesená)
1. **`3-023r` (blok 1), `3-023v` (blok 11)**: *bedarff man einn Monat / etc. thůt Wägen 2.* Překlad: „je třeba na jeden měsíc
   atd. – činí to 2 vozy“ (pozn. 1 na `3-023r`). Smysl zůstává nejasný. Návrh: ponechat.
2. **`3-018r`**: *Stadt die nicht gantz wol Leudt ist* → „není docela dobře opevněno“ (pozn. 3). Ponechal jsem to, ale možné
   je i „není příliš dobře položeno“ (*wol leit*). Rozhodne jen sken nebo paralelní místo.
3. **`3-024v`**: *sein besonder war / gefäß vnd füer* → „zvláštní výstroj[?], lafeta a potah“ (pozn. 1). Ponecháno.
4. **`3-013v`**: *zug* (vozový průvod, pochod) jsem přeložil „vojsko na pochodu {zug}“ / „pochod“ a odkaz vede na `tazeni`.
   Pokud se zavede heslo „pochod“, je třeba odkaz přesměrovat.
5. **`3-014r`, `3-014v`**: *mit aller rüstung* (výzbroj zbrojnice) je bez odkazu, protože heslo `zbroj` znamená brnění.

## Podezřelá místa přepisu
Všechna místa dávky už mají poznámku z dřívějších kol. Jde o tiskové chyby ověřené ve skenu ve 2. revizi a zde nic neměním:
`3-013v`/`3-015r` *Schiffbürcken*; `3-015r` *schwerffen*; `3-016v` *sprich er*; `3-017r` *Wager*, *so ler*, *keinen*;
`3-018r` *schirfflich*, *beschatzung*, *dariber*, *Leudt*; `3-018v` *befleisset*, *gedecken*; `3-019v` *geleuter*, *der Salpeters*;
`3-021r` *zu sotern*, *gůtem*, *alles stück*; `3-021v` *vnd ein Brechgeschütz*, *Perchgeschütz*; `3-022r` *nottufft*,
*Augpurgischs*; `3-024r` *Notschlagen*, *93*, *Blechenbüchen*; `3-024v` *war*; `3-025r` *vnd zweien achsen*;
`3-025v` *20. Centner*; `3-026r` *133*; `3-027r` *1800*, *Augspurgischs gewichs*.
Nové podezřelé čtení jsem nenašel.

## Chyby struktury
Nenalezeny.

## Návrhy do glosáře

| id | cs | de | kategorie | pozn |
|---|---|---|---|---|
| `hlavni-houf` (přesunout tvar) | hlavní houf | + `gewaltig hauff` | jednotky | Tvar je dnes u hesla `sik`, takže `{gewaltig hauff}` vedl na šik (`3-014r`). Odebrat ze `sik`. |
| `kotouc` (přesunout tvar) | kotouč (nízké kolo) | + `schweiben` | delostrelectvo | Dnes je *schweiben* u hesla `otocny-kotouc`. Na `3-027r` jde o *hölzen schweiben* = dřevěné kotouče (srov. *höltzen scheiben* l. 28r). |
| `zbroj` (odebrat tvary) | zbroj | − `Kriegßrüstung`, `Kriegßrüstungen`, `Kriegsrüstung` | vyzbroj | Na `3-021v` a `3-022r` stojí vedle *Harnisch* („mit Harnisch, allerlei gewehr vnd Kriegßrüstungen“), tedy obecně válečná výzbroj a výstroj. Navrhuji nové heslo `valecna-vyzbroj` (válečná výzbroj) nebo dát tyto tvary do `bez_odkazu`. Totéž platí pro malé *rüstung* ve zbrojnici (`3-014r`, `3-014v`). |
| `pazba` (odebrat tvar) | pažba | − `Anschlag` | vyzbroj | *anschlag* je u Solmse obvykle „návrh, plán“ (`3-018r`) nebo „rozpočet“ (`3-022v` *obgemeltem anschlag nach*). Dát ho do `bez_odkazu`. |
| `tazeni` / `delovy-kladkostroj` (kolize) | dělostřelecký kladkostroj | `züg`, `Züge`, `Zug` (v dělostřelecké části) | delostrelectvo | Opakuji návrh z revize2-B: v 3. knize (l. 13v–28r) je *züg* téměř vždy kladkostroj (*Bock* + *kloben*), jen výjimečně tažení (`3-015r` *alle züg so er thůt*, `3-016r` *in was Zügen*). Tvary *züg/Züg* by bylo nejlépe dát do `bez_odkazu`, aby se nevázaly na `tazeni`. Kladkostroje jsou proto v celé dávce bez odkazu. |
| `zvedaci-koza` (doplnit tvar) | zvedací koza | + `zigböck` | delostrelectvo | `3-016r` (*zigböck mit andern wenden*). Pozor: tvar *Esel* u tohoto hesla koliduje s osly v trénu (`3-013v`). Doporučuji ho dát do `bez_odkazu`. |
| `tezka-dela` (doplnit tvary) | těžká děla | + `schweren Geschütz`, `groß geschütz` | delostrelectvo | `3-025v` (*zum schweren Geschütz*), `3-018r` (*das groß geschütz*). |
| `navijak` (nové) | naviják, vrátek | `Winden`, `wenden` | delostrelectvo | `3-014v`, `3-016r`; nyní bez hesla. |
| (formule, ne heslo) | úřad a povinnost | `Ampt vnd befelch` | – | Ne heslo, jen sjednocení: v dávce teď všude „úřad {Ampt} a povinnost“ (dříve „úřad a pravomoc“), stejně jako jinde v knize (2×). |
