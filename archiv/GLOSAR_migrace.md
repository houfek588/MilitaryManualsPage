# Migrace na třívrstvý glosář (Fáze 4.2) – archiv

Historický záznam přechodu na sdílený třívrstvý glosář (Varianta A). Současný stav popisuje [GLOSAR.md](../GLOSAR.md);
průběh celé fáze je v [agy_revize01.md](agy_revize01.md) (Mezikrok 4.2) a navazující revize v [revize02.md](revize02.md).

## Výchozí stav

Do migrace si každá kniha nesla vlastní úplnou kopii celého glosáře (`3 159` záznamů v 8 souborech
`knihy/*/glosar.yaml`). Nová architektura oddělila **české pojmy** (`glosar/zaklad.yaml`), **jazykové tvary originálu**
(`glosar/jazyky/<jazyk>.yaml`, tehdy `de` a `it`; další jazyky – francouzština, latina, španělština… – se měly
přidávat jedním souborem tvarů) a **knižní specifika** (`knihy/<slug>/glosar.yaml`). Při migraci vzniklo 957 pojmů
v `zaklad.yaml`, 766 německých a 247 italských mapování tvarů a knižní glosáře se ztenčily na 78 hesel.

Kolize tvarů z migrace se zapisovaly do `k_rozhodnuti` v jazykových souborech a postupně se rozhodly (dnes jsou
seznamy prázdné). Přijatá rozhodnutí níže hlídá `glosar/kontroly.yaml` (test `testy/test_glosar.py`).

---

## Audit 8 knih: vyřešení 13 nalezených kolizí / driftů (dříve GLOSAR.md § 4)

Živý audit všech 8 `knihy/*/glosar.yaml` odhalil **13 `id` s odlišným `cs`** napříč knihami. Podle rozhodnutí autora projektu platí pro migraci v kroku 4.2 tato pravidla:

### A. Sjednocení napříč všemi knihami v `glosar/zaklad.yaml`
- **`basta`** → všude sjednotit na **`bašta`** (včetně německých tisků 16. stol. *Polwerck/Bollwerck/Pastey* i italských *bastione/baluardo*).
- **`stanoviste`** → sjednotit na **`stanoviště`**.
- **`slechtic-od-del`** → sjednotit na **`šlechtic dělostřelectva`**.
- **`protimina`** → sjednotit na **`protimina`**.
- **`heslo`** → sjednotit na **`heslo`**.
- **`hlidka`** → sjednotit na **`hlídka`** (DE *Schildwacht/Sentinell*, IT *scolta/ascolta*).
- **`kridlo`** → sjednotit na **`křídlo`**.
- **`obchuzka`** → sjednotit na **`obchůzka`**.

- **`most`** → sjednotit na **`most`** (DE *Brücken*, IT *ponte/ponti*), v `pozn` uvést, že dobové německé *Brücke* označuje vedle mostu přes příkop i dřevěnou ložnou podlahu (plošinu) pod děla v baště či baterii.
- **`svah` → `svah-hradba`** → přejmenovat `id` na **`svah-hradba`** (`cs: svah hradby / valu`, DE *Böschung, Abdachung, Docierung, Talud*, IT *scarpa* – šikmo skloněný líc hradby, valu, předprsně či příkopu).

### B. Rozdělení kolizních `id` na samostatné pojmy
- **`rota` vs. `rada`:**
  - `rota` = **`rota`** (jen DE *Rotte* – nejmenší útvar pěchoty o 6–10 mužích pod rotmistrem).
  - Italské tvary *fila, file, filo, filara…* přesunout do již existujícího hesla **`rada`** = **`řada`** (DE *Glied/Glid* – řada mužů v šiku, protějšek zástupu *Reye*).
- **`zaloha` vs. `lecka`:**
  - `zaloha` = **`záloha`** (DE *Halt* / záložní oddíl).
  - `lecka` = **`léčka`** (nové samostatné `id` pro IT *imboscata, aguato*).
- **`pulmesic` vs. `pulmesic-sik`:**
  - `pulmesic` = **`půlměsíc`** (opevnění / demi-lune v 17. stol.).
  - `pulmesic-sik` = **`půlměsíc (šik)`** (taktická formace v `della-valle-1528`).
