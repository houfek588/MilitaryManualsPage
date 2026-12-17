# Revize F – Vegetius 1529, 078r–094v (dřevořezy ke knize IV a začátek přídavku o puškařství)

Zkontrolováno 34 stran: 24 dřevořezů (078r–089v, skeny 155–178) a 10 textových stran (090r–094v, skeny 179–188).
Všechny mají `stav: zkontrolovano`, `overeno_clovekem: false`. Strany 095r–100v jsem neotevíral ani neměnil.
- `over_strany.py … --prisne`: 34 stran, 0 chyb, 1 varování (092r „fein“ = jemný, správné čtení).
- `over_glosar_odkazy.py`: 0 nefunkčních odkazů z 606.

## Přehled oprav

| Druh | Počet | Kde |
|---|---|---|
| Popis dřevořezu – věcná oprava proti výřezu/skenu | 9 | 078r (konstrukce podvozku a vratidla), 078v (horní díl s háky je samostatný, patky), 079r, 079v (lancknecht nesahá „vzhůru“, ranec nejistý), 080r (příkop), **080v (podrážky jsou tři, ne čtyři)**, 081v, 086r (rozlišení čtyř hadic), 087r (dva provazy se spirálou), 089v (ruce, kružidlo, kotouč, jílec – sjednoceno s 002v) |
| Popis – zmírnění nepodloženého tvrzení | 5 | 078r–079v („Patří k“ → „Tematicky souvisí s“ – pojízdný ani hákový žebřík text nepopisuje), 082v (zápalná koule jen „snad“), 085r (materiál vaku), 090r (lafeta „dvoukolová“, nápis na moždíři) |
| Oprava přepisu `de` podle skenu | 6 | 090r **„Dye“ → „Hye“** (textura H), 091r schopeyssen → schopeysen, gantz → ganntz, zwelfft → zwelfftt; 091v hertzenn → hertzem, wilt → wilte |
| Věcná oprava překladu | 6 | 090r „zbožní a pevní“ → „řádní a stateční“ (from vnnd fest), „výzbrojí {zeug}“ bez odkazu na vojsko; 091r nadpis (kdo chce být puškařem), 091v „chovat ke světu“ → „k lidem, mezi nimiž žije“; 092r „vyvař ze dvou třetin“ → „o dvě třetiny“; 092r–092v „má dost“ → „je dovařen“ (hat sein gnůg), „nachytal se“ → „přichytil / usadil se“ |
| Stylistika | ~8 | 090r souvětí o knížatech (shoda podmětu), 090v, 091v „co je tvrdé“, 093v „odděluješ“, 083r rod |
| Terminologie – doplněné odkazy `{}` (první výskyt na stránce) | 19 | ledek {Salbetter} 090v, 091v, 092r, 093v, 094r, 094v; libra {pfund(t)} 090v, 091r, 091v, 093r, 094v; lot 093r, 094v; cent 093r; puškař {püchsenmayster} 091r, {püchsen maister} 091v; dělo {püchß} 091v; uhlí {kol} 091v, 094v; salmiak 093v |
| Terminologie – odkazy přesunuté na první výskyt / zrušené duplicity | 7 | 091r, 091v (puluer, salbeter), 092r (2×), 093v, 094r, 094v (kolen) |
| Poznámky zkrácené / zpřesněné | 5 | 090r n. 1–3, 091r n. 4, 091v n. 8 |

Párování bloků, `pokracovani` a hranice stran (089v→090r, 091v/092r, 092r/092v „lederlachen“, 093v/094r rubrika, 094v→095r) jsou v pořádku; 094v končí celým odstavcem, 095r je neotevřená kostra.

## Sporná místa k rozhodnutí člověkem

1. **090r, nadpis přídavku – „Hye“ místo „Dye“.** Iniciála je texturové H (svislá vlasová čára + oblouk), formule „Hye nachuolget“ je obvyklá. Opraveno v `de`. **`kniha.yaml` (poznamky_k_prekladu, STRUKTURA NADPISŮ) stále cituje „Dye nachuolget“** – navrhuji opravit na „Hye“ (soubor jsem neměnil).
2. **090r, „vnd sich mit jrem zeug gen jren feinden … zůschicken“** – v úvodu o obraně zámků chápu *zeug* jako výzbroj, válečný materiál, ne jako Vegetiovo *exercitus*. Odkaz `{zeug}` (vedl na „vojsko“) jsem zrušil a překládám „se svou výzbrojí“. Návrh: přeložit „se svým vojskem“ jen v případě, že má platit jednotné pravidlo knihy *Zeug = vojsko*.
3. **090v, otázka 3: „Ist aber die büchß den dritteil hyntz an den vierdten geteilten“** – CS: „Je-li však dělo [naplněno] po třetí díl až ke čtvrtému dílu“ s poznámkou (3/4 komory). Výklad je nejistý. Uvažoval jsem také o čtení „komora rozdělená na čtyři díly, nabitá do třetího“, smysl by byl tentýž. Ponecháno.
4. **090v, otázka 3: „schusset weiter vnd pricht die püchß vil ee dauon“** – text tvrdí, že menší nálož dostřelí dál a zároveň dělo spíš roztrhne. Překlad je doslovný (věrný němčině). Tento rozpor nijak nevysvětluji.
5. **092v, „Das ist yn vyerlay weyß genant … als Alant / als herdt vnnd als weyß“** – výčet je porušený, překlad doslovný, poznámka zůstává (viz zpráva H).
6. **093r, „man gibt des selben Salniter ein centner pro florin“** – CS „cent takového salnitru se prodává za zlaté {florin}“ s poznámkou o vypadlém čísle. Alternativa „za [?] zlatých“.
7. **094r, „roher nultter Salbetter“** – sken zřetelně „nultter“ (nikoli *multter*). Význam neznámý, ponecháno v uvozovkách.
8. **094v, „dem krancken gůtt“, „nitt gemain gůtt“, „kainen öscht“** – výklady překladatele (kupec, neobyčejně dobrý, suky) ponechány s poznámkami. Nejistá je hlavně „nitt gemain gůtt“: lze číst i „není obecně dobrý“, což ale nesedí s doporučením ke koupi.
9. **Nesoulad s 002v (není moje strana):** popis [[002v]] říká, že lancknecht je „otočený doprava“. Na shodném dřevořezu 178 (089v) hledí profilem doleva, zdviženou rukou gestikuluje vlevo. Navrhuji v 002v ověřit a opravit na „otočený doleva“.

## Nejistá čtení
- 090r moždíř: drobná písmena na obruči („ALNV“?), snad zrcadlově obrácená. V popisu jsou uvedena jako nejistá.
- 090r „frenndtschafft“ (tisk) – v `de` je ponecháno „freundtschafft“ (n/u ve švabachu).
- 092v „Salniter / Saluiter“ (n/u nerozlišitelné), ponecháno „Salniter“.
- 093r–093v chybějící iniciály W (prázdné místo v sazbě) – „WJlt“ doplněno překladatelem, ponecháno.

## Vady výřezů dřevořezů (neopravováno)
Výřezy versových stran jsou soustavně **uříznuté vpravo** (chybí pravý rám a pruh obrazu, asi 5–12 % šířky):
- **drevorez-158.jpg (079v) – vážně vadný**: obsahuje jen levou horní čtvrtinu (1000 × 874 px), chybí celá dolní část s lancknechtem a pata žebříku.
- uříznuté vpravo: 156 (078v; chybí část lancknechta s vidlicí), 160, 162 (muž u kola z části), 164 (muž vpravo), 166, 168, 170, 172, 174, 176, 178 (089v; chybí část hlavně a pravý rám).
- 155 (078r): chybí levý rám a konec kliky.
- 179 (090r): v okrajích výřezu je text sousedních sloupců (prosvítání), obraz je úplný.
Ostatní rectové výřezy (157, 159, 161, 163, 165, 167, 169, 171, 173, 175, 177) jsou v pořádku. Výřezy 161, 163, 171, 173, 175 obsahují signatury archů pod rámem, což nevadí.

## Návrhy do glosáře (knižní vrstva vegetius-1529, needitováno)
| id | cs | de (tvary) | kategorie | pozn |
|---|---|---|---|---|
| libra (doplnit) | libra | pfunnd | míry | v přídavku i „pfunnd“ |
| merenka / měděnka (doplnit tvary) | měděnka | spongrün, Yspanicum | delostrelectvo | heslo existuje (Spangrün, Isponicum), tvary z 093r nenalezne |
| skalice (doplnit) | skalice | Galitzen stein, galitzenstain | – | 093v, 093r (fungují přes normalizaci, pro jistotu) |
| alant (nové, sporné) | alant | Alant, alant, allann, aland, alan | – | nečistota oddělovaná od ledku spolu se solí (snad kamenec) |
| taras (nové) | taras | Taras | opevneni | zemní a dřevěný val, předprseň |
| para (nové) | pára (výpar) | dunst, dampff, tampff | delostrelectvo | plyny ze spáleného prachu vyhánějící střelu (Feuerwerkbuch) |
| ucpavaci-zelezo (nové) | ucpávací železo | schopeysen, Schopeysen | delostrelectvo | pěchovadlo ucpávky mezi kamenem a hlavní |
| hrudkovy-prach (nové) | hrudkový prach | knollet puluer, knollent puluer | delostrelectvo | protiklad „geräden puluer“ (sypký prach) |
| rtut (nové) | rtuť | kecksilber, kecksylber, kecksilbers | – | 092v, 094v |
| sira (doplnit) | síra | Lebendiger schwebel | – | tvar 094v nenalezne (heslo má „lebendigen Schwebel“) |
| kamenec (doplnit) | kamenec | alumen yspanicum | – | 093v |

Klín (bissen, byssen, speidel) z návrhu dávky H: heslo `klin` je v knižní vrstvě obsazeno šikem (Cuneus). Pro dřevěné klíny k zaklínování kamene navrhuji samostatné heslo `klin-delo` (klín, byssen / bissen / speidel / verbissen).

## Osoby a místa pro rejstřík
- Niger Berchtoldus („Černý Bertold“, tradičně Berthold Schwarz) – 091r.
- Benátky (Venedig) – 094r, 094v; řecká země („kriechen landt“) – 091r.
