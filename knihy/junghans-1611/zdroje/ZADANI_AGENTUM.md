# Společné zadání pro agenty – Adam Junghans von der Olnitz, KriegsOrdnung zu wasser vnd Landt (Kolín 1611)

Projekt: `C:\Projects\RT\MilitaryManuals` (Python vždy `python -I`, `PYTHONIOENCODING=utf-8`; YAML zapisuj přes
`nastroje/yaml_io.py` `dump(obj, pathlib.Path(...))`, nikdy neotvírej soubor pro zápis předem). Kniha: `knihy/junghans-1611`.
Nejdřív přečti `PRAVIDLA_PREKLADU.md` a `kniha.yaml` (hlavně `poznamky_k_prekladu`). Závazný glosář:
`python -I nastroje/glosar_io.py knihy/junghans-1611` (✗ = zakázané varianty). Vzory hotových stran podobného obsahu:
úřady a soud `knihy/wintzenberger-1588/strany/`, `knihy/fronsberger-1564/strany/`, `knihy/solms-1559/strany/`;
smíš je porovnat kvůli terminologii, překládáš ale tento text.

## Zdroj
- Skeny v plném rozlišení (asi 1600 × 2200) jsou stažené:
  `C:/Users/houfe/AppData/Local/Temp/claude/s/869264491343/scratchpad/olnitz/hr/NNN.jpg` (NNN = sken, 3 číslice; strana N = sken N + 24).
  Nic nestahuj, složku `hr` neměň. OCR: `zdroje/ocr_bsb/NNNN.txt` (4 číslice) – pomůcka pro rychlost, plná chyb.
- **Každou stranu přečti ze skenu celou**: rozřež ji na 3 vodorovné pruhy s překryvem (vlastní podsložka scratchpadu
  `…/scratchpad/olnitz/<dávka>/`) a každý pruh otevři nástrojem Read. OCR oprav slovo po slově; drobné a sporné místo zvětši.
  Čísla, jména, částky, nadpisy a první i poslední řádek ověř dvakrát. Nedomýšlej slova podle smyslu bez opory ve skenu.

## Přepis (`de`)
- Pravopis tisku zachovej (vnd/vnnd, auff, Proffoß, Munsterschreiber, Arkoley, Leytenampt), ſ → s, ß a u/v, i/j podle tisku,
  zkratky rozepiš (vñ → vnd, ē → en/em, dz → das, ꝛc. → etc., Herꝛ → Herr), iniciálu doplň do slova (*DEr*, *WJr*).
  Přehlásky podle tisku (ü, ö, ä). Zjevnou tiskovou chybu ponech a vysvětli v poznámce.
- Vynech živé záhlaví, čísla stran, signatury a kustody. Slovo rozdělené přes hranici stran patří celé na stranu, kde končí;
  první slovo další strany si přečti a návaznost ohlídej. Pokračující odstavec má `pokracovani: true`.
- Odstavce 1 : 1 podle tisku. Nadpisy podle úrovní v `kniha.yaml`; víceřádkový nadpis = jeden blok; číslo nad nadpisem patří do něj.
- **Dvousloupcové strany** (např. soupis Armady s. 28–34): nejdřív celý levý sloupec, potom pravý.
- **Tabulky a rejstříky** (`tabulka`): sloupce a řádky přesně podle tisku, záhlaví (i sázené na výšku) jako první řádek; prázdná
  buňka = ''. Krátké dvojice „položka – číslo“ také jako tabulka. Číselný zápis tisku ponech v `de` (iij½, 12. fl.),
  v `cs` česky (3½, 12 zl.). Součty přepočti; nesedí-li, ponech tisk a dej poznámku.
- **Obrázky**: dřevořez, kresba šiku nebo obrazec z písmen a teček = blok `obrazek`, `soubor: drevorez-NNN.jpg` (NNN = sken,
  3 číslice; další na téže straně `drevorez-NNNb.jpg`, `c`…), `popis` česky: co ukazuje, přepis i překlad popisků
  a počty řad. Obrazec nepřepisuj do textu; souvislý text vedle obrazce je samostatný odstavec. Zdobné iniciály neuváděj.
  Soubor nevytvářej; do zprávy napiš přibližný výřez v pixelech skenu (x, y, šířka, výška).
- Hranice obrázku a textu: popisky přímo v obrazci patří do `popis`, věty do odstavců.

## Překlad (`cs`), stav `chybi_original` → `prelozeno`
- Věrný, úplný, přirozená čeština; plynulost „středně“: přetížená souvětí rozděl, tón vojáka a písaře (přísloví, jadrné
  obraty) zachovej. Přísahy, řeči velitelů a soudní formule mají znít slavnostně, ale srozumitelně.
- Terminologie podle glosáře a `kniha.yaml`. `{Tvar z tisku}` při prvním výskytu na straně, opsaný přesně z `de` téže strany.
  Běžná slova a vlastní jména do `{}` nedávej. *Schelm* = padouch (u zběha a bezectného), ne „šelma“.
- Vlastní jména v ustálené české podobě; u španělských lodí a velitelů Armady přelož jména světců česky, jména velitelů piš
  v ustálené podobě (Diego Flores de Valdés) a podobu tisku dej do poznámky, liší-li se výrazně.
- Rozlišuj, kdo mluví (profous, rychtář, řečník obžaloby či obžalovaného, přísedící); podmět nedomýšlej, nejasnost uveď.
- Falešní přátelé: *Knecht* = pacholek/lancknecht, *billich* = po právu, *schlecht* = prostý, *Vrlaub* = propuštění/svolení,
  *etwan* = někdy, *vielleicht* podle kontextu, *freyen* = svobodně, *mögen* = moci, *Recht* = soud i právo, *gemein* =
  obecný i obec (shromáždění mužstva), *Partey* = strana/oddíl, *Commis* = komis (příděl potravin).
- Poznámky `[^n]` jen v `cs`, text v `poznamky`: osoby, události, míry, tiskové chyby, nejisté čtení; krátce. Neopakuj glosář.
  Fakt, který si nemůžeš ověřit, označ jako pravděpodobný, nebo ho vynech. Text poznámky s „: “ zapisuj přes `dump`.

## Výstup
- Edituj jen strany své dávky; sousední jen čti. `id`, `list`, `strana`, `sken`, `overeno_clovekem` neměň. Glosář, `kniha.yaml`
  ani jiné soubory neupravuj, nic necommituj. Ukládej po každé straně.
- Na konci `python -I nastroje/over_strany.py knihy/junghans-1611 <všechna id> --prisne` (0 chyb kromě chybějících
  `drevorez-*.jpg`) a `python -I nastroje/over_glosar_odkazy.py knihy/junghans-1611` (nefunkční odkazy své dávky oprav
  na tvar, který glosář zná, nebo `{}` odstraň a navrhni heslo).
- Zpráva `zdroje/kontrola/preklad-<dávka>.md`: nejistá čtení (strana, de, důvod), sporný výklad, chyby součtů, výřezy
  obrázků, návrhy hesel (tvar → česky). Do odpovědi shrnutí do 10 řádků.
