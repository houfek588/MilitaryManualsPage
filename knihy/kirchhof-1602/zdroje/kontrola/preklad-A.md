# Překlad – dávka A (skeny 1–20): titul, ctenari, venovani-1…4, predmluva-1…6, 001–008

Přepis ze skenů HAB (výřezy 2000 px), překlad, `stav: prelozeno`, `overeno_clovekem: false`.
`over_strany.py … --prisne`: 20 stran, 0 chyb, 0 varování; `over_glosar_odkazy.py`: v dávce žádný nefunkční odkaz.

## Obsah
- **titul** – úplný titul (černo-červený tisk): obsah tří „rozprav“ (pevnosti a posádky / úřady pluku pěchoty,
  verbování, přehlídka, artikulní list, šiky, ležení, řeči / stanné právo, právo dlouhých pík, hrdelní právo);
  autor „deß Fürstlichen Hauses Spangenbergs jetzigen Burggrafen“; Frankfurt n. M., Joachim Brathering 1602.
- **ctenari** – 7 veršů „Zum Christlichen Leser“ (blok `verse`).
- **venovani-1–4** – věnování bratřím Albrechtu Ottovi, Filipovi a Jindřichu Vilémovi, hrabatům ze Solmsu (vládnout
  a chránit jako úřad vrchnosti, chvála solmského rodu, smysl knížky); datováno „auff dem Hauß Spangenberg / den 19. Maij / Anno 1602“.
- **predmluva-1–6** – předmluva čtenáři: Kirchhofův životopis (útěk ze studií k lancknechtům, služba do r. 1555,
  pobyt u dělostřelců a zbrojmistrů, zajetí Burgunďany 10. 6. 1558 a 33 dní ve vězení v Lucemburku), proč píše,
  „papíroví vojáci“ a válčení z knih, výklad slova „Feindt“ a „Feldtherr“, členění na tři díly a odkazy E./A./D.
- **001–008** – Erster Theil, kap. I–VIII: co je válka; příčina války (Boží trest/zkouška); zda křesťan smí válčit
  (odkaz na Luthera 1526/27 a A. Muscula 1558, čtyři články „křesťanského pravidla“, Summa); útočné a obranné války,
  přísloví starých Němců, biblické příklady (Abraham, David, Jóchanan, Makabejští); jak se páni mají chystat k válce
  (Kroisos, L 14); volba plukovníků a dalších velitelů; jednat podle služebního listu.

## Nejistá čtení a sporná místa
| strana | de | pozn. |
|---|---|---|
| titul | „Lägerschlagen / **Auffsein** / Bevrlauben“ | písmeno poškozené, lze číst i „Auffſern“; přepsáno Auffsein (vytažení z ležení). |
| predmluva-1 | „Dannenher **ein geringes** nicht angesehen“ | v tisku „ein jgeringes“ (znak j/ſ před slovem), přepsáno bez něj, v poznámce. |
| predmluva-2 | „zwischen S. Wendel / vnd dem Closter Tuli / im **Glesserthal**“ | písmeno po „Gl-“ špatně otištěné, název údolí nejistý. |
| predmluva-2 | „gute **Kappen**“ | vyloženo jako „pořádné šarvátky/rány“, nejisté. |
| predmluva-2/3 | „was ich nit biß daher mit dem Leib erstattet … das vbrige meiner Fedder / vnnd der Memorien … zu Hülff kommen wöllen“ | anakolut, překlad podává pravděpodobný smysl. |
| predmluva-5/6 | „ist nur **wahnschafft** zu-|gangen“ | vyloženo „zběžně, nedokonale“ (wahnschaffen = nepovedený). |
| predmluva-6 | „keinen **abbescheiden**“ | nejspíš tisková chyba za „abgescheiden“; ponecháno. |
| 002 | „daß **nich** Fragens“ | tak v tisku; ponecháno. |
| 002 | „Exod. 26.“ | věcně patrně Lev. 26 (chyba tisku/autora), v poznámce. |
| 003 | „Gott **versuchem**“ | tak v tisku (chyba za versuchen). |
| 004 | marginálie „1. Reg. 6.“, „2. Par. 52.“ | míněno 2 Kr 6,16 (= 4. Reg.) a 2 Pa 32,8 – chyby tisku, v poznámce. |
| 004 | začátek „Es ist sich aber vor dem bösen …“ | bez odsazení → veden jako `pokracovani: true` (4. článek z str. 3), ačkoli str. 3 končí krátkým řádkem. |
| 005 | marginálie „Gen 18.“, „drey hundert“ | příběh je v Gn 14 (318 mužů). |

Ověřeno ve zvětšeném výřezu: data (19. Maij 1602; Anno 55, 58; 10. Junii; „drey Tag vber einen Monat“), letopočty
Luther „Anno 27.“ a Musculus „Anno 58.“, všechny marginálie (biblické odkazy, „Chartacei milites“, „Encomion Belli“,
„Feindt / wie zu verstehen“, „Notwehr recht…“, „Wagen vmbwenden“, „Herodotus lib. 1. Clio genennet“).

## Terminologická rozhodnutí
- Kriegs Regiment (titul) → „válečný řád“ (glosář); Kriegshandlungen → „Válečné činy“ (shodně se str. 53 jiné dávky).
- **Feldtherr** (predmluva-6) → „vojevůdce“ shodně se str. 53, s poznámkou, že jde o válčícího panovníka (= Kriegsherr).
- Kriegsleut → válečníci (kniha.yaml), Kriegsvolck → válečný lid, Bestallung → služební list, Oberkeit → vrchnost,
  Hofleute → dvořané (bez `{}`, glosář heslo nemá), Stehendt Recht → stanné právo (bez `{}`).
- Ozdobná dřevořezová hlavička na str. 1 není jako `obrazek` zařazena (jen výzdoba), zmíněna v poznámce.

## Návrhy do glosáře
- `Feldtherr, Feldtherrn` → přidat jako tvar k heslu **válečný pán**, nebo založit heslo „vojevůdce (Feldtherr)“ s pozn.
  „pán/kníže, který válku vede a platí“ – sjednotit se str. 53 (tam „vojevůdce“).
- `Hofleut, Hofleuten` → **dvořané** (kat. jízda; pozn. „šlechtická/dvorská těžká jízda“).
- `Stehendt Recht` → **stanné právo** (kat. soud).
- `Gardthauffen` → tvar k heslu **gartování** (houfy gartujících knechtů).
- `Jahrbestallung` → **roční služební list** (kat. služba).
- `Artalarey` → tvar k heslu **dělostřelectvo**; `Feldtlägern`, `Feldtzügen`, `Häuptleuten`, `Landtsknecht Häuptleut` – ověřit, zda normalizace tvarů pokrývá (odkazy fungují u Feldtzügen, Feldtlägern, Häuptleuten; složenina „Landtsknecht Häuptleut“ ne).
- `Kriegshauffen` → **válečný houf** / šik.

## Osoby a místa (rejstřík)
Osoby: Hans Wilhelm Kirchhof; Albrecht Otto I., Filip a Jindřich Vilém ze Solmsu (Solms-Laubach) a jejich otec
Jan Jiří I.; Filip I. Velkomyslný, lantkrabě hesenský; Jan VI. z Leyen, arcibiskup trevírský (nejmenován); Titus Livius;
Julius Caesar; Martin Luther; Andreas Musculus; Kain, Ábel, Abraham, Lot, David, Jóchanan syn Káreachův, Makabejští;
Kroisos; Hérodotos.
Místa: Solms, Münzenberg, Sonnewalde; Spangenberg; Hesensko, Katzenelnbogen, Diez, Ziegenhain, Nidda; Sankt Wendel,
klášter Tholey, „Glesserthal“; Lucemburk (Lützelburg); Trevír; Španělsko, Francie; Sodoma; Siklag; Frankfurt n. M.

## Hranice dávky
- Konec: str. 8 končí „Ist auch bedencklich vnd“ (kustoda „gantz“); str. 009 (jiná dávka) začíná „gantz nachtheilig …“
  s `pokracovani: true` – české „Je to také povážlivé a | velmi nevýhodné …“ navazuje.
- Všechny přechody uvnitř dávky (venovani-1→2→3, predmluva-1→…→6, 001→…→008) jsou ošetřeny `pokracovani: true`.

## Ostatní
- kniha.yaml (`autor_zivot`) uvádí „purkrabí v Kasselu“; titul i podpis věnování ho uvádějí jako purkrabího
  **na Spangenbergu** („deß Fürstlichen Hauses Spangenbergs jetzigen Burggrafen“) – navrhuji opravit.
- Titul zmiňuje jako druhou část pluk pěchoty, verbování atd., kdežto předmluva (predmluva-6) popisuje 2. díl jako
  „Feldtläger“ a 3. díl jako soudní řízení – rozdíl je v originále.
