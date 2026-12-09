# Revize 2 – dávka R11 (099r–108v)

Zkontrolováno 20 stran (099r 099v 100r 100v 101r 101v 102r 102v 103r 103v 104r 104v 105r 105v 106r 106v 107r 107v 108r 108v),
všechny proti skenu bsb00045899 (skeny 205–224) po pásech, sporná slova užším výřezem. Kontext 098v a 109r jen čten.
Všechny strany mají `stav: zkontrolovano`, `overeno_clovekem: false` (žádná strana dávky nebyla ověřena člověkem).

- `over_strany.py --prisne`: 20 stran, **0 chyb**, 1 varování (101v blok 8 – krátká sentence „Das Kriegßvolck nimpt zu…“,
  poměr délek je dán odkazem `{…}`, text úplný).
- `over_glosar_odkazy.py`: v dávce 0 nefunkčních odkazů (v knize zbývají 2 mimo dávku: 110r `{Oberster Trůcksäß}`, 113v `{Liberey}`).
- Verše 102r–107r: počty řádků `de` = `cs` ověřeny proti skenu (102r 32, 102v 38, 103r 16+19, 103v 38, 104r 27+7,
  104v 19+16, 105r 38, 105v 38, 106r 18+16, 106v 22+12, 107r 24, 107v 2).

## Přehled změn podle stran

### Opravy přepisu `de` (podle skenu)
| Strana | Opravy |
|---|---|
| 099r | *fürkomme → fürkömme*, *zuflihen → zufliehen*, *Jtem → Item* |
| 099v | bez změn (ověřeno; tisk má *kundtschaffe* na konci řádku – ponecháno *kundtschafft*) |
| 100r | *Jtem an den Zeunen → Item*, *möß → moß* (4. odstavec; tisk) ; *starꝛdten* ověřeno (tisk zřetelně) |
| 100v | *zweintzig → zwentzig*, *dartzů → darzů* (2×), *dartzwischen → darzwischen* |
| 101r | bez změn (ověřeno) |
| 101v | *schwerd → schewrd* (tisková chyba ponechána podle tisku) |
| 102r | bez změn (32 veršů ověřeno) |
| 102v | *dartzů → darzů* |
| 103r | *dartzu → darzu* (2×), *Büchsensteyn → Büchensteyn* (tisk) |
| 103v | *Dartzu → Darzu*, *dartzů → darzů* |
| 104r | *gschickten → gschicksten* |
| 104v | *zuspruch → zusprůch* |
| 105r | bez změn (ověřeno) |
| 105v | *zurück → zurůck* |
| 106r | bez změn (ověřeno) |
| 106v | *nun → nuh* (tisk) |
| 107r, 107v | bez změn (ověřeno) |
| 108r | *ståten/ståter → stäten/stäter* (å → ä podle pravidel) |
| 108v | ***daß er sich Kriegs vnterwinde → ehe er sich…*** (tisk; mění smysl), ***ähne → äbne*** (rovina), *mutmassen → můtmassen*, *nun → nuh*, *verruchter → verrůchter*, *frech → fräch*, *Feldt → Felde* |

### Věcné opravy překladu a stylistika
| Strana | Změny `cs` |
|---|---|
| 099r | *fürkömme mit gůter gewahrsame* = „a ať se tomu zabrání dobrou ostrahou“ (bylo „pod dobrou ostrahou nařídí“); *jhr zukunfft* = příchod [obránců]; *die man melden vnd anzeygen sol* = „kteří mu mají být jmenovitě oznámeni a ukázáni“; *Item* bez dvojtečky; zrušena pozn. ke *Kreyde/Losung* (kryje heslo *polní znamení*), místo ní `{kreyden}` |
| 099v | *beseitz eingeschlagen* = „po stranách“ (bylo „šikmo“); *Schrancken* = zábrany (ne „ohrady“ – odkaz by vedl na soudní ohradu); nadpis „Úskok proti posádce hradu na hoře“; *Bergknappen* = horníci (glosář); *vnzibel* = svinstvo |
| 100r | *malstatt* bez odkazu (glosář: soudní místo – homonymum), poznámka upřesněna; nová pozn. 2 k *Oberster* = vrchní velitel („nejvyšší [hejtman]“); pozn. 3 k *starꝛdten* přepsána (snad *Wardten*/*Standten*); *anschleg* = plány; *handschützen* = střelci s ručnicemi; *Schlösser* = hrady; *vmbreissen* (příkopy) = „odstranit“ – zrušena pozn. 3 |
| 100v | *Schiffreiche wasser* = splavná voda (vypuštěno přidané „velké“); *Schiffbrücken* = lodní most (glosář knihy); *schräncken ein Hag* = „splete ohrada“; *verbawen* = „zahradili se“; Aglar bez `{}` (vlastní jméno); **pozn. 3 přepsána: zdrojem je Notkerův popis avarských „kruhů“** (dubové a bukové kmeny, 20 stop, kámen a hlína), pozn. 1 a 2 zpřesněny |
| 101r | Ofen, Bäst, Lamparter bez `{}` (vlastní jména); *lunden* = doutnáky (glosář); pozn. 3 doplněna o Pavla Diákona |
| 101v | *falschen Fanen … gepracticiert* = „pod falešnou korouhví nastrojilo mnoho úkladů“; věta o Herodovi/Josephovi přestavěna; *kundtschaffter* = zvěd (glosář) |
| 102r | nadpis bez `{Maximilian}`; verš 26 *Halt deinen Adel schon vnd werth* = „chovej svou urozenost čistou a ctěnou“; poslední verš s čárkou (báseň pokračuje na 102v) |
| 103r | *Schantzen/körb setzen* = „šancují, staví koše“; doplněny odkazy (prach, koule, průvodce, knechti, koše) |
| 104r | pozn. 1 (*dein Boßheyt*) doplněna o druhé čtení (Boßheit = špatnost/slabost) |
| 104v | *zusprůch/fordrung* = „spory o nároky a pohledávky“; *mustern auß* = vyřadit [z vojska]; *mit krieg beladen* = „válkou [mezi sebou]“; ***wart deß platz vnd gegent ebn*** = „pečlivě dbej na místo a krajinu“ (bylo „rovnou krajinu“ – *eben* je příslovce) |
| 105r | odkazy (šarvátka, kořist, knecht, křídla, hejtmani); nová pozn. 1 k *Ob deine würden ligen nider* |
| 105v | *erstahn* = přestát (bylo „vybojovat“) |
| 106r | *Vil starcker Schloß vnd Stätt gemacht* = „postavilo se mnoho pevných hradů a měst“; *vom stegreiff* = „z pochodu“; *schelm* = ničema; pozn. k blidám zkrácena (heslo *blida* v glosáři existuje), s odkazem `[[102r|l. CII r]]` |
| 106v | „dej mu za to do moci něco jiného“ + pozn. zkrácena; Homér bez `{}` („nám písemně podává“) |
| 107r | *Wer das begert sprech Amen* = „Kdo si to přeje, ať řekne: Amen“; popis vinětky opraven (souměrný arabeskový ornament, ne „proplétaný uzel“) |
| 107v | **popis dřevořezu přepsán podle skenu** (4 vousatí muži: s mečem, ve zbroji s chocholem, s partyzánou, starší s velitelskou holí; pes; rám s trofejemi) a odkaz na stejný štoček `[[004v|l. IV v]]` (ověřeno – popis 004v se shoduje) |
| 108r | *die Felder zuehren* = „obdělávaly pole“ (*ären* = orat; bylo „ctily pole“); nová pozn. 1 o chybějícím nadpisu „Vorrede“; poznámky přečíslovány |
| 108v | nadpis „O smělém uhájení nabyté vrchnosti a panství“; **„dříve než se pustí do války“** (podle opraveného *ehe*); výčet „šíři, dálku, roviny, výšiny“ (bylo „vzdálenost, blízkost“); *verrůchter* = bezohledný; *vnentpärlichen fall … glücks* = „nevyhnutelné zvraty v běhu okrouhlého štěstí“ |

### Doplněné / odstraněné odkazy `{}`
Doplněny první výskyty termínů glosáře na všech stranách (ležení, jízda, pěchota, stráž, válečný lid, polní znamení, heslo,
houf/šik, zbroj, zvěd, příkop, útok, posádka, ohňostroj, ručnice, píka, halapartna, dělo, horník, kompas, bašta, polní děla,
vozová hradba, hákovnice, střelec, lodní most, bojový vůz, libra, vojsko, doutnák, korouhev, stan, válečný rada, hejtman,
zbrojmistr, puškař, knecht, šancovní koš, šikovatel, praporečník, rotní druh, buřič, rytíř, šarvátka, kořist, řada, křídlo,
blida, výzbroj, soud, vrchnost, úředníci, šance, rytířstvo, celý houf).
Odstraněny: `{malstatt}` (100r → soudní místo), `{wehr}` (106r → zbraň), `{Aglar}`, `{Ofen}`, `{Bäst}`, `{Lamparter}`,
`{Maximilian}`, `{Homerus}` (vlastní jména), duplicitní `{Ordnung}` na 101r. Nelinkováno záměrně: *anschlag/anschleg*
(glosář → pažba), *Kundtschafft* ve smyslu „zpráva“ (glosář → svědectví), *Schrancken* (→ soudní ohrada), *Räth* ve smyslu „rady“.

## Rozhodnutá stará sporná místa
1. **100r *starꝛdten*** (094r-103v č. 3) – tisk na skenu zřetelně *starꝛdten*; ponecháno, překlad „z těch stanovišť“ vyhovuje
   všem čtením; poznámka uvádí *Wardten* (Warten = strážní výšiny) a *Standten*. Rozhodnuto (smysl jistý).
2. **101r *Anno 43.*** (094r-103v č. 8) – ponecháno podle tisku „[15]43“ s poznámkou (obléhání Pešti 1542).
3. **107v kustoda „Vorrede“** (104r-113v č. 9) – na 108r v tisku žádný nadpis není (sken 223: záhlaví *Aller Kriegßhendel*,
   pak iniciála W). Nadpis nedoplněn; vada tisku zaznamenána poznámkou 1 na 108r.
4. **107v dřevořez** (104r-113v č. 10) – blok `drevorez-222.jpg` existuje (soubor je v `obrazky/`; zpráva 1. kola uváděla
   chybně 216). Popis přepsán podle skenu.
5. **Úrovně nadpisů** (104r-113v č. 11) – ponecháno: 107v úroveň 1, 108v oddíly úroveň 2, podnadpisy veršů 103r–106v úroveň 3.
6. **Verše** (094r-103v č. 9) – ponecháno volné, věrné znění bez systematického rýmu; počty řádků souhlasí.
7. **108v *fräffner errettung*** (104r-113v č. 6) – rozhodnuto „smělé“ (*frevel* = smělý, opovážlivý); *errettung* přeloženo
   „uhájení“ (obsahem jde o udržení moci nového vládce).

## Sporná místa (k rozhodnutí)
1. **104r** *„Daß dir dein Boßheyt nicht bring rew“* (přeneseno) – CS „aby ti jeho zloba nepřinesla žal“ + pozn. Alternativy:
   doslovně „tvá zloba“, nebo *Boßheit* = špatnost/slabost („aby ti tvá slabost nepřinesla žal“).
2. **106v** *„Gewinst eim das sein mit gwalt an / Dem mach ein anders vnderthan“* (přeneseno) – CS „dej mu za to do moci něco
   jiného“ + pozn. Alternativa „učiň ho [sobě] poddaným jinak“.
3. **105r** *„Ob deine würden ligen nider“* (nové) – CS „I kdyby tvoji [lidé] padli“; možné i *Würden* = důstojnost. Poznámka.
4. **101v** *„Herodes bawt vor Jherusalem Wellschütten … darauff Josephus im Krieg der Juden mit vnnd durch list viel
   practiciert“* (nové) – CS bere Josepha jako zpravodaje („vypráví, že se při tom mnoho podnikalo lstí“); lze číst i tak, že
   lstmi působil Josephus sám (jako obránce Jotapaty). Navrhuji ponechat.
5. **Bollwerck = bolverk / bašta** (nové, celoknižní) – glosář má pro *Bollwerck* heslo **bašta**, kniha však důsledně píše
   „bolverk“ (068v, 084v, 097v, 098r, 099v, 100v, 111v, 112r). Ponecháno „bolverk“ kvůli jednotě; rozhodnout, zda sjednotit na
   „bašta“, nebo doplnit „bolverk“ do glosáře knihy jako výjimku.
6. **100r a dál *der Oberst(er)* = „nejvyšší [hejtman]“** – odkaz `{Oberster}` vede na heslo plukovník; v textu i poznámce je
   vysvětleno, že jde o vrchního velitele. Případně zvážit zvláštní tvar v glosáři knihy.

## Nejistá čtení
- 099v *kundtschaffe* (konec řádku, patrně *kundtschafft* s ulomeným t) – v `de` ponecháno *kundtschafft*.
- 100r *möß* (1. odstavec) – přehláska na skenu nezřetelná, ponecháno *möß*; ve 4. odstavci zřetelně *moß*.
- 104v *zusprůch* – nadepsané znaménko nejisté (ů/ü).
- 101v *ist not* – tisk vypadá jako *noe* (poškozené t); ponecháno *not*.

## Hranice dávky
- 098v → 099r: 098v končí nadpisem úskoku, 099r začíná iniciálou *JSt* (nový odstavec) – v pořádku.
- 108v → 109r: *„daß Gottsforcht im Felde | ein war grundfeste ist“* – věta i CS plynule navazují; 109r (mimo dávku) jsem neměnil.

## Návrhy do glosáře
| id | cs | de | kategorie | pozn |
|---|---|---|---|---|
| (bašta) | doplnit poznámku / výjimku knihy „bolverk“ | Bollwerck | opevneni | viz sporné místo 5 |
| zatarasy-hag | ohrada (zához) | Hag, Landhag | opevneni | Ohrada či zához z kmenů a proutí, zemský hraniční zátaras. |
| fojtstvi | fojtství | Vogtey, Vogteyen | pravo | Správní obvod svěřený fojtovi (108v). |
| zemsky-mir | zemský mír | Landsfried | pravo | Zákaz svépomoci a války uvnitř země (108r). |
| prehlidka (tvar) | – | mustern auß | sluzba | Doplnit k heslu *přehlídka* tvar „mustern auß“ = vyřadit při přehlídce (104v). |
| strelec | doplnit tvar | handschützen | zbrane | Střelci s ručnicemi (100r); dnes nefunkční odkaz. |
| delovy-kamen | doplnit tvar | Büchensteyn | delostrelectvo | Tisková podoba na 103r. |

Rejstřík osob a míst (dávka): Attila, Aquileia (*Aglar*, 100v); Uhři / Avaři (100v); Vegetius (100v–101r); Budín (*Ofen*),
Pešť (*Bäst*), Dunaj, Turci (101r); Sebastian Münster (101r, 101v); Langobardi (*Lamparter*), Pavel Diákon (101r, pozn.);
Saxo Grammaticus, Frotho (*Frato*), Ettola, Hadingus (*Hading*), Tuna/Duna (101r); Antiochos I., Galaté (101v); Herodes,
Jeruzalém, Josephus Flavius (101v); Maxmilián I. (102r); Gedeon, Izrael (103r); Homér, Achilles, Julius Caesar (106v–107r);
Abraham, Mojžíš, Jozue, Juda Makabejský, Kornélius, Sergius (108r); Notker Koktavý (100v, pozn.).
