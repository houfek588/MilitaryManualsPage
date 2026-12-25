# Revize překladu – dávka S (`023v`–`027v`)

- **Kniha:** `knihy/whitehorne-1573` (Peter Whitehorne, *Certaine wayes for the ordering of Souldiours in battelray*, Londýn 1573)
- **Rozsah:** 9 stran (`023v`, `024r`, `024v`, `025r`, `025v`, `026r`, `026v`, `027r`, `027v`)
- **Výsledek validace:**
  - `python -I nastroje/over_strany.py knihy/whitehorne-1573 023v 024r 024v 025r 025v 026r 026v 027r 027v --prisne` → **9 stran, 0 chyb, 0 varování**
  - `python -I nastroje/over_glosar_odkazy.py knihy/whitehorne-1573` → **326 odkazů, 0 nefunkčních**
- **Stav všech 9 stran:** `stav: zkontrolovano`, `overeno_clovekem: false`.

## Souhrn oprav podle druhu

| Druh opravy | Počet | Strany |
|---|---:|---|
| Přepis `de` proti skenu | 0 | všech 9 stran nezávisle ověřeno řádek po řádku proti pruhům PDF (`p/<id>_1..3.jpg`, vybrané detaily i v IIIF) – bez chyb |
| Věcná / terminologická oprava v `cs` | 3 | `024v` (sudy s vyraženými víky), `025v` (`odeber` místo `sejmi` u zazděných kotlů), `026r` (`hmota` místo `podstata` sjednoceno s `024v`–`025v`) |
| Odkaz do glosáře `{…}` | 1 | `025v` (doplněno `{roche Alum}` po doplnění glosáře) |
| Poznámky překladatele | 2 | `023v` (opraven rozsah Biringucciovy předlohy z `23 v – 25 v` na `23 v – 27 v`), `025v` (odstraněna cizojazyčná citace z paměti *it. allume di rocca*) |
| Stylistika v `cs` | 2 | `024r`, `027r` |
| Párování / hranice stran / nadpisy | 0 | ověřeno, beze změn |

## Tabulka stran a významné opravy

| Strana | Hlavní změny a zjištění |
|---|---|
| `023v` | Hranatý nadpis úrovně 1 `[Of Saltpeter and Gunpouder]` / `[Ledek a střelný prach]` i nečíslovaný nadpis kapitoly (shodný s obsahem na `051r`) v pořádku. Přepis `de` včetně `toombes`, `sottill`, ligatur `ee` (`exceeding`, `seeing`, `seene`, `seemeth`, `bee`, `keepe`) a `{Saltpeter}`, `{Gonpoulder}`, `{brimstone}` ověřen bez chyb. **Poznámka 1 opravena:** rozsah převodu z Biringuccia *De la pirotechnia* (kniha X, kap. 1) rozšířen z „na listech 23 v – 25 v“ na „(listy 23 v – 27 v)“ – celá kapitola o ledku pochází z téže předlohy. |
| `024r` | Přepis `de` ověřen řádek po řádku včetně `.xxxj.`, `foũde → founde` (chybějící `in` před `Macedonia`), tiskové chyby `minerable`, vlnovek (`peraduenture`, `stronger`, `commeth`), `þe`/`þt` a ligatur (`booke`, `foorthe`, `needefull`, `too`, `bee`, `good`, `woorke`, `wood`). **Stylistika `cs`:** „lze chutí jazyka ucítit“ → „lze na jazyku pocítit“; „především však musíš opatřit velkou stodolu“ → „především se však musí opatřit velká stodola“ (věrnější trpnému rodu `muste be prouided` a navazujícím pasivům). |
| `024v` | Přepis `de` ověřen řádek po řádku včetně `.50. or .60. or .100,` (čárka za `100`), `cauldernes`, `capacetie`, `twoo pares` (tisková chyba za `partes`), `soo`, `three`, `good`, `clothe` a rozděleného slova přes hranici `thicke-|nes` (přesunuto celé na `025r`). **Věcná oprava `cs`:** „sudy s vyraženými dny“ / „Ve dně každého z těch sudů s vyraženým dnem“ → „sudy s vyraženými víky“ / „sudů s vyraženým víkem“ (odstraňuje protimluv a odpovídá anglickému rozlišení `heads` = horní dno/víko vs. `bottom` = spodní dno). |
| `025r` | Přepis `de` ověřen řádek po řádku včetně počátečního `thickenes`, `rewe`, `see`, `good`, `too`, a věcného omylu tisku `the firste yearthe` (ponecháno věrně v `de` i `cs` „první zemi[^1]“ s výstižnou poznámkou). Návaznost `024v → 025r` (`na píď` \| `tlustou vrstvu země`) plynulá. Beze změn obsahu. |
| `025v` | Přepis `de` ověřen řádek po řádku včetně `.ij.` (dvakrát), `remeedie`, `hoopes`, `good`, `heede`, `seeme`, `three`, `see` a hranice `025v → 026r` (bez děleného slova, plynulá návaznost „opadne, čirá“ \| „a pěkná, azurové barvy“). **Doplněn odkaz do glosáře:** `{roche Alum}` u „skalního kamence“. **Věcná oprava `cs`:** „Potom ji sejmi“ → „Potom ji odeber“ (kotle jsou zazděné v peci, `walled thereon`). **Poznámka 1:** odstraněna cizojazyčná citace z paměti (*it. allume di rocca*), ponechán český výklad k vynechanému mezikroku přípravy louhu z popela a vápna. |
| `026r` | Přepis `de` ověřen řádek po řádku včetně tiskových chyb `wiil`, `reade`, `boyliug`, varianty `caudron`, rozdělení slitého `purgeit` → `purge it`, čísel `.iij. or iiij. daies` a `ij. wayes`, a ligatur `bee`, `sooner`, `seene`, `wood`, `coole`, `seeth`, `seething`, `seeming`, `neede`, `exceeding`. **Sjednocení `cs`:** „podstata ledku {Saltpeter} nezhoustne“ → „hmota ledku {Saltpeter} nezhoustne“ (věcně přesnější i sjednocené s překladem `substaunce` jako „hmota“ na `024v`–`025v`). Překlad *maister vertue of the water* („hlavní síly vody“ s pozn. 1) i *aqua fortis* (pozn. 2) věrný a jasný. |
| `026v` | Přepis `de` ověřen řádek po řádku včetně `boyling too`, `hoole`, `cawldron`, `thē → then`, `soo`, `three`, `doo`, `seethe`, `seething`, nového odstavce `Also saltepeter…` a rozděleného slova přes hranici `saltepe-|ter,` (přesunuto celé na `027r`). Překlad `cs` plynulý a věrný; beze změn obsahu. |
| `027r` | Přepis `de` ověřen řádek po řádku (včetně ověření `thereof` ř. 25 v IIIF `s59.jpg`), potvrzeny tvary `salet`, `powlder`, `vesseell` (tisková chyba), `shalbe`, `ingendred`, `mooste`, `cooles`, `soone`, `looke`, `beeing`, `coole`, `peece`, `good`, `beene`. Překlad `salet` jako „šalíř {salet}[^1]“ s krátkou poznámkou o využití přilby jako tavicí nádoby je přesný; rozlišení `in powlder` („na prášek“, bez `{}`) vs. `make powlder` („k výrobě prachu {powlder}“) a `peece` („kus“, bez `{}`) správné. **Stylistika `cs`:** „byly nalezeny způsoby, jak způsobit, aby rostl“ → „byly nalezeny prostředky, jak docílit, aby rostl“ (`meanes … to cause`). |
| `027v` | Přepis `de` ověřen řádek po řádku včetně `yeelde`, `first`, nadpisu `The maner howe to make all sortes of Gunpouder. Chapter xxiiii.` (`hovve → howe`, bez `¶`), iniciály `Gunpouder`, `fire woorkes`, chybějících teček před `For`, střídání `Harkabuses`/`Harkebuses`, vlnovek `scāt → scant`, `frō → from`, `peeces`, `good`, `three`, `bee`, `see`. Nadpis Kapitoly 24 shodný s obsahem na `051r.yaml`; elipsa u *In Harkabuses…* (`zato [se užívá] u jistých ohňových děl`) i idiom *a quaites caste* („na dohod kotoučem[^2]“) i hranice `027v → 028r` („ode vší“ \| „vlhkosti či mokra“) a všechny glosářové odkazy (`{Saltpeter}`, `{Gunpouder}`, `{Brimstone}`, `{Coales}`, `{great ordinaunce}`, `{peeces}`, `{Bombardier}`, `{Harkabuses}`, `{hande gunnes}`, `{Serpentine pouder}`) v pořádku. Beze změn obsahu. |

## Ověřené tiskové chyby a omyly předlohy (ponechány v `de`)
- `024r`: vypadlá předložka `in` (`founde Macedonia`), tisková chyba `minerable` (za `minerall`) – vysvětleno v pozn. 2.
- `024v`: tisková chyba `twoo pares` (za `twoo partes`) – vysvětleno v pozn. 1.
- `025r`: omyl předlohy `the firste yearthe` (místo `firste water` / it. předloha „první voda“) – ponecháno v `de` i `cs` a vysvětleno v pozn. 1.
- `026r`: tiskové chyby `wiil` (za `will`), `reade` (za `readie`), `boyliug` (obrácené *n* za `boyling`); slité `purgeit` rozděleno na `purge it`.
- `027r`: tisková chyba `vesseell` (za `vessell`).
- `027v`: chybějící interpunkce před velkým `For` (dvakrát); číslování `Chapter xxiiii.` navazující po nečíslované kapitole o ledku (vysvětleno v pozn. 1).

## Sporná místa k rozhodnutí člověkem
1. **`024r` pozn. 1 – konkrétní číslo kapitoly Plinia:** Poznámka uvádí odkaz „Plinius Starší o něm pojednává v *Naturalis historia* XXXI, 46.“ (z obecné znalosti; ve starším kapitolovém dělení je *nitrum* skutečně XXXI, 46 = §§ 106–122, zatímco Whitehorne sám uvádí jen knihu XXXI). Ponecháno jako správné; uvádím k vědomí, že konkrétní číslo kapitoly pochází z obecné znalosti.
2. **`023v` pozn. 1 – odkaz na Biringuccia:** Převod z Biringuccia *De la pirotechnia*, kniha X, kap. 1 (Benátky 1540) pochází z obecné znalosti (předloha není v edici); u všech technických detailů (čtyři živly, *acqua maestra*, *celata*/šalíř, tři vody) však spolehlivě odpovídá.
3. **`027v` – `In Harkabuses, and hande gunnes, is not occupied common pouder, but aboute certayne fire woorkes`:** Přeloženo „V arkebuzách {Harkabuses} a ručnicích {hande gunnes} se běžný prach nepoužívá, zato [se užívá] u jistých ohňových děl“. Doplněk `[se užívá]` v hranatých závorkách dobře zachycuje anglickou elipsu (podmětem zůstává běžný prach); alternativně by šlo chápat elipsu volněji („nýbrž [jiný druh], a [jiný] u jistých ohňových děl“), ale anglická skladba mluví jednoznačně pro zvolený překlad.

## Návrhy do glosáře
- Všechny odkazy `{…}` v dávce S (`023v`–`027v`) jsou již v glosáři pokryty (0 nefunkčních odkazů).
- Žádné nové heslo není v této dávce nezbytné (pokud by se napříč pozdějšími dávkami F1–F3 sjednocovala terminologie ohňových děl, lze zvážit heslo `ohnove-dilo` s tvarem `fire woorkes` z `027v`).
- **Osoby a místa pro rejstřík:** Plinius (`Plinie`, `024r`), Itálie (`Italye`, `023v`), Makedonie (`Macedonia`, `024r`).
