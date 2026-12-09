# Společné zadání pro agenty – Albrecht von Preußen, Kriegsordnung (rukopis, Královec 1555)

Projekt: `C:\Projects\RT\MilitaryManuals` (Windows; Python spouštěj `python -I`, v Pythonu nastav
`sys.stdout.reconfigure(encoding='utf-8')`; soubory zapisuj v UTF-8, YAML přes `nastroje/yaml_io.py`
`dump(obj, pathlib.Path(...))` – nikdy neotvírej soubor pro zápis předem). Kniha: `knihy/albrecht-1555`.
Nejdřív přečti: `PRAVIDLA_PREKLADU.md` a `knihy/albrecht-1555/kniha.yaml` (hlavně `poznamky_k_prekladu` – zdroj,
písmo, struktura, obrazy, tabulky, závazná terminologie). Glosář: `python -I nastroje/glosar_io.py
knihy/albrecht-1555` (závazný; má přednost před kniha.yaml; hesla s „✗ nepoužívat“ dodržuj). Vzory hotových stran:
text `knihy/schwendi-1593/strany/120.yaml`, rejstřík `knihy/schwendi-1593/strany/rejstrik-1.yaml`, verše
`knihy/cornazzano-1520/strany/001v.yaml`, tabulka `knihy/cataneo-1574/strany/032v.yaml`, kresba šiku
`knihy/seldeneck-1480/strany/095r.yaml`, obrázek `knihy/schwendi-1593/strany/signet.yaml`.

## Rukopis
Ms. boruss. fol. 441 (SBB Berlín), věnovací exemplář pro polského krále Zikmunda II. Augusta, Královec 1555,
folio. **OCR NEEXISTUJE – celý německý text přepisuješ ze skenu.** Strany jsou už založené (`strany/<id>.yaml`,
`stav: chybi_original`, pole `sken` = číslo snímku SBB, `list` = foliace). Prázdné strany nejsou založeny.

**Skeny** (obrazový server SBB automatické dotazy odmítá – NEZKOUŠEJ ho):
- originál z PDF knihovny (nejlepší kvalita, šířka 1000 px): `C:\Users\houfe\AppData\Local\Temp\claude\8715394c39d65d7a\9fddb762-2bcc-4de7-8882-3687a60eb2f3\scratchpad\pre\pdf\p-NNN.jpg`, kde **NNN = sken − 1** (3 číslice; sken 47 = p-046.jpg) – jen ČÍST;
- tytéž strany v knize: `knihy/albrecht-1555/obrazky/sken-NNNN.jpg` (4 číslice, sken).
- **Výřez ×2** (bez něj písmo spolehlivě nepřečteš): `python -I C:\Users\houfe\AppData\Local\Temp\claude\8715394c39d65d7a\9fddb762-2bcc-4de7-8882-3687a60eb2f3\scratchpad\alb\vyrez.py <sken> <y0%> <y1%> <vystup.jpg> [x0% x1%]`
  – výstup ukládej do vlastní podsložky scratchpadu (`...\scratchpad\alb\<dávka>\`) a čti nástrojem Read. Stranu
  čti po pásech asi 20–25 % výšky (s malým překryvem); nadpisy a okraje (marginálie) zvlášť.

## Přepis (pole `de`)
- Pravidla písma a pravopisu viz kniha.yaml (ſ → s, u/v, i/j podle rukopisu, zkratky rozepiš, iniciálu doplň).
  Rozlišuj pečlivě e/n/r, c/t, f/ſ, v/w, nn/m/ui, číslice 4/5/7 a 1/7. **Čísla, počty, částky a míry ověř dvakrát**
  – jsou to data. Slova nedomýšlej podle smyslu bez opory ve skenu; kde si nejsi jistý, napiš nejpravděpodobnější
  čtení a uveď ho v poznámce a ve zprávě („čtení nejisté“). Nečitelné = „[…]“.
- Odstavce 1 : 1 podle rukopisu (nový odstavec = odsazení / zdobný začátek řádku). Odstavec pokračující z předchozí
  strany má `pokracovani: true`. Verše (titul, rýmovaná předmluva, kartuše): odstavec = sloka / skupina veršů, verše
  oddělené `\n` (blok `|-`), jak je v rukopisu.
- Marginálie (poznámky na okraji) přepiš do `poznamky` s umístěním a v `cs` k nim dej `[^n]`.

## Překlad (pole `cs`) – stav `chybi_original` → `prelozeno`
- Věrný a čtivý, úřední a vojenský jazyk převeď do srozumitelné češtiny; dlouhá souvětí lze rozdělit. Verše přelož
  jako prózu po verších / skupinách (rým nevytvářej). Latina kartuše: překlad do češtiny.
- Terminologie podle glosáře a kniha.yaml; `{Termín z rukopisu}` jen u termínů, které glosář zná (ověř výpisem),
  při prvním výskytu na stránce, tvar přesně podle `de`. Běžná slova do `{}` nedávej.
- Poznámky `[^n]` (jen v `cs`, text v `poznamkach`): krátké a věcné – osoby, míry a měna, přepočty, nejasné dobové
  pojmy, nejistá čtení. Žádné spekulace vydávané za jistotu. Poznámky s „: “ piš jako blok `|-`.
- Kresby a tabulky podle oddílů OBRAZY a TABULKY A ROZPOČTY v kniha.yaml.
- Rejstřík (rejstrik-*): seznam položek s čísly listů; v `cs` odkaz `[[NNNr|položka]]` na list rukopisu (id má 3
  číslice + r, např. [[015r|…]]); ověř, že id existuje (`knihy/albrecht-1555/strany/`).

## Výstup
- Edituj jen strany své dávky; po každé straně ulož. Pomocné soubory jen ve **vlastní podsložce scratchpadu**.
- Po dokončení: `python -I nastroje/over_strany.py knihy/albrecht-1555 <id …> --prisne` – 0 chyb, žádná
  „poznámka bez odkazu“; `python -I nastroje/over_glosar_odkazy.py knihy/albrecht-1555` – nefunkční odkazy ve
  své dávce oprav na známý tvar, nebo `{}` odstraň (glosář needituj).
- Zpráva `zdroje/kontrola/preklad-<dávka>.md`: nejistá čtení (de + důvod), ověřené a chybné výpočty,
  terminologická rozhodnutí, termíny, které glosář nezná (návrh: tvar → český termín), stav hranic dávky
  (věta přes hranici stran).
- Do odpovědi shrnutí do 10 řádků.
