# Dávka G1 (028r–030v): přepis a překlad dokončen

Přeloženo všech 6 přidělených stran (`028r`, `028v`, `029r`, `029v`, `030r`, `030v`, skeny 61–66; pokračování a závěr kapitoly 24 o výrobě střelného prachu). U všech nastaveno `stav: prelozeno`, `overeno_clovekem: false`.

## Kontrola návazností a okrajů
- **027v → 028r:** Na `027v` je na posledním řádku `…from all` a kustoda `humi-`; slovo `humiditie` stojí celé na 1. řádku `028r` (`pokracovani: true`). Česká návaznost s přeloženým `027v.yaml` („…vysušen ode vší“ → „vlhkosti či mokra;“) je plynulá.
- **030v → 031r:** Závěrečný odstavec kapitoly 24 na `030v` končí zužujícím se závěrem a ozdobným typografickým vlysem (nevyřezává se) a plynule uvádí tabulku 23 receptur na `031r`–`032v`.
- **Marginálie:** Zkontrolovány okraje všech šesti stran. Marginálie se nachází **pouze na `028v`** (vlevo vedle 3. odstavce): *Hovve too make coole vvhere vvith gunpoulder is made.* → přepsána a přeložena jako poznámka č. 3 na `028v` (*Howe too make coole where with gunpoulder is made.* – Jak vyrábět uhlí, z něhož se dělá střelný prach.). Na `029v` ani na ostatních stranách dávky G1 žádné další marginálie nejsou (údaj „Marginálie (029v)“ v `ZADANI_AGENTUM.md` patřil ve skutečnosti na `028v`).
- **Ověření skenů:** Přepis pořízen z 250 DPI pruhů z PDF (`p/<id>_1..3.jpg` a zvětšených výřezů z `s/<id>.jpg`). IIIF endpoint `iiif.archive.org` v době práce vracel HTTP 502 Bad Gateway.

## Nejistá čtení
- **029r, blok 2, ř. 34–35 (`botomes`):** Na konci ř. 34 (`…there be some haue the bo-`) překrývá konec slova hnědá skvrna/dírka v papíru; na dalším řádku následuje `tomes of brasse.` Podle dostupného místa na řádku šlo o `bo- / tomes` (`botomes`) nebo `bot- / tomes` (`bottomes`). Přepsáno `botomes`.

## Tiskové chyby originálu (ponechány v `de`)
- **028r, blok 2:** `common ponder` (obrácené `u` za `pouder`), `as I baue saide` (`b` místo `h` za `haue`).
- **028r, blok 3:** `hande, Gunne pouder` (sazečská čárka mezi `hande` a `Gunne`).
- **028v, blok 1:** `I haue vsed comun water, & therefore I am able to saye whiche of those thinges is beste` – podle smyslu následující věty i podle italské předlohy (V. Biringuccio, *De la Pirotechnia*, kniha X, kap. 2: „non vi saprei dire“) v tisku patrně vypadlo slovo `not`. Přeloženo věrně podle tisku a vysvětleno v poznámce č. 1.
- **029v, blok 1:** `deeuise` (s ligaturou `ee` za `deuise`).
- **029v, blok 2:** `dissoule` (přesmyčka za `dissolue`).
- **030r, blok 1:** `your muste drye it well` (tisková chyba za `you muste`).
- **030v, blok 1:** `sundrie men,` (čárka místo tečky na samém konci kapitoly).

## Sporná místa a nejistá fakta
- **028v, blok 2:** EN `some of kerses:` → CS `a někteří řeřichu[^2]`. Slovo *kerses* označuje v angličtině 16. století obvykle řeřichu (*cresses*), přesné botanické ztotožnění je však v kontextu dřevin a rostlin bohatých na dřeň nejisté (mohlo jít i o zkomoleninu pro duté lodyhy *kexes* či o volný převod položky z italské předlohy Biringucciho). Přiznáno v poznámce č. 2.
- **028v, blok 1:** EN `I am able to saye` → CS `dokážu říci[^1]` (ponecháno podle anglického tisku s vysvětlující poznámkou o pravděpodobném vypadnutí `not`, viz výše).
- **030v, blok 1:** EN `the brimstone being first put in by a litle, and a litle` → CS `přičemž síra se nejprve přidává po troškách`. Přeloženo věrně podle anglického znění Whitehorna (v Biringucciho předloze se rtuť přidávala postupně do roztavené síry).

## Návrhy doplnění tvarů do glosáře
Všechny nefunkční odkazy z dávky G1 zjištěné skriptem `over_glosar_odkazy.py` se týkají dosud nezapsaných pravopisných variant existujících hesel:
- `id: arkebuza` (`cs: arkebuza`): doplnit tvar `Harkebuse` (028r)
- `id: drevene-uhli` (`cs: dřevěné uhlí`): doplnit tvary `coole` (028v), `cole` (029r) (případně i `cooles`, `coales`, `coale`)
- `id: ledek` (`cs: ledek`): doplnit tvar `Saltepeter` (029v, 030r – vyskytuje se i na dalších stranách knihy)
- (Volitelně k existujícímu heslu pro střelný prach: tvary `gunpoulder`, `poulder` na 028v, 029v.)

## Validace
- `python -I nastroje/over_strany.py knihy/whitehorne-1573 028r 028v 029r 029v 030r 030v --prisne`: **6 stran, 0 chyb, 0 varování**.
- `python -I nastroje/over_glosar_odkazy.py knihy/whitehorne-1573`: v dávce G1 pouze výše navržené pravopisné varianty (`{Harkebuse}`, `{coole}`, `{cole}`, `{Saltepeter}`).
