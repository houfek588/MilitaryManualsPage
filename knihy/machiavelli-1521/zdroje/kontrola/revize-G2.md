# Revize dávky G2 – Machiavelli 1521, fol. 108 r – 115 r (skeny 223–237)

Stav: 15 stran zrevidováno, `stav: zkontrolovano`, `overeno_clovekem: false`.
`over_strany.py … --prisne`: 0 chyb, 0 varování. Odkazy `{…}` z těchto stran: všechny vedou na heslo glosáře
(ověřeno týmž mapováním jako `over_glosar_odkazy.py`; celoknižní běh skriptu v době revize padal na chybě YAML
na jiné straně mimo dávku).

## Odstavce a repliky
Každou stranu jsem prošel po zvětšených pruzích (×3). Tisk na 108 r – 115 r **nemá žádný nový odstavec** (žádné
odsazení, žádný krátký východový řádek uprostřed strany) ani jméno jiného mluvčího. Celý úsek je jediná replika
Fabrizia, takže je správně jeden blok na stranu s `pokracovani: true`. Výjimkou je explicit na 115 r („Fine del Settimo
et ultimo Libro …“), sazený jako samostatné dva řádky. Ten zůstává samostatným blokem `odstavec`, protože nadpis
zadání nepřipouští.

## Hranice
- 107 v → 108 r: „constituendo pena à | chi non lo osseruasse“, cs „stanovil trest pro | kdo by to nedodržel“. Navazuje.
- Uvnitř dávky ověřeno na skenu: sot|to (→108 v), com|modita (→109 r), uir|tuosamente (112 v: kustoda
  „tuosamente“, slovo celé na 113 r), me|diante (→113 v), han|no (→114 r), lo|ro (→115 r). Všechny jsou v pořádku.
- 115 r → 115 v („NICCOLO Machiauegli … a chi leggie“) navazuje.
- Errata (124 r) končí položkou „Car. cvij.“, pro listy 108–115 tedy nic neopravují.

## Opravy (souhrn)
| strana | změna |
|---|---|
| 108 r | „chi le porta, ui puo essere ingannato“ přeloženo věrněji: „může být sám oklamán [o jejich obsahu]“ (dříve „o ničem vědět nemusí“). Poznámka k „[leggere?]“ zpřesněna. |
| 108 v | „andare nel campo che assedia“: „do ležení obléhatelů“ (místo „tábora“, sjednocení ležení × tábor). |
| 109 r | „difficilmente si preuede“: „těžko se dá předvídat“. |
| 109 v | „dentro agli steccati“: **palisáda {steccati}** (dříve „ohrada“ bez odkazu), poznámka upravena. |
| 110 v | „alcuna spia è uenuta in campo … al suo alloggiamento“: „do ležení … do svého ubytování {alloggiamento}“ (podle ZADANI_REVIZE). „si accommodi col sito“: „ať tomu přizpůsobí volbu místa“. |
| 111 r | „vojevůdci {Capitani}“, „v zimovištích {stanze}“ (heslo je už v glosáři), „řadili své šiky“ (dříve „šikovali šiky“). |
| 111 v | Závěrečná věta „Circa alle altre cose, quanto si aspetta à cauagli“ přeložena plynuleji. |
| 112 r | **Věcná oprava**: „et parte fuggirò quella pena“. „Parte“ je tu příslovce „zároveň, přitom“, ne „zčásti“; nově „a tím zároveň uniknu trestu“. Doplněno „vojevůdce {Capitano}“. |
| 112 v | Stejná oprava: „Et parte ui osseruerò quanto promissi“ = „a zároveň vám dodržím, co jsem slíbil“ (dříve „zčásti vám tím splním“). „le difficulta & le facilita“: „co je … obtížné a co snadné“ (dříve „obtíže a snadnosti“). Doplněno „vojevůdci {Capitani}“. |
| 113 v | „Ma è una bonta in molte parti defettiua“: „Tato jejich dobrost je však v mnoha ohledech nedostatečná“ (dříve „Je to však dobrota …“). |
| 114 v | „domobranu {ordinanza}“ (dříve bez odkazu). |
| 115 r | Explicit sjednocen: „… Niccola Machiavelliho, florentského občana a sekretáře.“ |
| 110 r, 113 r, 114 r | Beze změn textu (jen stav). |

Pravopis `de` jsem porovnal se skenem. Znak „Et“ (ligatura) i běžné „&“ a „et“ odpovídají tisku, takže jsem `de` neměnil.

## Sporná místa
- **112 r** „io uoglio tornare à proposito, et parte fuggirò quella pena in che si costuma condannare in questa terra
  coloro che non ui tornano“. CS: „chci se vrátit k věci, a tím zároveň uniknu trestu, k němuž se v tomto městě obvykle
  odsuzují ti, kdo se nevracejí.“ Jde o hříčku se slovesem „tornare“. Na kterou florentskou sankci naráží (vyhnanci,
  kteří se nevrátí či poruší vyhnanství? nebo nepřítomnost v úřadu?), nevím jistě. Poznámka to uvádí jako nejisté.
- **113 v** „uedrete come e manca loro“ a **114 v** „se pure perdeuano lo stato, e uoleuano perdere la uita“. V náhledu
  je nad „e“ snad akcent („è“), který by tu stál jako zájmeno e'. Ponechal jsem „e“ podle přepisu překladatele.
  Rozhodne větší sken.
- **113 r** „Tullio Hostilio“: v náhledu spíš „Tallio“. Ponecháno „Tullio“, poznámka u strany to uvádí.
- **115 r** „che [potro?] farsi principe“: v náhledu je čitelné spíš „potro“ (Wikisource „potèo“). Čtení „potrò“ by
  nedávalo smysl, proto ponecháno `[potro?]` s poznámkou.
- **108 r** „puo [leggere?] & trouare“: slovo zřetelně začíná „le…“, takže „fingere“ (Wikisource) tisk nemá.
  Ponecháno `[leggere?]`.

## Návrhy do glosáře
- `protimina`: doplnit tvar `caua all'incontro`, `caue all'incontro` (109 r; zatím bez odkazu).
- `squadra` × `kvadrant`: u Machiavelliho je „squadre“ (111 r „le prime squadre … dalle seconde & dalle terze“) oddíl
  nebo linie, nikoli kvadrant. Navrhuji knižní výjimku „oddíl ← squadra, squadre“ (nebo „sled“ podle ZADANI_REVIZE).
- `tromba` × `ohnivá trouba`: na 112 r („non daua il segno con la tromba“) jde o trubku (signální nástroj). Navrhuji
  knižní výjimku „trubka ← tromba, trombe“.
- `kasemata`: tvar „casa matta / case matte“ už v glosáři je. `zimoviště ← stanze`, `palisáda ← steccati`
  a `domobrana ← ordinanza` už také jsou, beze změny.

## Osoby a místa pro rejstřík
Viz zprávu překladu `preklad-G2.md`. Beze změny, nic nového.

## Stáhnout ve větším rozlišení
| strana | sken | co je nejisté |
|---|---|---|
| 108 r | 223 | ř. 23 „puo [leggere?] & trouare“ |
| 113 r | 233 | ř. 2 „Tullio / Tallio Hostilio“ |
| 115 r | 237 | ř. 11 „che [potro?] farsi principe“ |

Akcenty a apostrofy (113 r „è, possibile o, no“, „due o, tre“; 113 v „come e manca“; 114 v „e uoleuano“; 108 r
„lordina“, „fodero dentro“) nejsou samy o sobě důvodem ke stažení. Při stažení výše uvedených stran se ale dají ověřit
souhrnně. 114 v („poteua“) je v náhledu čitelné, ze seznamu jsem ho vyřadil.
