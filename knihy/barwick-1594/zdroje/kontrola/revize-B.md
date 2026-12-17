# Barwick 1594 – revize dávky B (005r–013v, sken 22–39)

Všech 18 stran je zkontrolovaných proti skenu (celé strany v šířce 1500 px: začátek a konec, kustody, marginálie, čísla, jména)
a proti EEBO-TCP. Mají `stav: zkontrolovano` a `overeno_clovekem: false`.
`over_strany.py --prisne`: 18 stran, 0 chyb, 0 varování. `over_glosar_odkazy.py`: 529 odkazů, 0 nefunkčních.

## Přehled oprav (typ a počet)
| Typ | Počet | Kde |
|---|---|---|
| Zkratka y s nadepsaným e (TCP „y•“, v `de` „ye“) rozepsána na *the* | 9 | 006r, 009v, 010v, 011v, 012r (ověřeno ve skenu: yͤ), 012v (2×), 013v (2×) |
| Vlnovka / ligatura v marginálii rozepsána | 3 | 008r *cōmodious* → commodious, 010r *womā* → woman, 011r *blāke* → blanke |
| Velké U = V (souhláska) v `de` | 4 | 006r *Uiolence* → Violence, 009r *Uant-garde* (2×), *Uantgarde* → Vant-garde, Vantgarde (+ `{Vant-garde}` v `cs`) |
| Přepis `de` podle skenu | 1 | 013v *threwe* → **thrue** (tisk „thrue away“, TCP stejně; překladatel to modernizoval) |
| Doplněné odkazy `{}` na nová hesla glosáře | 21 | Lieftenaunt (007r), Corporalles of the fielde, Sargeants maiors, Partesants (007v), skowring sticke (008r), tuch boxe, priminge Iron, tuch hole (008v), Fawcon (009r), Cannoniers (009v), Fauconits, Robinets, Organpipes, Bases, Hagbuts a crooke (010v), Cros-bowe (011r), pointe blancke, Cannonier (011v), Larum (013r), Liefetenant, Gouernor (013v) |
| Poznámky zrušené (vysvětluje je glosář) a přečíslované | 5 | 007v (2), 008v (1), 010v (2); 009r zkrácena |
| Věcné / překladové opravy v `cs` | 12 | viz níže |
| Opravy poznámek | 5 | 005r (errata, „Treis-maynes“), 006r (marg.), 011v (marg.), 012r (Boulogne) |

**Věcné a stylistické opravy `cs`:**
- 005r: „very proper Gentlemen“ = *urostlí* (ne „zdatní“) šlechtici; poslední věta strany uhlazena („Ještě dále uvedu jednu věc“).
- 005v: „a counseller“ → „jednomu [královskému] radovi“ (doplněk v závorce).
- 006r: „to suffer the footmen to giue their volley“ = *dovolil pěchotě vypálit salvu*; marginálie „through his own ouersight“ = *vlastní neprozřetelností*; značka [^4] přesunuta za větu.
- 006v: rozbitá věta „A protože jsem slyšel … : nejsem toho mínění“ přepsána („Slyšel jsem sice …, ale já toho mínění nejsem“); „this is some parte to shew“ uhlazeno.
- 007r: „the two hundreth so parted, shall be the weaker in both the partes“ = *takto rozdělená dvoustovka bude slabší v obou částech* (ne „obě stovky“); „hindred“ = *vázne*.
- 007v: „a mener … the least“ = *méně významné … nejméně významné [osobnosti]* (ne „menší … nejmenší“).
- 008v: „what was the shot of Harquebuzers there?“ = *co tam svedla střelba arkebuzírů?*
- 009v: „would not haue ouer shot themselues so farre“ = *by se nedopustili takového omylu* (navazuje na „by se Francouzi“ na 009r).
- 010v: „hand strokes“ = *muž proti muži*; „Organpipes“ = varhanová děla (glosář).
- 011r: „with more and surer leuell“ = *mířit přesněji a jistěji* (ne „s větší mírou“); zdvojené „přímý výstřel … point and blancke“ přeformulováno; „pin“ = čep (muška).
- 011v: „will not faile … of his marke“ – opraven čas (*nemine*, ne „neminul“); Cannonier = dělostřelec (glosář; i v marginálii).
- 013r: „so be called them“ = *tak jim vynadal*.

**Párování:** beze změn – bloky odpovídají odstavcům tisku. Hranice stran ověřené ve skenu: know-|ledge (005r: „ledge“ stojí v řádku kustody, další strana ale začíná „ledge concerning“, slovo tedy končí na 005v – správně), ene-|mies, hun-|dred (007r: „dred. Againe“ v jednom řádku bez odsazení – správně `pokracovani`), mat-|ter, argu-|ments, hea-|ring. Navázání na 004v (nadpis 005r) a 014r (013v „a jednoho“ → 014r „dalšího jezdce“) je v pořádku.

**Errata:** poznámka „fol. 5, ř. 32“ je na 005r správně (31. řádek sazby + nadpis = ř. 32, „of mine knowledge“); opraveno její znění („*mine knowledge* na *mine owne knowledge*“). Poznámky „lieftenants → leutenants“ jsou na 007r a 013v; 007v ani jiné strany dávky tvar nemají.

## Sporná místa k rozhodnutí člověkem
1. **U = V jen „před souhláskou“?** Zadání říká „Velké U před souhláskou“, ale jeho příklady (Uauntgarde, Uambrases) mají U před samohláskou ve funkci souhlásky v. Převedl jsem proto i *Uiolence* → Violence (006r) a *Uant-garde* → Vant-garde (009r). Jinde v knize zůstávají *Uicount, Uictualles, Uarmendois* (jiné dávky), ale už je tam i *Vicount* a *Vermandois*. Doporučuji sjednotit celou knihu na V.
2. **007v, marginálie** *The proper showes of weapons for foot bands.* – CS „Náležité rozvržení zbraní pro pěší setniny“. Slovo *showes* je nejasné (snad *shewes* = ukázky, nebo tisková chyba); ponecháno s poznámkou.
3. **008v, marginálie** *A Harquebuzer neede not being perfect to incounter a man at armes.* – chybí sloveso (asi *fear*). CS „Arkebuzír, je-li dokonale vycvičen, nemusí se bát utkat s kyrysníkem“.
4. **009r, „5000. men at armes, & archers“** – CS „kyrysníků {men at armes} a lučištníků {archers}“ s poznámkou, že jde o jezdce ordonančních setnin. Bylo by přesnější „archerů“ (bez odkazu na heslo lučištník), protože odkaz `{archers}` vede na pěšího lučištníka.
5. **007r, „Countie of Creance“** – osobu se nepodařilo určit (snad zkomolené jméno francouzského hraběte). Ponecháno „hrabě de Creance“.
6. **010r, „Curriers“** – bez `{}`. Přeloženo „curriery“ s poznámkou (lehká arkebuza, podle OED obdoba kalivru).
7. **006r, „slaine with his owne men and freends“** – Barwickův výklad (Randall padl vlastní salvou) proti kronikám; ponecháno doslovně s poznámkou.
8. **005v, „about the tenth yeere of her Maiesties raigne“** – Randolph padl 12. 11. 1566, tj. na konci 8. roku vlády; údaj tisku ponechán, vysvětlen v poznámce.

## Nejistá čtení
- 011r: tisk „in the ꝛight“ (poškozené r), čteno *right* (TCP „[…]ight“).
- 013v: tisk „thrue away“ (ne *threwe*), opraveno podle skenu.
- 005r, marginálie: „Treis-|maynes“ (TCP „Tre[…]smaynes“), v `cs` poznámce uvedeno.

## Návrhy do glosáře (glosář needitován)
| id | cs | anglické tvary | kategorie | pozn |
|---|---|---|---|---|
| varhanové dělo (doplnit) | varhanové dělo | Organpipes | dělo | glosář má jen *Organpipe*; odkaz funguje díky normalizaci, tvar ale doplnit |
| currier (nové) | currier | Curriers | zbraň | druh lehké arkebuzy, význam nejistý (Barwick 010r) |
| luk v pažbě (nové) | luk v pažbě | Long-bowe in a Tyller, Tiller-bowe | zbraň | dlouhý luk na pažbě se spouští |
| licí pánev (nové) | licí pánev | casting panne | výstroj | k tavení olova na koule (008r) |
| střílna (nové) | střílna | lowpe, lowpes | opevnění | 010v |
| vrátný pevnosti (nové) | šlechtický vrátný | Gentleman Porter | úřad | úředník pevnosti, který měl na starosti brány a klíče (012v) |
| archer (ordonanční) (nové?) | archer | archers (franc. jízda) | jízda | lehčí jezdec ordonanční setniny; odlišit od pěšího lučištníka (009r) |

**Osoby pro rejstřík:** Nicholas a Andrew Tremayne, Sir Richard Lee, Edward Randall (Randolph), kapitáni Cornewall, Gorlay, Skreuen, Ward, Haruy; Sir John Smythe; Karel V., Jindřich II., Emanuel Filibert Savojský, François de Guise, hrabě de Creance (?), Julián Romero; Sir John Wallop, kapitán Basset, John de Vere, 16. hrabě z Oxfordu, pan de Outings.
**Místa:** Irsko, Nizozemí, Tilbury, Saint-Quentin, Gravelines, Renty, Cambrai, Bouvignes, Namur, Máza, Dinant, Boulogne, Calais, Guînes, Ardres, Hammes, Ambleteuse, Mewnam Bridge, Sindercase Church, Buckhole/Buckhold, Mon pleasure a mon gardenet.
