# Revize R03 – Albrecht, Kriegsordnung 1555, fol. 1 r – 9 v (skeny 47–64)

Všech 18 stran (001r–009v) jsem prošel proti skenu řádek po řádku (výřezy ×2, sporná slova ×3–6). Všechny mají
`stav: zkontrolovano`, `overeno_clovekem: false`. Výsledek `over_strany.py --prisne`: 18 stran, 0 chyb, 0 varování.
`over_glosar_odkazy.py`: v dávce 0 nefunkčních odkazů. V celé knize je jediný nefunkční odkaz `{halbe mortir}`
na 032v, který patří do jiné dávky.

## Opravy přepisu `de`
| Strana | Bylo | Opraveno | Důvod |
|---|---|---|---|
| 002r | zwo kuhe | zwu kuh | sken má „zwu küh“; „kuh“ tu stojí jako plurál (bez -e), viz nejistá čtení |
| 003r | zu gestellen oder bogen | in gestellen oder bogen | rukopis má „Jn“ se stejnou literou jako „Jm leger“ o dva řádky níže, ne „zu“ |
| 003v | wil ich hie mit seinem … tittel | wil ich hiemit seinem … tittel | slovo je rozdělené přes konec řádku („hie=\|mit“) |
| 004r | Trometter | Trometern | konec slova je ve skenu ×6 „-metern“ (dativ pl.) |
| 007v | Dartzu die pauren | Dartzu die Bauren | rukopis má velké B |

Ostatní přepis odpovídá skenu, překladatel B03 pracoval pečlivě. Ověřená čísla: 2–3 kuchaři, 1–2 sklepníci,
1–2 pekaři, 2–3 tesaři, 2 švadleny/ošetřovatelky, 2 pomocnice, 2 a více žen, 2 krejcary a 1 zlatý měsíčně,
3–4 poštovní koně, 2 krávy, 2–3 kozy, 3 válečné rady, stráž na 8/7/6/5 dílů nebo čtvrtina lidu, 3–4 skladiště prachu.

## Věcné a stylistické opravy překladu `cs`
| Strana | Změna |
|---|---|
| 001r | Opraven význam: „kein vertröstung … darauff legen“ = „nemá na ni skládat žádnou naději“, ne „slibovat jí pomoc“. Uhlazena věta o obléhání a doplněno „buď … nebo“. |
| 001v | „Der herr die fraw“ = „manžel manželku“, dříve „pán [svou] paní“. |
| 002r | Opravena modalita „das hauss nimmermer … lassen“ (= „nemá nikdy nechávat“, dříve „nenechá“). Věta o koních přestavěna („k vytahování kamení, dříví, děl …“), aby čeština plynule navazovala přes hranici 002r → 002v. |
| 002v | Upraveno místo „Inen verfelt“: „Inen“ = obráncům (dativ), ne „jimi“ (věžemi). Opravena i poznámka 1. |
| 003r | „im leger“ = „z [nepřátelského] ležení“. Poznámka 1 opravena podle nového čtení „in gestellen“. |
| 003v | Uhlazen nadpis artikulního listu. Titulová formule přeložena podle „hiemit“ („tímto chci každému přiznat jeho náležitý titul“). |
| 004r | Herold a trubač převedeni do množného čísla podle „Erngoldt / Trometern“. |
| 006r → 006v | Věta „zu iren buchssen | sehen“ byla rozdělena negramaticky; nově „mají na své zbraně často | dohlížet …“. |
| 007r | V odstavci o pravomoci rady byla dvakrát „konečnost“ („konečně … a nakonec“), sloučeno do „s konečnou platností právně rozhodnout“. Uhlazena i formule „vnuerwegert … bey iren eiden“. |
| 007v | „das ein ietzlicher kan zukomen“ = „aby to každý mohl zvládnout“, dříve „vystřídat“. |
| 009r | „vnd ander lerman sich begeben“ = „nastane nějaký poplach“. Přidané „či jiné příhody“ bylo pryč. |

## Doplněné odkazy do glosáře (podle ZADANI_REVIZE)
- `{Schloss}`, `{schloss}` a `{schlosser}` jsem doplnil na 001r–009v (vždy při prvním výskytu na stránce).
- Dál jsem doplnil `{besazung}` (nadpis 001r), `{oberst heuptman}` (003v, 007r), `{kriegs Reth}` (003v, 007r, 007v), `{leuttenampt}` a `{obrikeit}` (007r).
- `{Erngoldt}`, `{Trometern}` a `{bolitten}` jsou na 004r, `{politen}`, `{tagwach}` a `{wachzetel}` na 008v, `{wachzetel}` také na 007v.
- `{kreitzer}` je na 005r, `{zeug}` na 005v a `{ladtschauffeln}` na 006r.
- `{vorwach}` je na 008r, `{spill}` na 009r a `{arclarey}` na 009v.
- Duplicitní odkaz na téže stránce jsem odstranil: `{kriegs Rath}` na 007r, protože stejné heslo už odkazuje `{kriegs Reth}`.

## Sporná místa (k rozhodnutí)
1. **Hodnost „oberst“ v řádu posádky (004r–009v).** Podle glosáře je přeložena jako „plukovník“. Poznámka na 004r
   vysvětluje, že je to týž velitel jako „oberst heuptman“ (nejvyšší hejtman, 003v, 007r) a „oberheuptman“ (008v).
   Návrh: ponechat „plukovník“ s poznámkou. Alternativa je „nejvyšší hejtman“ všude v oddílu 001r–014v, aby čtenář
   neviděl dvě různé hodnosti.
2. **003r „in gestellen oder bogen“.** Rukopis má „Jn“. Výklad „ve výdřevě nebo v klenbě“ (podzemní chodby) je
   nejistý.
3. **002v „es werden gewonlich die prunnen … Inen verfelt von der feindt schiessen“.** Nově to čtu jako dativ
   „jim“ (obráncům). Čtení „jimi“ (troskami věží) je jen věcně podobné, ne gramaticky.
4. **008v „Es soll auch kein wach die vor gewacht hat / es sey dan die nacht wach vor zugegen“.** Sloveso
   v rukopisu chybí, v cs je doplněno „[nemá odejít]“ s poznámkou. Ponechat.
5. **005v „welche man auf der achs schiest“.** Poslední slovo je v rukopisu přepisované (schiest / scheust?).
   Výklad „z lafety (na ose kol)“ ponechán s poznámkou.
6. **001r „kirchweich“.** Čtení „kirchweich“ jsem ve skenu ×4 potvrdil (stejný tvar ch jako v „mach“).
   Výklad „posvícení“ = bitva ponechán v uvozovkách s poznámkou.

## Nejistá čtení
- **002r „zwu kuh“:** slovo je širší než následující „zwo“, nad u je oblouček. Možné je i „zwou“.
- **005r „steudner“:** n/u je nejisté, poznámka zůstala.
- **005v „follen der wehren“:** poznámka zůstala. Pro „schiest“ viz sporné místo 5.
- **003v „als meinen rotmeistern“:** „meinen“ je čitelné jen spíš, poznámka zůstala.
- **003v „Burckfriedens“:** rukopis může mít „Burckfridens“. Ponecháno, odkaz funguje.
- **007r „erwelet / erwelen / erwelt“ a 007v „erwelung“:** e/o se tu neliší spolehlivě. Na 007v vypadá spíš
  „erwolung“, na 007r „zuer|welen“ spíš e. Ponecháno jednotně „erwel-“.
- **008r „die taghut vnd wach auch heraus“:** rukopis má snad „herauser“ (hornoněm. heraußer). Smysl je stejný,
  ponecháno.
- **006v „handtschutz“:** rukopis píše spíš odděleně „handt schutz“. Ponecháno.

## Hranice dávky a stran
- **Začátek dávky (001r):** začíná nadpisem oddílu (úroveň 1), předchozí strana `rejstrik-6` text nenavazuje. V pořádku.
- **Konec dávky (009v → 010r):** 009v končí celým odstavcem a 010r (jiná dávka, needitováno) začíná novým
  odstavcem „So sich die feindt …“. V pořádku.
- **Uvnitř dávky:** zkontroloval jsem `pokracovani` u přechodů 002r→002v (celé slovo „hochgebew“ je na 002v),
  002v→003r, 003v→004r, 005r→005v, 006r→006v (opravena česká věta), 008v→009r a 009r→009v.
- **Vady skenu ani rukopisu:** nejsou, foliace 1–9 je souvislá.

## Návrhy do glosáře
| tvar (de) | cs | heslo / pozn. |
|---|---|---|
| liuerung | deputát | nové heslo, kategorie správa/žold: naturální příděl od panstva (005r) |
| schiltwachter, schiltwachtern | hlídkový (dozorce stráže) | nové, nebo tvar k heslu stráž: obchází stráž, přebírá heslo (008r) |
| oberheuptman | nejvyšší hejtman | tvar k heslu nejvyšší hejtman (008v) |
| buchssenhauss | zbrojnice | tvar k heslu zbrojnice (009v) |
| Camer buchssen | komorové dělo | tvar (009v) |
| stein … buchssen | kamenné dělo | tvar (009v, dělené „stein / vnd Camer buchssen“) |
| wundt artzt, wund artzt | ranhojič | tvar s mezerou (005v) |
| handtschutz, handt schutz | střelec z ruční zbraně | nové, nebo tvar k heslu ručnice (006v) |
| kasten vogt | správce sýpky | nové heslo, kategorie úřady (005r) |
| zunt ruth, zuntrutten | zapalovací hůl | ověřit tvar (006r; odkaz `{zunt ruth}` funguje) |

Osoby a místa pro rejstřík: žádné. Přísaha používá zástupné „N.“.
