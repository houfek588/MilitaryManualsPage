# Revize – dávka Q: 203 v – 216 r (sken 405–430)

Stav: 26 stran zkontrolováno, `stav: zkontrolovano`, `overeno_clovekem: false` (beze změny).
`over_strany.py … --prisne`: 26 stran, 0 chyb, 0 varování. `over_glosar_odkazy.py`: 0 nefunkčních odkazů.

Přepis `de` jsem strojově porovnal s OCR e-rara (všech 26 stran) a sporná místa ověřil ve skenu (208 v, 209 v, 212 r,
213 v, 214 r, 215 v). Přepis je spolehlivý a opravy OCR od překladatele sedí. Tisk má „a“ bez přízvuku, malé písmeno
po tečce („au besoing. tant y a“ 209 v, „i'ay dit. autant“ 214 r, „qu'elles ont. il fault“ 215 v), „soubs couleur de
fuitif“, „& finablement“ a „cecte partie“ (ligatura ct místo st, 213 v).
Návaznost 203 r → 203 v (konec druhé knihy, nadpis třetí knihy) a 216 r → 216 v („mais qu'ils | soyent“ = „ale | že
jinak budou…“) je v pořádku. Párování: kromě nadpisů a začátků obou kapitol (203 v, 212 v) má každá strana jeden
blok `odstavec` s `pokracovani: true` (tisk sází text bez odstavcových zlomů). Ponechal jsem to tak.

## Změny po stranách
| strana | změna |
|---|---|
| 203 v | `{lieutenant general}` doplněno (podle ZADANI_REVIZE). Poznámka 1 o obsahu třetí knihy opravena: tvrdila „obrana měst, obléhání, povinnosti po vyhrané bitvě“, kniha má ale podle obsahu (3 v) kapitoly lsti / dobývání měst / vojenské zákony a soud / tresty / odměny a omluvu autora |
| 204 r | „jsou užiti k něčemu“ → „použiti“ |
| 204 v | *il sera home pour en arracher la plus part*: „bude s to odvést jich většinu“ → „dokáže jich většinu vylákat“. Věta o Pompeiovi: „vidím na to jediný lék – … –:“ → „lék, který na to vidím, je…“ („jediný“ v originále není) |
| 205 r | „a tak je přinutili“ → „ho“ (*la* = město); *pardon general* „generální“ → „všeobecné papežské odpustky“; slovosled |
| 205 v | *son secret & son estat* → „jeho tajemství a stav jeho věcí“; „podniknou nějakou akci“ (moderní) → „něco podniknou“ |
| 206 v | *gros uarlets* „obyčejné pacholky“ → „prosté čeledíny“ (uallet = čeledín) |
| 207 r | „Chce-li poznat“ → „Kdo chce poznat“ (neosobní *on se peult aider*) |
| 207 v | *difficile* „nesnadněji schůdnou“ → „hůře přístupnou“. Přestavěná věta „marně čeká, že vojsko… mu ti, kdo nás oklamali…“ (míchání osob, nesrozumitelný slovosled). Odkaz v poznámce opraven: kapitola III druhé knihy začíná na [[138r]], ne na listu 140 |
| 208 r | *dangereuse queue* „má v zápětí něco nebezpečného“ → „přinese nějakou nebezpečnou dohru“; *estonner* „aby se zarazili“ → „aby je to vyděsilo“ |
| 208 v | „co najde patřícího druhým“ → „co najde u druhých“; „A nelze, aby…“ → „A nemůže se stát, aby…“ |
| 209 v | „Proto, a aby šli bránit…“ → „Kvůli tomu a také proto, aby šli bránit…“ |
| 210 v | „jen když je tam terén vhodný“ → „pokud je ovšem terén vhodný“ |
| 211 r, 214 r, 216 r | `{lieutenant general}` doplněno při prvním výskytu |
| 211 v | „kdysi porazil … kdysi pochodilo“ → „jednou porazil“ (*une fois*) / „kdysi“ (*iadis*) |
| 212 r | slovosled „Co bylo, jak říkám, takto nařízeno, vykonali…“ |
| 215 v | `{gouuerneurs}` doplněno (heslo guvernér) |
| 206 r, 209 r, 210 r, 212 v, 213 r, 213 v, 214 v, 215 r | beze změny textu, jen `stav` |

## Rozhodnutá sporná místa ze zprávy preklad-Q
1. **general**: rozlišení překladatele ponechávám. *le / ce / nostre general* = nejvyšší hejtman `{general}`, neurčité
   obecné *un general* (205 v, 206 v, 208 v, 214 v, 215 r) = vojevůdce. Výjimkou je *lieutenant general*, který podle
   ZADANI_REVIZE dostal `{lieutenant general}`.
2. 213 v „Ie ne scay pas sur quelle esperance…“: doslovný překlad s poznámkou ponechán (sken čtení potvrzuje).
3. 209 v „Marquis de Mortare“: ponecháno doslovně s poznámkou.
5. 210 r „qu'ils n'auront peu retirer“ = „než dokázali udržet“: ponecháno.
6. 208 v „s'en donront mauuais signe“: ponecháno s poznámkou.
10. 214 r „ainsi que ie uoy dire“ = „jak hned řeknu“: ponecháno.
11. 206 v *capitaines* u Scipiona = „hejtmani“: ponecháno (v poznámce je, že Frontinus má setníky).

## Dál sporné (k rozhodnutí člověkem)
- **213 v**, poznámka 2 o Casale Monferrato („auoit appellé les Francois … aimant mieulx son party, que celuy de
  l'Empereur“): historický kontext (válka 1536–1537?) jsem neověřil a formulace v poznámce je opatrná. Doporučuji ověřit.
- **209 v**: Gian Giacomo Medici, „markýz z Mortary“. Titul nesedí (později markýz z Marignana). Možná jde o záměnu
  autora, nebo je míněn jiný velitel.
- **214 r** „Si elle est batable d'artillerie, qu'il en ait un pourtraict“: přeloženo podmínkově („Dá-li se ostřelovat…,
  ať si opatří nákres“). Možné je i čtení jako další bod výčtu („zda se dá ostřelovat; ať si opatří nákres…“).
- **215 r** *tabourins* = osoby (bubeníci). Odkaz `{tabourins}` vede na heslo „buben“ (viz návrh níže).

## Tiskové chyby (ponechány v `de`)
213 v „cecte partie“ (= ceste), 211 r „par ces soldars mesmes“ (= ses), 214 r „ie uoy dire“ (= uay), 216 v (mimo
dávku) „ce parlement ce faict“ (= se faict).

## Návrhy do glosáře
| id | cs | fr tvary | kategorie | pozn |
|---|---|---|---|---|
| bubenik (nové) nebo úprava `buben` | bubeník | tabourin (osoba), tabourins | jednotky | fr. *tabourin* = buben i bubeník; u vyjednávání (215 r) jde o osobu |
| zaloha (nové) | záloha | embusche, embusches | taktika | ukrytý oddíl k přepadu (210 v, 211 r) |
| sarvatka (nové) | šarvátka | escarmouche, escarmouches | taktika | drobný boj předních oddílů (210 v) |
| kapitulace (nové) | dohoda (kapitulace) | composition | oblehani | *par composition* = vzdání města na základě úmluvy (213 r – 214 v) |
| podkop (nové) | podkop | mine, miner | oblehani | 214 r–v |
| prulom (nové) | průlom | bresche | oblehani | 213 r |
| zbeh (nové, volitelně) | zběh | fuitif, fuitifs | sluzba | předstíraný zběh jako lest (212 r, 215 r) |
| zved (doplnit tvar) | zvěd | espies | – | množné *espies* (206 v) odkaz funguje, jen pro úplnost |

## Osoby a místa
Beze změny proti preklad-Q: Pompeius (Cauca), Publius Valerius (Epidaurus), Alexandr Veliký (Thrákové), Ventidius
(Parthové), Claudius Nero a Livius Salinator, Scipio a Syfax, Marius (Kimbrové, Galové, Lombardie), Hannibal a Fabius,
Jugurtha a Metellus, Antiochos III., Graubündenští / Šedý spolek, Gian Giacomo Medici (Musso), Pavia 1525, Grimoald
(Asti, Frankové), Memnon z Rhodu, Ženeva a Švýcaři, savojský vévoda, Casale Monferrato, Janov, Karel VII.,
Alfons V. Aragonský; Vlámové, Angličané, Španělé, Němci.
