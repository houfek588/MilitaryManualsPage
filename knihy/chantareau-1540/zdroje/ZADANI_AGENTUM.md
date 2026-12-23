# Společné zadání pro agenty – Jacques Chantereau, Le miroir des armes militaires (rukopis, kolem 1540)

Projekt: `C:\Projects\RT\MilitaryManuals` (Windows; Python spouštěj `python -I`, v Pythonu nastav
`sys.stdout.reconfigure(encoding='utf-8')`; soubory zapisuj v UTF-8). Kniha: `knihy/chantareau-1540`.
Nejdřív přečti: `PRAVIDLA_PREKLADU.md`, `knihy/chantareau-1540/kniha.yaml` (hlavně `poznamky_k_prekladu` –
zdroj, struktura, obrazce, terminologie) a přehled glosáře `python -I nastroje/glosar_io.py knihy/chantareau-1540`.

## ORIGINÁL JE FRANCOUZSKÝ RUKOPIS
Pole **`de` obsahuje francouzský text** (název pole je historický, znamená „originál“), `{Termín}` v `cs` je
francouzský tvar z rukopisu. Německá pravidla OCR (§ 2) a německá terminologie (§ 3) neplatí – platí terminologie
z `kniha.yaml`. Vzorem francouzské knihy je `knihy/dubellay-1553` (stejná doba a prostředí; smíš se podívat, jak
tam vypadají strany a poznámky, a drž se jejích termínů). **OCR neexistuje** – text čteš ze snímku.

## Strany a snímky
- Strany jsou kostry (`stav: chybi_original`, `bloky: []`). Pole `id`, `list`, `strana`, `sken` neměň.
  `titul` (fol. 1 r), `001v` (dedikační kresba), `002r` … `030v`, `031r` … `040v` (skládané tabule; líc =
  rozložený snímek), `041r`. Snímek stránky = pole `sken` (číslo zobrazení Gallica „f“).
- **Gallica blokuje automatický přístup (Cloudflare) – NEPOUŽÍVEJ ji a nic neobcházej.** Jediný zdroj je PDF
  celého rukopisu stažené ručně z Gallica (ark:/12148/btv1b10509400n) a uložené v `raw/` (složka není v gitu). Když tam
  není, požádej o ně uživatele a bez něj sken neověřuj. **Strana PDF = sken + 2.** Obrázek stránky v plném rozlišení (asi 970 × 1536 px, u skládaných
  tabulí asi 1300 × 1024 px) vytáhni do své podsložky scratchpadu:
  `pdfimages -f <sken+2> -l <sken+2> -j "raw/<soubor>.pdf" <tvoje-podsložka>/s<sken>` → `s<sken>-000.jpg`
  a otevři ho Readem. Na detail vyřízni část a zvětši ji (PIL, `Image.LANCZOS`, 2–3×). Hlášku „MiKTeX requires
  Windows 10“ ignoruj.
- **Disk C: je skoro plný** – dočasné obrázky po použití mazej (jen ve své podsložce scratchpadu).

## Přepis rukopisu
- Humanistická kurzíva, dobře čitelná; nadpisy a první řádky kapitálou. Pravopis rukopisu zachovej (u/v, i/j:
  ieunesse, vtile, auoir; faict, souldars; velká písmena podle rukopisu), **akcenty nedoplňuj**, apostrof doplň
  podle smyslu (m'a, qu'il, d'oysiuete, l'ennemy). Zkratky rozepiš: vlnovka / čárka nad samohláskou → n/m
  (itentiō → intention, grādes → grandes, aiseemēt → aiseement), vře / vre se zkratkou → vostre, nře → nostre,
  q̃ → que, p̃ / ꝑ → par / per / pre podle smyslu, ⁊ / & → & (ponech). Iniciálu doplň do slova.
- Rukopis dělí věty tečkami uprostřed řádku i tam, kde by stála čárka: v `de` je převeď na čárky nebo tečky
  podle smyslu (střídmě), jinak interpunkci neměň.
- Pozdější foliaci (číslo vpravo nahoře), knihovní signatury (Colbert 2687, Regius 7112.3.3) a razítko
  „Bibliotheca regia“ nepřepisuj – zmiň je jen v poznámce na titulu / tam, kde jsou.
- Co nejde přečíst, označ `[…]` a uveď ve zprávě. Nejisté čtení `[slovo?]`.

## Bloky
- **Odstavce** podle rukopisu (nový odstavec = nová iniciála nebo odsazení). Odstavec přes hranici stran: na
  další straně `pokracovani: true`. Slovo rozdělené přes hranici stran patří celé na stranu, kde končí.
- **Nadpisy** (nevymýšlej další): úroveň 1 = titul (fol. 1 r) a věnování („Au tresillustre et treschrestien Roy
  …“); úroveň 2 = nápisy v kartuších nad obrazci („Bataillon de troys cent picquiers. Armez de arquebusiers sus les
  helles.“) a případné vlastní nadpisy oddílů, pokud je rukopis má.
- **Obrazce** (kresby šiků): blok `obrazek` se souborem `obrazec-<sken>.jpg` (druhý na stránce
  `obrazec-<sken>b.jpg`) uloženým do `knihy/chantareau-1540/obrazky/` – výřez z obrázku stránky (PIL crop, JPEG
  kvalita 90, šířka jako originál, nejvýš 1600 px; nezvětšuj). Výřez má obsahovat celý obrazec včetně nápisů FRONC
  / FLANC / HELLE a ozdobného rámu kolem obrazce, ale ne kartuši s textem, která je přepsaná zvlášť (když jsou
  kartuše a obrazec propletené, vyřízni celek). Ke každému `popis` česky: tvar šiku, počet řad a mužů v řadě
  (spočítej, a porovnej s textem; nesoulad do poznámky), co značí písmena (p = pikenýři, a = arkebuzíři, h =
  halapartníci, o = … – podle textu; nevíš-li, napiš to), barevná písmena (např. velké A A uprostřed = prapory?),
  nápisy s překladem. Písmena obrazce do `de` nepřepisuj.
- **Skládané tabule** (031r … 040r): celý rozložený list jako jeden obrázek `obrazec-<sken>.jpg` (bez šedého
  pozadí skeneru), popis podrobně.
- **Dedikační kresba** (001v, sken 8): celá jako `kresba-8.jpg` s popisem (stan, klečící autor podává knihu králi
  Františku I., královský erb s lilií a řádem sv. Michala, salamandr v plamenech, erb vlevo – popiš, neidentifikuj
  naslepo). Ozdobné iniciály nevyřezávej.
- Text v ozdobném rámu (kartuši) = `odstavec` (nadpis v horní kartuši = `nadpis` úrovně 2).

## Překlad
- Věrný, čtivý (plynulost „středně“ – dlouhá souvětí rozděl). Autor oslovuje krále „Sire“ = „Sire“ (ponech),
  „vostre Maieste“ = „Vaše Veličenstvo“; vyká. Vynechané nutné doplnění do [hranatých závorek].
- Terminologie podle `kniha.yaml` a glosáře (`glosar/jazyky/fr.yaml`); `{Termín z rukopisu}` **jen u termínů
  glosáře** (hodnosti, útvary, zbraně, zbroj, šik a jeho části), při prvním výskytu na stránce, tvar přesně podle
  `de` – NE u obecných slov (souldars, guerre, gens, ennemy …). Kde glosář chybí, zvol překlad, drž ho v celé
  dávce a navrhni heslo do zprávy (glosář needituj).
- **Závazně:** bataillon = šik (u obrazců „šik“, poprvé v dávce „šik (bataillon)“); picquiers = pikenýři,
  picque = píka; arquebusiers = arkebuzíři; hallebardiers = halapartníci; capitaine = hejtman; enseigne = prapor
  (praporečník podle smyslu); fronc / front = čelo; helle / aile = křídlo; flanc = bok; rang = řada; file =
  zástup; corselet = půlzbroj; gens de pied = pěchota / pěší; souldars = vojáci.
- Čísla v `cs` arabsky (troys cent = 300). Výpočty mužů v řadách ověř a nesoulad uveď v poznámce.
- **Poznámky**: osoby (František I., dauphin Jindřich, dauphine Kateřina Medicejská, Markéta Francouzská,
  Montejean, Annebaut …), místa a události (Turín, Piemont 1536–1538, Lyon), reálie (organizace francouzské pěchoty,
  legie Františka I. z roku 1534), nejasná místa a chyby písaře (v `de` ponech, vysvětli). Stručně.
- Poznámky obsahující „: “ piš v YAML jako blok `|-` (nebo v uvozovkách).
- Překladatel nastaví `stav: prelozeno`, kontrolor `stav: zkontrolovano`; `overeno_clovekem` zůstává `false`.

## Výstup
- Edituj jen strany své dávky (a obrázky `obrazky/*-<sken>*.jpg` svých snímků); stranu před a za dávkou jen čti.
- Pomocné soubory a obrázky jen ve **vlastní podsložce scratchpadu**. Ukládej stranu po straně (při přerušení
  limitem se pokračuje od první strany, která ještě nemá stav `prelozeno`).
- Po dokončení: `python -I nastroje/over_strany.py knihy/chantareau-1540 <id …> --prisne` – 0 chyb.
- Zprávu ulož do `knihy/chantareau-1540/zdroje/kontrola/<preklad|revize>-<dávka>.md`: přehled stran (obsah
  stručně), nejistá čtení, sporná místa (FR + CS + důvod), návrhy hesel (id, cs, francouzské tvary, kategorie,
  pozn), osoby a místa, seznam obrázků. Do odpovědi vrať shrnutí do 10 řádků.
