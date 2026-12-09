# Kritické zhodnocení projektu (`revize02`)

- **Datum:** 2026-12-03
- **Stav repozitáře:** větev `review01`, `projekt.yaml` → verze `5.1.0` (živý web na GitHub Pages ukazuje `5.0.0`)
- **Metoda:** čtení kódu, dokumentace, vygenerovaných `docs/*/data.js` a ukázkových stran (Ott 010r, Wintzenberger 020r).
  Testy ani build nebylo možné spustit (pracovní prostředí na počítači nenaběhlo kvůli nedostatku místa na disku).

**Shrnutí:** Technicky nadprůměrně povedený a dobře zdokumentovaný projekt, jehož hlavní problém není kód, ale
nepoměr mezi rychlostí strojové výroby obsahu a kapacitou lidského ověřování.

---

## 1. Mapa projektu

- **Co to je:** statická dvojjazyčná edice 8 raně novověkých vojenských příruček (6× DE, 2× IT), originál ↔ překlad,
  rejstřík, hledání, PDF; nasazení přes GitHub Actions na GitHub Pages.
- **Data:** 1 740 stran (1 strana tisku = 1 YAML v `knihy/<kniha>/strany/`), k tomu OCR, IIIF manifesty, zprávy agentů
  a výřezy dřevořezů (~57 MB obrázků).
- **Glosář:** třívrstvý (`glosar/zaklad.yaml` 957 hesel → `glosar/jazyky/{de,it}.yaml` → knižní výjimky),
  slučuje ho jediný `nastroje/glosar_io.py`.
- **Nástroje:** `build.py` (562 ř.), validátor `over_strany.py`, drobné skripty, `web/app.js` (869 ř.), 5 sad testů,
  3 agenti v `.claude/agents` (přepisovač, překladatel, kontrolor).
- **Tempo:** soubory 13. 11. – 2. 12. 2026 → 8 knih a verze 5.x za tři týdny.

| Kniha | Stran | Poznámek | Stav |
|---|---|---|---|
| Solms 1559 | 652 | 1 021 | vše `zkontrolovano` (strojově) |
| Tartaglia 1554 | 256 | 231 | 154 hotových, 102 prázdných (knihy VII–IX) |
| Fronsberger 1564 | 249 | 361 | strojově |
| Lavater 1651 | 164 | 287 | strojově |
| Della Valle 1528 | 158 | 281 | strojově |
| Wintzenberger 1588 | 111 | 206 | strojově |
| Ott 1530 | 82 | 184 | strojově |
| Bern 1615 | 68 | 40 | strojově |
| **Ověřeno člověkem** | **0 / 1 740** | | |

---

## 2. Co je opravdu dobré

- **Datový model.** Strana = soubor, blok = originál + překlad; zrcadlení se nerozjede, diffy jsou čitelné, stav strojové
  kontroly (`stav`) je oddělený od ověření člověkem (`overeno_clovekem`).
- **Poctivost vůči čtenáři.** Web jasně říká „překlad převážně AI“ a u každé strany ukazuje „neověřeno člověkem“;
  hlášení chyb přes formulář s předvyplněnou stranou.
- **Odborná úroveň.** Kontrolované strany jsou překladově slušné, poznámky věcné, chyby předlohy poctivě ponechané
  a vysvětlené. `SPORNA_MISTA.md` je výborný nástroj pro rozhodování člověkem.
- **Inženýrská kázeň.** Build bez závislostí kromě PyYAML, deterministický výstup, funguje na `file://`,
  test parity Python ↔ JS, CI s validací a testy před nasazením.

---

## 3. Kritické nálezy (podle závažnosti)

### 3.1 Nula ověřených stran a ověřování nestíhá výrobu
1 740 stran při 15–20 min/strana ≈ 450–580 hodin práce. Každá další kniha propast zvětšuje. Kontrolu dělá LLM po LLM
(korelované chyby), takže `zkontrolovano` neříká nic o odborné správnosti.

### 3.2 Pokyny agentům odkazují na starý glosář (skutečná chyba)
- `.claude/agents/prekladatel.md` (bod 2), `.claude/agents/kontrola-prekladu.md` (bod 2) a `PRAVIDLA_PREKLADU.md` § 3
  („Terminologie podle `glosar.yaml`“) odkazují jen na `knihy/<kniha>/glosar.yaml`.
- Po migraci na třívrstvý glosář mají knižní glosáře dohromady jen 78 hesel; závazná terminologie je v
  `glosar/zaklad.yaml` a `glosar/jazyky/<jazyk>.yaml`. Agent u nové knihy terminologii neuvidí – validátor sice hlásí
  `nepouzivat`, ale doporučený překlad agent nedostane.

### 3.3 Revize leží na nesloučené větvi a nikdy neprošla CI
HEAD je `review01` se 7 commity (testy, glosář, mobil, SEO). Workflow `.github/workflows/pages.yml` se spouští jen na
push do `main`, takže na tomto kódu CI nikdy neběželo. Živý web je na `5.0.0`, lokálně `5.1.0`. Fajfky v
`agy_revize01.md` jsou zatím jen tvrzení agenta.

### 3.4 Ochrana ověřených stran je jen slovní
Zákaz měnit strany s `overeno_clovekem: true` je jen v promptech. Řešení: při ověření ukládat otisk obsahu
(`overeno_otisk`), validátor pak hlásí chybu při každé změně ověřené strany.

### 3.5 Originál = OCR opravené LLM, bez systematického srovnání se zdrojem
Namátková kontrola (normalizovaný text strany vs. `ocr_bsb`) dává ~97 % shodu u obou stran a sedí délky – žádné
hromadné vymýšlení. Model ale dopisuje i to, co OCR nemá (např. švábské *ů* v *zů sůchen*). Doporučení: zařadit do
`over_strany.py` míru podobnosti `de` ↔ OCR s varováním pod prahem – levné a chytí vynechané či vymyšlené odstavce.

### 3.6 Licence
- Chybí `LICENSE` i deklarace licence překladů a poznámek → nikdo je nesmí legálně převzít.
- Lavaterův německý text je z DTA (CC BY-SA 4.0) – minimálně tato část musí být výslovně pod stejnou licencí.
- Skeny BSB mají podmínku NoC-NC a web zároveň žádá o dary – spíš šedá zóna, ale stojí za ověření (nejde o právní radu).

### 3.7 Obsah je pro vyhledávače neviditelný a špatně citovatelný
HTML knihy je prázdná kostra, text vykresluje JS přes `#` adresy; `sitemap.xml` má 10 URL. Řešení: build generuje
i statické HTML po kapitolách nebo stranách.

### 3.8 Drobnosti
- 102 prázdných stran Tartaglii je publikovaných jako strany „bez textu“.
- `.git` pack 141 MB – v historii zůstaly původní neoptimalizované obrázky; commity „add new book“ přidávají celou knihu najednou.
- `build_kniha()` je jedna funkce o ~210 řádcích; `app.js` monolit.
- `agy_revize01.md` leží v kořeni jako pracovní poznámka; `prvotni_zadani.txt` mluví o „anglickém originálu“.
- Della Valle má na kartě titul „Val“ – vypadá jako useknutý.

---

## 4. Doporučené pořadí kroků

1. Opravit odkazy na glosář v agentech a v `PRAVIDLA_PREKLADU.md`; spouštět CI (bez nasazení) i na pull requesty; sloučit `review01`.
2. Pozastavit přidávání knih a přesměrovat kapacitu na ověřování: nejdřív rozhodnout `SPORNA_MISTA.md`, pak náhodný
   vzorek stran z každé knihy → odhad chybovosti a jeho zveřejnění.
3. Otisk obsahu u ověřených stran a srovnání `de` ↔ OCR ve validátoru.
4. `LICENSE` (např. CC BY-SA 4.0 obsah + MIT kód) a statické HTML pro vyhledávače.
