# Společné zadání pro agenty – Luis Gutiérrez de la Vega, Nuevo tractado y compendio de re militari (Medina del Campo 1569)

Projekt: `C:\Projects\RT\MilitaryManuals` (Windows; Python spouštěj `python -I`, v Pythonu nastav
`sys.stdout.reconfigure(encoding='utf-8')`; soubory zapisuj v UTF-8). Kniha: `knihy/vega-1569`.
Nejdřív přečti: `PRAVIDLA_PREKLADU.md`, `knihy/vega-1569/kniha.yaml` (hlavně `poznamky_k_prekladu` – zdroj,
struktura, marginálie, terminologie) a přehled glosáře `python -I nastroje/glosar_io.py knihy/vega-1569`.

Práce probíhá ve dvou krocích: **1. přepis** (agent `prepisovac`, strany `chybi_original` → `chybi_preklad`,
pole `cs` se nevyplňuje) a **2. překlad** (agent `prekladatel`, `chybi_preklad` → `prelozeno`, přepis `de`
se jen kontroluje a opravuje, kde je zjevně chybný).

## ORIGINÁL JE ŠPANĚLSKÝ TISK
Pole **`de` obsahuje španělský text** (název pole je historický, znamená „originál“), `{Termín}` v `cs` je
španělský tvar z tisku. Německá pravidla OCR (§ 2) a německá terminologie (§ 3) neplatí – platí terminologie
z `kniha.yaml`. Nejbližší vzor v edici je **Salazar 1536** (`knihy/salazar-1536`) – španělština, podobné pojmy;
drž se jeho překladů (viz i `knihy/salazar-1536/zdroje/ZADANI_REVIZE.md`, oddíl „Závazné sjednocení“).

## Strany, skeny a OCR
- Strany jsou kostry (`stav: chybi_original`, `bloky: []`). Pole `id`, `list`, `strana`, `sken` neměň.
  `titul` (fol. 1 r), `001v`, `002r` … `074v`, `075r` … `076v` (nefoliované listy K3–K4: konec obsahu a tiráž).
  **List N r = sken N + 2 (pravá polovina snímku), list N v = sken N + 3 (levá polovina snímku).**
- **Sken** je dvoustrana z PDF BNE: `knihy/vega-1569/obrazky/sken-NNNN.jpg` (NNNN = sken čtyřmístně, asi
  1420 × 1140 px, 200 dpi). Otevři ho Readem. Na drobné zkratky, tildy a čísla na okrajích si vyřízni a zvětši
  polovinu / třetinu strany (PIL `crop` + `resize` ×2, JPEG) do **své podsložky scratchpadu** a otevři Readem.
  Soubory `sken-*.jpg` jsou zároveň náhledy pro web – **neměň je, nemaž je a nepřidávej nové `sken-*`**.
- Originální PDF (jen pro jistotu, větší rozlišení nemá): `raw/Nuevo-tractado-y-compendio-de-Remilitari-por-el-capitan-Luys-Gutierrez-de-la-Vega.pdf`
  (strana PDF = sken).
- **OCR** BNE: `knihy/vega-1569/zdroje/ocr_bne.txt` – jeden souvislý text bez hranic stran, velmi slabý (dvoustrany
  často slité do jednoho řádku, ſ/f, ç, tildy, rozdělená slova). Místo najdi hledáním výrazných slov. **Text
  přepisuj podle skenu**, OCR ti jen zrychlí čtení.
- **Disk C: je skoro plný** – dočasné obrázky po použití hned mazej (jen ve své podsložce scratchpadu).

## Přepis tisku
- Antikva, oktáv. Pravopis tisku zachovej (u/v, i/j, y podle tisku: vna, auer, yr, ay; ç, ss, x, ph, th:
  dixo, exercito, Capitan; velká písmena podle tisku), dlouhé ſ → s, **akcenty nedoplňuj** (tisk je téměř nemá;
  kde je má, ponech), apostrof jen kde je stažení. Zkratky rozepiš: vlnovka / čárka nad samohláskou → n/m
  (cõ → con, cópañia → compañia, tã → tan, quãdo → quando), q̃ / ꝗ → que, đ → de (dl → del podle smyslu),
  nr̃o / nfo → nuestro, V.S. / V. I. y R. S. ponech jako zkratku oslovení, &c. ponech. Iniciálu doplň do slova.
- Tisk má čárky i lomítka málo – interpunkci ponech podle tisku. Rozdělené slovo na konci řádku spoj.
- Vynech živé záhlaví („Prouision / Real.“, „Epistola.“, „A los lectores.“, „Parte Tercera / De re militari. 61.“),
  foliaci, signatury (A iij, B ij, K iij) a kustody.
- Co nejde přečíst, označ `[nečitelné]`; nejisté čtení `[slovo?]`; obojí uveď ve zprávě.
- **Marginálie v kap. 47 a dalších:** zkratky a čísla na okraji („pi. 23“, „ar. 3 … 207“) přepiš na začátek
  odstavce, k němuž patří, v hranatých závorkách: `de` „[pi. 23]“, „[ar. 3 – 207]“. Při překladu `cs` „[pik. 23]“,
  „[ark. po 3 – 207]“; první výskyt v kapitole vysvětli poznámkou (pi. = pikenýři na zástup / počet, ar. 3 =
  arkebuzíři po třech, číslo = celkový počet). Jiné marginálie jako poznámka „Marginálie: *…* – …“.

## Bloky
- Odstavce podle tisku (odsazení, ¶ – ¶ do `de` nepiš). Odstavec přes hranici stran: na další straně
  `pokracovani: true`. **Slovo rozdělené přes hranici stran patří celé na stranu, kde končí.**
- **Nadpisy** (nevymýšlej další): úroveň 1 = titul, aprobace („Muy P. Señor.“), „Prouision Real“ (nadpis podle
  živého záhlaví na 2 v: „Prouision Real.“), věnování („Illustrissimo y Reuerendissimo Señor.“), „Del Auctor a los
  lectores.“, tištěné nadpisy částí („Parte …“, pokud jsou), „Tabla de los capitulos …“; úroveň 2 = nadpisy kapitol
  („Capitulo primero de la orden que se ha de tener para caminar vna compañia.“). Podpisy (Iuan Zapata de Cardenas,
  podpisy rady pod Prouision) = odstavce.
- **Titul (fol. 1 r):** text jako nadpis + odstavce (dedikace, impresum, „Con licencia del Real consejo.“); obrázek
  nevyřezávej (tiskařský křížek není ilustrace). Ozdobné dřevořezové iniciály nevyřezávej, zmiň je jen v poznámce
  na straně, kde je první.
- **Obsah (Tabla, 74 v – [76] r):** každá položka = jeden řádek bloku `seznam` (pokud ho over_strany nepřijme,
  odstavec na položku); číslo listu ponech v `de` na konci („… caminar vna compañia. Fo. 11.“).
- Vyobrazení (pokud nějaké najdeš): blok `obrazek` se souborem `obrazec-<sken>.jpg` v `knihy/vega-1569/obrazky/`
  (výřez z `sken-NNNN.jpg`, JPEG kvalita 85, nezvětšuj) a českým `popis`.

## Rozhodnuto po přepisu (závazné pro překlad)
- Přepis všech 152 stran je hotový (zprávy `zdroje/kontrola/prepis-A…D.md` – přečti zprávu své dávky: tiskové
  chyby, nejistá čtení, osoby). `de` měň jen při zjevné chybě proti skenu a uveď to ve zprávě.
- Slova sázená v tisku dohromady se v `de` píší odděleně jako v Salazarovi (de la, a los, en el, por la, si no);
  skutečná stažení (del, al, desto, dello, quel, sobrello) a příklonná zájmena / analytické futurum (dando les,
  sacar se ya) zůstávají podle tisku.
- Nadpisy kapitol mají v `de` zkratku podle tisku („CAP. 12.“, „CAPI.“, „Capitu. veynte y tres …“); v `cs` jednotně
  „Kapitola 12. Jak se mají …“ (číslo arabsky). Nadpisy částí: „PARTE Primera.“ (11 r), „PARTE segunda.“ (27 v)
  a další → „Část první.“, „Část druhá.“, „Část třetí.“ (úroveň 1).
- Kapitoly 48 a 49 v tisku nejsou (po kap. 47 následuje kap. 50) – jednou poznámkou u nadpisu kap. 50.
- Marginálie kap. 47 stojí na straně, kde jsou vytištěny (061r, 068r, 069v i uprostřed odstavce) – ponech.
  Chybné součty v kap. 47 (seznam v `prepis-D.md`) vysvětli poznámkami.
- První dřevořezovou iniciálu (Y na 2 r) zmiň jednou poznámkou; další ne.

## Překlad (krok 2)
- Věrný, čtivý (plynulost „středně“ – dlouhá souvětí rozděl). Kapitán píše prakticky a v 1. osobě; ponech jeho
  tón. Oslovení: „V. Illustriss. y Reuerendiss. Señoria“ = „Vaše Jasnost a Důstojnost“, „Su Magestad“ = „Jeho
  Veličenstvo“. Vynechané nutné doplnění do [hranatých závorek].
- Terminologie podle `kniha.yaml` a glosáře (`glosar/jazyky/es.yaml`); `{Termín z tisku}` **jen u termínů glosáře**
  (hodnosti, útvary, zbraně, zbroj, šik a jeho části, služba, ležení), při prvním výskytu na stránce, tvar přesně
  podle `de` – NE u obecných slov (gente, guerra, hombres, pueblo …). Kontroluj
  `python -I nastroje/over_glosar_odkazy.py knihy/vega-1569` a nefunkční odkazy na svých stranách odstraň nebo oprav
  (glosář needituj; chybějící pojem navrhni do zprávy).
- Čísla v `cs` arabsky. **Výpočty šiků ověř** (počet mužů, zástupů, řad, arkebuzírů) a nesoulad uveď v poznámce;
  v `de` ponech tisk.
- **Poznámky**: osoby, místa, události (tažení v Africe a Itálii, Filip II., kardinál Diego de Espinosa), reálie
  španělské pěchoty (tercio, sargento mayor, alojamiento, boletas), tiskové chyby (v `de` ponech, vysvětli),
  nejasná místa. Stručně. Poznámky obsahující „: “ piš v YAML jako blok `|-` (nebo v uvozovkách).
- Překladatel nastaví `stav: prelozeno`, kontrolor `stav: zkontrolovano`; `overeno_clovekem` zůstává `false`.

## Výstup
- Edituj jen strany své dávky; stranu před a za dávkou jen čti.
- Pomocné soubory a obrázky jen ve **vlastní podsložce scratchpadu**. Ukládej stranu po straně (při přerušení
  se pokračuje od první strany, která ještě nemá cílový stav).
- Po dokončení: `python -I nastroje/over_strany.py knihy/vega-1569 <id …> --prisne` – 0 chyb.
- Zprávu ulož do `knihy/vega-1569/zdroje/kontrola/<prepis|preklad|revize>-<dávka>.md`: přehled stran (obsah
  stručně), opravy proti OCR (u přepisu), nejistá čtení, sporná místa (ES + CS + důvod), návrhy hesel (id, cs,
  španělské tvary, kategorie, pozn), osoby a místa. Do odpovědi vrať shrnutí do 10 řádků.
