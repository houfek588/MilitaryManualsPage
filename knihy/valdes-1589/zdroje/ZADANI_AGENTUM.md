# Společné zadání pro agenty – Francisco de Valdés, Espeio y deceplina militar (Brusel 1589)

Projekt: `C:\Projects\RT\MilitaryManuals` (Windows; Python spouštěj `python -I`, v Pythonu nastav
`sys.stdout.reconfigure(encoding='utf-8')`; soubory zapisuj v UTF-8). Kniha: `knihy/valdes-1589`.
Nejdřív přečti: `PRAVIDLA_PREKLADU.md`, `knihy/valdes-1589/kniha.yaml` (hlavně `poznamky_k_prekladu` – zdroj,
struktura, terminologie) a přehled glosáře `python -I nastroje/glosar_io.py knihy/valdes-1589`.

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
  `titul` (fol. 1 r), `001v`, `002r` … `041v`, `042v` (fol. 42 r je prázdná a nemá stranu).
  **List N r = sken N + 2 (pravá polovina snímku), list N v = sken N + 3 (levá polovina snímku).**
- **Sken** je dvoustrana z PDF BNE: `knihy/valdes-1589/obrazky/sken-NNNN.jpg` (NNNN = sken čtyřmístně, asi
  1300–1340 × 910 px, 180 dpi). Otevři ho Readem. Na drobné zkratky, tildy a čísla si vyřízni a zvětši polovinu
  / třetinu strany (PIL `crop` + `resize` ×2, JPEG) do **své podsložky scratchpadu** a otevři Readem.
  Soubory `sken-*.jpg` jsou zároveň náhledy pro web – **neměň je, nemaž je a nepřidávej nové `sken-*`**.
- Originální PDF (jen pro jistotu, větší rozlišení nemá): `raw/R-8454-pdf.pdf` (strana PDF = sken). Od skenu 45
  (pravá strana) následuje Londoñova rozprava – ta do této knihy nepatří (samostatná kniha `londono-1589`).
- **OCR** BNE: `knihy/valdes-1589/zdroje/ocr_bne.txt` – jeden souvislý text bez hranic stran, slabý (dvoustrany
  často slité do jednoho řádku, ſ/f, tildy, rozdělená slova). Místo najdi hledáním výrazných slov. **Text
  přepisuj podle skenu**, OCR ti jen zrychlí čtení. Funguje i `pdftotext -f <sken> -l <sken> -layout raw/R-8454-pdf.pdf -`
  (stejně slabé, ale po stranách).
- Exemplář BNE má rukopisné přípisky, podtržení a závorky čtenáře – **nepřepisuj je** (jen pokud zakrývají text,
  uveď to ve zprávě).
- Disk C: má málo místa – dočasné obrázky po použití hned mazej (jen ve své podsložce scratchpadu).

## Přepis tisku
- Antikva (dialog), kurzíva (privilegium, věnování, aprobace), kvart, asi 25 řádků. Pravopis tisku zachovej (u/v, i/j, y podle tisku: vna, auer,
  yr, ay; ç, ss, x, ph, th: dixo, exercito, Capitan; velká písmena podle tisku), dlouhé ſ → s, **akcenty
  nedoplňuj** (tisk je téměř nemá; kde je má, ponech: à), apostrof jen kde je stažení. Zkratky rozepiš: vlnovka
  / čárka nad samohláskou → n/m (cõ → con, quãdo → quando, deuẽ → deuen), q̃ → que, đ → de; Magd. → Magestad;
  V. S. Illma. → vuestra Señoria Illustrissima (jen kde je zkratka). &c. ponech. Iniciálu doplň do slova.
- **Verzálky** na začátku odstavce, v titulu a nadpisech převeď na běžný zápis s velkými počátečními (ESPEIO →
  Espeio, DIALOGO MILITAR → Dialogo militar, IMPORTVNACION → Importunacion; V/u podle výslovnosti).
- Slova sázená v tisku dohromady piš odděleně jako ve Vegovi (de la, a los, en el, por la, si no); skutečná
  stažení (del, al, desto, dello, quel) a příklonná zájmena (dando les, hazer se ya) zůstávají podle tisku.
- Tisk má interpunkci řídkou – ponech podle tisku. Rozdělené slovo na konci řádku spoj.
- Vynech živé záhlaví („DIALOGO MILITAR DEL / OFFICIO DEL SARG. MAYOR.“), foliaci, signatury (A 2, H 3) a kustody.
- Co nejde přečíst, označ `[nečitelné]`; nejisté čtení `[slovo?]`; obojí uveď ve zprávě.
- **Tištěné marginálie** (apostillas na vnějším okraji, menší písmo) do textu `de` NEPIŠ. Značky poznámek
  `[^n]` patří jen do `cs`, které se při přepisu nevyplňuje – proto marginálie při přepisu ulož do `poznamky`
  strany (n = pořadí na straně) s textem: „Marginálie: *Padre de los soldados el Sargento mayor.* [k bloku 3, u slov
  „el Sargento mayor es“]“. Překladatel pak vloží `[^n]` do `cs` na odpovídající místo, doplní za kurzívu
  „ – český překlad“ a hranatou závorku s umístěním smaže. Marginálie přecházející přes hranici stran patří na
  stranu, kde začíná. Varování over_strany „poznámka bez odkazu v textu“ je po přepisu v pořádku (zmizí po překladu).

## Bloky
- Odstavce podle tisku (odsazení / verzálky na začátku). Odstavec přes hranici stran: na další straně
  `pokracovani: true`. **Slovo rozdělené přes hranici stran patří celé na stranu, kde končí.**
- **Nadpisy** (nevymýšlej další): úroveň 1 = titul (1 r), „Priuilegio.“ (1 v), „Espeio y deceplina militar,
  par manera de vn Dialogo militar del Maestre de Campo Francisco de Valdes: En el qual se trata del Officio del
  Sargento mayor.“ (2 r, nad královským povolením tisku), věnování (3 r: „Al Illustrissimo Señor Don Fadrique
  Aluarez de Toledo …“), nadpis dialogu (3 v: „Dialogo militar de Francisco de Valdes, Maestre de Campo.“).
  „Interlocutores. Londoño. Vergas.“ = odstavec. Podpisy, „Y firmado“, data, „FIN.“ = odstavce.
- **Dialog:** mluvčí jsou v tisku vyznačeni zkratkou uvnitř řádku (Lond., L., Varg., V.). **Každá promluva =
  nový odstavec** začínající zkratkou mluvčího přesně podle tisku (i když tisk pokračuje na stejném řádku).
  Promluva přes hranici stran = `pokracovani: true`.
- **Titul (fol. 1 r):** text jako nadpis + odstavce; orla a ozdoba nejsou ilustrace. Rukopisný vlastnický
  přípis („Sum Bonauenturæ Vulcanij …“) nepřepisuj, zmiň ho poznámkou (Bonaventura Vulcanius, humanista v Leidenu).
- **42 v – tiskařská značka** Rogera Velpia (dvouhlavý orel v kartuši s anděly): blok `obrazek` se souborem
  `obrazec-0045.jpg` v `knihy/valdes-1589/obrazky/` (výřez z levé poloviny `sken-0045.jpg` bez razítka knihovny,
  JPEG kvalita 85, nezvětšuj), `de` prázdné nebo opis nápisu kartuše, pokud je čitelný, a český `popis`.
- Ozdobné dřevořezové iniciály nevyřezávej; první (D na 2 r) zmiň jednou poznámkou.

## Rozhodnuto po přepisu (závazné pro překlad)
- Přepis všech 83 stran je hotový (zprávy `zdroje/kontrola/prepis-A…D.md` – **přečti zprávu své dávky**: tiskové
  chyby, nejistá čtení `[?]`, výpočty, osoby a místa, návrhy hesel). `de` měň jen při zjevné chybě proti skenu
  a uveď to ve zprávě.
- **Marginálie (244)** jsou v `poznamky` stran ve tvaru „Marginálie: *…* [k bloku N, u slov …]“; některé dávky tam
  mají i poznámky k tiskovým chybám. Každé poznámce dej značku `[^n]` v `cs` na odpovídající místo, marginálii
  doplň „ – český překlad“ a hranatou závorku s umístěním smaž. Poznámky na straně přečísluj, aby šly v `cs`
  popořadě (1, 2, 3 …). Tiskové chyby, které nejsou v poznámkách (seznam ve zprávě přepisu), vysvětli novou
  poznámkou. Tištěné výpočty na okraji (např. 1200/60/20, 2500/50) přelož jako marginálii a ověř.
- Mluvčí: v `de` zůstávají zkratky podle tisku (L., Lond., V., Varg.); v `cs` vždy „Londoño:“ / „Vargas:“ na
  začátku odstavce (u `pokracovani: true` bez jména). „Interlocutores. Londoño. Vergas.“ = „Rozmlouvají: Londoño,
  Vargas.“ (+ poznámka: tisk „Vergas“, aprobace na 41 v podepsána Alonso de Vargas; čtenář připsal „Debe ser
  Vargas“).
- Pravopis tisku ponechán i tam, kde se liší od zadání („Senor/Senoria“ bez vlnovky ve věnování, „Maestro de Campo“
  na 2 r, „A importunacion“ na 3 r) – přelož podle smyslu, bez poznámky.
- Titul (1 r) v `cs`: „Zrcadlo a kázeň vojenská od mistra ležení Francisca de Valdés, v níž se pojednává o úřadu
  nejvyššího šikovatele. S rozpravou o tom, jak navrátit vojenskou kázeň do lepšího a dávného stavu, od dona
  Sancha de Londoño, mistra ležení.“ (impresum přelož).

## Překlad (krok 2)
- Věrný, čtivý (plynulost „středně“ – dlouhá souvětí rozděl). Dialog dvou zkušených mistrů ležení – ponech
  hovorový, zdvořilý tón („Señor Vargas“ = „pane Vargasi“; vykání „vos“ = vy). Mluvčí v `cs` plným jménem
  s dvojtečkou: „Londoño: …“, „Vargas: …“ (zkratku v `de` ponech). Oslovení „vuestra Señoria Illustrissima“ =
  „Vaše Jasnost“, „Su Magestad“ = „Jeho Veličenstvo“. **Marginálie** z přepisu (v `poznamky`, s umístěním
  v hranaté závorce) doplň o překlad – „Marginálie: *Padre de los soldados el Sargento mayor.* – Nejvyšší šikovatel
  je otcem vojáků.“ –, umístění smaž a značku `[^n]` vlož do `cs` k odpovídajícímu slovu (vzor knihy/barret-1598).
  Číslování poznámek na straně přečísluj tak, aby šlo v `cs` popořadě. Vynechané nutné doplnění do [hranatých závorek].
- Terminologie podle `kniha.yaml` a glosáře (`glosar/jazyky/es.yaml`); `{Termín z tisku}` **jen u termínů glosáře**
  (hodnosti, útvary, zbraně, zbroj, šik a jeho části, služba, ležení, žold), při prvním výskytu na stránce, tvar
  přesně podle `de` – NE u obecných slov (gente, guerra, hombres, pueblo …). Kontroluj
  `python -I nastroje/over_glosar_odkazy.py knihy/valdes-1589` a nefunkční odkazy na svých stranách odstraň nebo
  oprav (glosář needituj; chybějící pojem navrhni do zprávy).
- **escudo(s)** je zde obvykle mince (zlatý escudo) → „escudo / escudů“ **bez `{}`** (glosář má escudo =
  štít; odkaz jen tam, kde jde opravdu o štít).
- Čísla v `cs` arabsky; peníze (escudos, ducados, reales, maravedis, placas) ponech v původní měně; výpočty ověř.
- **Poznámky**: osoby (Sancho de Londoño, Alonso de Vargas, Fadrique Álvarez de Toledo, vévoda z Alby, antičtí
  autoři), místa a události (Nizozemí, Itálie, Afrika, tažení Karla V. a Filipa II.), reálie španělské pěchoty
  (tercio, sargento mayor, šikování a počty šiků – výpočty ověř), právní a mravní pojmy,
  tiskové chyby (v `de` ponech, vysvětli), nejasná místa. Stručně. Poznámky obsahující „: “ piš v YAML jako blok
  `|-` (nebo v uvozovkách).
- Překladatel nastaví `stav: prelozeno`, kontrolor `stav: zkontrolovano`; `overeno_clovekem` zůstává `false`.

## Výstup
- Edituj jen strany své dávky; stranu před a za dávkou jen čti.
- Pomocné soubory a obrázky jen ve **vlastní podsložce scratchpadu**. Ukládej stranu po straně (při přerušení
  se pokračuje od první strany, která ještě nemá cílový stav).
- Po dokončení: `python -I nastroje/over_strany.py knihy/valdes-1589 <id …> --prisne` – 0 chyb.
- Zprávu ulož do `knihy/valdes-1589/zdroje/kontrola/<prepis|preklad|revize>-<dávka>.md`: přehled stran (obsah
  stručně), opravy proti OCR (u přepisu), nejistá čtení, sporná místa (ES + CS + důvod), návrhy hesel (id, cs,
  španělské tvary, kategorie, pozn), osoby a místa. Do odpovědi vrať shrnutí do 10 řádků.
