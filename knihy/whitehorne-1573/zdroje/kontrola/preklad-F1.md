# Zpráva překladatele – dávka F1 (`whitehorne-1573`)

**Rozsah:** 6 stran (`040r`, `040v`, `041r`, `041v`, `042r`, `042v`; listy 40 r – 42 v, skeny 85–90).  
**Stav po uložení:** `stav: prelozeno`, `overeno_clovekem: false`.  
**Vyříznuté obrázky:**
- `knihy/whitehorne-1573/obrazky/obrazec-040r.jpg` (883×544 px, 179 kB) – dřevořez ohnivých trub a rozložené dřevěné trouby s obručemi (náleží k závěru kap. 29).
- `knihy/whitehorne-1573/obrazky/obrazec-042v.jpg` (889×535 px, 197 kB) – dřevořez ohnivých hrnců, šipek s kuličkami a vrhacích závěsů (náleží k předchozím kapitolám 30–33).

**Validace:**
- `python -I nastroje/over_strany.py knihy/whitehorne-1573 040r 040v 041r 041v 042r 042v --prisne`: **6 stran, 0 chyb, 0 varování**.
- `python -I nastroje/over_glosar_odkazy.py knihy/whitehorne-1573`: **0 nefunkčních odkazů** ve stranách dávky F1.

---

## Hranice stran (rozdělená slova)
- `039v` → `040r`: slovo `mix-|ture` přesunuto celé jako `mixture` na začátek `040r` (ověřeno na `039v_3.jpg`).
- `041v` → `042r`: slovo `there-|of:` přesunuto celé jako `thereof:` na začátek `042r`.
- `042v` → `043r`: slovo `bod-|kin,` na konci `042v` ponecháno pro `043r` (na `043r_1.jpg` začíná text přímo celým `bodkin,`).

---

## Nejistá čtení (ověřeno v IIIF skenech 85, 88, 89)
- `040r` ř. 2: `lightyly` – v IIIF skenu 85 jednoznačně čitelné `lightyly` (tisková odchylka za *lightly*).
- `040r` ř. 4: `good` – v PDF je koncové `d` lehce oslabené, v IIIF skenu 85 zřetelně `good` (s ligaturou `ꝏ`).
- `041v` nadpis: `Cap. xxxiii:` – za římským číslem je dvojtečka `:` (ověřeno v IIIF skenu 88).
- `041v` ř. 16: `prooue` – obsahuje švabachovou ligaturu `ꝏ` (srov. `smooke` na téže straně), přepsáno dle pravidel jako `oo`.
- `042r` ř. 13 a 17: `ponder` – v obou výskytech je v sazbě obrácená litera `u` jako `n` (ověřeno v IIIF skenu 89; srov. `pouder` v ř. 10 téže strany). Ponecháno v `de` jako tisková chyba (obdobně jako `nnmber` na `006v`).
- `042r` ř. 22: `theyr` – v IIIF skenu 89 zřetelné `theyr` (dobový zápis za *there*).

---

## Chyby tisku v originálu (ponechány v `de`)
- `040r`: `lightyly` (za *lightly*).
- `040v`: `caudron` (bez `l`, srov. `cauldron` na `042r`); **chybné číslo kapitoly `Cap. xxix.`** – číslo 29 má už kapitola o ohnivých troubách na `039v`, předchozí kapitola na `040r` má číslo 30 a následující na `041r` číslo 32 (správně by měla být 31; ponecháno 29 a vysvětleno v poznámce `[^1]`).
- `041r`: `dissorder` (zdvojené `ss`), `puting` (jedno `t`), `poulder` (vedle `pouder`).
- `041v`: `prengnant` (za *pregnant*), zdvojené slovo `quicke quicklye:`, dvojtečka za `Cap. xxxiii:`.
- `042r`: dvakrát `ponder` místo `pouder`, `brimstone;` (středník uprostřed výčtu), `wilbe` (slitě).
- `042v`: mezera uvnitř slova `tu r-pentine` (spojeno při odstranění dělení řádku).

---

## Sporná místa a dobové látky
- `040r`, `042r`, `042v` – EN: `aqua vitæ` / `Aqua vitæ` → CS: „pálenka“ + poznámka, že v předloze stojí *aqua vitae* (silná pálenka / vinný líh).
- `040v`, `042v` – EN: `baye Salte` → CS: „mořská sůl“ + poznámka (hrubá mořská sůl získávaná odpařováním mořské vody).
- `041r` – EN: `three partes of brasse and one of tinne` → CS: „ze tří dílů mosazi a jednoho dílu cínu“ + poznámka, že v 16. století *brasse* označovalo vedle mosazi i měď či slitinu mědi (s cínem pak vzniká křehký bronz).
- `041r` – EN: `as bigge as small boules` → CS: „velké jako malé hrací koule“ + poznámka (koule užívané ve hře *bowls*).
- `041r` – EN: `hauing blowen a litle` → CS: „a chvíli zasyčí“ + poznámka (krátce zafouká či zasyčí plamen z otvoru).
- `042r`, `042v` – EN: `oyle of stones` → CS: „kamenný olej“ + poznámka (*oleum petrae*, přírodní ropa / nafta).
- `042v` – EN: `Rasapina` → CS: „borová pryskyřice“ + poznámka (z it. *rasa di pino*, borová pryskyřice či z ní získaná kalafuna).
- `042v` – EN: `half a part of oyle of stones , and oyle of linte seede , as muche of the one as of the other` → CS: „půl dílu kamenného oleje a oleje ze lněného semene, od jednoho tolik co od druhého“ (zachována mírná dvojznačnost předlohy, zda jde o půl dílu dohromady, nebo po půl dílu z každého).
- `040r`, `040v`, `041r`, `041v`, `042v` – Názvy kapitol 30, 29 [31], 32, 33, 34 sjednoceny s obsahem na `051r.yaml`.

---

## Návrhy hesel a tvarů do glosáře
(Glosář nebyl upravován.)

### Doplnění tvarů ke stávajícím heslům
- `ledek`: doplnit tvary `Saltepeter`, `saltepeter` (`042r`, `042v`).
- `strelny-prach` (střelný prach): doplnit tvar `poulder` (`041r`, `042r`).
- `doutnak` (doutnák): případně doplnit tvar `matche` (`040r`, `040v`, `042r`; normalizátor jej nicméně již spojuje s `match`).

### Případná nová hesla pro oddíl o ohňových dílech
- `serpentinovy-prach` | cs: `serpentinový prach` | tvary: `serpentine pouder`, `serpentine poulder` (`040v`, `041r`, `041v`, `042r`, `042v`).
- `divoky-ohen` | cs: `divoký oheň` | tvary: `wilde fire` (`042v`).
- `ohnove-dilo` | cs: `ohňové dílo` | tvary: `fyre worke`, `fire worke`, `fyreworke`, `fyreworkes` (`040r`, `040v`, `041v`).
- `ohniva-trouba` | cs: `ohnivá trouba` | tvary: `trunkes of fire` (`042r`; dále `trombes`, `trunckes` na `039v`).
