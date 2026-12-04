# Kontrola tabulek – dávka C (Lochner 1557, Druhá knížka)

Strany `023v`–`030v` (sken 50–64), 15 stran, 406 řádků tabulky (14 × 27 + 28). Každá strana ověřena ve skenu
BSB v nativním rozlišení (výřezy horní/dolní poloviny tabulky, sporné buňky zvětšeny 3×). Všechny strany mají
`stav: zkontrolovano`, `overeno_clovekem: false`; `over_strany.py --prisne`: 15 stran, 0 chyb, 0 varování.

## Odchylky tisku od výpočtu

| strana | sken | řádek (knechti) | sloupec | tisk | výpočet | poznámka |
|---|---|---|---|---|---|---|
| 027r | 57 | 79 200 | do křídel | **229** | 239 (281² = 78 961) | [^1]; čtení jisté (2 bez spodní kličky, srv. 139 a 339 nad a pod) |
| 030r | 63 | 96 600 | v řadě | **210** | 310 | [^1]; zbytek 500 v tisku odpovídá řadě 310, jde o tiskovou chybu 2 místo 3 |

Obě hodnoty jsou přepsány v `de` i `cs` (v `cs` se značkou `[^1]`), poznámka uvádí tisk × výpočet.
Ostatní buňky, včetně čísel praporců u násobků 400 (149–250), odpovídají výpočtu. Počet řádků (27, na 030v 28),
první a poslední řádek všech stran sedí: 59 500 → 62 100, 62 200 → 64 800, …, 97 300 → 100 000. Poslední řádek
knihy: 250 | 100000 | 316 | 144. Pod tabulkou na 030v už není žádný další text.

Položky z `ocr_rozdily.txt` pro skeny 50–64 jsou až na dvě výše uvedené chyby OCR (6 ↔ 0, slepená čísla,
3 ↔ 2 apod.).

## Text vsazený do tabulky

Ve skenu se vyskytují dvě sazby (šablona ve stranách měla „Knechten … schlachtordnung gemacht / … Vnnd inn“):

- **A, „geschlossen“** (023v, 024r, 024v, 025r, 025v, 026v, 027v, 028r, 028v, 029r, 029v, 030v):
  `Auß solchen knechten ein geuierdte schlacht ordnung geschlossen / kommen inn ein gliedt.` + `Vnd in die flügel.`
  (malé „knechten“; tisk „sch|lacht ordnūg“, „flü=|gel“). V `cs` je teď „Sestaví-li se z tolika knechtů čtvercový šik, …“.
- **B, „gemacht“** (026r, 027r, 030r): `Auß solchen Knechten ein geuierdte schlacht ordnung gemacht / kommen inn ein gliedt.`
  + `Vnnd inn die flügel.` (tisk „ge=|uierdte“, „schlacht|ordnūg gemacht/“, „Ha=|ben.“). `cs` zůstává „Udělá-li se …“.
- „Haben.“ je všude kromě 028r, 028v a 029v. Tam je v tisku rozděleno „Ha|ben“ bez tečky (bez spojovníku
  i tečky), proto je v `de` přepsáno `Haben` bez tečky. „Mají.“ v `cs` je ponecháno.

## Sporná / nejistá místa

1. **„schlacht ordnung“ s mezerou**: v sazbě A je na řádku „lacht ordnūg“ viditelná mezera, v sazbě B je zlom
   řádku mezi „schlacht“ a „ordnūg“. Přepsal jsem to podle tisku jako dvě slova `schlacht ordnung`. Šablona měla
   `schlachtordnung`. Zadání zmiňuje jen spojení „sch lacht → schlacht“. Je potřeba sjednotit s dávkami A/B:
   buď všude `schlacht ordnung` (jako v tisku), nebo všude `schlachtordnung`.
2. **„Haben“ bez tečky** (028r, 028v, 029v): tečka za „ben“ ve skenu není vidět (sken 59, 60, 62).
   Navrhuji ponechat `Haben`, nebo doplnit `Haben.` kvůli jednotnosti.
3. **„geschlossen /“** na 028r (sken 59): virgule je slabě vytištěná, vypadá skoro jako čárka. Přepsal jsem ji jako `/`.
4. **„inn die“** na 027r a 030r: koncové „e“ v „die“ je u okraje sloupce poškozené. Čtu „die“.
5. **Záhlaví na 029v (sken 62)**: tisk má v posledním sloupci „Knetch“ (přesmyčka místo „Knecht“). Záhlaví podle
   zadání neměním, můžeš ale zvážit poznámku.
6. Čtení na hranici: 024r 63 400 / 251 / 399, 025v 71 300 / 267 / 11, 027r 80 800 / 284 / 144 (jednička slabá),
   029v 94 300 / 307 / 51 (bez první číslice, tedy 51), 030r 95 100 / 308 / 236 (prostřední 3 má sestupnou
   kličku, nejde o 2). Všechna tato čísla odpovídají výpočtu.

## Návrhy do glosáře

Žádné nové termíny. Text v tabulkách používá jen hesla, která už v glosáři jsou: Knecht, geuierdt, Schlachtordnung, Glied, Flügel.
