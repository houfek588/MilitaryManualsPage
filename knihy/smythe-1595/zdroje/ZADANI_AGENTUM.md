# Společné zadání pro agenty – Sir John Smythe, Instructions, Obseruations, and Orders Mylitarie (Londýn 1595)

Projekt: `C:\Projects\RT\MilitaryManuals` (Windows; Python spouštěj `python -I`, v Pythonu nastav
`sys.stdout.reconfigure(encoding='utf-8')`; soubory zapisuj v UTF-8). Kniha: `knihy/smythe-1595`.
Nejdřív přečti: `PRAVIDLA_PREKLADU.md`, `knihy/smythe-1595/kniha.yaml` (hlavně `poznamky_k_prekladu` – zdroj,
struktura, marginálie, povely, terminologie) a přehled glosáře `python -I nastroje/glosar_io.py knihy/smythe-1595`.

## ORIGINÁL JE ANGLICKY
Pole **`de` obsahuje anglický text** (název pole je historický, znamená „originál“), `{Termín}` v `cs` je anglický
tvar z tisku. Německá pravidla OCR a terminologie neplatí – platí `kniha.yaml`. Vzorem je **`knihy/smythe-1590`**
(týž autor, tatáž terminologie – podívej se, jak tam vypadají strany, marginálie a poznámky; závazný je oddíl
„Sjednocení“ v `knihy/smythe-1590/zdroje/ZADANI_REVIZE.md`), dále `knihy/barret-1598` a `knihy/barwick-1594`.

## Strany, text a sken
- Strany jsou kostry (`stav: chybi_original`, `bloky: []`). Pole `id`, `list`, `strana`, `sken` neměň.
  `titul` (sken 0); `venovani-1` … `venovani-25` (sken 2–26, venovani-N = sken N + 1); `obsah-1` … `obsah-3`
  (sken 28–30); `errata` (sken 35); text `001` … `111` (strana N = sken N + 35) a `124` … `220` (strana N =
  sken N + 23; stránky 112–123 v tisku neexistují – číslování přeskakuje, nic nechybí).
- **Text originálu: ruční přepis EEBO-TCP** `knihy/smythe-1595/zdroje/tcp/NNNN.txt` (NNNN = sken na 4 číslice).
  Značení: `# ` = nadpis, prázdný řádek = nový odstavec, `[[marginálie: …]]` = tištěná glosa na okraji vložená
  u místa, kde stojí, `…` = v TCP nečitelné písmeno, `[…]` = nečitelné slovo či úsek, `x | y | z |` = řádek
  tabulky (errata). Slova rozdělená na konci řádku jsou spojená. TCP je pořízen z exempláře vydání 1594 (tytéž
  archy) – **ber ho jako základ `de`**, ale každou stranu zkontroluj se skenem: začátek a konec strany (slovo
  rozdělené přes hranici stran patří celé na stranu, kde končí), hranice odstavců, čísla, jména, `…` a `[…]`
  (dočti ze skenu), zkratky s vlnovkou (rozepiš: „cōmon“ → common, „thē“ → them/then podle smyslu), marginálie.
  Kdyby se TCP a sken lišily, platí sken a rozdíl uveď v poznámce a ve zprávě.
- **Věnování (`venovani-1` … `25`) TCP pro vydání 1595 NEMÁ** – vydání 1595 má věnování nově vysázené a zhruba
  pětkrát rozšířené. Přepisuj ho **ze skenu** slovo po slovu. `zdroje/tcp/venovani_1594.txt` je kratší znění
  z roku 1594: začátek a konec se shodují a řada vět také – smíš ho použít jako pomůcku při čtení, ale text
  `de` musí odpovídat skenu 1595 (pravopis, interpunkce, pořadí). OCR archivu (`zdroje/ocr_ia/`) je velmi špatné.
  Titulní list (sken 0) a obsah (sken 28–30) se od TCP 1594 také mohou lišit – rozhoduje sken.
- **Sken** (mikrofilm, 7733 × 11344 px – VŽDY žádej zmenšenou šířku):
  `curl -sL -o <tvoje-podsložka-scratchpadu>/sNNN.jpg "https://iiif.archive.org/iiif/bim_early-english-books-1475-1640_instructions-obseruatio_smythe-sir-john_1595%24<sken>/full/1500,/0/default.jpg"`
  a otevři ho Readem. Detail: `…%24<sken>/<x>,<y>,<w>,<h>/1400,/0/default.jpg` (souřadnice plného rozlišení;
  při šířce 1500 je měřítko ≈ 5,16). Pro přepis věnování si stáhni horní a dolní polovinu strany zvlášť ve
  větším rozlišení (např. `0,0,7733,5800/1600,` a `0,5500,7733,5844/1600,`). Při chybě 503 použij
  `https://archive.org/download/bim_early-english-books-1475-1640_instructions-obseruatio_smythe-sir-john_1595/page/n<sken>_w1500.jpg`.
  Stahuj jen potřebné a dočasné obrázky po použití maž (jen ve své podsložce scratchpadu). PDF v `raw/` nepoužívej.
- **Přepis `de`:** pravopis tisku (u/v, i/j: vse, haue, Iohn; koncová -e; velká písmena podle tisku; piquers,
  mosquetiers, harquebuziers), VV/vv → w, ſ → s, & ponech. Kurzívu v `de` neznač. Vynech živé záhlaví („The
  Epistle / Dedicatorie“, „Instructions and / Orders Militarie“, „Instructions for / enrolling and Mustring“,
  „The Table.“), čísla stran, signatury (A 3, ¶ 2) a kustody. Iniciálu doplň do slova (TCP „THE chiefe“ →
  „The chiefe“, „HOw“ → „How“).

## Bloky
- **Odstavce** podle TCP/tisku. Odstavec přes hranici stran: na další straně `pokracovani: true`.
- **Nadpisy** (nevymýšlej další): úroveň 1 = titulní list, věnování (venovani-1), obsah (obsah-1), errata,
  nadpis první části na 001 („Certen Instructions, obseruations and orders militarie …“) a druhé části na 179
  („Certen proceedinges and obseruations …“); úroveň 2 = nadpisy oddílů uvnitř částí (v TCP `# ` na stranách
  textu). Dlouhé nadpisy dej celé jako nadpis (cs věrně, smí být mírně zkrácený jen u titulu). Krátké glosy na
  okraji („How piquers …“) jsou marginálie, ne nadpisy.
- **Marginálie:** v `de` je NEPIŠ do textu. K místu, kde stojí `[[marginálie: …]]`, dej v `cs` značku `[^n]`
  a do `poznamky` text `Marginálie: *<anglické znění>* – <český překlad>` (blok `|-`). Číslování poznámek na
  stránce průběžné od 1. Věnování má marginálie také (odkazy na autory „Lib. 1. de Repub.“, shrnutí) – přepiš je
  ze skenu stejně.
- **Podpis a datum** věnování („From my house at Badewe in Essex …“, „Your louing friende, Io. Smythe.“) jako
  samostatné bloky `odstavec`.
- **Obsah** (`obsah-1` … `3`): každá položka je samostatný blok `odstavec` (de: „How Captaines … pag. 3.“; cs:
  „Jak mají kapitáni … str. 3“). Položka přes hranici stran: `pokracovani: true`.
- **Errata** (sken 35): nadpis + položky jako blok `seznam` (cs: „Str. 5, ř. 23: vypusť *And march*“ …). Opravy
  v `de` na stranách NEPROVÁDĚJ – na příslušné straně jen poznámka „Errata opravují …“ a překlad smí sledovat
  opravu. (Překladatel textové dávky: projdi errata na skenu 35 / `tcp/0035.txt` a poznámky doplň na své strany.)
- **Obrázky:** jen tiskařský znak na titulu (sken 0) jako blok `obrazek` `znak-0.jpg` (výřez z IIIF, šířka
  nejvýš 1000 px, uložit do `knihy/smythe-1595/obrazky/`) s popisem. Ozdobné lišty, iniciály a viněty
  nevyřezávej. Text v knize nemá jiné obrazce.

## Překlad
- Věrný, čtivý (plynulost „středně“). Smythe píše dlouhá, obřadná souvětí s mnoha vsuvkami a výčty; souvětí smíš
  rozdělit, ale neztrácej podmínky, výjimky a čísla – jde o přesné pokyny k šikování. **Čísla, počty řad
  a zástupů, rozměry a stránkové odkazy musí sedět.** Nutná doplnění do [hranatých závorek].
- **Povely** v uvozovkách přelož česky jako povel („Zavřete řady a zástupy!“), anglické znění zůstává v `de`.
- **Řady × zástupy:** rankes = řady (vedle sebe, napříč), files = zástupy (za sebou); „by frunt / by flankes“ =
  „na čele / v boku (do hloubky)“; „broad square“ = široký čtverec (šik širší než hluboký), „square of ground“
  / „square of men“ rozlišuj podle smyslu (čtverec terénu × čtverec mužů).
- Terminologie podle `kniha.yaml`, glosáře a `knihy/smythe-1590/zdroje/ZADANI_REVIZE.md` (oddíl Sjednocení).
  `{Termín z tisku}` **jen u termínů glosáře** (ověř ve výpisu `glosar_io.py`), při prvním výskytu na stránce,
  tvar přesně podle `de`. Kde glosář chybí, zvol překlad, drž ho v dávce a navrhni heslo do zprávy (glosář
  needituj).
- Míry: pace = krok, foote = stopa, yard = yard, inch = palec, ell = loket; mince: pound = libra, shilling = šilink.
- **Poznámky**: osoby (Alexander Severus, Platón, Vegetius, Caesar, La Noue, Karel V., Filip II., vévoda z Alby
  …), místa a události (Uhry a Turci, Nizozemí, Francie, Armada 1588), dobové reálie (domobrana hrabství, trained
  bands, spor luk × palné zbraně); nejasná místa; tiskové chyby v `de` ponech a vysvětli. Stručně.
- Poznámky obsahující „: “ piš v YAML jako blok `|-`.
- Překladatel nastaví `stav: prelozeno`; `overeno_clovekem` zůstává `false`.

## Výstup
- Edituj jen strany své dávky (a obrázky svých skenů); stranu před a za dávkou jen čti.
- Pomocné soubory a skeny jen ve **vlastní podsložce scratchpadu** `C:\Users\houfe\AppData\Local\Temp\claude\s\221499830651\scratchpad\sm-<dávka>`.
  Ukládej stranu po straně.
- Po dokončení: `python -I nastroje/over_strany.py knihy/smythe-1595 <id …> --prisne` (s `PYTHONIOENCODING=utf-8`)
  – 0 chyb; `python -I nastroje/over_glosar_odkazy.py knihy/smythe-1595` – 0 nefunkčních odkazů.
- Zprávu ulož do `knihy/smythe-1595/zdroje/kontrola/preklad-<dávka>.md`: přehled stran (obsah stručně, kde
  začínají oddíly), rozdíly TCP × sken, nejistá čtení, sporná místa (EN + CS + důvod), návrhy hesel (id, cs,
  anglické tvary, kategorie, pozn), osoby a místa. Do odpovědi vrať shrnutí do 10 řádků.
