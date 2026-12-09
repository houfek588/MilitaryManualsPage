# 3. revize – Solms 1559, dávka K1B (`1-014r` – `1-027r`)

Rozsah: 27 stran (skeny 37–64). Revize podle `zdroje/ZADANI_REVIZE3.md`: jen přepis `de` v YAML, skeny ani OCR jsem neotvíral
a `de` jsem neměnil. Struktura bloků, `id`, `sken`, `pokracovani`, `stav: zkontrolovano` i `overeno_clovekem: false`
zůstaly beze změny. Sousedy `1-013v` a `1-027v` jsem jen četl, návaznost vět na obou hranicích sedí.

Kontrola: `over_strany.py … --prisne` → **27 stran, 0 chyb, 1 varování** (`1-026r` *ein hauffen fein* je autentické
příslovce, falešný poplach). `over_glosar_odkazy.py` → 0 nefunkčních odkazů.

## Přehled změn podle stran

| Strana | Věcné opravy a poznámky | Odkazy `{}` |
|---|---|---|
| 1-014r | Vypuštěno přidané „[jednotný]“ (válečný řád). *für ein Regiment zu nemen geordnet* → „nařídilo, aby ji pluk měl za svou správu“, *mit maß vnd Artickeln* → „s mírou a články“. Poznámka 1 zkrácena a rozhodnuta (viz níže). „znalců války“ → „znalců válečnictví“ (heslo). | + `Kriegsordnung`, + `Kriegßuerstendigen` |
| 1-014v | *das die recht wol geregirt werden* → „aby byly soudy řádně spravovány“ (dříve „aby byla [justice] spravována“). | − `Reuter recht` (duplicitní `soud`), − `Kriegßleuten` (duplicitní `valecny-lid`) |
| 1-015r | *Damit aber diser sach mag abzuhelffen sein* → „Má-li se však této věci odpomoci“ (dříve „Aby se však ta věc rozhodla“). „znalci války“ → „znalci válečnictví“. | + `Kriegßuerstendigen` |
| 1-015v | bez změny | – |
| 1-016r | bez změny; *erschweren* rozhodnuto (viz níže) | – |
| 1-016v | – | − `hauffen` (*gemeiner hauffen* = prostý lid, ne šik) |
| 1-017r | – | + `Obrigkeit` |
| 1-017v | dřevořez, bez změny | – |
| 1-018r | *wann ein gůthertziger jm ein freuntlich wort zusprechen will* → „i když chce dobrosrdečný člověk někomu říci přívětivé slovo, první, co vysloví, je…“ (dříve nejasné, kdo komu). | – |
| 1-018v | *so offt … verzuckt*: vypuštěn výkladový doplněk „kdykoli [je zaslechl]“ → „tolikrát smekal“. | − `Gemein` (biblická obec Izraele ≠ heslo `obec` = mužstvo) |
| 1-019r | – | + `Oberkeit` |
| 1-019v | Čl. 8: *on vorwissen* → „bez předchozího vědomí [velitelů]“ (doplněk dříve bez závorek). Čl. 12: *Büchsen* → „ručnice“. | + `Oberkeit`; − `Büchsen` (vede na `delo`, jde o ruční zbraň jezdce) |
| 1-020r | – | − `Gericht`, `Kriegßrecht` (duplicitní `soud`), − `Rath` (zasedající soudní rada ≠ `valecny-rada`) |
| 1-020v | Čl. 22 a 23 (jezdecké články, rytmistři, koně): *Fendlein / Fendlin* → „korouhev“ (sjednoceno s čl. 17 na 1-020r). *ein gleicheit vornemen* → „zavedly tak rovnost“; *gůte regierung* → „dobrá správa“; *Lermen* (rozruch, ne poplach). | + `Obrigkeit`, + `Justitien`; − `Recht` (dupl.), − `auffruhr` (dupl.) |
| 1-021r | *Lermen vnd auffruhr* → „rozbroje a vzpoury“. | + `Justitien`; − `Lermen` (homonymum: rozbroj, ne poplach) |
| 1-021v | Jezdecký soud: *Fendrichen / Fendrich* → „korouhevníky“ (2×). Formule *hege / span oder ban* sjednocena s 1-014v („zahajuje, vymezuje či zapovídá“). *gerechtigkeit vnd Justitien* → „spravedlnosti a justice“ (dříve „práva a spravedlnosti“). | + `Justitien` |
| 1-022r | *auch wol macht* → „má rovněž moc“ (dříve „plnou moc“). *Kriegßuerstengigen* → „znalce válečnictví“. | − `Veldoberster` (tvar v `de` není, tisk má *Veldoberber*; poznámka 1 platí); + `Justitien` |
| 1-022v | – | + `vndergraben`, + `sprengen` |
| 1-023r | – | − `Commißherrn` (vede na `proviantni-pan`, duplicitní s `Prouiantherrn` v téže větě); + `Obrigkeit` |
| 1-023v | bez změny | – |
| 1-024r | *nit beschreiben* přeloženo podle smyslu jako *mit beschreiben* („Popíši proto … i to, jak se má ležení rozbíjet“); dříve „Nebudu … popisovat“, což odporovalo souvislosti. Poznámka 2 přepsána. | + `Paß` |
| 1-024v | *Rüstung* (příslušenství děl) → „veškerým příslušenstvím“. | − `Büchsen` (dupl. `delo`), − `Rüstung` (≠ zbroj) |
| 1-025r | „muže znalé války“ → „své znalce válečnictví“. | + `Kriegßuerstendigen`, + `Justitien`, + `beuten` |
| 1-025v | *in gůter Rüstung gehalten* → „v dobré pohotovosti“. | + `Justitia`; − `Vngern` (vlastní jméno), − `Rüstung` |
| 1-026r | – | − `zug` (pochodový šik ≠ `tazeni`); + `paß` |
| 1-026v | Čl. 7: *ein zug verwachen* → „ohlídat a ochránit pochod“. | − `zug`, − `stücken` (dupl. `delo`) |
| 1-027r | *gemeinen Heerwagen* → „obyčejných válečných vozů“ (heslo). *rüstung* → „pohotovosti“. | + `Heerwagen`, + `Feldgeschütz`; − `rüstung` |

Plynulost: jen drobné úpravy uvedené výše, text 2. revize je jinak čtivý a věrný. Poznámky: zkrácena a zpřesněna 1-014r/1,
přepsána 1-024r/2; ostatní poznámky jsou věcně správné a neopakují glosář.

## Rozhodnutá stará sporná místa

1. **1-014r** *für ein Regiment zu nemen* (vláda × pluk): rozhodnuto pro „vládu, správu“, protože navazuje *wie darüber
   geregiert … werden soll*. Nově „nařídilo, aby ji pluk měl za svou správu“, poznámka zkrácena.
2. **1-016r** *erschweren*: ponecháno čtení *erschwören* („přísahou vymoci“), protože jde o odstavec o klení a přísahání.
   Poznámka platí.
3. **1-016v** *auffhebung*: ponecháno „v klení vytahujeme a zle o nich mluvíme“, protože to zahrnuje i význam „vyčítat“.
   Poznámka platí.
4. **1-018v** „kdykoli [je zaslechl]“: doplněk vypuštěn. Tisk neříká, při jaké příležitosti král korunu smekal, proto
   nově věrně „tolikrát smekal“.
5. **1-019v** čl. 6 *so ins Leger gehörig*: ponecháno u proviantu („proviant, který patří do ležení“). Chráněn je
   proviant určený pro ležení, smysl článku se tím nemění.
6. **1-021r** *gestehenden*: ponecháno „s udělenými tresty“, protože vyhovuje oběma čtením. Poznámka platí.
7. **1-024r** *nit / mit beschreiben*: rozhodnuto podle smyslu pro *mit*, viz tabulka. V tisku (podle 2. revize ověřeno
   ve skenu) stojí *nit*, jde tedy o tiskovou chybu, kterou vysvětluje poznámka.

## Sporná místa k rozhodnutí

1. **Fendlein / Fendrich v jezdeckých článcích 1. knihy.** Na 1-020v (čl. 22–23) a 1-021v (jezdecký soud) jsem podle
   pravidla „u jízdy korouhev / korouhevník“ změnil „praporec“ → „korouhev“ a „praporečník“ → „korouhevník“. Odkaz
   `{Fendrichen}` vede na heslo `praporečník`, protože heslo „korouhevník“ v glosáři chybí (viz návrhy). Pokud autor chce
   pravidlo pro korouhevníka uplatňovat jen v knihách 6–9, je potřeba vrátit 1-021v (2 místa).
2. **1-020r** *mit seinem Fendlein vnd Reuttern* – článek o soudu „zu Roß vnd zu fuß“. Ponechána „korouhev“, protože jde
   o jezdce.
3. **1-024r** *nit beschreiben*: pokud by se mělo držet doslovné znění tisku, vrátit původní „Nebudu proto … popisovat“.
   Navrhuji ponechat současný překlad podle smyslu.
4. **1-025r čl. 3** *das die mit gůter versehung der Personen geordnet werden* („aby byla [píce] zařízena s dobrým
   zajištěním osob“): nejasné, zda jde o ochranu pícujících, nebo o obsazení lidmi. Překlad nechávám neutrální.
5. **1-015r / 1-014v** *Oberst / Oberster* v souvislosti, kde jde o polního hejtmana (vrchního velitele). Podle závazného
   pravidla je přeloženo „plukovník“. Upozorňuji jen, že čtenář může tápat, zda jde o tutéž osobu jako *Feldoberst*.

## Podezřelá místa přepisu

Nová podezřelá čtení jsem nenašel. Známé tiskové chyby mají poznámky: *bescherung*, *Kencht* (1-015r), *nach … nach*
(1-016r), *Gott Volck* (1-018v), *gestraff* (1-019r), *puncken* (1-020v, 1-024v), *gestehenden*, *Gerichßbůch*,
*vnderhaltund* (1-021r), *gerichs Rath* (1-021v), *Veldoberber*, *Kriegßuerstengigen* (1-022r), *allhei* (1-023r),
*des dʒ*, *nit beschreiben*, *fünfftzehen* × 12 bodů (1-024r), *gesechehen*, *freinen* (1-024v), *füteruug* (1-027r).
- 1-014v *geht gebandt oder gespant* – *geht* = zkrácené *gehegt* (poznámka 2 platí).

## Chyby struktury

Žádné jsem nezjistil.

## Návrhy do glosáře

| id | cs | de | kategorie | pozn |
|---|---|---|---|---|
| `korouhevnik` (nové) nebo doplnit `prapornik` | korouhevník | Fendrich, Fendrichen (u jízdy) | velitele | Podle rozhodnutí autora: u jízdy korouhevník. Nyní všechny tvary vedou na `praporečník` (1-021v). |
| `delo` (pozn. / `bez_odkazu`) | – | Büchsen | zbrane | *Büchse* jednotlivého jezdce či pěšáka = ručnice (1-019v čl. 12). Zvážit samostatný tvar *Büchsen* u `rucnice` nebo upozornění v pozn. |
| `zbroj` (pozn.) | – | Rüstung, rüstung, zurüstung | zbrane | Často jde o „výstroj, příslušenství, pohotovost“, ne o zbroj (1-024v, 1-025v, 1-027r). Tvar *Rüstung* by měl být v `bez_odkazu`, nebo potřebuje samostatné heslo „výstroj“. |
| `tazeni` (pozn.) | – | zug | sluzba | *zug* u Solmse často znamená pochodový šik či pochod (1-026r, 1-026v), ne tažení. |
| `obec` (pozn.) | – | Gemein | jednotky | V biblických citátech (1-018v, Lv 24) jde o obec Izraele, ne o vojenskou obec; neodkazovat. |
| `proviantni-pan` (zvážit) | komisní pán | Commißherrn | zold | Na 1-023r stojí *Commißherrn / Prouiantherrn* vedle sebe jako dva úřady. Zvážit samostatné heslo „komisní pán“ (správce komisu). |
| `antiochos-iv` (nové) | Antiochos IV. Epifanés | Antiocho | osoby | 1-018v (2 Mak 9). Tvar *Antiochus* teď v glosáři vede na Antiocha I., pro toto místo nesprávně. |
| `poplach` (pozn.) | – | Lermen | sluzba | *Lermen vnd auffruhr* = rozruch, rozbroje (1-020v, 1-021r), ne poplach. |
