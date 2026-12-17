# Společné zadání pro agenty – Vegetius, Vier bücher der Ritterschafft (Augsburg 1529)

Projekt: `C:\Projects\RT\MilitaryManuals` (Windows; Python spouštěj `python -I`, v Pythonu nastav
`sys.stdout.reconfigure(encoding='utf-8')`; soubory zapisuj v UTF-8). Kniha: `knihy/vegetius-1529`.
Nejdřív přečti: `PRAVIDLA_PREKLADU.md`, `knihy/vegetius-1529/kniha.yaml` (hlavně `poznamky_k_prekladu` – zdroj,
znění, nadpisy, dřevořezy, terminologie), `knihy/vegetius-1529/glosar.yaml` a přehled glosáře
`python -I nastroje/glosar_io.py knihy/vegetius-1529`.

## Strany
- Strany jsou kostry (`stav: chybi_original`, `bloky: []`), založené `nastroje/zaloz_strany.py`. Pole `id`, `list`,
  `strana`, `sken` neměň. Id: `titul` (sken 1) a listy `002r` … `100v` (list [N] r = sken 2N − 1, [N] v = sken 2N).
- **Originál (`de`)**: výchozí je OCR `knihy/vegetius-1529/zdroje/ocr_bsb/NNNN.txt` (NNNN = sken, 4 číslice) – švabach
  ve dvou sloupcích, OCR místy chybné (ſ/f, u/n, ü/å, slitá a rozdělená slova, prohozené sloupce, zbytky iniciál).
  **Každou stranu porovnej se skenem**:
  `curl -s -o <tvoje-podsložka-scratchpadu>/sNNN.jpg "https://api.digitale-sammlungen.de/iiif/image/v2/bsb10140682_<NNNNN>/full/1600,/0/default.jpg"`
  (NNNNN = sken na 5 číslic) a otevři nástrojem Read; drobné písmo zvětši výřezem
  (`…/bsb10140682_<NNNNN>/<x>,<y>,<w>,<h>/1200,/0/default.jpg`; plný sken má asi 2190 × 3660 px). Stahuj jen potřebné,
  **disk C: je skoro plný** – dočasné obrázky po použití maž. Pravopis tisku zachovej (*vnd*, *Ritterschafft*,
  *Kryeg*, *yetzt*, *ů*), zkratky rozepiš (vñ → vnd, ē → en, ꝛc. → etc.), vynech signatury archů (A ij …) a kustody;
  slovo rozdělené přes hranici stran patří celé na stranu, kde končí. Ozdobné iniciály doplň do slova.
- **Bloky**: nadpisy (`uroven` podle `kniha.yaml`; nadpis kapitoly „Das erst Capitel“ + název kapitoly jako jeden
  nadpis), odstavce 1 : 1 podle sazby, `pokracovani: true` u odstavce, který přechází z předchozí strany (i z levého
  sloupce do pravého ne – sloupce jsou jeden tok textu). Seznamy kapitol na začátku knih jako `seznam` se stejným
  počtem položek v `de` i `cs`.
- **Dřevořezy**: na celostránkový dřevořez (a na každý obrázek v sazbě) dej blok `typ: obrazek`,
  `soubor: drevorez-<sken>.jpg` (druhý obrázek na téže straně `drevorez-<sken>b.jpg`) a `popis` – co výjev nebo stroj
  ukazuje (konstrukce, kola, střechy, háky, obsluha, krajina), všechny nápisy a písmena s přepisem a překladem
  (např. „MAVERBOR“ na skenu 64) a k jaké kapitole patří, pokud to lze z textu určit (Vegetius IV popisuje
  kočky, berany, věže, žebříky, mosty; přídavek ohňostroje a puškařství). Netvrď, co na obrázku není. Soubor
  obrázku nevyřezávej – výřezy udělá koordinátor nástrojem `vyrez_drevorezy.py`. Ozdobné rámy, iniciály a lišty
  nejsou samostatné obrázky (rám titulu a jeho výjev popiš v bloku obrázku na titulu, soubor `drevorez-1.jpg`).
- **Překlad (`cs`)**: věrně a čtivě – plynulost „středně“: dlouhá souvětí dělit na věty, kde to smysl dovolí, přirozený
  český slovosled. Překládáme NĚMECKÝ text; kde se odchyluje od latiny Vegetia (chyba, vynechávka, přídavek
  překladatele), přelož němčinu a poznamenej latinské znění (kniha, kapitola). Terminologie podle `kniha.yaml`
  a glosáře – hlavně **Ritter = voják** (ne rytíř), **Ritterschafft = vojenství / vojsko**, **Wagenburg = ležení**.
  `{Termín z tisku}` jen u tvarů, které glosář zná, při prvním výskytu na stránce, tvar přesně podle `de`. Kde
  glosář chybí, zvol překlad, drž ho v celé dávce a navrhni heslo do zprávy (glosář needituj).
- **Poznámky**: antické reálie a osoby (Cato, Celsus, Frontinus, Scipio, Hannibal, Lakedaimoňané …), nejasná místa,
  tiskové chyby (v `de` je ponech, vysvětli), odchylky od latiny. Stručně; neopakuj výklad glosáře.
  Poznámky obsahující „: “ piš v YAML jako blok `|-`.
- Překladatel nastaví `stav: prelozeno`; `overeno_clovekem` zůstává `false`.

## Výstup
- Edituj jen strany své dávky; stranu před a za dávkou jen čti (návaznost vět).
- Pomocné soubory a skeny jen ve **vlastní podsložce scratchpadu** – sdílené soubory přepisují jiní agenti.
  Ukládej stranu po straně (při přerušení limitem se tak nic neztratí).
- Po dokončení: `python -I nastroje/over_strany.py knihy/vegetius-1529 <id …>` (s `PYTHONIOENCODING=utf-8`, BEZ
  `--prisne`) – 0 chyb; varování „obrázek drevorez-… zatím neexistuje“ jsou v pořádku (výřezy doplní koordinátor);
  `python -I nastroje/over_glosar_odkazy.py knihy/vegetius-1529` – 0 nefunkčních odkazů.
- Zprávu ulož do `knihy/vegetius-1529/zdroje/kontrola/preklad-<dávka>.md`: přehled stran (kde začínají knihy
  a kapitoly, které strany jsou dřevořezy), nejistá čtení ze skenu, odchylky od latiny, sporná místa (DE + CS +
  důvod), návrhy hesel (id, cs, de, kategorie, pozn). Do odpovědi vrať shrnutí do 10 řádků.
