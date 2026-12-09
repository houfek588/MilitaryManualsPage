# Kritická revize projektu a plán úprav (`agy_revize01`)

- **Projekt:** MilitaryManuals (Knihovna historických vojenských manuálů)
- **Revize k verzi:** `5.0.0` (`projekt.yaml`)
- **Rozsah projektu při revizi:** 8 knih, `1 740` YAML stran, `265` obrázků, `3 159` glosářových záznamů napříč knihami, `knihy/` `85,8 MB`, generované `docs/` `77,9 MB`
- **Ověřené prostředí:** Python 3 (`PyYAML`, `Pillow 10.0.1`), Node.js (`node`), bez nutnosti instalovat další závislosti (`pytest` není nainstalován → ideální je stdlib `unittest` + `node`)
- **Průběžný stav:** ✅ Fáze 0, ✅ Fáze 1, ✅ Fáze 2, ✅ Fáze 3, ✅ Fáze 5, ✅ Mezikrok 4.1, ✅ Mezikrok 4.2 a ✅ Mezikrok 4.3 hotové. Testy: 36/36 OK (ověřeno 2026-12-03).

---

## 1. Co funguje výborně (invarianty, které musíme zachovat)

Než se pustíme do změn, je důležité pojmenovat jádro návrhu, které je nadstandardně povedené a **nesmí se refaktoringem rozbít**:

1. **Datový model 1 strana = 1 YAML** se zrcadlenými bloky (`de` ↔ `cs`) a oddělením redakčního stavu (`stav`) od lidské revize (`overeno_clovekem`). Skvěle se verzuje v Gitu a usnadňuje paralelní práci i kontrolu překladu.
2. **Offline-first statická distribuce (`file://` + GitHub Pages):** vše funguje bez lokálního serveru (`window.EDICE`, lokální WOFF2 fonty, inline SVG, přenos `?tema=` v `tema.js` kvůli Firefoxu na `file://`).
3. **Nulový build-toolchain bloat:** čistý Python build (`nastroje/build.py`), žádný npm/webpack/bundler, `CSafeLoader`, deterministický cache-busting `?v=<sha1[:10]>`, inkrementální kopírování obrázků (`kopiruj_zmenene`), kompaktní index `[bi, start, end]` a `komprimuj_demap`.
4. **Praktické ediční funkce:** hlášení chyb s předvyplněným kontextem přes Google Forms i `mailto:` fallbackem, volitelný tisk vybraných oddílů do PDF.

---

## 2. Soupis nalezených problémů

### A. Funkční chyby a bezpečnostní nedostatky

| ID | Stav | Závažnost | Soubor / místo | Popis problému |
|---|---|---|---|---|
| **A1** | ✅ Hotovo | Vysoká | `nastroje/web/app.js` | **Rozbitý PDF export nadřazených kapitol.** Opraveno přes `potomciOddilu()` — `#/tisk/<id>` předvybere rodiče včetně všech podkapitol. |
| **A2** | ✅ Hotovo | Vysoká | `nastroje/web/app.js`, `app.css` | **Tooltipy (`#bublina`) fungují jen na `mouseover`/`mouseout`.** Opraveno — podpora dotyku (první klepnutí otevře popover s akčním odkazem a zavíracím `×`), klávesnice (`focusin`/`focusout`, `Escape`, `aria-describedby`), klikatelných odkazů uvnitř bubliny (zpožděné zavírání) a automatického překlápění nad/pod kotvu přes `vypoctiPoziciBubliny()`. |
| **A3** | ✅ Hotovo | Střední | `nastroje/web/app.js` | **Filtrování rejstříku nechává prázdné hlavičky kategorií.** Opraveno — prázdné `.kat` se při filtrování skrývají. |
| **A4** | ✅ Hotovo | Střední | `nastroje/web/app.js`, `app.css` | **Hledání zahlcuje historii prohlížeče a skrývá shody v originálu.** Opraveno — `history.replaceState` v rámci `#/hledat`, shody v `cs` i `de`, filtr `Vše / Jen překlad / Jen originál` a přesné mapování pozic `najdiPozici()` i pro NFD kombinační znaky. |
| **A5** | ✅ Hotovo | Střední | `nastroje/build.py`, `nastroje/web/index.html` | **Neošetřené vkládání HTML (XSS / rozbitý markup).** Opraveno — doplněno `esc()` pro `{{NAZEV}}`, `{{AUTOR}}`, `{{ROK}}` v `build.py` i pro všechna pole karet v `index.html`. |
| **A6** | ✅ Hotovo | Střední | `nastroje/web/app.css`, `app.js` | **Nefunkční zalamování stránek v PDF.** Opraveno — tiskový výstup přikládá `.u1-zacatek` k sekcím úrovně 1 (včetně korektní návaznosti na `.predel`). |
| **A7** | ✅ Hotovo | Střední | `nastroje/web/app.css`, `app.js` | **Přetékání širokých tabulek na mobilu.** Opraveno — `<table>` je obalen v `<div class="tab-wrap">` s `overflow-x: auto`. |
| **A8** | ✅ Hotovo | Nízká | `nastroje/build.py`, `nastroje/web/app.js` | **Tvrdý fallback na `obrazky/drevorez-1.jpg`.** Opraveno — `build.py` předává `titul_zaloha` jen tehdy, když soubor skutečně existuje; jinak se `<figure>` bez 404 skryje. |
| **A9** | ✅ Hotovo | Nízká | `nastroje/web/app.js` | **Křehké skládání `document.title`.** Opraveno — klonuje `h1`, odstraní `.de` a bere celý `.textContent.trim()`. |
| **A10** | ✅ Hotovo | Nízká | `nastroje/build.py`, `nastroje/web/o-projektu.html` | **Zastaralá tiráž zdrojů skenů.** Opraveno — `{{SKENY_ZDROJE}}` se generuje automaticky z `knihy/*/kniha.yaml` (BSB München, UB Bern, HAB Wolfenbüttel, Getty Research Institute). |

---

### B. Validace dat, chybějící testy a mezery v CI/CD

| ID | Stav | Závažnost | Soubor / místo | Popis problému |
|---|---|---|---|---|
| **B1** | ✅ Hotovo | Vysoká | `testy/` | **Nulové automatické testy.** Založena bez-závislostní sada `unittest` (`test_build.py`, `test_over_strany.py`, `test_parita_py_js.py`, `test_data_invarianty.py` — 16 testů). |
| **B2** | ✅ Hotovo | Vysoká | `testy/test_parita_py_js.py` | **Ručně synchronizovaná duplicitní logika.** Pokryto přímým paritním testem Python ↔ Node.js nad `normNem`/`normIt`/`plain`/`najdiHeslo`. |
| **B3** | ✅ Hotovo | Vysoká | `nastroje/over_strany.py` | **Validátor přeskakuje kontrolu všech dřevorytů.** Opraveno — chybějící `drevorez-*` nyní běžně varuje a při `--prisne` selže jako chyba. |
| **B4** | ✅ Hotovo | Vysoká | `nastroje/build.py` | **Tiché pohlcování chyb YAML.** Opraveno — `build.py --prisne` při nevalidním YAML vyvolá chybu a zastaví build. |
| **B5** | ✅ Hotovo | Střední | `.github/workflows/pages.yml` | **Slabé CI před nasazením.** Opraveno — CI nyní pouští `over_strany.py --prisne`, `build.py --prisne` i `python -m unittest discover -s testy -v`. |

---

### C. Architektura, datový model a škálování/výkon

| ID | Stav | Závažnost | Soubor / místo | Popis problému |
|---|---|---|---|---|
| **C1** | ✅ Hotovo | Vysoká | `glosar/`, `nastroje/glosar_io.py`, `knihy/*/glosar.yaml` | **Duplikace glosářů a terminologický drift.** Opraveno (Varianta A dle `GLOSAR.md`) — zaveden `glosar/zaklad.yaml` (957 pojmů), `glosar/jazyky/{de,it}.yaml` (766/247 tvarů) a `nastroje/glosar_io.py`; 8 knižních glosářů ztenčeno z `3 159` na `78` záznamů (0 regresí, +204 dříve nefunkčních `{…}` automaticky opraveno, všech 13 kolizí vyřešeno, přidán `testy/test_glosar.py`). Doladěno 2026-12-03: rozhodnuty všechny kolize tvarů po migraci (`glosar/ROZHODNUTI.md`), kontextová kontrola zákazů a přednost delších spojení. |
| **C2** | ✅ Hotovo | Střední | `nastroje/build.py`, `nastroje/web/app.js` | **Synchronní načítání celé knihy v jednom souboru.** Opraveno — knihy s `>= 1 000` bloky dělí bloky do dynamicky načítaných `casti/cN.js` (po 250 blocích, 100% funkční na `file://`): `solms-1559/data.js` klesl z `3 291 kB` na `619 kB` (5,3×), `fronsberger-1564` z `1 513 kB` na `299 kB`, `lavater-1651` z `1 100 kB` na `305 kB`, `tartaglia-1554` z `1 077 kB` na `150 kB`. |
| **C3** | ✅ Hotovo | Střední | `nastroje/optimalizuj_obrazky.py`, `over_strany.py` | **Neoptimalizovaná obrazová data.** Opraveno — nový skript `optimalizuj_obrazky.py` zmenšil 207/265 obrázků (`68,20 MB` → `56,27 MB`, −17,5 %, celkové `docs/` `77,9 MB` → `65,99 MB`) při zachování názvů i čitelnosti 1200 px; do `over_strany.py` přidáno varování pro obrázky nad `500 kB`. |
| **C4** | ✅ Hotovo | Střední | `projekt.yaml`, `build.py`, `index.html`, `o-projektu.html`, `kniha.html` | **Neviditelnost pro vyhledávače a slabé sdílení odkazů.** Opraveno — přidáno `url` do `projekt.yaml`, `<meta name="description">`, Open Graph (`og:title`, `og:description`, `og:url`, `og:image`), Twitter card, `canonical` a automatické generování `docs/sitemap.xml` a `docs/robots.txt`. |
| **C5** | ✅ Hotovo | Nízká | `nastroje/build.py`, `over_strany.py`, `app.js` | **Jazykově zavádějící klíč `de` a podpora dalších jazyků.** Opraveno — `build.py` i `over_strany.py` podporují alias `orig` vedle `de` (a `tvary` vedle `de` v glosáři); zaveden registr `JAZYKY` a obecná normalizace `norm_obecna`/`normObecna` pro budoucí jazyky (`fr`, `la`, `es`, `nl`…). |

---

### D. Uživatelský design (UX), přístupnost a informační architektura

| ID | Stav | Závažnost | Soubor / místo | Popis problému |
|---|---|---|---|---|
| **D1** | ✅ Vyřešeno (4.3) | Vysoká | `nastroje/web/index.html` | **Chybí vyhledávání napříč všemi knihami a filtrování knihovny.** V hlavičce rozcestníku už je připraven prázdný placeholder `<span class="hledat"></span>`, ale uživatel nemůže hledat pojem ani citát napříč celou knihovnou (8 knih) ani filtrovat knihy podle jazyka, století nebo tématu. |
| **D2** | ✅ Hotovo | Střední | `nastroje/web/kniha.html`, `app.css`, `app.js` | **Ztráta ovládací lišty na mobilu.** Opraveno — `.kniha-lista` vytažena jako samostatná kompaktní sticky lišta (na mobilu 1 řádek: `☰`, název knihy, `Originál`, rozbalovací `🔍` s menu a hledáním; na desktopu šetří 70 px na výšku). |
| **D3** | ✅ Hotovo | Střední | `nastroje/web/kniha.html`, `app.js`, `app.css` | **Chybí rychlá navigace v obsahu během čtení.** Opraveno — přidán vysouvací panel obsahu (`#obsah-drawer`, tlačítko `☰` / klávesa `T`) se zvýrazněním aktuální kapitoly a tlačítko „Rozbalit vše / Sbalit vše“ v TOC i v panelu. |
| **D4** | ✅ Hotovo | Střední | `nastroje/web/app.css` | **Typografie dlouhých historických textů.** Opraveno — dlouhý text originálu (`.radek > .de`) používá vzpřímený `Open Sans` (`--orig: var(--text)`, `font-style: normal`) místo celoplošné kurzívy; originál je odlišen barvou a jemnou velikostí, vnořené `<i>` zůstává kurzívou. |
| **D5** | ✅ Hotovo | Nízká | `nastroje/web/index.html` | **Duplicitní metadata na kartách a předěly stran.** Duplicitní souhrn na kartách v `index.html` opraven; původní výrazný styl `.predel` ponechán záměrně na přání autora pro přehledné oddělení stran. |
| **D6** | ✅ Hotovo | Nízká | `nastroje/web/app.js`, `app.css` | **Nevyužitý přepínač skrytí skenu.** Opraveno — v pohledu strany (`V.strana`) přidán přepínač `Skrýt sken / Zobrazit sken` napojený na `body.bez-sken` s uložením v `localStorage`. |

---

### E. Úklid repozitáře, mrtvý kód a AI agenti

| ID | Stav | Závažnost | Soubor / místo | Popis problému |
|---|---|---|---|---|
| **E1** | ✅ Hotovo | Střední | `nastroje/` + `nastroje/archiv/` | **Smíchané produkční nástroje a jednorázové migrace.** Opraveno — sdílená `dump()` vytažena do `nastroje/yaml_io.py`, 7 jednorázových skriptů přesunuto do `nastroje/archiv/`, aktualizovány `README.md` a `PRIDANI_KNIHY.md`. |
| **E2** | ✅ Hotovo | Střední | `nastroje/web/app.css` | **Mrtvé CSS, duplicity a roztříštěné media queries.** Opraveno — odstraněno `--panel-sirka` i duplicitní `color:` u `.chip`/`a.term`, sloučeny 3 bloky `@media (max-width:820px)` i 3 bloky `@media print`, `.u1-zacatek` aktivní, `body.bez-sken` ponecháno pro Fázi 3. |
| **E3** | ✅ Hotovo | Nízká | `nastroje/web/logo-original.png` | **Nepoužívaný zdrojový soubor v distribučních webových podkladech.** Odstraněno z `nastroje/web/` (dostupné v git historii). |
| **E4** | ✅ Hotovo | Nízká | `.claude/agents/` | **Zastaralí a duplicitní agenti.** Opraveno — `prekladatel.md` a `kontrola-prekladu.md` zobecněny pro DE/IT (16.–17. stol.), více zdrojů originálu (`ocr_bsb`, `ocr_ia`, `dta`, sken), iniciály/hranice stran a `--prisne` v revizi; přidán volitelný agent `prepisovac.md` pro paleografický přepis a audit OCR proti skenu; jednorázové kopie (`*-bern.md`, `*-solms.md`) odstraněny. |

---

## 3. Doporučený postup úprav (optimální pořadí)

### Proč právě toto pořadí?

Nejčastější chybou při revizích je začít refaktoringem nebo redesignem **dřív, než existují testy**. U tohoto projektu to platí dvojnásob, protože má `1 740` ručně ověřovaných stran a duplicitní Python/JS logiku. Optimální posloupnost proto staví nejdřív **záchrannou síť**, pak opraví **konkrétní rozbité věci**, následně **vyčistí kód a repozitář**, a teprve nad čistým a otestovaným základem buduje **nové UX a architektonické funkce**:

```
Fáze 0 (Testy + validace + CI)
   ↓  záchranná síť proti regresím
Fáze 1 (Rychlé opravy chyb a bezpečnosti – P0/P1)
   ↓  uživatelé okamžitě dostanou bezchybný web
Fáze 2 (Refaktoring a úklid kódu / repozitáře)
   ↓  čistá základna pro další vývoj
Fáze 3 (UX, mobilní čtení a přístupnost)
   ↓  zásadní zlepšení čtenářského zážitku
Fáze 4 (Sdílený glosář + vyhledávání napříč knihovnou)
   ↓  datová konzistence a skoková užitná hodnota
Fáze 5 (Výkon, optimalizace médií a SEO)
      připravenost na růst k 15–30+ knihám
```

---

### ✅ Fáze 0 — Záchranná síť: testy, přísná validace a CI *(HOTOVO)*

**Cíl:** Získat automatickou kontrolu nad celým buildem, daty všech 8 knih i shodou Python ↔ JS logiky **bez přidání jediné nové externí závislosti** (`unittest` + `node`).

- **Úkoly:**
  - [x] Založit složku `testy/` se standardním Python `unittest` (`python -m unittest discover -s testy`):
    - [x] `test_build.py` — jednotkové testy funkcí v `nastroje/build.py` + syntetický build knihy (escapování, `titul_zaloha`, fail-fast YAML).
    - [x] `test_over_strany.py` — testy validátoru (chybějící dřevoryt, odkazy, poznámky).
    - [x] `test_parita_py_js.py` — paritní test Python ↔ Node.js nad `normNem`/`normIt`/`plain`/`najdiHeslo`.
    - [x] `test_data_invarianty.py` — integrační test nad vygenerovanými `docs/*/data.js` všech 8 knih a statickými HTML.
  - [x] Opravit `nastroje/over_strany.py`:
    - [x] Přidat kontrolu existence souborů i pro `drevorez-*` (běžně varování, s `--prisne` chyba).
    - [x] Zkontrolovat existenci všech obrázků u všech 8 knih (ověřeno: 0 chybějících obrázků).
  - [x] Zpřísňující přepínač `--prisne` do `nastroje/build.py` (řeší **B4**).
  - [x] Aktualizovat `.github/workflows/pages.yml` (`over_strany.py --prisne`, `build.py --prisne`, `unittest`).
- **Dotčené soubory:** `testy/*` (nové), `nastroje/over_strany.py`, `nastroje/build.py`, `.github/workflows/pages.yml`.
- **Definition of Done:** ✅ Splněno (16/16 testů OK, `over_strany.py --prisne` 0 chyb, `build.py --prisne` OK).

---

### ✅ Fáze 1 — Rychlé opravy chyb a bezpečnostní/obsahové záplaty (Quick wins) *(HOTOVO)*

**Cíl:** Odstranit všechny jasně reprodukovatelné chyby z části A s minimálním zásahem do architektury a okamžitým přínosem pro čtenáře.

- **Úkoly:**
  - [x] **Oprava PDF exportu nadřazených kapitol (A1 + A6):** při otevření `#/tisk/<id>` zaškrtnout rodiče včetně všech jeho potomků (`potomciOddilu`); doplnit třídu `.u1-zacatek` k sekcím úrovně 1 v tiskovém výstupu.
  - [x] **Oprava filtrování rejstříku (A3):** při filtrování glosáře skrýt prázdné `.kat`.
  - [x] **Oprava vyhledávání (A4):** `history.replaceState(...)` v `#/hledat`, zobrazení shod v `cs` i `de`, přepínač `Vše / Jen překlad / Jen originál`, přesné mapování pozic `najdiPozici()` pro kombinační znaky.
  - [x] **Escapování šablon a karet (A5):** `esc()` pro `{{NAZEV}}`, `{{AUTOR}}`, `{{ROK}}` v `build.py` a `esc()` pro všechny položky karet v `index.html`.
  - [x] **Oprava drobných chyb (A7, A8, A9, A10, část D5):**
    - [x] Obalit renderované `<table>` do `<div class="tab-wrap">` s `overflow-x: auto`.
    - [x] Odebrat tvrdý fallback na `obrazky/drevorez-1.jpg` (`titul_zaloha` z `build.py`).
    - [x] Opravit čtení `document.title` (klon `h1` bez `.de`).
    - [x] Dynamická tiráž skenů `{{SKENY_ZDROJE}}` v `o-projektu.html`.
    - [x] Zjednodušit duplicitní souhrn stavu stran na kartách knih v `index.html`.
  - [x] Doplnit regresní testy v `testy/` (escapování, `titul_zaloha`, `potomciOddilu`, `najdiPozici` s NFD diakritikou).
- **Dotčené soubory:** `nastroje/web/app.js`, `nastroje/web/app.css`, `nastroje/web/index.html`, `nastroje/web/o-projektu.html`, `nastroje/build.py`, `testy/*`.
- **Definition of Done:** ✅ Splněno (všechny chyby A1, A3–A10 opraveny a ověřeny testy; web v `docs/` znovu sestaven).

---

### ✅ Fáze 2 — Refaktoring, čištění kódu a úklid repozitáře *(HOTOVO)*

**Cíl:** Zjednodušit údržbu předtím, než budeme měnit UI a datovou vrstvu.

- **Úkoly:**
  - [x] **Úklid `nastroje/` (E1):**
    - [x] Vytáhnout sdílenou funkci `dump()` z `import_md.py` do `nastroje/yaml_io.py` a přepojit `zaloz_strany.py`, `normalizuj_zkratky.py`, `odkazy_strany.py`, `odkazy_rytiny.py`.
    - [x] Přesunout 7 jednorázových importů a migrací (`migrace_sken_45899.py`, `import_md.py`, `import_lavater.py`, `import_bern.py`, `import_solms.py`, `solms_kostry_6_9.py`, `solms_plukovnik.py`) do `nastroje/archiv/`.
    - [x] Aktualizovat odkazy v `README.md` a `PRIDANI_KNIHY.md`.
  - [x] **Odstranění balastu (E3):** odstraněn nepoužívaný `nastroje/web/logo-original.png` (`116 kB`).
  - [x] **Vyčištění `nastroje/web/app.css` (E2):**
    - [x] Sloučeny 3 bloky `@media (max-width:820px)` i 3 bloky `@media print` do jednoho responzivního a jednoho tiskového bloku.
    - [x] Odstraněna mrtvá proměnná `--panel-sirka` a duplicitní deklarace `color:` v `.chip` a `a.term`.
    - [x] `body.bez-sken` ponecháno s komentářem pro přepínač ve Fázi 3.
  - [x] **Zpřehlednění `nastroje/web/app.js`:**
    - [x] Odděleny čisté logické funkce (`normNem`, `normIt`, `bezDiakritiky`, `plain`, `vytvorNajdiHeslo`, `potomciOddilu`, `slucTiskoveRozsahy`, `najdiPozici`) pro přímý import v Node.js testech bez narušení `file://`.
  - [x] **Sjednocení AI agentů v `.claude/agents/` (E4):**
    - [x] Zobecnit `prekladatel.md` a `kontrola-prekladu.md` na vícejazyčný vstup (němčina + italština, 16.–17. stol.) a obecné archivy (`ocr_bsb`, `ocr_ia`, `dta`, sken), doplnit praxi se skeny/iniciálami a `--prisne` v revizi.
    - [x] Odstranit jednorázové per-book kopie (`kontrola-prekladu-bern.md`, `kontrola-prekladu-solms.md`, `prekladatel-solms.md`).
- **Dotčené soubory:** `nastroje/*`, `nastroje/web/app.css`, `nastroje/web/app.js`, `.claude/agents/*`, `README.md`, `PRIDANI_KNIHY.md`.
- **Definition of Done:** Žádné duplicitní CSS bloky, čistý adresář `nastroje/`, testy z Fáze 0 stále 100% zelené, build generuje funkční web bez regrese.
- **Riziko:** Nízké až střední (hlavně opatrnost při úpravě `app.js`, aby zůstalo funkční `file://` načítání).

---

### ✅ Fáze 3 — UX, přístupnost (a11y) a mobilní čtenářský zážitek *(HOTOVO)*

**Cíl:** Proměnit web z dobře fungujícího desktopového nástroje v příjemnou, přístupnou čtečku na desktopu, tabletu i mobilu.

- **Úkoly:**
  - [x] **Přístupné a dotykové tooltipy / popovery (A2):**
    - [x] Přepsáno `#bublina` pro dotyk (tap otevře popover s akčním odkazem a tlačítkem `×`), klávesnici (`focusin`/`focusout`, `Escape`, `aria-describedby`) i hover s prodlevou zavření pro kliknutí na odkazy uvnitř bubliny.
    - [x] Přidáno automatické překlápění polohy nad/pod kotvu a ořez u okrajů (`vypoctiPoziciBubliny()` + test v Node.js).
  - [x] **Kompaktní sticky lišta na mobilu (D2):**
    - [x] `.kniha-lista` oddělena jako lepkavá jednořádková lišta (`☰`, název knihy, `Originál`, rozbalovací `🔍` s menu a vyhledáváním).
  - [x] **Navigace v obsahu během čtení (D3):**
    - [x] Přidán vysouvací panel obsahu (`#obsah-drawer`, klávesa `T`) se zvýrazněním aktivní kapitoly a rozbalením nadřazených větví.
    - [x] Přidáno tlačítko „Rozbalit vše / Sbalit vše“ v pohledu `V.obsah` i v panelu.
  - [x] **Přepínač skrytí skenu (D6):**
    - [x] Napojeno `body.bez-sken` na tlačítko `Skrýt sken / Zobrazit sken` v `V.strana` s uložením do `localStorage`.
  - [x] **Čtenářská typografie a vizuální klid (D4, D5):**
    - [x] Dlouhý historický originál (`.radek > .de`) přepnut na vzpřímený `Open Sans` (`--orig: var(--text)`, `font-style: normal`) místo celoplošné kurzívy.
    - [x] Původní výrazný styl předělů stran (`.predel`) záměrně zachován pro jasné rozlišení hranic stran.
- **Dotčené soubory:** `nastroje/web/app.js`, `nastroje/web/app.css`, `nastroje/web/kniha.html`, `testy/test_parita_py_js.py`.
- **Definition of Done:** ✅ Splněno (18/18 testů OK, `build.py --prisne` OK).

---

### ✅ Fáze 4 — Vícejazyčnost, sdílený glosář (Varianta A) a vyhledávání napříč knihovnou *(HOTOVO)*

**Cíl:** Připravit projekt na libovolné další jazyky (FR, LA, ES, NL…), odstranit duplikaci a drift glosářů přes třívrstvý pojmový model (podrobná specifikace v [`GLOSAR.md`](../GLOSAR.md)) a doplnit vyhledávání + filtry na úvodní stránce knihovny.

Fáze je rozdělena do **3 samostatných mezikroků**, které na sebe čistě navazují a každý končí zeleným buildem a testy:

#### ✅ Mezikrok 4.1 — Příprava na vícejazyčnost (`C5` + obecný registr jazyků) *(HOTOVO)*
- **Úkoly:**
  - [x] **Obecný registr jazyků a bezpečný fallback (`build.py`, `app.js`):**
    - [x] Přidána obecná normalizace `norm_obecna` / `normObecna` (malá písmena, `ſ→s`, `ß→ss`, `œ→oe`, `æ→ae`, Unicode NFD bez diakritiky, `[a-z]`) a výběr přes `vyberNorm(jazyk)`.
    - [x] Vytvořen jednotný registr `JAZYKY` + `jazyk_info(kod)` v `build.py` s předáváním `orig_nazev` do `data.js` a `jazyk`/`jazyk_nazev` do `KNIHY`.
  - [x] **Podpora aliasu `orig` vedle `de` (`C5`):**
    - [x] `build.py` (`orig_bloku`) a `over_strany.py` podporují `orig:` vedle `de:` bez migrace stávajících YAML stran; `build.py` akceptuje i `tvary:` vedle `de:` v glosáři.
  - [x] **Rozšíření `bezDiakritiky` pro vyhledávání:** doplněno `ß→ss`, `œ→oe`, `æ→ae` s přesným mapováním pozic v `najdiPozici()`.
  - [x] **Testy:** přidány paritní testy pro `norm_obecna` / `vyberNorm` / `œ`/`ß` a testy syntetické francouzské knihy s polem `orig:` (`21/21 OK`).
- **Dotčené soubory:** `nastroje/build.py`, `nastroje/over_strany.py`, `nastroje/web/app.js`, `testy/*`.
- **Definition of Done:** ✅ Splněno (21/21 testů OK, `build.py --prisne` OK).

#### ✅ Mezikrok 4.2 — Třívrstvý sdílený glosář (Varianta A — viz [`GLOSAR.md`](../GLOSAR.md)) (`C1`) *(HOTOVO)*
- **Úkoly:**
  - [x] **Rozhodnutí 13 nalezených driftů/kolizí** (`basta` → `bašta`, `svah` → `svah-hradba`, `most` → `most`, `rota` vs. `rada`, `zaloha` vs. `lecka`, `pulmesic` vs. `pulmesic-sik`, `slechtic-od-del`, `protimina`, `heslo`, `hlidka`, `kridlo`, `obchuzka`, `stanoviste` — viz [`archiv/GLOSAR_migrace.md`](GLOSAR_migrace.md), dříve `GLOSAR.md § 4`).
  - [x] **Sdílený loader `nastroje/glosar_io.py`:** deterministický merge `glosar/zaklad.yaml` ← `glosar/jazyky/<jazyk>.yaml` ← `knihy/<slug>/glosar.yaml` s prioritou knižních homonym.
  - [x] **Napojení na `build.py`, `over_strany.py` a `over_glosar_odkazy.py`.**
  - [x] **Migrace stávajících 8 knih:** `glosar/zaklad.yaml` (957 pojmů), `glosar/jazyky/de.yaml` (766), `glosar/jazyky/it.yaml` (247), knižní `glosar.yaml` ztenčeny z `3 159` → `78` hesel (0 nově rozbitých odkazů, +204 dříve nefunkčních `{…}` automaticky opraveno).
  - [x] **Testy integrity glosáře (`testy/test_glosar.py`):** 4 testy (`26/26 OK`).
  - [x] Aktualizace `README.md` a `PRIDANI_KNIHY.md`.
- **Dotčené soubory:** `GLOSAR.md`, `glosar/*`, `nastroje/glosar_io.py`, `knihy/*/glosar.yaml`, `nastroje/{build.py,over_strany.py,over_glosar_odkazy.py}`, `testy/test_glosar.py`, `README.md`, `PRIDANI_KNIHY.md`.
- **Doladění (zjištěno revizí 2026-12-03, `revize02.md`):**
  - [x] Test kolizí tvarů slíbený v `GLOSAR.md § 5` bod 3 doplněn (`test_kolize_tvaru_jsou_rozhodnute`); kolize jsou zapsané v `glosar/jazyky/{de,it}.yaml` (`homonyma` / `k_rozhodnuti`).
  - [x] Rozhodnuto 36 německých a 6 italských kolizí z `k_rozhodnuti` (obě sekce jsou prázdné). Rozhodnutí jsou zapsaná v `glosar/ROZHODNUTI.md` (soubor už v repozitáři není) a vygenerovaná přes `nastroje/kolize_glosare.py` → `glosar/KOLIZE_K_ROZHODNUTI.md`. Po rozhodnutí přeloženy i dotčené pasáže (Feldoberster, Lermenplatz, Zugordnung, Beutmeister, Kriegs Oberster).
  - [x] Pokyny agentům (`.claude/agents/*.md`) a `PRAVIDLA_PREKLADU.md` § 3 odkazují na všechny tři vrstvy a na výpis sloučeného glosáře `python -I nastroje/glosar_io.py knihy/<kniha>`.
  - [x] Zrušen parametr `povolit`. Zákazy `nepouzivat` se kontrolují kontextově: platí jen tam, kde originál obsahuje tvar hesla nebo kde na heslo vede `{Termín}`. Kontrola originálu i rejstřík dávají přednost nejdelšímu spojení (*Oberste Feldhauptman*, „nejvyšší polní hejtman“).
  - [x] Logická revize glosáře (`glosar/REVIZE_GLOSARE.md`, soubor už v repozitáři není) přinesla tyto opravy:
    - zúžené výrazy `hledat`, které chytaly cizí slova;
    - odstraněno 35 zbytečných knižních záznamů;
    - sloučená hesla `delo`, `hradba` a `proviantni-pan`;
    - homonyma Commiß, Zündpulver a Brantmeister.

    Zbylé věcné otázky (B4–B6, C, E) jsou terminologické a tuto fázi neblokují.
  - Známé omezení: italská normalizace (odříznutí koncové samohlásky) slévá *bombardiere* × *bombardiera* a *ponte* × *ponto*. Dvojice ponto/ponti je vedená jako homonymum a Della Valle má knižní přednost „most“; *bombardiera* v textech nemá žádný odkaz `{…}`, takže dnes nemá dopad. Jemnější pravidlo by vyžadovalo změnu i v `app.js` (hlídá ji test parity).
- **Definition of Done:** ✅ Splněno (31/31 testů OK, `over_strany.py --prisne` 0 chyb, `build.py --prisne` OK, `k_rozhodnuti` prázdné, pokyny agentům aktualizované).

#### ✅ Mezikrok 4.3 — Vyhledávání napříč knihami a filtry na `index.html` (`D1`) *(HOTOVO)*
- **Rozhodnutí (2026-12-03):** hledá se v překladu i v originálu (přepínač „Hledat v“); hledání má vlastní kartu **Hledání** v menu vedle „Knihovna“ a „O projektu“; součástí stránky je **společný glosář** vycházející jen ze základní vrstvy `glosar/zaklad.yaml`.
- **Úkoly:**
  - [x] **Data pro hledání v `build.py`** (`hledaci_data`, `katalog_hledani`): `docs/hledani/katalog.js` (`window.HLEDANI_KATALOG` – knihy s jazykem a rokem, kapitoly s foliem, hesla rejstříků, společný glosář s tvary originálu a počty výskytů v knihách) a plné texty `docs/hledani/<kniha>.js` (`window.HLEDANI_TEXT`), které se načítají až při dotazu – funguje i z `file://`; osiřelé texty smazaných knih build odstraní.
  - [x] **Stránka `hledani.html` + `hledani.js`:** pole s průběžným hledáním (bez ohledu na diakritiku), filtry Jazyk originálu / Století / Hledat v (vše, jen překlad, jen originál), shody v glosáři, kapitolách a rejstřících knih, úryvky se zvýrazněním a proklikem `<kniha>/index.html#/kap/<oddíl>/<blok>`, odkaz „Všech N výsledků v knize“ do hledání uvnitř knihy, detail hesla `#heslo/<id>` s odkazy do rejstříků knih; stav v hashi (sdílitelný odkaz).
  - [x] **Vyhledávací pole v hlavičce** `index.html` a `o-projektu.html` (formulář → `hledani.html?q=…`), odkaz „Hledání“ v menu všech stránek včetně čtečky knihy.
  - [x] **Datově řízené filtry knihovny na `index.html`:** Jazyk a Století generované z `KNIHY` (nový jazyk/století přibude sám), kombinovatelné s řazením, stav v hashi (`#jazyk=it&stoleti=17&raz=autor`), počet „N z M knih“.
  - [x] **Sdílené jádro `jadro.js`** (`bezDiakritiky`, `plain`, `najdiPozici`, `stoleti`, `esc`) pro čtečku, knihovnu i hledání – jedna implementace, parita s Pythonem dál testovaná.
  - [x] **Testy:** invarianty `docs/hledani/` (katalog ↔ knihy, počty bloků, indexy oddílů a stran, glosář jen z `zaklad.yaml`, žádné osiřelé texty, SEO `hledani.html`), build syntetické knihy (`test_build_data_pro_hledani`), čisté funkce `hledani.js` a `jadro.stoleti` v Node.js.
- **Dotčené soubory:** `nastroje/build.py`, `nastroje/web/{jadro.js,hledani.js,hledani.html,index.html,o-projektu.html,kniha.html,app.js,app.css}`, `testy/`.
- **Definition of Done:** ✅ Splněno (36/36 testů OK, `over_strany.py --prisne` 0 chyb, `build.py --prisne` OK; v prohlížeči ověřeno hledání, filtry, detail hesla, proklik na blok v knize a mobilní zobrazení).

---

### ✅ Fáze 5 — Výkon, optimalizace médií a SEO (škálování do budoucna) *(HOTOVO)*

**Cíl:** Připravit projekt na další růst (15–30+ knih) při zachování rychlého načítání a lepší dohledatelnosti z vyhledávačů.

- **Úkoly:**
  - [x] **Optimalizace obrázků (C3):**
    - [x] Vytvořen `nastroje/optimalizuj_obrazky.py` (Pillow: progresivní JPG `q=78`, max. šířka 1200 px, bezztrátová komprese PNG + odstranění zbytečného alfa kanálu, režim `--zkouska`).
    - [x] Spuštěno nad všemi 8 knihami: 207/265 obrázků zmenšeno z `68,20 MB` → `56,27 MB` (−17,5 %; `docs/` celkem `65,99 MB`).
    - [x] Do `nastroje/over_strany.py` přidáno varování při velikosti obrázku nad `500 kB`.
  - [x] **Škálování velkých `data.js` (C2):**
    - [x] Knihy s `>= 1 000` bloky ukládají bloky po 250 ks do `casti/cN.js?v=<hash>` s dynamickým načítáním přes `<script>` (`window.EDICE_CAST`) — plně kompatibilní s `file://` (`solms-1559/data.js`: `3 291 kB` → `619 kB`).
    - [x] Přidány testy `castiProRozsah` a ověření úplnosti všech částí v `testy/`.
  - [x] **SEO a sdílení odkazů (C4):**
    - [x] Přidáno `url` v `projekt.yaml` a `seo_hlava()` v `build.py` (`<meta name="description">`, Open Graph, Twitter card, `canonical`) do `index.html`, `o-projektu.html` i `kniha.html`.
    - [x] Automatické generování `docs/sitemap.xml` a `docs/robots.txt` + pokrytí testy.
- **Dotčené soubory:** `projekt.yaml`, `nastroje/build.py`, `nastroje/optimalizuj_obrazky.py`, `nastroje/over_strany.py`, `knihy/*/obrazky/*`, `nastroje/web/{index.html,o-projektu.html,kniha.html,app.js}`, `testy/*`, `README.md`.
- **Definition of Done:** ✅ Splněno (19/19 testů OK, `over_strany.py --prisne` 0 chyb, `build.py --prisne` OK).

---

## 4. Rychlá matice priorit a stav postupu

| Fáze | Stav | Hlavní přínos | Náročnost | Závislost |
|---|---|---|---|---|
| **Fáze 0** — Testy, validace, CI | ✅ Hotovo | Ochrana proti regresím v 1 740 stranách | Malá–střední | žádná |
| **Fáze 1** — Opravy chyb (A1, A3–A10) | ✅ Hotovo | Okamžité odstranění viditelných bugů a XSS | Malá | po Fázi 0 |
| **Fáze 2** — Refaktoring a úklid | ✅ Hotovo | Čistý kód, uklizená `nastroje/`, sjednocení agenti | Malá–střední | po Fázi 0 |
| **Fáze 3** — UX, mobil, přístupnost | ✅ Hotovo | Funkční mobilní čtení a dotykové tooltipy | Střední | po Fázi 2 |
| **Fáze 4** — Sdílený glosář + globální hledání | ✅ Hotovo | Konec terminologického driftu + hledání v knihovně | Střední–vyšší | po Fázi 0 a 2 |
| **Fáze 5** — Výkon, obrázky, SEO | ✅ Hotovo | Rychlost u velkých knih a vyhledatelnost | Střední–vyšší | po Fázi 0 |

**Doporučení pro nejbližší krok:** všechny fáze plánu jsou hotové; zbývá dořešit otevřené terminologické otázky v `glosar/REVIZE_GLOSARE.md` (B4–B6, C, E) a pokračovat v ručním ověřování stran.
