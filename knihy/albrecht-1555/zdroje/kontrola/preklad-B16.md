# Zpráva k dávce B16 – albrecht-1555: obrazce přeskupování šiků (fol. 171 r – 180 v)

Strany: 171r–180v (20 stran, skeny 343–362). Všechny mají stav `prelozeno` a `overeno_clovekem: false`.
Kontrola `over_strany.py … --prisne` hlásí 0 chyb a 0 varování. Na stranách dávky nezůstal žádný nefunkční odkaz `{…}` (`over_glosar_odkazy.py`).
Nové výřezy jsou v `obrazky/`: obrazec-354, -355, -356, -357, -358, -359.jpg (šířka do 1000 px, JPEG 82).

## Obsah
- **171r** – nadpis oddílu (úroveň 1, v rukopisu ve tvaru obráceného trojúhelníku): „Volgen die figuren dardurch alle andere geuierte ordnung vnd hauffen … verordnet …“. Obrazce ukazují, jak lze šik zdvojit, zmenšit, protáhnout, převést do kruhu, půlkruhu, trojúhelníku nebo kosočtverce či udělat dutý. Základem je vždy červeně vyznačený čtverec. Následuje **první obrazec**: šest do sebe vepsaných čtverců pro 3000, 6000, 12000 a 24000 mužů.
- **171v** – pokračování: pátý čtverec (48000, červený = základní čtverec všech obrazců) a šestý (96000, „kvůli poměru“). **172r** je samotný nákres.
- **172v** – **druhý obrazec**: pět dutých čtverhranných houfů vyňatých jeden z druhého (24000 + 12000 + 6000 + 3000 + 3000 = 48000), „jediný houf lancknechtů“. Výhodou je skrytá doprava děl uvnitř houfů. **173r** je nákres.
- **173v** – **třetí obrazec**: pět kruhových houfů, klamání nepřátelských zvědů. **174r** je nákres.
- **174v** – **čtvrtý obrazec**: pět půlkruhů. Změny tvaru se dělají podle místa, protitahu nepřítele a podle toho, kolik lidu chce velitel ukázat. **175r** je nákres.
- **175v** – **pátý obrazec**: z pochodového šiku tří houfů (vpředu i vzadu 2 řady střelců z hákovnic) do čtverce (A na A, B na B). **176r** je nákres.
- **176v** – **šestý obrazec** („Die Sechste figur“ – bez „Volget“): pochodový šik ze dvou částí do čtverce. Text a nákres jsou na jedné straně.
- **177r** – **sedmý**: ze čtverce široký šik 2 : 1 (A, B). **177v** – **osmý**: ze čtverce trojúhelník (A, B).
- **178r** – **devátý**: čtverec na roh a dva malé čtverce (A–D). **178v** – **desátý**: čtverec na roh se čtyřmi překlopenými trojúhelníky (A–D). **179r** – **jedenáctý**: „korunový“ tvar se třemi hroty (A–D). Na všech je text i nákres.
- **179v–180v** – závěrečný výklad („Solcher vorgesetzter figuren …“, nadpis úrovně 2, viz níže). Červený čtverec (48000) je jen příklad, lze vzít libovolný počet. Kdo rozumí geometrii, najde další změny. Výhoda přeskupování (Římané, Alexandr, Hannibal, Skanderbeg). Příklad dutého houfu z 12000 mužů podle tabulky. Totéž lze u jízdy („Jgel“ = ježek). Kulatý dutý houf.

## Rozhodnutí o členění
- **Nadpisy úrovně 2 („Volget die N figur“)**: kaligrafický nadpis v rukopisu plynule přechází do věty („Volget die erste figur in welcher …“, „Volget die sibende figur / Jn welcher …“). Nadpis obsahuje jen kaligrafickou část. Odstavec začíná pokračováním věty (171r: „in welcher …“ → „v němž …“).
- **179v „Solcher vorgesetzter figuren“**: jen tato slova jsou psána velkou frakturou, věta pokračuje kurzívou („werden noch on zal vil zumachen …“). Udělal jsem z nich nadpis úrovně 2 („Takových obrazců, jako jsou výše uvedené,“) a odstavec „lze udělat ještě nesčetně mnoho …“. **Upozornění k zadání**: tato pasáž je na **179v** (sken 360), ne na 180r.
- **Strany jen s nákresem** (172r, 173r, 174r, 175r, 176r): blok `obrazek` se souborem `sken-NNNN.jpg`.
- **Text a nákres na jedné straně** (176v–179r): blok `obrazek` s výřezem `obrazec-<sken>.jpg`.
- **Ukončovací tah** na konci odstavců (podobný „ꝛc“) nepřepisuji. Uprostřed věty ho přepisuji jako „etc.“: 174v „dritten etc. vierungen“, 179v „schlachtordnungen etc.“.
- 175v: řádek „Vnd helt geradt souil innen …“ začíná zdobným tahem na okraji, proto je to samostatný odstavec. 180r: „Dem thue ich also / ich gehe in die taffel …“ ponechávám uvnitř odstavce (bez odsazení).

## Ověřené výpočty
- Čtverce 1. obrazce: 3000 → 6000 → 12000 → 24000 → 48000 → 96000. Každý čtverec je opsán předchozímu otočenému o 45°, takže má dvojnásobnou plochu (sedí s nákresem 172r). Formulace „gleich noch so gross … als die vorgemelten alle bede / drey / vier / funffe“ ale doslova neplatí (3000 + 6000 = 9000 ≠ 12000; 3000 + 6000 + 12000 + 24000 = 45000 ≠ 48000). Vysvětleno poznámkou na 171r a 171v.
- 48000 mužů podle tabulky ([[072v]]: 48384 = 336 × 144): strana 1008 stop = 72 prutů = **7 provazů 2 pruty** (3 stopy v řadě, 7 stop do hloubky, 1 prut = 14 stop, 1 provaz = 10 prutů). Je to poznámka na 171v.
- 2. obrazec: 24000 + 12000 + 6000 + 3000 + 3000 = 48000 ✓. Stejné rozdělení platí pro kruhy (3.) a půlkruhy (4.).
- 7. obrazec: čtverec s → obdélník 2s × s/2 ✓. 8.: trojúhelník o základně 2s a výšce s ✓. 9.: ½ + ¼ + ¼ ✓.
- **180r – dutý houf z 12000**: 6000 = řádek tabulky 6069 = 119 × 51 ✓ (071v). 12000 = 12096 = 168 × 72. Vzadu zůstane 72 − 51 = **21 řad ✓**. Na bocích ale vychází (168 − 119) : 2 = **24½**, ne „22 glidt“ z rukopisu. **Nesoulad** je v textu ponechán a vysvětlen poznámkou. Čtení „22“ je ve výřezu zřetelné. Zbytek je 12096 − 6069 = 6027 ≈ 6000 ✓.
- Čísla 3000, 6000, 12000, 24000, 48000, 96000, 119, 51, 22, 21, 12000, 6000 jsem ověřil dvakrát ve výřezech ×2.

## Nejistá čtení a sporná místa
| strana | originál | čtení / překlad | proč |
|---|---|---|---|
| 171r | „ein rautten“ | kosočtverec | dělení „raut-|ten“ |
| 171r | „in allerley furm“ | tvarů | „furm“ (= Form), u/o nejisté |
| 171r | „als die vorgemelten alle bede“ | oba předešlé | čte se jako „vorgemelthallebede“, slitý zápis |
| 172v | „als in der ersten der raume platz“ | volné prostranství | raum = prázdný, volný |
| 172v | „vnd sich durch geschicklichkeit der kriegsleut wissen sich … voneinander zuthun“ | „se dovedou … rozestoupit“ | zdvojené „sich“ ponecháno podle rukopisu |
| 172v | „gantz verborgen in einem itzlichen hauffen kan fort bringen“ | děla skrytě uvnitř houfu | výklad (děla v dutém vnitřku) je v poznámce s „patrně“ |
| 173v | „dem feindt abzusigen“ | nad nepřítelem zvítězit | absiegen |
| 175v | „wil man sie auff den seitten auch haben / mag man die hindern hinfur lassen ziehen“ | „může nechat zadní vytáhnout dopředu“ | smysl nejistý, poznámka |
| 179r | „Es werden von forn zu zwo spitzen heraus genummen“ | „zepředu se vyjmou dva hroty“ | „zu“ nejasné, poznámka podle nákresu |
| 179r | písmena v nákresu: pravý klín „D | C“, vpravo „C“ nahoře, „D“ dole | přepsáno podle nákresu | D je zčásti rozmazané |
| 179v | „wolgeübte kriegsleuth“ | dobře vycvičené | w/v na začátku slova nejisté |
| 179v | „geometri ein wenig verstet“ | rozumí | slovo rozdělené „ver-|stet“ |
| 180r | „in ab brechung vnd irmachung der feindt“ | škození a mýlení nepřítele | Abbruch, Irremachung, poznámka |
| 180r | „man mags auch an als gefar heraus lassen ziehen“ | zhruba, bez přesného počítání | „ohne alle Gefährde“, poznámka |
| 180r | „22 glidt“ | 22 řad (zástupů) | výpočet dává 24½, viz výše |

## Terminologická rozhodnutí
- **hauffen** → houf, bez `{}` (glosář má Hauffen pod „šik“; stejně jako B09). Výjimka je „ein hauff landtsknecht“ → „houf lancknechtů {landtsknecht}“.
- **vierung** → čtverec, **quadrat / quadraten / quatrat** → kvadrát; `{quadrat}` a `{quatrat}` (glosář: čtverec ← Quadrat, Quatrat), „quadraten“ bez `{}` (viz návrhy). Ve dvojici „vierung oder quadrat“ = „čtverec neboli kvadrát“. **geuierter platz** → čtverhranné prostranství, **geuierte ordnung** → čtverhranný šik {ordnung}.
- **vberlengt / vberbreit** → protáhnout do délky / do šířky, **vberbreitte ordnung** → široký šik.
- **rundung** → kruh, **halbe zirckel** → půlkruh, **zirckel** → kruh (ne „kružidlo“ z glosáře, proto bez `{}`). **driangel** → trojúhelník {driangel}.
- **hackenschützen / hacken schützen** → střelci z hákovnic. **glidt / glider** → řada (na 180r u boků ve smyslu zástupu, je to v poznámce).
- **gewaltige geschütz** → těžká děla, **grosse geschütz** → velká děla. **kundtschaffter** → zvěd. **kundtschafft** → vyzvídání / zprávy, bez `{}` (glosář: svědectví).
- **Jgel** → ježek, bez `{}` (glosář zná jen Igel/Izel/Ygel).
- **Sel/Seil** → provaz (podle zadání), jen v poznámce na 171v. V textu dávky tato míra nepadá. Pozor: v B04 je provazec, v B09 sel – je třeba sjednotit.
- **feldtherr** → vojevůdce, **oberster** → plukovník, **kriegsleut** → válečníci, **kriegsverstendiger** → znalec války (bez `{}`).

## Návrhy do glosáře (glosář jsem neupravoval)
| heslo | nový tvar | kategorie / pozn. |
|---|---|---|
| ježek | Jgel | šik; 180v, kruhová obrana proti přepadení |
| šik | geuierte ordnung, geuierten ordnung, geuierter hauff | 171r, 177r, 177v, 180r |
| střelec z hákovnice | hackenschützen (malé h), hacken schützen | 175v, 176v (asi funguje už přes normalizaci) |
| čtverec | quadraten | ⚠ „Quadraten“ je teď u hesla kvadrant (měřicí přístroj), ale v tomto rukopisu znamená čtverce (172v, 178r–179v). Odkaz by vedl na špatné heslo, proto tam `{}` není. Navrhuji pro albrecht knižní výjimku. |
| (nové) čtverec / vierung | vierung, vierungen | geometrie šiku, čtverec (geuierter platz) |
| (nové) znalec války | kriegsverstendiger, kriegsverstendigen | osoba |
| (nové) kruh (šik) | rundung, zirckel | pro tuto knihu: zirckel = kruh, ne kružidlo |
| (nové) provaz | Sel, Seel, Seil | míra; 1 provaz = 10 prutů = 140 stop (sjednotit s B04/B05/B09) |

## Osoby a místa pro rejstřík
- Římané („Römer“) – 179v
- Alexandr Veliký („der gross Alexander“) – 179v
- Hannibal – 179v
- Skanderbeg, Jiří Kastriota („Scanderbeck“) – 179v

## Hranice dávky
- Před dávkou je 169v (dvojstrana 169 v – 170 r, poslední malovaný šik, zatím `chybi_original`). 171r začíná novým oddílem, nic nepokračuje.
- Uvnitř dávky přechází věta z 179v na 180r: „… Jre grosse | sig nirgent anderst …“. Česky: „dosáhli svých velkých | vítězství …“. 180r má `pokracovani: true`. Na ostatních hranicích stran věta nepokračuje. 171r → 171v je nový odstavec („Auff der funfften vierung“).
- Za dávkou: 180v končí „… vorgemelte figuren gnugsam erklert“. 181r (B17) začíná novým oddílem o vozových hradbách (podle rejstříku „10 figuren zu den wagenburgen“).
- Vady skenu: žádné. Všechny listy 171–180 jsou souvislé, chybějící ani zdvojené snímky nejsou.
