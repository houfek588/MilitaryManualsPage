# Kritická revize projektu a plán úprav (`agy_revize01`)

- **Projekt:** MilitaryManuals (Knihovna historických vojenských manuálů)
- **Revize k verzi:** `5.0.0` (`projekt.yaml`)
- **Rozsah projektu při revizi:** 8 knih, `1 740` YAML stran, `265` obrázků, `3 159` glosářových záznamů napříč knihami, `knihy/` `85,8 MB`, generované `docs/` `77,9 MB`
- **Ověřené prostředí:** Python 3 (`PyYAML`, `Pillow 10.0.1`), Node.js (`node`), bez nutnosti instalovat další závislosti (`pytest` není nainstalován → ideální je stdlib `unittest` + `node`)
- **Průběžný stav:** ✅ Fáze 0 a ✅ Fáze 1 hotové (16/16 testů v `testy/` OK, `over_strany.py --prisne` 0 chyb, `build.py --prisne` OK); další na řadě je **Fáze 2**.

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
| **A2** | ⬜ Zbývá | Vysoká | `nastroje/web/app.js` | **Tooltipy (`#bublina`) fungují jen na `mouseover`/`mouseout`.** Na mobilech a tabletech jsou odkazy na glosář, poznámky a zkrácené popisy nepoužitelné; nefungují pro ovládání klávesnicí (`focusin`/`focusout`), chybí `aria-describedby`, bublina se u spodního okraje obrazovky nepřeklápí nahoru a při najetí myší na odkaz uvnitř bubliny okamžitě mizí. |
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
| **C1** | ⬜ Zbývá | Vysoká | `knihy/*/glosar.yaml` | **Duplikace glosářů a terminologický drift.** Každá kniha drží vlastní úplnou kopii glosáře (`3 159` hesel celkem). Už nyní existuje ověřený rozpor: např. `basta` je přeložena jako `bašta` (Bern, Lavater) vs. `bolverk` (Fronsberger, Ott, Solms, Wintzenberger); `slechtic-od-del` jako `dělostřelecký šlechtic` vs. `šlechtic dělostřelectva`. Oprava definice se dnes musí ručně promítat do 8 souborů. |
| **C2** | ⬜ Zbývá | Střední | `docs/solms-1559/data.js` (`3 291 kB`) | **Synchronní načítání celé knihy v jednom souboru.** U největších titulů (`solms-1559`, `fronsberger-1564`) se při otevření jediné stránky blokujícím `<script>` stahuje a parsuje celá kniha najednou. Na pomalejším mobilním připojení to výrazně zpožďuje první vykreslení. |
| **C3** | ⬜ Zbývá | Střední | `knihy/*/obrazky/` (`265` souborů, až `788 kB`) | **Neoptimalizovaná obrazová data.** Několik knih obsahuje velké nekomprimované JPG/PNG (např. `della-valle-1528` až `788 kB`, `solms-1559` až `752 kB`, `lavater-1651` až `752 kB`, `fronsberger-1564` PNG až `574 kB`). Celá složka `knihy/` má `85,8 MB` (`docs/` `77,9 MB`). |
| **C4** | ⬜ Zbývá | Střední | `nastroje/web/kniha.html` + hash routing (`#/kap/...`) | **Neviditelnost pro vyhledávače a slabé sdílení odkazů.** Hash routing znamená, že Google ani sociální sítě nevidí jednotlivé kapitoly ani hesla glosáře; chybí Open Graph (`og:title`, `og:description`, `og:image`), `<meta name="description">` i `sitemap.xml`. |
| **C5** | ⬜ Zbývá | Nízká | `PRAVIDLA_PREKLADU.md:9`, `knihy/*/strany/*.yaml` | **Jazykově zavádějící klíč `de`.** I italské knihy (`della-valle-1528`, `tartaglia-1554`) používají pro originální text YAML klíč `de` (kvůli zpětné kompatibilitě s buildem). Do budoucna zvážit alias/podporu klíče `orig` při zachování kompatibility s `de`. |

---

### D. Uživatelský design (UX), přístupnost a informační architektura

| ID | Stav | Závažnost | Soubor / místo | Popis problému |
|---|---|---|---|---|
| **D1** | ⬜ Zbývá | Vysoká | `nastroje/web/index.html` | **Chybí vyhledávání napříč všemi knihami a filtrování knihovny.** V hlavičce rozcestníku už je připraven prázdný placeholder `<span class="hledat"></span>`, ale uživatel nemůže hledat pojem ani citát napříč celou knihovnou (8 knih) ani filtrovat knihy podle jazyka, století nebo tématu. |
| **D2** | ⬜ Zbývá | Střední | `nastroje/web/app.css:245` | **Ztráta ovládací lišty na mobilu.** Na obrazovkách `<= 820px` se `.hlava` přepíná na `position: static`, takže čtenář na mobilu během čtení dlouhé kapitoly ztrácí rychlý přístup k přepínači originálu, vyhledávání i navigaci. |
| **D3** | ⬜ Zbývá | Střední | `nastroje/web/app.js` (pohled `V.kap`, `V.obsah`) | **Chybí rychlá navigace v obsahu během čtení.** Čtenář se při čtení kapitoly nemůže podívat do postranního/vysouvacího obsahu bez opuštění stránky; v samotném TOC navíc chybí tlačítko „Rozbalit vše / Sbalit vše“. |
| **D4** | ⬜ Zbývá | Střední | `nastroje/web/app.css:11` | **Typografie dlouhých historických textů.** Proměnná `--serif` ukazuje na `--text` (`Open Sans`, bezpatkové písmo) a dlouhé pasáže historického originálu jsou vysázené kurzívou bezpatkovým písmem, což je při delším srovnávacím čtení únavnější než čitelný románský (případně patkový) řez s odlišením barvou/odsazením. |
| **D5** | 🟡 Částečně | Nízká | `nastroje/web/app.css` (`.predel`), `index.html` | **Vizuální šum v textu a duplicitní metadata na kartách.** ✅ Duplicitní souhrn stavu stran na kartách v `index.html` opraven; ⬜ zjemnění vizuální váhy `.predel` zbývá ve Fázi 3. |
| **D6** | ⬜ Zbývá | Nízká | `nastroje/web/app.css:200` | **Nevyužitý přepínač skrytí skenu.** CSS obsahuje připravené pravidlo `body.bez-sken`, ale UI nenabízí tlačítko, kterým by si čtenář v pohledu strany sken dočasně schoval (užitečné na menších monitorech). |

---

### E. Úklid repozitáře, mrtvý kód a AI agenti

| ID | Stav | Závažnost | Soubor / místo | Popis problému |
|---|---|---|---|---|
| **E1** | ⬜ Zbývá | Střední | `nastroje/` (18 skriptů na jedné úrovni) | **Smíchané produkční nástroje a jednorázové migrace.** Vedle jádra (`build.py`, `over_strany.py`, `overeno_clovekem.py`, `zaloz_strany.py`, `stahni_ocr_*.py`, `vyrez_drevorezy.py`, …) leží přímo v kořeni jednorázové importy a migrace (`migrace_sken_45899.py`, `import_md.py`, `import_lavater.py`, `import_bern.py`, `import_solms.py`, `solms_kostry_6_9.py`, `solms_plukovnik.py`). |
| **E2** | 🟡 Částečně | Střední | `nastroje/web/app.css` | **Mrtvé CSS, duplicity a roztříštěné media queries.** ✅ `.u1-zacatek` už je aktivně využito v tisku; ⬜ odstranění `--panel-sirka`, duplicitního `color:` u `.chip`/`a.term`, vyřešení `body.bez-sken` a sloučení 3 bloků `@media (max-width:820px)` zbývá ve Fázi 2. |
| **E3** | ⬜ Zbývá | Nízká | `nastroje/web/logo-original.png` (`116 kB`) | **Nepoužívaný zdrojový soubor v distribučních webových podkladech.** `build.py` jej zbytečně udržuje v `nastroje/web/`, přestože web používá `logo.png` (`6,3 kB`). |
| **E4** | ⬜ Zbývá | Nízká | `.claude/agents/` | **Zastaralí a duplicitní agenti.** `prekladatel.md` a `kontrola-prekladu.md` jsou psané natvrdo pro němčinu a BSB (nepočítají s italštinou ani jinými archivy); navíc v adresáři zůstaly per-book kopie (`kontrola-prekladu-bern.md`, `kontrola-prekladu-solms.md`, `prekladatel-solms.md`). |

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

### ⬜ Fáze 2 — Refaktoring, čištění kódu a úklid repozitáře

**Cíl:** Zjednodušit údržbu předtím, než budeme měnit UI a datovou vrstvu.

- **Úkoly:**
  - [ ] **Úklid `nastroje/` (E1):**
    - [ ] Přesunout jednorázové importy a migrace (`migrace_sken_45899.py`, `import_md.py`, `import_lavater.py`, `import_bern.py`, `import_solms.py`, `solms_kostry_6_9.py`, `solms_plukovnik.py`) do `nastroje/archiv/`.
    - [ ] Ponechat v `nastroje/` pouze aktivní výrobní a ediční nástroje.
    - [ ] Aktualizovat odkazy v `README.md` a `PRIDANI_KNIHY.md`.
  - [ ] **Odstranění balastu (E3):** přesunout nebo smazat nepoužívaný `nastroje/web/logo-original.png` (`116 kB`) mimo webové zdroje.
  - [ ] **Vyčištění `nastroje/web/app.css` (E2):**
    - [ ] Sloučit tři rozptýlené bloky `@media (max-width:820px)` do jednoho přehledného responzivního bloku.
    - [ ] Odstranit mrtvou proměnnou `--panel-sirka` a duplicitní deklarace `color:` v `.chip` a `a.term`.
    - [ ] Rozhodnout o `body.bez-sken`: buď jej v Fázi 3 napojit na přepínač v UI, nebo jej prozatím vyčistit.
  - [ ] **Zpřehlednění `nastroje/web/app.js`:**
    - [x] Oddělit čisté logické funkce (`normNem`, `normIt`, `bezDiakritiky`, `plain`, `vytvorNajdiHeslo`, `potomciOddilu`, `najdiPozici`) pro přímý import v Node.js testech bez narušení `file://`. *(Hotovo v rámci Fáze 0/1)*
    - [ ] Zpřehlednit zbylé vnitřní sekce (stav, renderer, pohledy, události).
  - [ ] **Sjednocení AI agentů v `.claude/agents/` (E4):**
    - [ ] Zobecnit `prekladatel.md` a `kontrola-prekladu.md` na vícejazyčný vstup (němčina + italština) a obecné archivy (BSB, e-rara, DTA, IA).
    - [ ] Archivovat nebo odstranit jednorázové per-book kopie (`*-bern.md`, `*-solms.md`), aby se nemusely udržovat paralelně.
- **Dotčené soubory:** `nastroje/*`, `nastroje/web/app.css`, `nastroje/web/app.js`, `.claude/agents/*`, `README.md`, `PRIDANI_KNIHY.md`.
- **Definition of Done:** Žádné duplicitní CSS bloky, čistý adresář `nastroje/`, testy z Fáze 0 stále 100% zelené, build generuje funkční web bez regrese.
- **Riziko:** Nízké až střední (hlavně opatrnost při úpravě `app.js`, aby zůstalo funkční `file://` načítání).

---

### Fáze 3 — UX, přístupnost (a11y) a mobilní čtenářský zážitek

**Cíl:** Proměnit web z dobře fungujícího desktopového nástroje v příjemnou, přístupnou čtečku na desktopu, tabletu i mobilu.

- **Úkoly:**
  1. **Přístupné a dotykové tooltipy / popovery (A2):**
     - Přepsat `#bublina` tak, aby reagovala na `click`/tap (na dotykových zařízeních), `focusin`/`focusout` (klávesnice) i hover s malou prodlevou zavření (aby šlo najet myší do bubliny a kliknout na odkaz v poznámce).
     - Přidat automatické překlápění polohy (nahoru/dolů + hlídání levého/pravého okraje viewportu), `role="tooltip"` / `aria-describedby` a zavírání klávesou `Escape`.
  2. **Kompaktní sticky lišta na mobilu (D2):**
     - Namísto `position: static` na `<= 820px` zavést úzkou jednořádkovou sticky hlavičku (zpět na obsah, rychlý přepínač originálu, tlačítko menu/hledání), aby čtenář neztrácel ovládání uprostřed kapitoly.
  3. **Navigace v obsahu během čtení (D3):**
     - Přidat vysouvací drawer (příp. na širokých obrazovkách volitelný postranní panel) s aktuálně vyznačenou kapitolou bez nutnosti opustit čtenou stranu.
     - V pohledu `V.obsah` přidat tlačítko „Rozbalit vše / Sbalit vše“.
  4. **Přepínač skrytí skenu (D6):**
     - Napojit existující `body.bez-sken` na tlačítko v pohledu strany (`V.strana`) s uložením preference do `localStorage`.
  5. **Čtenářská typografie a vizuální klid (D4, D5):**
     - Zvážit načtení patkového písma (nebo jemné typografické odlišení bez celoplošné kurzívy pro dlouhý historický originál) – ověřit čitelnost u dlouhých frakturových přepisů.
     - Zjemnit vizuální váhu `.predel` (čísel folií/stran) tak, aby sloužily jako nenápadná okrajová/průběžná orientace bez rozbíjení rytmu čtení.
- **Dotčené soubory:** `nastroje/web/app.js`, `nastroje/web/app.css`, `nastroje/web/kniha.html`, případně `nastroje/web/fonts.css` + fonty.
- **Definition of Done:** Plně ovladatelné klávesnicí i na 375px mobilním viewportu bez horizontálního přetékání; tooltipy fungují na dotyku i myši.
- **Riziko:** Střední (nutno ručně otestovat na desktopu, úzkém mobilním okně i v režimu tisku PDF).

---

### Fáze 4 — Datová architektura: sjednocený glosář a globální vyhledávání

**Cíl:** Zlikvidovat terminologický drift mezi knihami a naplnit prázdný potenciál úvodní stránky knihovny.

- **Úkoly:**
  1. **Sdílený glosář + knižní přepisy (C1):**
     - Zavést centrální slovníky podle jazyka originálu, např. `glosar/spolecny-de.yaml` a `glosar/spolecny-it.yaml` (příp. společný základ + jazykové vrstvy).
     - Knižní `knihy/<slug>/glosar.yaml` ponechat jen pro specifická hesla nebo cílené přepisy dané knihy (`build.py` provede deterministický merge: sdílený základ ← knižní přepis).
     - Provést jednorázový audit existujících 8 glosářů (začít ověřenými rozdíly `basta`, `slechtic-od-del`), rozhodnout kanonické překlady a zbytek přesunout do sdílené vrstvy.
     - Přidat do `testy/` kontrolu konfliktů a duplicitních aliasů v glosáři.
  2. **Vyhledávání napříč všemi knihami a filtry na `index.html` (D1):**
     - Rozšířit `build.py` o generování kompaktního globálního indexu (např. `docs/hledani-index.js` s normalizovaným textem kapitol/glosáře nebo lehkým náhledem pro rychlé celoknihovní hledání, plně funkční na `file://`).
     - Zapojit prázdný `<span class="hledat"></span>` v `index.html` a doplnit filtr knih podle jazyka (`DE` / `IT`), období (16. / 17. stol.) a stavu revize.
- **Dotčené soubory:** `glosar/*` (nové), `knihy/*/glosar.yaml`, `nastroje/build.py`, `nastroje/web/index.html`, `nastroje/web/app.css`, `testy/*`.
- **Definition of Done:** Jediná změna v centrálním glosáři se automaticky propíše do všech dotčených knih; z úvodní stránky lze vyhledat pojem napříč celou knihovnou a prokliknout se přímo na příslušnou stranu/kapitolu.
- **Riziko:** Střední (sloučení glosářů vyžaduje pečlivý diff nad všemi 8 knihami, aby se nezměnily záměrné historické odchylky konkrétního autora; je nutné předem zkontrolovat velikost výsledného globálního indexu).

---

### Fáze 5 — Výkon, optimalizace médií a SEO (škálování do budoucna)

**Cíl:** Připravit projekt na další růst (15–30+ knih) při zachování rychlého načítání a lepší dohledatelnosti z vyhledávačů.

- **Úkoly:**
  1. **Optimalizace obrázků (C3):**
     - Napsat jednorázový/opakovatelný skript (pomocí již nainstalovaného `Pillow`), který provede bezpečnou optimalizaci velkých PNG/JPG (převod fotorealistických/skenovaných PNG na kvalitní JPG/WebP, zmenšení zbytečně obřích rozlišení při zachování čitelnosti dřevorytů, odstranění EXIF).
     - Přidat do `over_strany.py` varování při překročení doporučeného limitu velikosti obrázku (např. `> 350 kB`).
  2. **Škálování velkých `data.js` (C2):**
     - U knih nad určitou hranici (např. `solms-1559` s `3,47 MB`) zvážit rozdělení na lehký `meta.js` (obsah + glosář + struktura kapitol pro okamžité vykreslení) a dynamicky načítané textové části po knihách/svazcích (fungující přes dynamický `<script>` tag, takže zůstane 100% kompatibilní s `file://`!).
  3. **SEO a sdílení odkazů (C4):**
     - Doplnit `<meta name="description">`, Open Graph (`og:title`, `og:description`, `og:image`) a `canonical` do generovaných `index.html`, `o-projektu.html` a `kniha.html`.
     - Vygenerovat `docs/sitemap.xml` a `docs/robots.txt` v `build.py`.
     - (Volitelně) V další iteraci zvážit generování statických vstupních HTML stránek pro jednotlivé knihy/kapitoly s okamžitým progresivním převzetím JS čtečkou.
- **Dotčené soubory:** `nastroje/build.py`, nový skript `nastroje/optimalizuj_obrazky.py`, `knihy/*/obrazky/*`, `nastroje/web/kniha.html`, `nastroje/web/index.html`, `nastroje/web/app.js`.
- **Definition of Done:** Viditelné snížení velikosti `docs/` (zejména u největších obrázků), rychlejší první načtení `solms-1559`, validní `sitemap.xml` a Open Graph náhledy při sdílení odkazu.
- **Riziko:** Střední až vyšší (rozdělení `data.js` na lazy-loaded části je citlivá architektonická změna — dělat až jako poslední krok s plným pokrytím testy z Fáze 0).

---

## 4. Rychlá matice priorit a stav postupu

| Fáze | Stav | Hlavní přínos | Náročnost | Závislost |
|---|---|---|---|---|
| **Fáze 0** — Testy, validace, CI | ✅ Hotovo | Ochrana proti regresím v 1 740 stranách | Malá–střední | žádná |
| **Fáze 1** — Opravy chyb (A1, A3–A10) | ✅ Hotovo | Okamžité odstranění viditelných bugů a XSS | Malá | po Fázi 0 |
| **Fáze 2** — Refaktoring a úklid | ⬜ Zbývá *(další)* | Čistý kód, uklizená `nastroje/`, sjednocení agenti | Malá–střední | po Fázi 0 |
| **Fáze 3** — UX, mobil, přístupnost | ⬜ Zbývá | Funkční mobilní čtení a dotykové tooltipy | Střední | po Fázi 2 |
| **Fáze 4** — Sdílený glosář + globální hledání | ⬜ Zbývá | Konec terminologického driftu + hledání v knihovně | Střední–vyšší | po Fázi 0 a 2 |
| **Fáze 5** — Výkon, obrázky, SEO | ⬜ Zbývá | Rychlost u velkých knih a vyhledatelnost | Střední–vyšší | po Fázi 0 |

**Doporučení pro nejbližší krok:** Pokračovat **Fází 2** (úklid `nastroje/` do `nastroje/archiv/`, vyčištění `app.css`, odstranění `logo-original.png` a sjednocení `.claude/agents/`), aby byla čistá základna pro UX úpravy ve Fázi 3.
