# Společné zadání pro agenty – Sancho de Londoño, Discurso sobre la forma de reduzir la disciplina militar (Brusel 1589)

Projekt: `C:\Projects\RT\MilitaryManuals` (Windows; Python spouštěj `python -I`, v Pythonu nastav
`sys.stdout.reconfigure(encoding='utf-8')`; soubory zapisuj v UTF-8). Kniha: `knihy/londono-1589`.
Nejdřív přečti: `PRAVIDLA_PREKLADU.md`, `knihy/londono-1589/kniha.yaml` (hlavně `poznamky_k_prekladu` – zdroj,
struktura, terminologie) a přehled glosáře `python -I nastroje/glosar_io.py knihy/londono-1589`.

Práce probíhá ve dvou krocích: **1. přepis** (agent `prepisovac`, strany `chybi_original` → `chybi_preklad`,
pole `cs` se nevyplňuje) a **2. překlad** (agent `prekladatel`, `chybi_preklad` → `prelozeno`, přepis `de`
se jen kontroluje a opravuje, kde je zjevně chybný).

## ORIGINÁL JE ŠPANĚLSKÝ TISK
Pole **`de` obsahuje španělský text** (název pole je historický, znamená „originál“), `{Termín}` v `cs` je
španělský tvar z tisku. Německá pravidla OCR (§ 2) a německá terminologie (§ 3) neplatí – platí terminologie
z `kniha.yaml`. Nejbližší vzory v edici jsou **Vega 1569** (`knihy/vega-1569`) a **Salazar 1536**
(`knihy/salazar-1536`) – španělština, stejné pojmy; drž se jejich překladů (viz `zdroje/ZADANI_REVIZE.md` obou
knih, oddíl „Závazné sjednocení“).

## Strany, skeny a OCR
- Strany jsou kostry (`stav: chybi_original`, `bloky: []`). Pole `id`, `list`, `strana`, `sken` neměň.
  `titul` (fol. 1 r; fol. 1 v je prázdná a nemá stranu), `002r`, `002v` … `044r`, `044v`.
  **List N r = sken N + 44 (pravá polovina snímku), list N v = sken N + 45 (levá polovina snímku).**
- **Sken** je dvoustrana z PDF BNE: `knihy/londono-1589/obrazky/sken-NNNN.jpg` (NNNN = sken čtyřmístně, asi
  1300–1340 × 910 px, 180 dpi). Otevři ho Readem. Na drobné zkratky, tildy a čísla si vyřízni a zvětši polovinu
  / třetinu strany (PIL `crop` + `resize` ×2, JPEG) do **své podsložky scratchpadu** a otevři Readem.
  Soubory `sken-*.jpg` jsou zároveň náhledy pro web – **neměň je, nemaž je a nepřidávej nové `sken-*`**.
- Originální PDF (jen pro jistotu, větší rozlišení nemá): `raw/R-8454-pdf.pdf` (strana PDF = sken). Svazek
  obsahuje nejdřív Valdésův dialog (skeny 1–45) – ten do této knihy nepatří.
- **OCR** BNE: `knihy/londono-1589/zdroje/ocr_bne.txt` – jeden souvislý text bez hranic stran, slabý (dvoustrany
  často slité do jednoho řádku, ſ/f, tildy, rozdělená slova). Místo najdi hledáním výrazných slov. **Text
  přepisuj podle skenu**, OCR ti jen zrychlí čtení. Funguje i `pdftotext -f <sken> -l <sken> -layout raw/R-8454-pdf.pdf -`
  (stejně slabé, ale po stranách).
- Exemplář BNE má rukopisné přípisky, podtržení a závorky čtenáře – **nepřepisuj je** (jen pokud zakrývají text,
  uveď to ve zprávě).
- Disk C: má málo místa – dočasné obrázky po použití hned mazej (jen ve své podsložce scratchpadu).

## Přepis tisku
- Kurzíva (věnování i text), kvart, asi 25 řádků. Pravopis tisku zachovej (u/v, i/j, y podle tisku: vna, auer,
  yr, ay; ç, ss, x, ph, th: dixo, exercito, Capitan; velká písmena podle tisku), dlouhé ſ → s, **akcenty
  nedoplňuj** (tisk je téměř nemá; kde je má, ponech: à), apostrof jen kde je stažení. Zkratky rozepiš: vlnovka
  / čárka nad samohláskou → n/m (cõ → con, quãdo → quando, deuẽ → deuen), q̃ → que, đ → de; Magd. → Magestad;
  **V. Exª Illmª → V. Excellentia Illustrissima** (tak to tisk píše sám na 43 v a 44 r); Illmo / Excellmo v nadpisech →
  Illustrissimo / Excellentissimo. &c. ponech. Iniciálu doplň do slova.
- **Verzálky na začátku odstavce** („ASSI mismo“, „DEVESE les dar“, „LOS Soldados“) převeď na běžný zápis
  („Assi mismo“, „Deuese les dar“, „Los Soldados“; V→u uvnitř slova podle tisku malých písmen). Titulní list
  a nadpisy přepiš běžnými písmeny s velkými počátečními (ne verzálkami), V/u podle výslovnosti (DISCVRSO →
  Discurso, REDVZIR → reduzir).
- Slova sázená v tisku dohromady piš odděleně jako ve Vegovi (de la, a los, en el, por la, si no); skutečná
  stažení (del, al, desto, dello, quel) a příklonná zájmena (dando les, hazer se ya) zůstávají podle tisku.
- Tisk má interpunkci řídkou – ponech podle tisku. Rozdělené slovo na konci řádku spoj.
- Vynech živé záhlaví („DISCIPLINA / MILITAR.“), foliaci, signatury (a 2, b 3) a kustody.
- Co nejde přečíst, označ `[nečitelné]`; nejisté čtení `[slovo?]`; obojí uveď ve zprávě.
- Tištěné marginálie (pokud nějaké najdeš) jako poznámka „Marginálie: *…* – …“.

## Bloky
- Odstavce podle tisku (odsazení / verzálky na začátku). Odstavec přes hranici stran: na další straně
  `pokracovani: true`. **Slovo rozdělené přes hranici stran patří celé na stranu, kde končí.**
- **Nadpisy** (nevymýšlej další): úroveň 1 = titul (1 r), věnování (2 r: „Al Illustrissimo y Excellentissimo
  Principe y Señor Don Fernando Alvarez de Toledo, Duque de Alva etc. …“), nadpis rozpravy (3 v: „Discurso sobre la
  forma de reduzir la disciplina militar, a meyor y antiguo estado, par Don Sancho de Londoño, Maestre del
  Campo.“ – „par“ je tisková chyba za „por“, ponech a v překladu poznamenej). Podpisy a datum = odstavce.
- **Titul (fol. 1 r):** text jako nadpis + odstavce („Dirigido al …“, impresum); orla není ilustrace.
- **44 v – tiskařská značka** Rogera Velpia (dvouhlavý orel v kartuši s anděly): blok `obrazek` se souborem
  `obrazec-0089.jpg` v `knihy/londono-1589/obrazky/` (výřez z levé poloviny `sken-0089.jpg` bez razítka knihovny,
  JPEG kvalita 85, nezvětšuj), `de` prázdné nebo text opisu kartuše, pokud je čitelný, a český `popis`.
- Ozdobné dřevořezové iniciály nevyřezávej; první (H na 2 r) zmiň jednou poznámkou.

## Rozhodnuto po přepisu (závazné pro překlad)
- Přepis všech 87 stran je hotový (zprávy `zdroje/kontrola/prepis-A…D.md` – **přečti zprávu své dávky**: tiskové
  chyby, nejistá čtení `[?]`, osoby a místa, návrhy hesel). `de` měň jen při zjevné chybě proti skenu a uveď to ve
  zprávě. Tiskové chyby ponechané v `de` vysvětli v poznámce (jednou, stručně) a přelož podle smyslu.
- Oslovení vévody: zkratky jsou rozepsány „V. Excellentia Illustrissima“ (tak tisk píše plně na 43 v – 44 r);
  v `cs` „Vaše Jasná Excelence“ (při prvním výskytu na 2 r poznámka: vévoda z Alby, titul Excellentia).
- Nadpis rozpravy na 3 v má v `de` „Discourso … par Don Sancho“ podle tisku; v `cs` „Rozprava o tom, jak navrátit
  vojenskou kázeň do lepšího a dávného stavu, od dona Sancha de Londoño, mistra ležení.“ (+ poznámka k „par“).
  Titul (1 r) v `cs` stejným názvem.
- Sazba: dedikace a začátek kurzívou, od 012r antikva (podstatné jen pro čtení skenu).
- **Verše** (5 v – 6 v tercíny o dělení kořisti; 32 r Gómez Manrique; 39 r – 40 v Homér latinsky a španělské
  převody): blok `verse`, `cs` = věrný nerýmovaný překlad po verších (stejný počet řádků); latinské verše přelož
  také. Pramen urči v poznámce (např. Homér, Ilias III, 1–9 – Trójané křičí jako jeřábi, Achájci táhnou mlčky;
  Gómez Manrique, „Regimiento de príncipes“ pro Isabelu Kastilskou), jen pokud si jsi jist.
- Statuty (33 r – 41 r): odstavce s tresty; ponech jejich formu („Que ningun soldado …“ = „Žádný voják ať …“).
- Výčty římských hodností a funkcí (13 r – 14 r: Tribuno, Augustales, Aquiliferos …) ponech v latinských tvarech
  a vysvětli stručně jednou poznámkou nebo vloženým [výkladem].

## Překlad (krok 2)
- Věrný, čtivý (plynulost „středně“ – dlouhá souvětí rozděl). Londoño píše jako zkušený velitel vévodovi
  z Alby; ponech věcný, místy kazatelský tón. Oslovení „V. Excellentia Illustrissima“ = „Vaše Jasná Excelence“,
  „Su Magestad“ = „Jeho Veličenstvo“. Vynechané nutné doplnění do [hranatých závorek].
- Terminologie podle `kniha.yaml` a glosáře (`glosar/jazyky/es.yaml`); `{Termín z tisku}` **jen u termínů glosáře**
  (hodnosti, útvary, zbraně, zbroj, šik a jeho části, služba, ležení, žold), při prvním výskytu na stránce, tvar
  přesně podle `de` – NE u obecných slov (gente, guerra, hombres, pueblo …). Kontroluj
  `python -I nastroje/over_glosar_odkazy.py knihy/londono-1589` a nefunkční odkazy na svých stranách odstraň nebo
  oprav (glosář needituj; chybějící pojem navrhni do zprávy).
- **escudo(s)** je u Londoña skoro vždy mince (zlatý escudo) → „escudo / escudů“ **bez `{}`** (glosář má escudo =
  štít; odkaz jen tam, kde jde opravdu o štít).
- Čísla v `cs` arabsky; peníze (escudos, ducados, reales, maravedis, placas) ponech v původní měně; výpočty ověř.
- **Poznámky**: osoby (vévoda z Alby, římští vojevůdci a autoři – Scipio, Marius, Caesar, Vegetius, Frontinus,
  Aelianus …), místa a události (Nizozemí 1567–1568, Numantie, Kimbrové a Teutoni …), reálie španělské pěchoty
  (tercio, sargento mayor, entretenidos, ventajas, auditor, barrachel, preboste), právní pojmy (tresty, soudy),
  tiskové chyby (v `de` ponech, vysvětli), nejasná místa. Stručně. Poznámky obsahující „: “ piš v YAML jako blok
  `|-` (nebo v uvozovkách).
- Překladatel nastaví `stav: prelozeno`, kontrolor `stav: zkontrolovano`; `overeno_clovekem` zůstává `false`.

## Výstup
- Edituj jen strany své dávky; stranu před a za dávkou jen čti.
- Pomocné soubory a obrázky jen ve **vlastní podsložce scratchpadu**. Ukládej stranu po straně (při přerušení
  se pokračuje od první strany, která ještě nemá cílový stav).
- Po dokončení: `python -I nastroje/over_strany.py knihy/londono-1589 <id …> --prisne` – 0 chyb.
- Zprávu ulož do `knihy/londono-1589/zdroje/kontrola/<prepis|preklad|revize>-<dávka>.md`: přehled stran (obsah
  stručně), opravy proti OCR (u přepisu), nejistá čtení, sporná místa (ES + CS + důvod), návrhy hesel (id, cs,
  španělské tvary, kategorie, pozn), osoby a místa. Do odpovědi vrať shrnutí do 10 řádků.
