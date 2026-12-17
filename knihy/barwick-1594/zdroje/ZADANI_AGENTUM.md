# Společné zadání pro agenty – Humfrey Barwick, A Breefe Discourse (Londýn, asi 1594)

Projekt: `C:\Projects\RT\MilitaryManuals` (Windows; Python spouštěj `python -I`, v Pythonu nastav
`sys.stdout.reconfigure(encoding='utf-8')`; soubory zapisuj v UTF-8). Kniha: `knihy/barwick-1594`.
Nejdřív přečti: `PRAVIDLA_PREKLADU.md`, `knihy/barwick-1594/kniha.yaml` (hlavně `poznamky_k_prekladu` – zdroj,
struktura, marginálie, terminologie) a přehled glosáře `python -I nastroje/glosar_io.py knihy/barwick-1594`.

## ORIGINÁL JE ANGLICKY
Pole **`de` obsahuje anglický text** (název pole je historický, znamená „originál“), `{Termín}` v `cs` je anglický
tvar z tisku. Německá pravidla OCR a terminologie neplatí – platí `kniha.yaml`. Vzorem jsou anglické knihy
**`knihy/smythe-1590`** (Barwick na Smytha přímo odpovídá a cituje ho – drž se jeho terminologie a podívej se,
jak tam vypadají strany, marginálie a poznámky) a `knihy/barret-1598`.

## Strany, text a sken
- Strany jsou kostry (`stav: chybi_original`, `bloky: []`). Pole `id`, `list`, `strana`, `sken` neměň.
  `titul` (sken 0); úvod `u002r` … `u007r` (list [N] r = sken 2N − 2); rozpravy `001r` … `026v` (list N r =
  sken 2N + 12); skládaná tabule `tab-01` (sken 66); `027r` … `035r` (list N r = sken 2N + 14).
- **Text originálu: ruční přepis EEBO-TCP** `knihy/barwick-1594/zdroje/tcp/NNNN.txt` (NNNN = sken na 4 číslice).
  Značení: `# ` = nadpis, prázdný řádek = nový odstavec, `[[marginálie: …]]` = tištěná glosa na okraji vložená
  u místa, kde stojí, `[…]` = v TCP nečitelné, `[[obrazec: …]]` = obrázek. Slova rozdělená na konci řádku jsou
  spojená, ligatura „ee“ černého písma (TCP „thrée“) je už převedená na „ee“. Přepis TCP je spolehlivý – **ber ho
  jako základ `de`**, ale každou stranu zkontroluj se skenem: začátek a konec strany (slovo rozdělené přes hranici
  stran patří celé na stranu, kde končí), hranice odstavců, čísla, jména, `[…]` (dočti ze skenu), zkratky
  s vlnovkou (rozepiš: „the ̄“ → them/then podle smyslu, „ca ̄“ → can, „woma ̄“ → woman), marginálie.
  TCP i sken jsou stejné sazby („setting 2“); kdyby se lišily, platí sken a rozdíl uveď v poznámce a ve zprávě.
- **Sken** (mikrofilm, 6116 × 9348 px – VŽDY žádej zmenšenou šířku):
  `curl -sL -o <tvoje-podsložka-scratchpadu>/sNNN.jpg "https://iiif.archive.org/iiif/bim_early-english-books-1475-1640_a-breefe-discourse-conce_bavarick-h_1594%24<sken>/full/1500,/0/default.jpg"`
  a otevři ho Readem. Detail: `…%24<sken>/<x>,<y>,<w>,<h>/1400,/0/default.jpg` (souřadnice plného rozlišení;
  při šířce 1500 je měřítko ≈ 4,08). Při chybě 503 použij
  `https://archive.org/download/bim_early-english-books-1475-1640_a-breefe-discourse-conce_bavarick-h_1594/page/n<sken>_w1500.jpg`.
  Stahuj jen potřebné a dočasné obrázky po použití maž (jen ve své podsložce scratchpadu). PDF v `raw/` nepoužívej.
- OCR archivu `zdroje/ocr_ia/` je velmi špatné – nepoužívej ho.
- **Přepis `de`:** pravopis tisku podle TCP (u/v, i/j: vse, haue, Iohn, Caliuer; koncová -e; velká písmena podle
  tisku), VV/vv → w (jen jméno „la Novv / la Nowe“ ponech), ſ → s, & ponech. Kurzívu v `de` neznač. Vynech živé
  záhlaví („Certaine discourses of warre“ / „and vse of weapons.“), čísla listů, signatury a kustody. Iniciálu
  doplň do slova (TCP „ANd“ → „And“, „IT is“ → „It is“).
- **Rukopisné přípisky** (např. jméno „Robert Gordone“ na titulu) do `de` nepatří; smíš je zmínit v poznámce.

## Bloky
- **Odstavce** podle TCP/tisku. Odstavec přes hranici stran: na další straně `pokracovani: true`.
- **Nadpisy** (nevymýšlej další): úroveň 1 = titulní list, připsání lordu Hunsdonovi (u002r), předmluva „To all
  skilfull Captaines and Souldiours …“ (u004r), titul rozprav na 001r („Certaine discourses written by Humfry
  Barwicke …“), „Faults escaped“ (035r); úroveň 2 = „The second discourse“ … „The 18. Discourse“ a nadpisy
  obrazců na 032v a 033r. Dlouhé nadpisy připsání a předmluvy dej celé jako nadpis (cs zkráceně a věrně).
- **Marginálie:** v `de` je NEPIŠ do textu. K místu, kde stojí `[[marginálie: …]]`, dej v `cs` značku `[^n]`
  a do `poznamky` text `Marginálie: *<anglické znění>* – <český překlad>` (blok `|-`). Číslování poznámek na
  stránce průběžné od 1.
- **Podpisy** („H. Barwick.“) jako samostatný blok `odstavec` (zarovnání netřeba).
- **Obrázky:** tiskařský znak na titulu (`znak-0.jpg`), obrazce šiků de La Noue na 032v a 033r (`obrazec-79.jpg`,
  `obrazec-80.jpg`) a skládaná tabule `tab-01` (`tab-01.jpg`, sken 66) jako blok `obrazek` s výřezem z IIIF
  (šířka nejvýš 1200 px, uložit do `knihy/barwick-1594/obrazky/`) a podrobným `popis` (co ukazuje, přepis
  a překlad písmen a nápisů). Text kolem obrazců (vysvětlivky B, C, 1, 4 …) jsou odstavce. Ozdobné lišty,
  iniciály a vinětu na u003v (sken 5) nevyřezávej. **Tabule tab-01** je na mikrofilmu nafocená složená – vidět je
  jen pruh s vlnami moře; popiš, co je vidět, a v poznámce uveď, že obrazec obrany pobřeží proti vylodění
  (k textu na 026v „as by this figure may be seene“) je v tomto exempláři nečitelný. Rub tabule (sken 67) je prázdný.
- **Errata** (035r): nadpis „Faults escaped.“, položky jako `seznam` (cs: „Fol. 2, ř. 6: má být *40*“ …), opravy
  v `de` NEPROVÁDĚJ – na příslušné straně jen poznámka „Errata opravují na …“ (fol. N = list N, „pag. 2“ = verso).

## Překlad
- Věrný, čtivý (plynulost „středně“). Barwick píše hovorově, v dlouhých souvětích a v 1. osobě, často vypráví
  vlastní zážitky („I did see …“) – zachovej osobní tón a polemiku se Smythem; souvětí smíš rozdělit.
  Oslovení „your Lordship / your Honour“ = Vaše Milosti. Nutná doplnění do [hranatých závorek].
- Terminologie podle `kniha.yaml`, glosáře a `knihy/smythe-1590/zdroje/ZADANI_REVIZE.md` (oddíl Sjednocení).
  `{Termín z tisku}` **jen u termínů glosáře** (ověř ve výpisu `glosar_io.py`), při prvním výskytu na stránce,
  tvar přesně podle `de`. Kde glosář chybí, zvol překlad, drž ho v dávce a navrhni heslo do zprávy (glosář
  needituj).
- Čísla v `cs` arabsky; míry: pace = krok, foote = stopa, yard = yard, score = dvacet („24. score“ = 480 [kroků]),
  mile = míle, league = míle (francouzská); mince: pound = libra, crowne = koruna.
- **Poznámky**: osoby (Smythe, Sir Roger Williams, lord Hunsdon, Gray z Wiltonu, Wentworth, Guise, La Noue …),
  místa a události (obléhání Guînes a ztráta Calais 1558, Leith 1560, Le Havre 1563, St-Quentin 1557, Boulogne,
  Ardres, Pikardie, Nizozemí), dobové reálie (spor luk × palné zbraně, Armada 1588); nejasná místa; tiskové chyby
  v `de` ponech a vysvětli. Stručně.
- Poznámky obsahující „: “ piš v YAML jako blok `|-`.
- Překladatel nastaví `stav: prelozeno`; `overeno_clovekem` zůstává `false`.

## Výstup
- Edituj jen strany své dávky (a obrázky svých skenů); stranu před a za dávkou jen čti.
- Pomocné soubory a skeny jen ve **vlastní podsložce scratchpadu**. Ukládej stranu po straně.
- Po dokončení: `python -I nastroje/over_strany.py knihy/barwick-1594 <id …> --prisne` (s `PYTHONIOENCODING=utf-8`)
  – 0 chyb; `python -I nastroje/over_glosar_odkazy.py knihy/barwick-1594` – 0 nefunkčních odkazů.
- Zprávu ulož do `knihy/barwick-1594/zdroje/kontrola/preklad-<dávka>.md`: přehled stran (obsah stručně, kde
  začínají rozpravy), rozdíly TCP × sken, nejistá čtení, sporná místa (EN + CS + důvod), návrhy hesel (id, cs,
  anglické tvary, kategorie, pozn), osoby a místa, obrázky. Do odpovědi vrať shrnutí do 10 řádků.
