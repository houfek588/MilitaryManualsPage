# Zpráva revizora – dávka F1 (`whitehorne-1573`)

**Rozsah:** 6 stran (`040r`, `040v`, `041r`, `041v`, `042r`, `042v`; listy 40 r – 42 v, skeny 85–90).  
**Stav po revizi:** `stav: zkontrolovano`, `overeno_clovekem: false`.  
**Validace:**
- `python -I nastroje/over_strany.py knihy/whitehorne-1573 040r 040v 041r 041v 042r 042v --prisne`: **6 stran, 0 chyb, 0 varování**.
- `python -I nastroje/over_glosar_odkazy.py knihy/whitehorne-1573`: **OK (337 odkazů, 0 nefunkčních)**.

---

## Počty oprav podle druhu
- **Přepis originálu (`de` × sken):** 1 oprava (`041v`: `incountring` → `incountering`).
- **Věrnost a stylistika (`cs`):** 4 úpravy (`040r`, `040v`, `042r` 2×).
- **Terminologie a odkazy `{…}` do glosáře:** 16 doplnění/zpřesnění prvního výskytu na straně (`040r` 1×, `040v` 3×, `041r` 1×, `041v` 1×, `042r` 5×, `042v` 5×).
- **Poznámky pod čarou:** 2 odstraněné duplicitní poznámky k heslu `kamenný olej` (vysvětleno přímo v `pozn` glosáře; `042r`, `042v`), 1 sjednocení zápisu `*aqua vitæ*` (`040r`).
- **Obrázky a popisy:** 0 oprav (oba výřezy `obrazec-040r.jpg` i `obrazec-042v.jpg` zkontrolovány – rámečky úplné, bez ořezu, velikost pod 500 kB, `popis` přesně odpovídá vyobrazení včetně počtu sedmi obručí na spodní troubě a pěti kroužků vpravo dole na `040r`).
- **Hranatý nadpis úrovně 1 na `040r`:** ponechán beze změny.

---

## Přehled stran a důležité opravy

| Strana | Změny |
|---|---|
| `040r` | Doplněno `{aqua vitæ}` (první výskyt na straně); zpřesněna věta podle EN podmětu a předmětu (*the whiche … with your common matche may kindle the fyre*): „Ten můžeš … zapálit svým obyčejným doutnákem.“ → „Ten pak pomocí tvého obyčejného doutnáku snadno a rychle zapálí oheň, až se dostaneš tváří v tvář nepříteli.“; v pozn. 1 sjednoceno `*aqua vitæ*`. |
| `040v` | `{pouder}` u serpentinového prachu opraveno na `{serpentine pouder}`; doplněno `{turpentine}` a `{pouder}` (u „dobrého prachu“); zpřesněno „aby se láhev před vržením nejprve dobře rozhořela, zvláště hází-li se shora“ → „aby se nejprve dobře rozhořely, než budou vrženy, zvláště házejí-li se shora“ (odkazuje na „láhve nebo hrnce“, ne jen na láhev). |
| `041r` | `{pouder}` u serpentinového prachu opraveno na `{serpentine pouder}`. |
| `041v` | **Oprava `de`:** `incountring` → `incountering` (ř. 14, ověřeno v PDF pruhu `041v_2.jpg` i IIIF skenu `check_88.jpg`); doplněno `{serpentine pouder}`. |
| `042r` | Doplněno `{poulder}`, `{oyle of stones}`, `{saltepeter}`, `{aqua vitæ}`, `{turpentine}` a opraveno `{pouder}` → `{serpentine pouder}`; věcné zpřesnění `will sone kendell`: „snadno vzplane“ → „rychle vzplane“; zpřesnění `littel balles thereof maye be tyed`: „lze z ní udělat malé kuličky a přivázat je“ → „lze malé kuličky z této směsi přivázat“; odstraněna duplicitní poznámka k `oyle of stones` (vysvětleno v glosáři) a přečíslovány poznámky 1–2. |
| `042v` | Opraveno `{pouder}` → `{serpentine pouder}`, doplněno `{Saltepeter}`, `{Camphere}`, `{turpentine}`, `{oyle of stones}`, `{Aqua vitæ}`; odstraněna duplicitní poznámka k `oyle of stones` a přečíslovány poznámky 1–3. |

---

## Nezávislé ověření přepisu, hranic stran a tiskových chyb
Všech 6 stran bylo přečteno řádek po řádku proti 250 DPI pruhům (`p/<id>_1..3.jpg`) a sporná místa proti IIIF snímkům (`check_85.jpg`, `check_88.jpg`, `check_89.jpg`).

- **Hranice stran (ověřeno proti sousedním skenům):**
  - `039v` → `040r`: `mix-|ture` přesunuto celé jako `mixture` na začátek `040r` (ověřeno na `039v_3.jpg`).
  - `041v` → `042r`: `there-|of:` přesunuto celé jako `thereof:` na začátek `042r`.
  - `042v` → `043r`: `042v` končí `bod-` (kustoda `kin,`), ale `043r` v tisku začíná rovnou celým slovem `bodkin,` (chyba sazeče na přelomu listu, ověřeno na `043r_1.jpg`). Ukončení `042v` slovy `then a` bez `bod-` a plynulé navázání na `043r` (`šídlo, a do každého otvoru…`) je správné.
- **Ověřené tiskové odchylky a čtení (ponechány v `de`):**
  - `040r`: `lightyly` (ř. 2, IIIF potvrzuje `y-l-y`), `good` (ř. 4, IIIF potvrzuje koncové `d`), `common` (ř. 10, IIIF potvrzuje `o`).
  - `040v`: `caudron` (bez `l`), chybné číslo kapitoly **`Cap. xxix.`** (správně 31; ponecháno v `de` i `cs` a vysvětleno v poznámce `[^1]`).
  - `041r`: `dissorder`, `puting`, `poulder` (vedle `pouder`).
  - `041v`: **`Cap. xxxiii:`** (dvojtečka potvrzena v IIIF), `prengnant`, zdvojené `quicke quicklye:`, `prooue` a `smooke` (s ligaturou `ꝏ`).
  - `042r`: dvakrát **`ponder`** (ř. 13 a 17 – v sazbě obrácená litera `u` jako `n`, potvrzeno v IIIF), **`theyr`** (ř. 22, potvrzeno v IIIF), středník `brimstone;` (ř. 11), slitě `wilbe` (ř. 24).
  - `042v`: mezera uvnitř děleného slova `tu r-|pentine` (spojeno jako `turpentine`).
- **Sjednocení názvů kapitol s obsahem (`051r.yaml`):** názvy kapitol 30, 29 [31], 32, 33 a 34 přesně odpovídají znění v obsahu na `051r`.

---

## Sporná místa k rozhodnutí člověkem
1. **`042v` – podíl kamenného a lněného oleje**
   - **EN:** `half a part of oyle of stones , and oyle of linte seede , as muche of the one as of the other`
   - **CS:** „půl dílu kamenného oleje {oyle of stones} a oleje ze lněného semene, od jednoho tolik co od druhého“
   - **Důvod:** Originál připouští dvojí výklad (půl dílu dohromady, tj. po čtvrt dílu každého, nebo po půl dílu od každého). Překlad zachovává tutéž formulaci bez domýšlení.
2. **`041r` – slitina *brasse* a *tinne***
   - **EN:** `made of three partes of brasse and one of tinne`
   - **CS:** „ze tří dílů mosazi[^2] a jednoho dílu cínu“
   - **Důvod:** V 16. století slovo *brasse* označovalo nejen mosaz, ale běžně i měď či slitinu mědi (3 díly mědi + 1 díl cínu dávají křehký bronz vhodný pro tříštivé koule). Překlad „mosaz“ je ponechán s vysvětlující poznámkou `[^2]`.
3. **`042r` – tisková chyba `ponder` (2×)**
   - **EN:** `and the ponder ouer the fire … couered aboute with good ponder`
   - **CS:** „a prach … dobrým prachem“
   - **Důvod:** Ponecháno v `de` jako tisková chyba bez poznámky v `cs`, protože v překladu čtenáře nemate.

---

## Neověřená fakta
Žádná neověřená fakta ani cizí odkazy z paměti se v poznámkách nevyskytují.

---

## Návrhy do glosáře
(Glosář nebyl upravován.)

- **Doplnění `pozn` k existujícímu heslu:**
  - `palenka` (`pálenka` ← `aqua vitæ`, `Aqua vitæ`, `aqua vita`): doplnit `pozn: V dobových pramenech aqua vitæ – silná pálenka (vinný líh), užívaná mj. v zápalných směsích.` Po doplnění bude možné odstranit opakující se poznámky pod čarou na `040r`, `042r` a `042v`.
- **Případná nová hesla (pokud se budou sjednocovat napříč celým oddílem ohňových děl):**
  - `divoky-ohen` | cs: `divoký oheň` | tvary: `[wilde fire]` (`042v`) | kategorie: `delostrelectvo`
  - `ohnove-dilo` | cs: `ohňové dílo` | tvary: `[fyre worke, fire worke, fyreworke, fyreworkes]` (`040r`, `040v`, `041v`) | kategorie: `delostrelectvo`
  - `ohniva-trouba` | cs: `ohnivá trouba` | tvary: `[trunkes of fire, trumbe, trombes, trunckes]` (`042r`, `043r`, `039v`) | kategorie: `delostrelectvo`
  - `morska-sul` | cs: `mořská sůl` | tvary: `[baye Salte]` (`040v`, `042v`, `043r`) | kategorie: `delostrelectvo`
