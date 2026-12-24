# Společné zadání pro agenty – Girolamo Cataneo, Modo di formare con prestezza le moderne battaglie (Brescia 1571)

Kniha `knihy/cataneo-1571`. Nejdřív přečti `PRAVIDLA_PREKLADU.md`, `PROFIL_OBORU.md` § 2, `kniha.yaml` (`poznamky_k_prekladu`),
přehled glosáře `python -I -X utf8 nastroje/glosar_io.py knihy/cataneo-1571` a vzorové strany `strany/006r.yaml` a `strany/006v.yaml`.
Originál je ITALSKY; pole `de` = italský text (historický název pole), `{termín}` v `cs` = italský tvar opsaný z `de`.

## Předloha
- **Závazný je sken** (čistá antikva, věnování kurzívou). Snímky jsou stažené, nic nestahuj: `<SCR>/s/<id>.jpg` celá strana (šířka 1800, tabule 3900)
  a `<SCR>/p/<id>_1.jpg`, `_2`, `_3` tři překrývající se pruhy pro čtení (tabule pruhy nemají). `<SCR>` je v zadání dávky.
- `zdroje/ocr_ia/NNNN.txt` (NNNN = `sken`; u 023r je to 0051) je dobrý koncept, ale chybuje: ſ/f, vlnovky, u/v, číslice (3 → 5, 7, 8; 5 → 7; 4 → 5), slitá slova. Oprav slovo po slovu podle
  skenu a **každé číslo přečti ze skenu**. Číslice 3 má v tisku spodní dotah a snadno se splete s 5 nebo 7.
- Pole `id`, `list`, `strana`, `sken`, `sken_jinde` neměň.

## Přepis `de`
- Pravopis tisku: v na začátku slova a u uvnitř (vna, vguale, hauere, ouero), h, „&“, apostrofy, přízvuky podle tisku (à, è, più i piu, venirà). `ſ` → s, ligatury ſſ, ſs, ß → ss (pafsi = passi).
  Vlnovky a zkratky rozepiš: auāzano → auanzano, cō → con, ꝑ → per, ꝓportione → proportione, adunq; → adunque. Chybějící mezery po čárkách a uprostřed slitých slov doplň.
- Mluvčí jsou v tisku kapitálkami: přepiš „C. Seb.“, „C. Alb.“, „C. Sebastiano.“, „C. Alberico.“.
- Čísla nech, jak jsou v tisku, i s tečkou nebo čárkou kolem (fanti 5000. tra …). Vynech záhlaví, číslo listu, signaturu (B 2) a kustodu.
- Slovo dělené přes hranici stran patří celé na stranu, kde končí. Pokračující odstavec má `pokracovani: true`.

## Struktura
- **Úroveň 1:** titul, věnování, obsah (Tavola delle cose), „Girolamo Cataneo a' lettori“ (001r), redakční nadpis rozhovoru „[Ragionamento del far le battaglie]“ (002r, podle živého záhlaví). **Úroveň 3:** tabulky poměrů (004v), nadpis obrazce („Prima figura.“ → „První obrazec“).
- **Rozhovor:** každá replika = nový blok `odstavec`; v `cs` začíná **Hrabě Sebastiano.** nebo **Hrabě Alberico.** (tučně). Další odstavec téže repliky je samostatný blok bez jména.
- **Tabulky poměrů 004v–006r:** úvodní řádky a mezititulky jsou nadpis (úroveň 1, dál 3) nebo odstavec, řádky „Come …“ blok `tabulka` se dvěma sloupci `['1 1/5', 'Come 6 a, 5, vna volta, e vn quinto più larga, che lunga, la Battaglia.']`; řádky bez
  zlomku mají první buňku prázdnou. V `cs`: `['1 1/5', '6 ku 5: šik je jeden a jednu pětinu krát širší než hlubší.']`. Každý poměr ověř výpočtem (6 : 5 = 1 1/5) a porovnej číslo, zlomek i slova; nesrovnalost vysvětli poznámkou.
- **Zápis trojčlenky** (Prima / Seconda / Terza s čísly pod linkou) = `tabulka` 2 × 3 jako na 006r.
- **Obrazce:** nadpis (úroveň 3) + blok `obrazek` na místě, kde v tisku stojí: `soubor: obrazec-<id>.jpg` (další na téže straně `-b`, `-c`) a `popis`: co kresba znázorňuje, počty řad a mužů v jednotlivých částech a překlad všech nápisů
  (Larga fanti 71. per fila = šířka 71 pěšáků v řadě; Lunga file 70. = hloubka 70 řad; Armati della testa = pikenýři ve zbroji na čele). Nápisy uvnitř a podél obrazce patří do popisu, ne do samostatných bloků. Popis má být konkrétní, ale stručný; opakované měřítko o 50 krocích stačí uvést jednou větou.
  Popis musí odpovídat kresbě: prohlédni ji zvětšenou a spočítej, co se spočítat dá. Věta sázená jako popisek k více obrazcům (026r) je samostatný odstavec.
- **Výřez obrazce** vytvoř skriptem `python -I <SCR>/vyrez.py <id> x0 y0 x1 y1 knihy/cataneo-1571/obrazky/obrazec-<id>.jpg` (souřadnice v pixelech snímku `s/<id>.jpg`): celý obrazec i s nápisy po stranách a měřítkem, bez nadpisu „… figura“, bez textu
  okolo. Výsledek otevři a zkontroluj (vzor `obrazec-006v.jpg`); nic nesmí být uříznuté. Skládané tabule 016r, 020r, 023r: jeden blok s celou tabulí (šířka až 2000 px: poslední parametr skriptu; soubor pod 500 kB) a za ním pro každý obrazec tabule nadpis (úroveň 3)
  a vlastní výřez s popisem; oddělit je lze. Čtvrtinu stopy (007r, 027r) vyřízni také. Iniciály, vlysy a signet nevyřezávej.

## Terminologie této knihy
- **battaglia = šik**, **ordinanza = pochodový šik**. *lunghezza* šiku = **hloubka** (řady od čela k týlu), *larghezza* = **šířka** (muži v řadě): „lunga file 70, à fanti 71 per fila“ = hluboký 70 řad po 71 pěšácích. U prostoru, měřítka, řady nebo obdélníku na zemi (*sito*)
  je *lunghezza* délka.
- *quadra d'huomini, di numero d'huomini, di numero di gente* = čtvercový co do mužstva / počtu mužů; *quadra di terreno* = čtvercový co do plochy; *forma quadrata* = čtyřhranný. *più larga che lunga* = širší než hlubší; *proportione di egualità / inegualità* = proporce rovnosti / nerovnosti;
  „due volte, e vn terzo più larga“ = dva a třetinu krát širší (poměr 7 : 3, ne o tolik víc).
- *picche armate, armati, huomini armati di corsaletto* = **pikenýři ve zbroji**, muži ve zbroji (v půlzbroji {corsaletto}); *picche secche, picche disarmate, disarmati* = **pikenýři bez zbroje**; ne „ozbrojení / neozbrojení“, protože píku mají všichni. *fanti* = pěšáci, *huomini* = muži, *soldato perito* = zkušený voják.
- *armare la battaglia, la testa, i fianchi* = **obestavět** šik, čelo, boky [pikenýry ve zbroji]; *armare vn sito* = **obsadit prostor** (zjistit, kolik mužstva se na něj vejde); *sito* = prostor, místo.
- *testa, fronte* = čelo, *coda* = týl (u pochodového šiku a manipulu konec), *fianco* = bok, *angoli* = rohy šiku, *fila* = řada, *per fila* = v řadě. *corpo della battaglia* = těleso šiku. *à spalla à spalla* = rameno vedle ramene; *à schena* = za záda; *di mano in mano* = postupně.
- *marchiare* = pochodovat; *spezzare dell'ordinanza file 32* = oddělit z pochodového šiku 32 řad; *affermare* = zastavit; *far voltare faccia* = obrátit čelem; *commettere à* = uložit komu; *raddoppiare* = zdvojovat.
- *manipolo* = manipul; *maniche d'archibugieri* = rukávy arkebuzírů; *corni* = rohy arkebuzírů; *ala d'huomini d'arme* = křídlo kyrysníků; *caualli leggieri* = lehcí jezdci; *squadrone* = čtverhran (jízdy); *Sargente* = šikovatel; *Capitano* = kapitán.
- Počty: *partire per* = dělit čím, *ne viene / venirà* = vyjde, *multiplicare con* = násobit čím, *auanza* = zbývá, zbude, *radice* = odmocnina, *cauare* = odečíst, *sommare* = sečíst, *calcolo* = výpočet, *regola* = trojčlenka.
- *piede* = stopa, *oncia* = unce (1/12 stopy), *passo* = krok (5 stop, měřený), *passo andante* = běžný krok (dva dají jeden krok).

## Překlad
- Věrný a přirozený, plynulost „středně“. Dlouhá souvětí s gerundii rozděl do vět návodu („Vezme se…, vydělí se…“), nutné doplňky dej do `[ ]`. Čísla v `cs` číslicemi, v tisku slovy = slovy.
- **Výpočty musí vyjít:** každý znovu spočítej. Chybu tisku v `de` i `cs` nech a vysvětli stručnou poznámkou; správný výpočet nekomentuj. Porovnej i text s čísly v obrazci a s předchozími stranami, na které odkazuje.
- **Oslovení:** oba si vykají. *Signor Conte* = „pane hrabě“, *Vostra Signoria (Illustrissima)* = „Vaše (nejjasnější) Milost“, *Signor mio* = „můj pane“. Alberico je starší a proslulý vojevůdce, Sebastiano zdvořilý mladší příbuzný. Zdvořilosti přelož čtivě, ale nevynechávej.
  Věnování: *Molto Illustre* = „velmi vznešený“, *Vostra Signoria Illustre* = „Vaše vznešená Milost“; vzletný, ale srozumitelný sloh.
- `{termín}` jen u hesel glosáře, při prvním výskytu na straně, tvar přesně podle `de`. Vlastní jména do `{}` nedávej. Chybějící tvar nebo heslo navrhni ve zprávě; glosář needituj.
- Poznámky stručné a jen kde pomohou. Fakt si nevymýšlej; nejisté ztotožnění označ „snad“ nebo „patrně“ a uveď ve zprávě. Poznámky s „: “ piš jako blok `|-`. Odkaz uvnitř knihy: `[[009r|list 9 r]]`; na obrazec odkaž, jen když je na jiné straně.
- *Lunghezza* = hloubka vysvětluje poznámka na 006r; neopakuj ji.

## Výstup
- Překladatel nastaví `stav: prelozeno`, revizor `zkontrolovano`; `overeno_clovekem` zůstává `false`. Ukládej stranu po straně, cizí strany jen čti, necommituj, další agenty nespouštěj.
- Na konci `python -I -X utf8 nastroje/over_strany.py knihy/cataneo-1571 <id …> --prisne` (0 chyb) a `python -I -X utf8 nastroje/over_glosar_odkazy.py knihy/cataneo-1571` (ve tvé dávce jen tvary, které navrhuješ doplnit).
- Zpráva `zdroje/kontrola/<preklad|revize>-<dávka>.md`: nejistá čtení, sporná místa (IT + CS + důvod), chyby tisku a výpočtů, nejistá fakta, návrhy hesel a tvarů.

| Dávka | Strany | Obsah |
|---|---|---|
| A | titul, venovani-1 – 4, obsah, 001r–003v, kolofon | věnování, předmluva, začátek rozhovoru, druhy šiků |
| B | 004r–012v (006r a 006v jsou hotové vzory) | tabulky poměrů, výpočet a obestavění šiku, obrazce 1–9 |
| C | 013r–015v, 016r, 017r–019v, 020r, 021r–021v | šik co do plochy, první a druhý způsob pochodu, obrazce 10–23 |
| D | 022r–022v, 023r, 024r–030v | třetí způsob, rukávy, rohy, jízda, obsazení prostoru, obrazce 24–43 |
