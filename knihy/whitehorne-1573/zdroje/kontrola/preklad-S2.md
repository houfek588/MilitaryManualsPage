# Zpráva o překladu – dávka S2 (026r, 026v, 027r, 027v)

**Stav: přeloženo (`stav: prelozeno`, `overeno_clovekem: false`).**
Všechny čtyři strany byly přepsány ze snímků PDF (`p/<id>_1..3.jpg`) a sporná či méně zřetelná místa byla ověřena proti snímkům IIIF (`s57.jpg`–`s60.jpg` v `<SCR>/tmp/S2/`).

## Rozsah a hranice stran
- `026r` (list 26 r, sken 57): pokračování kapitoly o výrobě a čištění ledku (vaření, krystalizace, omývání, úvod ke dvěma způsobům čištění – vodou a ohněm). Hranice `025v` → `026r` bez děleného slova (`bothe clere` / `and faire`); plynulá návaznost českého překladu byla ověřena proti přeložené `025v.yaml` („opadne, čirá“ → „a pěkná, azurové barvy“).
- `026v` (list 26 v, sken 58): čištění ledku vodou (přidávání silného louhu, filtrace přes písek a plátno, opakované vaření a tuhnutí) a začátek nového odstavce o čištění ledku ohněm.
  - **Dělené slovo přes hranici `026v` → `027r`:** tisk dělí `saltepe-` (kustoda `ter,`) / `ter,`. Podle pravidel bylo celé slovo `saltepeter,` zařazeno na `027r` a `026v` končí slovy `the fatnes of` / `aby se odstranila mastnota`.
- `027r` (list 27 r, sken 59): čištění ledku ohněm v šalíři či jiné kovové nádobě se sírou, dále pěstování ledku poléváním půdy ledkovou vodou a znovuvyužití použité ledkové hlíny po uložení pod střechou.
- `027v` (list 27 v, sken 60): závěr kapitoly o ledku (6 řádků), následovaný nadpisem **Kapitola 24** (`uroven: 2`, `The maner howe to make all sortes of Gunpouder. Chapter xxiiii.`) a úvodem o třech složkách střelného prachu, rozdílech mezi druhy prachu pro děla, arkebuzy, ručnice a ohňová díla a o třech podmínkách dobrého prachu.
  - **Číslování kapitoly:** předchozí kapitola o ledku (od `023v`) číslo v tisku nemá; tato kapitola má v tisku `Chapter xxiiii.` (vysvětleno poznámkou `[^1]` na `027v`). Český název nadpisu je sjednocen s obsahem na `051r.yaml` („Kapitola 24. Jak vyrábět všechny druhy střelného prachu“).
  - **Hranice `027v` → `028r`:** tisk končí celým slovem `all` (kustoda `humi-`), na `028r` následuje `humiditie or moistenesse,`. Návaznost českého překladu na již přeloženou stranu `028r.yaml` byla ověřena („ode vší“ → „vlhkosti či mokra“).

## Ověřená čtení a chyby tisku originálu
Všechna níže uvedená místa byla potvrzena výřezy z IIIF skenů (`s57`–`s60`) a ponechána v `de` v podobě tisku:
- `026r`:
  - `caudron` (ř. 7) – dobová varianta bez *l* (jinde v tisku `cauldron`, na `026v` též `cawldron`).
  - `wiil` (ř. 7) – tisková chyba za *will*.
  - `reade` (ř. 9) – tisková chyba za *readie*.
  - `.iij. or iiij. daies` (ř. 12–13) – v IIIF jasně tři tahy (`iij.`), tj. 3 nebo 4 dny (odpovídá `three or fower dayes` na `026v`; srovnáno se dvěma tahy `ij. wayes` na ř. 32).
  - `boyliug` (ř. 21) – obrácená litera *n* (tisková chyba za *boyling*).
  - `purgeit` (ř. 21) – slito v sazbě, v `de` odděleno mezerou (`purge it`).
  - `therof` (ř. 24) vs. `thereof` (ř. 19) – odlišný pravopis tisku zachován.
- `026v`:
  - `in boyling too haue` (ř. 7) – v PDF kompresi působí `boyling` neostře, v IIIF jasně `boyling` a ligatura `tꝏ` (`too`).
  - `thē` (ř. 31) – vlnovka rozepsána jako `then`.
- `027r`:
  - `soo` (ř. 6), `mooste` (ř. 14) – ligatura `ꝏ` přepsána jako `oo`.
  - `powlder` (ř. 15, 26) – zřetelně s *l* (ověřeno v IIIF).
  - `vesseell` (ř. 22) – tisková chyba (zdvojené *e*, jinde `vessell`).
  - `shalbe` (ř. 23, 25; též `027v` ř. 3) – sjednoceno tak, jak je v tisku bez mezery.
- `027v`:
  - `hovve` v nadpisu – `vv` převedeno na `w` (`howe`), vypuštěn paragrafový znak `¶`.
  - Iniciála `G` + `Vnpouder` spojena jako `Gunpouder`.
  - `fire woorkes` (ř. 14 třetího bloku) – v IIIF jasná ligatura `wꝏrkes`.
  - `occupye it For that` a `accordingly For that` – v tisku chybí tečka před velkým `For` (ponecháno v `de`).
  - `Harkabuses` (ř. 12) vs. `Harkebuses` (ř. 17) – pravopisné střídání tisku zachováno.
  - `scāt`, `frō` (ř. 17–18) – vlnovky rozepsány jako `scant`, `from`.

## Sporná místa a překladatelská rozhodnutí
1. `026r`: *the whiche water being tasted, and seene to bee brought to suche passe* → „Když tuto vodu vyzkoušíš a poznáš, že dospěla do takového stavu“ – v raně novověké angličtině (a v italské předloze *assaggiare*) znamená *taste* jak ochutnání, tak obecně vyzkoušení (zkoušku kapkou či chutí); zvoleno neutrální „vyzkoušíš“.
2. `026r`: *maister vertue of the water* → „hlavní síly vody“ s poznámkou `[^1]` upozorňující na kalk z italského *acqua maestra* (silný louh z popela, vápna a kamence z konce `025v`).
3. `026r`: *aqua fortis* → ponecháno kurzívou `*aqua fortis*` s krátkou historickou poznámkou `[^2]` (dobová lučavka k rozlučování kovů).
4. `027r`: *take a salet, or some other yron or brasen vessell* → „vezmi šalíř {salet}[^1] nebo nějakou jinou železnou či mosaznou nádobu“ – *salet* (šalíř, otevřená železná přilba; v Biringucciovi *celata*) zde slouží jako kovová tavicí nádoba, což stručně vysvětluje poznámka `[^1]`.
5. `027v`: *In Harkabuses, and hande gunnes, is not occupied common pouder, but aboute certayne fire woorkes* → „V arkebuzách {Harkabuses} a ručnicích {hande gunnes} se běžný prach nepoužívá, zato [se užívá] u jistých ohňových děl“ – věta je v originále eliptická (doslovný překlad z italštiny: běžný dělový prach se neužívá v ručních zbraních, ale používá se v některých ohňových dílech); vloženo `[se užívá]`, aby neunikl podmět („běžný prach“).
6. `027v`: *driue their pellettes a quaites caste from their mouthes* → „vyhnat jejich kule na dohod kotoučem[^2] od ústí“ – dobové přirovnání (hra *quoits*, hod plochým kotoučem/kroužkem) vysvětleno v poznámce `[^2]`.

## Návrhy na doplnění glosáře
Glosář nebyl upravován. Všechny nefunkční odkazy z dávky S2 hlášené `over_glosar_odkazy.py` odpovídají navrženým tvarům/heslům níže:

**Doplnění anglických tvarů k existujícím heslům (`glosar/jazyky/en.yaml`):**
- `id: ledek` (`cs: ledek`) → doplnit tvary: `Saltepeter` (pokryje `Saltepeter` na `026v` a `saltepeter` na `027r` i další strany knihy)
- `id: kamenec` (`cs: kamenec`) → doplnit tvary: `allome` (`026r`; heslo už existuje v `glosar/zaklad.yaml`, chybí anglický tvar)
- `id: prach` (`cs: střelný prach`) → doplnit tvary: `powlder` (`027r`), případně `pouders` (`027v`)
- `id: drevene-uhli` (`cs: dřevěné uhlí`) → doplnit tvary: `Coales` (`027v`; `cooles` na `027r` již normalizátor spároval s `Coles`)
- `id: delostrelec` (`cs: dělostřelec`) → doplnit tvary: `Bombardier` (`027v`)
- `id: rucnice` (`cs: ručnice`) → doplnit tvary: `hande gunnes`, `hande gunne` (`027v`; heslo už existuje v `glosar/zaklad.yaml`, chybí anglické tvary)
- `id: arkebuza` (`cs: arkebuza`) → doplnit tvar: `Harkebuses` (`027v`, v textu až druhý výskyt, proto bez `{}`)

**Návrh nového hesla (`glosar/zaklad.yaml` nebo `knihy/whitehorne-1573/glosar.yaml`, obdobně k existujícímu `zrneny-prach`):**
- `id: serpentinovy-prach`, `cs: serpentinový prach`, `tvary: [Serpentine pouder, sarpentine pouder]`, `pozn`: Jemně utlučený nezrněný (moučkový) střelný prach, slabší než prach zrněný (`027v`, `031r`).

## Validace
- `python -I nastroje/over_strany.py knihy/whitehorne-1573 026r 026v 027r 027v --prisne` → **4 strany, 0 chyb, 0 varování**.
- `python -I nastroje/over_glosar_odkazy.py knihy/whitehorne-1573` → v dávce S2 pouze navržené chybějící tvary/heslo: `{allome}` (`026r`), `{Saltepeter}` (`026v`), `{saltepeter}` a `{powlder}` (`027r`), `{Coales}`, `{Bombardier}`, `{hande gunnes}` a `{Serpentine pouder}` (`027v`).
