# Společné zadání pro agenty – Walther Hermann Ryff, Der Geometrischen Büxenmeisterey (Norimberk 1558)

Projekt: `C:\Projects\RT\MilitaryManuals` (Windows; Python spouštěj `python -I`, v Pythonu nastav
`sys.stdout.reconfigure(encoding='utf-8')`; soubory zapisuj v UTF-8). Kniha: `knihy/ryff-1558`.
Nejdřív přečti: `PRAVIDLA_PREKLADU.md`, `knihy/ryff-1558/kniha.yaml` (hlavně `poznamky_k_prekladu`) a přehled závazné
terminologie `python -I nastroje/glosar_io.py knihy/ryff-1558`.

## Srovnání s Tartagliem (hlavní smysl této edice)
Ryffova kniha II je z velké části německý převod Tartaglii. Hotový český překlad Tartagliových Quesiti je v
`knihy/tartaglia-1554/strany/*.yaml` (italsky `de`, česky `cs`; kniha I střelba z děl od skenu 9, II koule z olova,
železa a kamene od skenu 62, III ledek a prach od 73, IV šiky od 85, V zaměřování od 108, VI opevnění a Turín od 127,
Gionta 140–154). Terminologie: `python -I nastroje/glosar_io.py knihy/tartaglia-1554`.
- Když Ryff překládá Tartagliu, **najdi odpovídající místo** (grep v českém i italském textu, např. „elevac“,
  „Turín“, „squadra“) a **převezmi tamní český termín**, aby šlo obě knihy porovnávat.
- U nadpisu každého oddílu, který odpovídá Tartagliovi, dej poznámku s paralelou: „Srov. Tartaglia, Quesiti,
  kniha I, quesito 3 ([[tartaglia]] list 5 r)“ – odkaz `[[…]]` mezi knihami nefunguje, piš jen text („Tartaglia,
  Quesiti I, 3, list 5 r“). Pokud jde o Nova scientia (1537), která v knihovně není, uveď to. Pasáže, které jsou
  Ryffovy vlastní (Vitruvius, zbrojnice, posádka), označ v poznámce jako samostatné.
- Do zprávy dej tabulku paralel (strany Ryff ↔ Tartaglia) a **terminologické rozdíly** (Ryff DE ↔ Tartaglia IT ↔
  zvolený český termín) – to je pro autora projektu nejcennější výstup.

## Strany
- Strany jsou kostry (`stav: chybi_original`, `bloky: []`). Pole `id`, `list`, `strana`, `sken` neměň.
  `titul` (sken 5, hlavní titul celého díla); kniha II: `001r` … `048v` (list N r = sken 2N + 211), druhá řada
  foliace `o-001r` … `o-044r` (list N r = sken 2N + 307).
- **Originál (`de`)**: výchozí je OCR `knihy/ryff-1558/zdroje/ocr_bsb/NNNN.txt` (NNNN = sken, 4 číslice), u švabachu
  místy chybné (ſ → f, x → r v „Büxen“, ü → u). **Každou stranu porovnej se skenem**:
  `curl -s -o <tvoje-podsložka-scratchpadu>/sNNN.jpg "https://api.digitale-sammlungen.de/iiif/image/v2/bsb00087691_<NNNNN>/full/1600,/0/default.jpg"`
  (NNNNN = sken na 5 číslic; plný sken asi 2336 × 3728 px) a otevři nástrojem Read; drobné písmo zvětši výřezem
  `…/bsb00087691_<NNNNN>/<x>,<y>,<w>,<h>/1200,/0/default.jpg`. Pravopis tisku zachovej, zkratky rozepiš, vynech živé
  záhlaví, číslo listu, signatury a kustody; slovo rozdělené přes hranici stran patří celé na stranu, kde končí.
  Ozdobné iniciály doplň do slova.
- **Bloky**: nadpisy podle `poznamky_k_prekladu`, odstavce 1 : 1 podle sazby, `pokracovani: true` u odstavce
  z předchozí strany. Rozhovor Architectus / Bawmeister: každá replika = blok, mluvčí tučně na začátku
  (**Architekt.** / **Stavitel.**). Výčty a tabulky jako `seznam` / `tabulka` se stejným počtem položek.
  Čísla, míry, proporce a výpočty přesně; tiskové chyby v `de` ponech a vysvětli.
- **Obrázky – vyřízni je sám.** Každý dřevořez (dělo, kvadrant, dráha střely, zdivo, bašta, plán Turína, šik) = blok
  `obrazek` se souborem `drevorez-<sken>.jpg` (druhý na téže straně `drevorez-<sken>b.jpg`) a českým `popis`
  (co ukazuje, přepis a překlad nápisů a písmen). Soubor: zjisti obdélník v plném skenu a stáhni
  `…/bsb00087691_<NNNNN>/<x>,<y>,<w>,<h>/<min(w,1200)>,/0/default.jpg` do `knihy/ryff-1558/obrazky/`; výsledek
  **otevři a zkontroluj**. Geometrické figury s písmeny popiš tak, aby text šel sledovat.
- **Překlad (`cs`)**: věrně a čtivě (plynulost „středně“), tón odborné příručky. `{Termín z tisku}` při prvním výskytu
  na stránce. Kde glosář chybí, zvol překlad (přednostně podle Tartaglii), drž ho v celé dávce a navrhni heslo do
  zprávy (glosář needituj).
- **Poznámky**: paralely s Tartagliem, osoby, místa, reálie, nejasná místa, tiskové chyby. Neopakuj výklad glosáře.
- Překladatel nastaví `stav: prelozeno`, kontrolor `stav: zkontrolovano`; `overeno_clovekem` zůstává `false`.

## Výstup
- Edituj jen strany své dávky; stranu před a za dávkou jen čti (návaznost vět).
- Pomocné soubory a skeny jen ve **vlastní podsložce scratchpadu**. Ukládej stranu po straně (při přerušení limitem
  se pokračuje od první strany, která ještě nemá stav `prelozeno`).
- Po dokončení: `python -I nastroje/over_strany.py knihy/ryff-1558 <id …> --prisne` – 0 chyb.
- Zprávu ulož do `knihy/ryff-1558/zdroje/kontrola/<preklad|revize>-<dávka>.md`: přehled stran, nejistá čtení ze skenu,
  sporná místa (DE + CS + důvod), obrázky, **paralely s Tartagliem a terminologické rozdíly**, návrhy hesel
  (id, cs, de, kategorie, pozn). Do odpovědi vrať shrnutí do 10 řádků.
