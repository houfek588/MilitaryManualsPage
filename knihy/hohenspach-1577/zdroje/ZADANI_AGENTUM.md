# Společné zadání pro agenty – Stanislaus Hohenspach, Kurtzer vnd notwendiger bericht der Feldtschreiberey (Heidelberg 1577)

Projekt: `C:\Projects\RT\MilitaryManuals` (Windows; Python spouštěj `python -I`, v Pythonu nastav
`sys.stdout.reconfigure(encoding='utf-8')`; soubory zapisuj v UTF-8, YAML přes `nastroje/yaml_io.py`
`dump(obj, pathlib.Path(...))` – nikdy neotvírej soubor pro zápis předem). Kniha: `knihy/hohenspach-1577`.
Nejdřív přečti: `PRAVIDLA_PREKLADU.md` a `knihy/hohenspach-1577/kniha.yaml` (hlavně `poznamky_k_prekladu` –
struktura, vzory rejstříků, závazná terminologie). Glosář: `python -I nastroje/glosar_io.py knihy/hohenspach-1577`
(závazný; má přednost před kniha.yaml). Vzory hotových stran: text `knihy/schwendi-1593/strany/120.yaml` (číslované
články), seznam `knihy/cleve-1558/strany/obsah-1.yaml`, tabulka `knihy/cataneo-1574/strany/032v.yaml`, obrázek
`knihy/schwendi-1593/strany/signet.yaml`.

## Kniha
Příručka pro polní (hejtmanské a přehlídkové) písaře, Heidelberg 1577, oktáv. Tisk je **foliován: list N r =
sken 2N + 19, N v = sken 2N + 20**; id strany `001r` = fol. 1 r (sken 21) … `036r` (sken 91, tiráž). Úvod: `titul`
(sken 5), `venovani-1` … `venovani-10` (skeny 7–16 = listy [2] r – [6] v; věnování tiskaře Jacoba Müllera rytíři
Clausi von Hattstatt). Skládaná tabule `wachtzedel` (sken 94). Prázdné strany jsou vynechány.

**Skeny** (obrazový server SBB automatické dotazy odmítá – NEZKOUŠEJ ho):
- plné rozlišení (šířka 1000 px) z PDF knihovny: `C:\Users\houfe\AppData\Local\Temp\claude\8715394c39d65d7a\9fddb762-2bcc-4de7-8882-3687a60eb2f3\scratchpad\hoh\pdf\iNNN.jpg` (NNN = sken, 3 číslice) – jen ČÍST, nemazat ani neměnit;
- tytéž strany v knize: `knihy/hohenspach-1577/obrazky/sken-NNNN.jpg` (4 číslice).
Prohlížej je nástrojem Read; drobné písmo zvětši výřezem (PIL crop + resize ×2) do vlastní podsložky scratchpadu.

**OCR:** `knihy/hohenspach-1577/zdroje/ocr_sbb.txt` – celý text v jednom souboru, **bez dělení na strany**
(řádky 1–330 titul a věnování, od ř. 331 text; strany začínají živým záhlavím „Feldſchreiberey.“ / „Vorrede.“ s
číslem listu, ne vždy čitelným). Svůj úsek najdi hledáním slov, která vidíš na skenu. OCR je středně kvalitní
(ſ, ꝛ, Ŋ, záměny písmen, rozpadlé seznamy a sloupce čísel) – **rozhoduje sken**.

## Překlad (prekladatel) – stav `chybi_original` → `prelozeno`
- Originál přepiš podle skenu s pomocí OCR: dobový pravopis ponech, „/“ (virgule) ponech, zkratky rozepiš podle
  kniha.yaml, živé záhlaví, čísla listů, signatury a kustody vynech, iniciálu doplň do slova. Slovo rozdělené přes
  hranici stran patří celé na stranu, kde končí. Odstavce 1 : 1 podle tisku; odstavec pokračující z předchozí
  strany má `pokracovani: true`.
- Nadpisy podle `kniha.yaml`; vzory rejstříků, výpočtů a listin podle oddílu VZORY v kniha.yaml (`seznam` /
  `tabulka`, jména ponech, součty přepočítej a nesoulad uveď v poznámce). „Das blat ist lär.“ (prázdný list ve vzoru
  rejstříku) přepiš jako odstavec.
- Překlad věrný a čtivý, úřední a účetní jazyk převeď do srozumitelné češtiny. Terminologie podle glosáře a
  kniha.yaml; `{Termín z tisku}` jen u termínů, které glosář zná (ověř výpisem), při prvním výskytu na stránce, tvar
  přesně podle `de`. Běžná slova do `{}` nedávej.
- Poznámky `[^n]` (jen v `cs`, text v `poznamky`): krátké a věcné – osoby (Claus von Hattstatt, Leonhart Fronsperger
  a jeho Kriegsbuch, na který věnování odkazuje), měna (zlatý = 60 krejcarů = 15 baců), přepočty žoldu, nejasné
  dobové pojmy, odchylky čtení. Žádné spekulace vydávané za jistotu.
- `wachtzedel`: blok `obrazek` se souborem `sken-0094.jpg` a českým `popis`em (co tabulka zachycuje, nadpis,
  sloupce, počet řádků); čitelný text tabule (nadpis, legenda pod tabulkou) přepiš a přelož jako odstavce. Kde je
  písmo na skenu nečitelné, napiš to v popisu, nehádej.
- `036r`: tiráž (odstavec) + tiskařský signet jen zmínit v poznámce.
- Zpráva `zdroje/kontrola/preklad-<dávka>.md`: sporná čtení (DE + důvod), ověřené a chybné výpočty, terminologická
  rozhodnutí, termíny, které glosář nezná (návrh: tvar → český termín).

## Výstup
- Edituj jen strany své dávky; po každé straně ulož. Pomocné soubory jen ve **vlastní podsložce scratchpadu**.
- Po dokončení: `python -I nastroje/over_strany.py knihy/hohenspach-1577 <id …> --prisne` – 0 chyb, žádná
  „poznámka bez odkazu“; `python -I nastroje/over_glosar_odkazy.py knihy/hohenspach-1577` – nefunkční odkazy ve
  své dávce oprav na známý tvar, nebo `{}` odstraň (glosář needituj).
- Do odpovědi shrnutí do 10 řádků.
