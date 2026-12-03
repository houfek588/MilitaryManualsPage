# Architektura třívrstvého glosáře (Varianta A)

Tento dokument popisuje cílovou strukturu sdíleného glosáře projektu **Vojenské manuály** (Fáze 4.2), navrženou tak, aby bez duplikací fungovala pro libovolný počet knih a jazyků originálu (němčina, italština, francouzština, latina, španělština, nizozemština, angličtina…).

---

## 1. Princip: tři vrstvy (jeden zdroj pravdy)

Dosud si každá kniha nesla vlastní úplnou kopii celého glosáře (`3 159` záznamů v 8 souborech). Nová architektura odděluje **české pojmy**, **jazykové tvary originálu** a **knižní specifika**:

```
glosar/
  zaklad.yaml            ← 1. vrstva: jazykově nezávislé české pojmy a kategorie
  jazyky/
    de.yaml              ← 2. vrstva: německé tvary originálu + jazykové výjimky bez_odkazu
    it.yaml              ← 2. vrstva: italské tvary originálu + jazykové výjimky bez_odkazu
    fr.yaml              ← budoucí jazyk = stačí založit jeden soubor tvarů
    la.yaml              ← …
knihy/<slug>/
  glosar.yaml            ← 3. vrstva: jen specifika konkrétní knihy (osoby, místa, extra tvary, přepisy)
```

Slučování všech tří vrstev zajišťuje jediný sdílený modul **`nastroje/glosar_io.py`**, který volá jak `nastroje/build.py`, tak `nastroje/over_strany.py` — validátor a build tak pracují nad identickým výsledkem.

> [!NOTE]
> Build do `docs/<kniha>/data.js` ukládá **pouze hesla, která mají pro jazyk knihy cizojazyčný ekvivalent a jsou v textu knihy skutečně označena jako `{Termín}`** (zobrazovaná jako `[Termín]`). Přidání nových pojmů do `glosar/zaklad.yaml` proto nijak nezvětší `data.js` ani nezanese cizí pojmy do rejstříků jiných knih.

---

## 2. Schéma jednotlivých vrstev

### Vrstva 1: `glosar/zaklad.yaml` (sdílené pojmy)
Obsahuje kanonický seznam kategorií a jazykově nezávislé definice vojenských pojmů (české heslo, vysvětlivka, regulární výrazy pro vyhledávání výskytů v češtině a zakázané překlady):

```yaml
kategorie:
  velitele: Velitelé, úřady a hodnosti
  jednotky: Vojsko, jednotky a šiky
  zbrane: Zbraně a výstroj
  delostrelectvo: Dělostřelectvo, střelba a munice
  opevneni: Ležení, opevnění a obléhání
  sluzba: Služba, stráže a pochod
  pravo: Vojenské právo a soudnictví
  zold: Žold, peníze a zásobování
  mereni: Měření, přístroje a geometrie
  miry: Míry, váhy a mince
  osoby: Osoby
  mista: Místa a národy

hesla:
  - id: oberst
    cs: plukovník
    kategorie: velitele
    hledat: ['\bplukovní[kc]']
    nepouzivat: [obrst, nejvyšší velitel pluku]
    pozn: Velitel pluku (Regiment) žoldnéřské pěchoty nebo jízdy, jmenovaný válečným pánem.

  - id: basta
    cs: bašta
    kategorie: opevneni
    hledat: ['\bbašt[aěuy]']
    pozn: Pětiboký vystupující obranný prvek renesančního a raně novověkého opevnění.

  - id: falkonet
    cs: falkonet
    kategorie: delostrelectvo
    hledat: ['\bfalkonet']
    pozn: Lehké polní dělo menší ráže (obvykle 1–3 libry železa či olova).
```

**Pravidla vrstvy 1:**
- Každé `id` je unikátní v celém `zaklad.yaml` (ASCII slug bez diakritiky).
- Jazykově závislé tvary (`de` / `tvary`) sem **nepatří** — ty žijí ve vrstvě 2.
- Specifické lokální osoby a místa, které se objevují jen v jedné knize (např. jednotliví tiskaři či lokální městečka), zůstávají v `knihy/<slug>/glosar.yaml`; významné nadnárodní postavy a místa (např. Karel V., Maxmilián I., Řím, Benátky) mohou být v `zaklad.yaml`.

---

### Vrstva 2: `glosar/jazyky/<jazyk>.yaml` (tvary originálu)
Soubor odpovídá kódu `jazyk` v `kniha.yaml` (např. `de`, `it`, v budoucnu `fr`, `la`, `es`…). Obsahuje mapu `id → seznam tvarů z tisku` a jazykové výjimky `bez_odkazu`:

```yaml
# glosar/jazyky/de.yaml
bez_odkazu:
  - Massen
  - Maß
  - Recht

tvary:
  oberst: [Oberst, Oberster, Obrister, Obrist]
  basta: [Bastion, Pastey, Pasteyen, Polwerck, Bollwerck]
  falkonet: [Falckonet, Falckanet, Falkonet]
```

```yaml
# glosar/jazyky/it.yaml
bez_odkazu: []

tvary:
  basta: [bastione, bastioni, baluardo, beloardo]
  falkonet: [falconetto, falconetti]
```

**Pravidla vrstvy 2:**
- Každý klíč v `tvary` **musí existovat** jako `id` v `glosar/zaklad.yaml` (hlídají automatické testy — zabrání osiřelým překlepům).
- Existuje-li kniha v jazyce, pro který zatím soubor `glosar/jazyky/<jazyk>.yaml` neexistuje, vrstva 2 se jednoduše přeskočí bez chyby a použijí se tvary z vrstvy 3.
- Doplňování pádových koncovek (např. německé `-n, -en, -e, -s…`) zůstává řízeno jazykovou konfigurací v `build.py` / `app.js`.

---

### Vrstva 3: `knihy/<slug>/glosar.yaml` (knižní specifika a přepisy)
Každá kniha drží už jen malý a přehledný soubor obsahující:
1. **Nová knižní hesla** (lokální osoby, místa, ojedinělé termíny této jediné knihy).
2. **Doplnění tvarů nebo přepis sdíleného hesla** (např. historicky odlišný překlad v 16. vs. 17. století nebo specifický dobový pravopis tohoto tisku).
3. **Knižní `bez_odkazu`** (pokud v této knize konkrétní tvar koliduje s obecným slovem) nebo volitelný přepis názvu kategorie (např. `pravo: Čest, souboj a vojenské právo` u Tartaglii).

```yaml
# Příklad: knihy/solms-1559/glosar.yaml (výřez)
bez_odkazu:
  - Zug

hesla:
  # 1. Cílený knižní přepis poznámky či názvu u sdíleného hesla (zbytek se dědí ze základu)
  - id: rada
    pozn: Glied – řada mužů vedle sebe; Lavater (s. 90) upozorňuje, že u něj se Glider a Reyen zaměňují.

  # 2. Doplnění pravopisné varianty specifické jen pro tento tisk (ostatní pole se dědí ze základu)
  - id: oberst
    tvary: [Obriſten]

  # 3. Knižně specifické heslo (v zaklad.yaml není)
  - id: reinhard-ze-solmsu
    cs: Reinhard hrabě ze Solmsu
    kategorie: osoby
    tvary: [Reinhart Graffe zu Solms]
    hledat: ['Reinhard\w*.*Solms']
    pozn: Autor traktátu (1491–1562), císařský polní maršálek a stavitel pevností.
```

> [!TIP]
> Pro zpětnou kompatibilitu akceptuje vrstva 3 pro tvary originálu jak nový klíč `tvary: [...]`, tak původní klíč `de: [...]`.

---

## 3. Pravidla slučování (`nastroje/glosar_io.py`)

Funkce `nacti_glosar(kniha_dir)` provádí deterministické sloučení v pořadí:
**`glosar/zaklad.yaml` → `glosar/jazyky/<jazyk>.yaml` → `knihy/<slug>/glosar.yaml`**

| Pole | Způsob sloučení (vrstva 3 na vrstvu 1+2) |
|---|---|
| `kategorie` | Slovníkový merge (`zaklad.kategorie \| kniha.kategorie`); kniha může přejmenovat nadpis kategorie. |
| `bez_odkazu` | Sjednocení seznamů (`jazyk.bez_odkazu ∪ kniha.bez_odkazu`). |
| `cs`, `kategorie` (u hesla), `pozn` | Pokud je pole v knize uvedeno, **přepíše** sdílenou hodnotu; jinak se dědí ze `zaklad.yaml`. |
| `tvary` / `de` | **Přidají se** ke sdíleným tvarům z `jazyky/<jazyk>.yaml` (s deduplikací). Chce-li kniha tvary plně nahradit, použije `nahradit_tvary: true`. |
| `hledat` | Pokud je v knize uvedeno, **přepíše** sdílené `hledat` (nutné právě při změně `cs`, např. `bašta` → `bolverk`). |
| `nepouzivat` | Pokud je v knize uvedeno a kniha mění `cs`, přepíše sdílené `nepouzivat`; jinak se sloučí (a z výsledku se automaticky vyřadí slova odpovídající aktuálnímu `cs`, aby si knižní přepis nehlásil varování sám proti sobě). Zákaz se vztahuje k pojmu, ne ke slovu: `over_strany.py` ho hlásí jen v bloku, jehož originál obsahuje tvar téhož hesla (nebo na heslo ukazuje `{Termín}`), takže „desátník“ zakázaný u rotmistra nevadí u Corporal. |
| `vynechat: true` | Volitelný příznak v knižním glosáři, pokud kniha výjimečně nechce zdědit konkrétní sdílené heslo. |

---

## 4. Audit současných 8 knih: vyřešení 13 nalezených kolizí / driftů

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

---

## 5. Jak se s glosářem pracuje v praxi

- **Přidání nového pojmu (obecný vojenský termín):** přidej heslo do `glosar/zaklad.yaml` a tvary originálu do `glosar/jazyky/<jazyk>.yaml`.
- **Přidání nového jazyka (např. francouzština `fr`):** založ `glosar/jazyky/fr.yaml` a namapuj francouzské tvary na existující `id` ze `zaklad.yaml` (české definice, kategorie i `hledat` získáš zdarma).
- **Knižně specifický termín (osoba, místo, lokální tvar):** přidej jen do `knihy/<slug>/glosar.yaml`.
- **Automatická ochrana v `testy/`:**
  1. Žádné duplicitní `id` v `zaklad.yaml` ani v rámci jedné knihy.
  2. Každé `id` v `glosar/jazyky/*.yaml` existuje v `glosar/zaklad.yaml`.
  3. Žádný normalizovaný tvar originálu nesmí v témže jazyce kolidovat na dvě různá `id` (neúmyslný konflikt aliasů),
     pokud kolize není vědomě zapsaná v `glosar/jazyky/<jazyk>.yaml`: `homonyma` = záměrné homonymum (např. *Laden* =
     lafeta / pažba; v knize rozhodne priorita knižního glosáře), `k_rozhodnuti` = kolize z migrace, které čekají na
     rozhodnutí (seznam se má jen zmenšovat). Build přiřadí kolidující tvar prvnímu heslu v pořadí glosáře, takže
     nerozhodnutá kolize = náhodný výsledek. Test (`test_kolize_tvaru_jsou_rozhodnute`) selže při nové kolizi
     i při zastaralém záznamu.
  4. Každé použité `kategorie` existuje v `kategorie`.
