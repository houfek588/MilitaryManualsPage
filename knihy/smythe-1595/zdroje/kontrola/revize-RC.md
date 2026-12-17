# Revize RC – Smythe 1595, strany 001–035 (sken 36–70)

Všech 35 stran: `stav: zkontrolovano`, `overeno_clovekem: false`. Každou stranu jsem porovnal se skenem (IIIF, šířka 1000 px):
začátek a konec strany, marginálie, čísla, hranice odstavců a errata. `cs` jsem porovnal s `de` větu po větě.
`over_strany.py … 001–035 --prisne`: 0 chyb, 0 varování. `over_glosar_odkazy.py knihy/smythe-1595`: 0 nefunkčních odkazů
(2476 odkazů).

## Přehled oprav (typ a počet)
| typ | počet | kde |
|---|---|---|
| věcné opravy překladu (posun smyslu, vynechávka, zápor) | 10 | 002, 004, 007, 008, 014, 019, 022, 027, 034, 015 (přeformulováno kvůli smyslu) |
| doplněné `{piques}`/`{pique}` u zbraně (dřív bez odkazu) | 25 stran | 005–006, 008–013, 017–019, 021–034 |
| `{compertiment(s)}` = oddělení (první výskyt) | 5 | 001, 002, 003, 004, 013 |
| jiné doplněné odkazy glosáře | 22 | Dimilances/dimilaunces, Reistres, drommers, drummer, phifer(s), paces, horsmen/horsemen, footmen, light horsmen, restes, squadron, mosquets, harquebuze(s) |
| chybné nebo nefunkční odkazy odstraněny | 2 | 019 `{battle}` = bitva (vedl na šik), 012 `{battleaxers}` (tvar není v glosáři) |
| sjednocení „v čele“ → „na čele“ (*in frunt*, podle A1) | asi 25 výskytů | 023, 025, 028, 031–035 |
| válečná sekera místo „bitevní sekera“ (cs glosáře) | 3 | 008 (pozn.), 011, 012 |
| stylistika (zdvojené sloveso, shoda podmětu, archaismus „postaviti“, anglicismus „akce“, toporné věty) | 12 | 004, 007, 015, 020, 025, 026, 028, 029, 030, 034, 035 |
| poznámky: smazané kvůli duplicitě s glosářem (polokopiník) | 2 | 005, 035 (přečíslováno) |
| poznámky: zpřesněné nebo zkrácené | 9 | 001, 004, 006, 009, 014, 016, 019, 021, 022, 024, 027 (odkazy `[[…]]` na str. 9, 25, 28, 30) |

### Nejdůležitější věcné opravy
- **002** „Besides that squadrons … the compertiments of diuers or many bands, are more conueniently … brought into their
  proportions …, with the compertiments of bands that doe not exceed … 10. or 11.“: dřív to vyznělo, jako by se šiky
  a oddělení stavěly „s odděleními“. Teď: šiky [sestavované z] oddělení mnoha setnin se snáz uvádějí do tvaru,
  *nepřesahují-li oddělení* 10–11 mužů v řadě.
- **004** marginálie „hath not bene according to true discipline vsed by our English nation“: oprava na „náš anglický
  národ už dlouho neužívá, ač odpovídá pravé kázni“ (dřív „naše vojsko“).
- **008** „without failing or erring“: dřív dvojí zápor „aniž by se … nezmýlil“, který smysl obracel.
- **014** povel *Triple your ranks … throughout*: „v celé setnině“ (dřív „všichni!“). Do poznámky jsem doplnil, že
  „two ranks to enter into one“ znamená: dvě řady vstoupí do třetí.
- **019** „vpon a battle well fought“ = „v tuze svedené bitvě“. Dřív „když se bitva svádí doopravdy“ a s chybným
  odkazem na šik.
- **022** doplněno vynechané *orderlie* („spořádaně a potichu rozpustit řady“). Návaznost 021 → 022 je v pořádku
  v `de` i `cs`: 021 končí „… guarding the“ / „přičemž nějaký přiměřený počet doprovází a chrání“, 022 začíná
  celým slovem „Ensignebearer“ / „praporečníka“. „Ensigne-“ pod 021 je jen kustoda.
- **027** „Battles and squadrons of piquers“: dřív chybělo „squadrons“. Teď „voje a šiky pikenýrů“.
- **034** doplněno vynechané *deformed* („nejohavnější nepořádek“) a rozpleteno nesrozumitelné souvětí o bočních
  řadách pikenýrů, které „zůstanou příliš krátké“.

### Sjednocení mezi překladateli A1 (001–021) a A2 (022–042)
- **compertiment = oddělení** platí v obou částech. A1 dřív psal bez `{}`, teď je odkaz u prvního výskytu na stránce.
  „Oddíl“ stojí jen u *troupe/troups* (017, 028, 030). Ověřeno grepem: žádné „oddíl“ za *compertiment*.
- **píka × pikenýr**: `{piques}` je jen u zbraně a `{piquers}` jen u vojáků. Kontrolní grep nenašel žádné `{piques}`
  u pikenýra ani `{piquers}` u píky.
- *in frunt / by flanks* = **na čele / v boku** v celé dávce (A2 psal „v čele“).
- Povely: *Auance your piques* „Postavte píky!“ (009) a *Vpright your piques* „Píky vzhůru!“ (022) na sebe navazují.
  Ve výkladu na 010 a v poznámce 022/4 jsou použité shodně.
- *battleaxe* = **válečná sekera** podle glosáře (A1 měl „bitevní sekera“).

### Errata (sken 35) – ověřeno počítáním řádků na skenu
Poznámky jsou na správných stranách: 5 ř. 23 (druhé *and march*), 7 ř. 18 (*armour*), 9 ř. 32 (v exempláři už
*their*), 21 ř. 16 (*or* vepsáno rukou), 31 ř. 26 (*opinion*, písmeno *s* vyjmuto, zůstala mezera). Další errata se
týkají až str. 36 a výš.

### Rozdíly TCP × sken (platí sken, ověřeno)
013 *fift ranke*, 014 *first ranke*, 019 *sight*, 032 *flaske, or touchboxe … flaske or tuchboxe* (TCP má tvary
prohozené), 033 *7. ranks of piques* (TCP *piquers*). Slova rozdělená přes hranici stran: Rei-|stres (009),
perfor-|mance (011), wea-|pon (015), so-|cietie (020), hea-|uens (023), Cap-|taines (035). Všechna jsou na stranách,
kde slovo končí.

## Sporná místa k rozhodnutí člověkem
1. **007** „distances … as well in frunt; that is in euery ranke from frunt to backe, as by flanks, that is betwixt
   euery ranke and ranke“ → „jak na čele – totiž v každé řadě, od přední až po zadní –, tak v boku“. Smythe jinde
   vymezuje *in frunt* jako rozestup mezi muži v řadě. Čtu to tak, že pravidlo platí pro všechny řady od první
   po poslední. Je možné i čtení „od čela k týlu“ (hloubka), které by ale bylo v rozporu s 003 a 035.
2. **012, 013, 021** *Rereward* ve smyslu týlu jedné setniny („the back of the piquers by some called Rereward“)
   má odkaz `{Rereward}` na heslo „zadní voj“. Poznámka 012/2 vysvětluje, že jde o týl. Rozhodněte, zda odkaz
   ponechat, nebo ho tu zrušit (v cs je „týl čili zadní voj“).
3. **001, 011, 019** „band or companie“ → „setnina čili kompanie {companie}“. Heslo *kompanie* je ve výjimkách
   knihy `vynechat`, odkaz proto vede na setninu. Stejný úzus mají i strany 036–039 jiné dávky. Návrh: buď ponechat
   dvojici jako stylistický ohlas originálu, nebo v celé knize psát jen „setnina“.
4. **006 a 032** *point and blanke*: na 006 bez odkazu („přesně proti“, obrazně), na 032 `{point and blanke}` →
   přímý výstřel (doslova o střelbě). Rozlišení podle smyslu se mi zdá správné.
5. **031** pozn. 1: identifikace kapitánů Barringtona, Westona a Maxeyho (essexská domobrana, Chelmsford 1588) je
   jen pravděpodobná a v poznámce je tak označená. Je potřeba ověřit v prameni (např. seznamy kapitánů
   essexské domobrany 1588).
6. **030** v `de` je umístění teček u čísel („aboue. 20.“, „within. 10.“) jiné než na skenu („aboue .20.“,
   „within .10.“). Na smysl to vliv nemá a neopravoval jsem to. Případně sjednotit podle skenu.
7. **Glosář × zadání**: heslo *polní maršálek* má mezi tvary *Maister of the Campe*, ZADANI_REVIZE ale určuje
   *maister of the Campe* = tábormistr (bez `{}`). V této dávce se termín nevyskytuje, týká se pozdějších stran.

## Návrhy do glosáře (needitoval jsem)
| id | cs | tvary (en) | kategorie | pozn |
|---|---|---|---|---|
| valecna-sekera (doplnit tvar) | válečná sekera | battleaxers | zbrane | 012 „halbarders, or battleaxers“ (muži se sekerami) |
| strelne-zbrane (nové) | střelné zbraně | weapons of volee, weapons of fire | zbrane | arkebuzy, muškety, luky na rozdíl od pík a krátkých zbraní; teď bez odkazu (004, 008, 012, 017) |
| valecne-broky (nové) | válečné broky | hailshot of war, haileshot of warre, round haileshot of warre, Perdigones de guerra | delostrelectvo | 029–030 |
| kyrys (doplnit) | kyrys | quirasses | zbrane | 026 |
| obestaveni-siku (doplnit) | obestavění | empaled | jednotky | 031, 033 |
| arkebuza (doplnit) | arkebuza | harguebuzes, harquebuezes | zbrane | 029, 030 |
| krok (doplnit) | krok | Geometricall pace | miry | marginálie 029: 5 stop |
| svetnice (doplnit) | světnice | Camerada | jednotky | 020 |
| zastupce-praporecnika (nové) | zástupce praporečníka | Deputy Ensignebearer, deputie Ensignebearer | velitele | 019–020 |
| velitelska-hul (nové) | velitelská hůl | leading staffe | zbrane | 021 |
| pohranicni-jezdec (nové) | pohraniční jezdec | borderers | jednotky | 004 |
| dekurio (nové) | dekurio | Decurion | velitele | 009 (vedle *Conductor*) |

## Osoby a místa pro rejstřík
Marcantonio Colonna, Ascanio della Corgna, Chiappino Vitelli (010); François de La Noue (031–032); Barrington,
Weston, Maxey (030–031); Chelmsford (031); Canterbury („Caunterburie pace“, 021); Itálie, Italové, Valoni,
Francouzi (010, 018); Španělé (*perdigones de guerra*, 030; *Spanish burgonet*, 019).
