# Společné zadání pro agenty – Du Bellay, Instructions sur le faict de la guerre (Paříž 1553)

Projekt: `C:\Projects\RT\MilitaryManuals` (Windows; Python spouštěj `python -I`, v Pythonu nastav
`sys.stdout.reconfigure(encoding='utf-8')`; soubory zapisuj v UTF-8). Kniha: `knihy/dubellay-1553`.
Nejdřív přečti: `PRAVIDLA_PREKLADU.md`, `knihy/dubellay-1553/kniha.yaml` (hlavně `poznamky_k_prekladu` – zdroj,
struktura nadpisů, terminologie) a přehled glosáře `python -I nastroje/glosar_io.py knihy/dubellay-1553`.

## ORIGINÁL JE FRANCOUZSKY
Pole **`de` obsahuje francouzský text** (název pole je historický, znamená „originál“), `{Termín}` v `cs` je
francouzský tvar z tisku. Německá pravidla OCR (§ 2) a německá výchozí terminologie (§ 3) neplatí – platí
terminologie z `kniha.yaml`. Vzorem cizojazyčných knih je `knihy/cornazzano-1520` (italsky) a
`knihy/cataneo-1574` (anglicky); smíš se podívat, jak tam vypadají strany.

## Strany a sken
- Strany jsou kostry (`stav: chybi_original`, `bloky: []`). Pole `id`, `list`, `strana`, `sken` neměň.
  Id = foliace tisku (`012r`, `012v` …); foliace přeskakuje 85–88 (po `084v` je `089r`) – text navazuje.
- Text originálu: OCR e-rara `knihy/dubellay-1553/zdroje/ocr_erara/NNNN.txt` (NNNN = sken na 4 číslice). OCR je
  slušné, ale s chybami (u/n, c/e, ſ → f, slitá slova, živé záhlaví a číslo listu vmíchané do textu, kurziva).
  **Každou stranu porovnej se skenem** a přepis oprav podle něj.
- Sken: id strany e-rara najdeš v `zdroje/ocr_erara/ids.tsv` (sloupce sken, id). Obrázek:
  `curl -sL -o <tvoje-podsložka-scratchpadu>/sNNN.jpg "https://www.e-rara.ch/i3f/v20/<id>/full/max/0/default.jpg"`
  (asi 1350–1450 × 2100 px), výřez v nativních souřadnicích `…/<id>/<x>,<y>,<w>,<h>/<šířka>,/0/default.jpg`.
- Přepis: pravopis tisku (u/v, i/j podle tisku: liures, ueulent, iusques; souldars, faict), apostrofy a akcenty
  podle tisku (à, ès, aßauoir s ß → ss), `&` ponech, zkratky rozepiš (q̃ → que, cõ → con, ẽ → en, õ → on, ꝑ → per,
  ſ → s). Vynech živé záhlaví (PREMIER LIVRE DE LA / DISCIPLINE MILITAIRE), číslo listu, signatury (B iiij)
  a kustody. Slovo rozdělené přes hranici stran patří celé na stranu, kde končí. Iniciálu doplň do slova.
- Marginálie (pokud na okraji jsou) přelož do poznámky překladatele u příslušného odstavce.

## Bloky
- Odstavce 1 : 1 podle tisku (`odstavec`), odstavec přes hranici stran: na další straně `pokracovani: true`.
- Nadpisy: úroveň 1 = titul, obsah (Table), předmluva vydavatele (4 r), Proeme de l'autheur (5 r), knihy
  („Le premier liure …“ podle tisku, „S'ensuit le second liure“, „S'ensuit le tiers liure“); úroveň 2 = kapitola:
  nadpis v tisku je věta zakončená „Chap. I.“ – celá věta s číslem je jeden nadpis (cs „Jak by měl král vést své
  války silou vlastních poddaných. Kapitola I.“), úroveň 3 = drobné nadpisy uvnitř kapitol.
- Obsah (Table, 2 r – 3 v): seznam kapitol po knihách – nadpis knihy (úroveň 2) a `seznam` (de a cs stejný počet
  položek; čísla listů ponech).
- **Obrazce** (šiky z písmen, plány ležení, rozkládací obrazec): blok `obrazek` s výřezem celé sazby obrazce
  (`knihy/dubellay-1553/obrazky/obrazec-<sken>.jpg`, druhý na téže straně `obrazec-<sken>b.jpg`, šířka
  min(w, 1200)), výsledek otevři a zkontroluj. `popis` česky: co obrazec ukazuje, význam písmen a značek,
  přeložené nápisy (s originálem v uvozovkách). Popisky uvnitř obrazce se nepřepisují jako text.
  Rozkládací obrazec na sken 172 (dvojstrana 82 v – 83 r) dej celý na `082v` (nadpis nad obrazcem jako
  `nadpis` úrovně 3 nebo součást popisu); na `083r` jen blok `obrazek` se stejným souborem a popisem
  „Pravá polovina rozkládacího obrazce – popis viz [[082v|list 82 v]].“
- Tabulky v textu jako `tabulka`, výčty jako `seznam`.

## Překlad
- Věrný, čtivý (plynulost „středně“ – rozděl přetížená souvětí, zachovej autorovu 1. osobu a tón rádce
  králi). Vynechaný podmět nebo nutné doplnění do [hranatých závorek].
- Terminologie podle `kniha.yaml` a glosáře; `{Termín z tisku}` **jen u termínů glosáře** (hodnosti, útvary,
  zbraně, zbroj, opevnění, ležení), při prvním výskytu na stránce – NE u obecných slov. Kde glosář chybí, zvol
  překlad, drž ho v celé dávce a navrhni heslo do zprávy (glosář needituj). Římské reálie (legie, kohorta,
  manipul, hastati, principes, triarii, velites) podle glosáře; francouzské dobové (bandes, enseignes,
  gendarmerie, harquebouziers) česky dobově.
- **Závazné sjednocení (podle dávek A–K):**
  - capitaine general / general / chef general jako velitel královského vojska = „nejvyšší hejtman“
    `{Capitaine general}`; obecně a u antiky (Scipio, Hannibal, „chef d'armée“) = „vojevůdce“; nikdy „generál“,
    „vrchní velitel“.
  - lieutenant general = „generální místodržitel“ (bez `{}`).
  - capporal = „kaprál“ (velitel asi 85 mužů), dizenier = „desátník“, chef d'escouade = „velitel družstva“,
    chef de chambre = „velitel světnice“.
  - bataille = „bitva“ (střetnutí) / „hlavní voj“ (střed vojska), batailles = „voje“; enfans perduz = „ztracený
    houf“; estradiots = „stradioti“; princes = „principové“; harquebuziers d'ordonnance = „ordonanční arkebuzíři“;
    monstre = „přehlídka“; poincte = „klín“ (postavení) / „roh“ (část šiku).
  - Nadpis kapitoly v `cs` vždy končí „Kapitola I.“ (ne „Kap.“).
- Čísla: římské číslice tisku (XXV. pas) v `cs` arabsky („25 kroků“); míry: pas = krok, pied = stopa,
  toise = sáh, lieue = míle (francouzská).
- **Poznámky**: autoři a prameny (Polybios, Vegetius, Frontinus, Machiavelli – Arte della guerra, z níž kniha
  hojně čerpá; Cornazzano), antické osoby a bitvy, francouzské a italské války 1494–1544 (Marignano, Pavia,
  Ravenna, Cerignola, švýcarští a němečtí žoldnéři, Francouzské legie Františka I. z roku 1534), nejasná místa;
  tiskové chyby v `de` ponech a vysvětli. Stručně, neopakuj glosář.
- Poznámky obsahující „: “ piš v YAML v uvozovkách nebo jako blok `|-`.
- Překladatel nastaví `stav: prelozeno`, kontrolor `stav: zkontrolovano`; `overeno_clovekem` zůstává `false`.

## Výstup
- Edituj jen strany své dávky; stranu před a za dávkou jen čti (návaznost odstavců).
- Pomocné soubory a skeny jen ve **vlastní podsložce scratchpadu**. Ukládej stranu po straně (při přerušení
  limitem se pokračuje od první strany, která ještě nemá stav `prelozeno`).
- Po dokončení: `python -I nastroje/over_strany.py knihy/dubellay-1553 <id …> --prisne` – 0 chyb.
- Zprávu ulož do `knihy/dubellay-1553/zdroje/kontrola/<preklad|revize>-<dávka>.md`: přehled stran (hranice
  knih a kapitol), nejistá čtení, sporná místa (FR + CS + důvod), návrhy hesel (id, cs, francouzské tvary,
  kategorie, pozn), osoby a místa. Do odpovědi vrať shrnutí do 10 řádků.
