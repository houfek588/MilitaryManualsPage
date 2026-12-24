# Mora 1570 – revize, dávka D (strany 036–055)

Všech 20 stran má `stav: zkontrolovano`. Pole `de` jsem četl proti všem třem pruhům snímku každé strany a pak je strojově porovnal s OCR; `cs` větu po větě proti `de`.
`over_strany.py --prisne`: 0 chyb, 0 varování. `over_glosar_odkazy.py`: 0 nefunkčních odkazů v celé knize.

## Počty oprav
| Druh | Počet | Strany |
|---|---|---|
| přepis `de` | 0 | – |
| význam a přesnost `cs` | 6 | 036 (2×), 044, 048, 051, 054 |
| terminologie | 5 | 039, 040, 050, 051, 052 |
| doplněk překladatele vyznačen `[…]` | 3 | 042, 049, 052 |
| značky `{…}` doplněné, opravené nebo odstraněné | 6 | 039 (2×), 044, 046, 049, 051 |
| poznámky nové nebo přepsané | 4 | nové 037, 042; přepsaná 046; zkrácená 054 |
| sloh | 2 | 042, 055 |

Beze změny textu: 038, 041, 043, 045, 047, 053.

## Důležité opravy
| Strana | Před → po | Důvod |
|---|---|---|
| 036 | „ušlechtilost a srdce rytíře, jaký je“ → „jak ušlechtilý a srdnatý rytíř to je“ | kalk *quale egli sia* |
| 036 | „urozenost a hodnota“ → „urozenost a udatnost“ | *ualore* |
| 039 | „chrániči paží“ → „pažními pláty {bracciali}“, doplněno `{manopole}` | shoda s jinou stranou knihy |
| 040 | „ve výpadu s kopím“ → „v nájezdu s kopím“ | *výpad* je v knize *sortita* |
| 044 | „já se na to necítím“ → „já k tomu nejsem způsobilý“ | *inatto*, jak říká i poznámka |
| 046 | příběh o vzbouřených vojácích: místo Tulla Hostilia na prvním místě Datames | viz níže |
| 048 | „ať ho jednou pokárá“ → „ať ho napoprvé pokárá“ | *per una uolta*; na 049 následuje trest pro toho, kdo se nenapraví |
| 049 | `{Luogotenente}` → `{Luogotenente generale}` | odkaz vedl na poručíka |
| 050–052 | „kvartýr“ → „čtvrť ležení“ | ZADANI_REVIZE (*quartiero*) |
| 051 | „jistě nezvládl námahu“ → „nemohl spolehlivě zvládat námahu“ | *fermamente* se vztahuje k *riuscire* |
| 054 | „zamotat opačně, než se má“ → „zamotat tak, že stojí naopak, než mají“ | nesrozumitelné |

## Výslovně prověřené body
- **Kdo komu velí (046–055):** překlad odpovídá originálu. Generální poručík zastupuje guvernéra a vede pěchotu, místo generálního kapitána pěchoty a jeho poručíka se ruší (046);
  heslo a rozkazy bere od guvernéra a bez jeho vůle si nebere pravomoc (049–050); trestá sám a guvernérovi to hlásí (049). Mistr ležení má ležení, zásobování, stráže, zavazadla, koše a zákopy
  pro děla a souzení (050–052). Nejvyšší šikovatel řadí vojsko, ostatní mu pomáhají, odpovědnost nese on (054). Věk: 50 let (051), 40 let (054).
- **Seznam chyb:** poznámky na 046, 047, 049 a 051 (2×) souhlasí se snímkem `obsah-3` i s tiskem na stranách. Jediný rozdíl: seznam cituje „come è sauissimo“, na 046 je vysázeno „e'sauissimo“ (poznámka to říká).
- **Výzbroj (037–039):** obě sestavy zbraní jsou přeložené správně, co je u boku a co u sedla souhlasí. Text druhy jízdy nerozlišuje.
- **Příběh 046–047:** překlad sedí (vojáci přeběhli k nepříteli, velitel to vydával za svůj rozkaz, nepřátelé přeběhlíkům nevěřili, spojenci zvítězili proti přesile). U Tulla Hostilia Albané jen odešli stranou,
  k nepříteli nepřeběhli; děj lépe odpovídá Datamovi (Nepos, *Datames* 6). Poznámka uvádí „patrně“. Odkaz je z paměti, v prameni jsem ho neověřil.

## Sporná místa k rozhodnutí člověkem
1. **037** *per la mercatura, che molti di questi nobili usano di fare con le loro pomposissime spese* – „kvůli kupčení, které … provozují svými okázalými výdaji“. Výklad (kupování úřadů) je odhad, nová poznámka 1.
2. **040** *pagato à proportione per caualliere ogni mese* – „poměrně podle počtu jezdců“, nebo „úměrně jako jezdec“ (poznámka 1).
3. **040** *atto à lacciargli* – „koně svázat“; může jít i o podvazování žil. Bez poznámky.
4. **040** *seruire nel passar … gli esserciti per ponti* – „místo mostů“, nebo „při přechodu po mostech“ (poznámka 2).
5. **042** *i cui membri … in mala parte usati* – vztaženo k opevnění, mluvnicky možné i k dělostřelectvu (nová poznámka 2).
6. **050** *lo muterà per due uolte* – vztaženo k heslu a rozkazům; přechod stran 049/050 je nejasný (poznámka 1).
7. **051** *per far trinciere & fianchi alle battaglie* – ze zavazadel se mají udělat „zákopy“ a krytí boků; *trinciere* tu patrně znamená spíš hradbu z vozů a zavazadel.
8. **054** *dalli Colonnelli, & suoi sargenti* – „jeho šikovatelé“ (nejvyššího šikovatele), nebo „jejich“ (plukovníků).
9. **054** *ingannato da qualche suo nemico* – protivník v boji, nebo osobní nepřítel (poznámka 1).

## Tiskové chyby (v `de` ponechány)
036 „sbarre scaramuccie“ bez čárky; 041 a 044 „in atto“; 045 „hauerà mostrato“ (jednotné číslo k „quelli“); 054 „attribuita“; a místa ze seznamu chyb. Početní chyby ani obrazce v dávce nejsou.

## Neověřená fakta
Nepos (046), Cassius Dio (047), Platón (041) – uvedeno podle obecné znalosti. „Mudrc“ na 044 a 047 zůstává neurčen.

## Pro vedení knihy
- „Kvartýr“ zůstává na 025 (dávka C, 2×) a na 039, kde jde o ubytování houfu při pochodu; 025 je vhodné sjednotit.
- *Qual sia il carico suo* je na 053 „jaký je jeho úkol“, na 056 „jaký je jeho úřad“ (stejně v `obsah-1`). Neměnil jsem to, oprava by zasáhla obsah.
- Glosář: k heslu čtvrť (ležení) doplnit tvary *quartiere, quartier*; k náboji ani dalším heslům nic nového. *Bracciali* vede na „předloketnice“, překlad v knize je „pažní pláty“ – zvážit úpravu.
