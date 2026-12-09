# Vojenské manuály – dvojjazyčné edice

Digitální edice raně novověkých vojenských příruček: německý originál (podle skenu) a český překlad,
čtené vedle sebe, s poznámkami překladatele, věcným rejstříkem, odkazy na skeny a exportem do PDF.

Web je čistě statický (HTML + CSS + JS, data vložená jako `<script>`), takže:
- **offline**: sestav web (`python -I nastroje/build.py`) a otevři `docs/index.html` dvojklikem,
- **GitHub Pages**: web sestavuje a nasazuje GitHub Actions (`.github/workflows/pages.yml`) při každém pushi do `main`:
  zkontroluje data všech knih (`over_strany.py`; chyba = nenasadí se), spustí `build.py` a nasadí `docs/`.
  Nastavení repozitáře: Settings → Pages → Build and deployment → Source: **GitHub Actions**.
  Na ostatních větvích (`develop`, revize…) a v pull requestech běží stejná kontrola, build a testy bez nasazení
  (`.github/workflows/kontrola.yml`) – chyba se tak ukáže dřív, než se větev sloučí do `main`.
  Lokálně se `docs/` dál sestavuje příkazem `python -I nastroje/build.py` (náhled, offline použití).

## Struktura

```
PRAVIDLA_PREKLADU.md        pravidla překladu a popis datového formátu (závazné pro lidi i agenty)
PRIDANI_KNIHY.md            postup přidání nové knihy (podklady → import nebo založení stran → glosář → agenti → build)
GLOSAR.md                   architektura třívrstvého sdíleného glosáře (Varianta A)
projekt.yaml                nastavení webu: autor, kontakt, skupina, sociální sítě, údaje pro podporu (dar), Google formulář „nahlásit chybu“ (formular)
glosar/
  zaklad.yaml               1. vrstva glosáře: společné české pojmy, kategorie, poznámky a hledat
  jazyky/<jazyk>.yaml       2. vrstva glosáře: tvary originálu a bez_odkazu podle jazyka (de.yaml, it.yaml, …)
knihy/
  fronsberger-1564/
    kniha.yaml              metadata knihy, zdroj skenů, pořadí předsádky, pokyny k překladu
    glosar.yaml             3. vrstva glosáře: jen knižní specifika, lokální osoby/místa a homonymní priority
    strany/<id>.yaml        ZDROJ PRAVDY: jedna strana tisku = jeden soubor (bloky DE ↔ CS, poznámky)
    obrazky/                vyobrazení z pracovního překladu + dřevořezy vyříznuté ze skenu (drevorez-<sken>.jpg)
    zdroje/                 OCR skenů (ocr_bsb/), IIIF manifest, zprávy z kontrol (kontrola/)
    SPORNA_MISTA.md         souhrn sporných míst překladu k rozhodnutí
nastroje/
  build.py                  sestavení webu do docs/ (--prisne = chyba YAML shodí build)
  over_strany.py            kontrola dat (struktura, párování, poznámky, terminologie, obrázky; --prisne pro CI)
  kolize_glosare.py         podklad k rozhodnutí kolizí tvarů glosáře (k_rozhodnuti) → glosar/KOLIZE_K_ROZHODNUTI.md
  over_glosar_odkazy.py     kontrola nefunkčních odkazů {Termín} do glosáře napříč knihami (--souhrn / --detail)
  overeno_clovekem.py       označení stran, které ručně ověřil člověk (pole overeno_clovekem + otisk obsahu)
  overeni.py                otisk obsahu ověřené strany (ochrana proti pozdějším změnám)
  yaml_io.py                sdílené ukládání YAML stran v jednotném formátu (funkce dump)
  glosar_io.py              třívrstvé slučování glosáře (zaklad ← jazyk ← kniha); samostatně vypíše terminologii knihy
  zaloz_strany.py           založení prázdných stran knihy bez pracovního překladu (převod snímek → list/strana)
  stahni_ocr_bsb.py         stažení OCR z digitale-sammlungen.de
  stahni_ocr_ia.py          stažení OCR z Internet Archive (djvu.xml) po stranách → zdroje/ocr_ia/NNNN.txt
  stahni_ocr_erara.py       stažení OCR z e-rara.ch (fulltext plain) po stranách → zdroje/ocr_erara/NNNN.txt + ids.tsv
  dta_strany.py             rozdělení přepisu Deutsches Textarchiv (TEI) po stranách → zdroje/dta/NNNN.txt
  vyrez_drevorezy.py        výřez dřevořezů ze skenu přes IIIF (bloky obrazek se souborem drevorez-*.jpg)
  optimalizuj_obrazky.py    bezpečná optimalizace obrázků v knihy/*/obrazky/ (--zkouska pro náhled úspory)
  normalizuj_zkratky.py     sjednocení přepisu zkratek tisku (ꝛc., vñ, …)
  odkazy_rytiny.py          Lavater: označení odkazů na mědirytiny v překladu značkou [[tab-NN|text]]
  odkazy_strany.py          označení odkazů na čísla stran („Čti s. 5“) značkou [[id|text]] (knihy se stránkováním)
  archiv/                   jednorázové importy a migrace (import_*.py, migrace_sken_45899.py, solms_*.py)
  web/                      šablony a aplikace (app.js, app.css, kniha.html, index.html, o-projektu.html, hledani.html + hledani.js,
                            jadro.js = čisté funkce sdílené čtečkou a hledáním, logo.png, payment_qr.png, fonts/)
testy/                      automatické testy (python -m unittest discover -s testy -v) – build, validátor, parita Python↔JS, invarianty docs/
docs/                       VYGENEROVANÝ web – není v gitu (.gitignore), sestavuje se lokálně i v GitHub Actions; needitovat ručně
.claude/agents/             specializovaní agenti: prepisovac (volitelný přepis/audit OCR proti skenu), prekladatel, kontrola-prekladu
Fronsberger/                původní pracovní překlad (export z Google Docs) – archiv, už se needituje
```

## Proč YAML po stranách
- čitelný a editovatelný v libovolném editoru, dlouhé texty jako bloky `|-` (jeden odstavec = jeden řádek → přehledné diffy v Gitu),
- jedna strana tisku = jeden soubor → korektury bez zásahu do kódu, snadné dělení práce (shardy po 15–20 stranách),
- každý blok drží originál i překlad pohromadě → zrcadlové zobrazení se nerozjede.

## Postup práce
1. Korektura: uprav `knihy/<kniha>/strany/<id>.yaml` (nebo terminologii v `glosar.yaml`).
2. Kontrola: `python -I nastroje/over_strany.py knihy/fronsberger-1564 [id …]`
3. Ruční ověření: po přečtení a schválení strany `python -I nastroje/overeno_clovekem.py knihy/fronsberger-1564 001r-002v --kdo "jméno"`
   (`--zrusit` zruší, `--prehled` vypíše ověřené a změněné, `--zmeny` porovná s posledním commitem). `stav: zkontrolovano` = strojová kontrola,
   `overeno_clovekem: true` = ověřil člověk; uložený otisk obsahu (`overeno_otisk`) hlídá, aby se ověřená strana už nezměnila
   (změna = chyba v `over_strany.py` i v CI, viz PRAVIDLA_PREKLADU.md § 5).
4. Sestavení webu: `python -I nastroje/build.py`
   Build trvá několik sekund a je deterministický: soubory nesou `?v=<otisk obsahu>`, takže prohlížeč stahuje znovu jen
   to, co se opravdu změnilo, a nezměněná kniha nevytvoří změnu v gitu. Rejstřík v `data.js` ukládá výskyty jako
   `[blok, začátek, konec]` a úryvky skládá prohlížeč; mapa tvarů obsahuje jen tvary z glosáře + výjimky, koncovky
   dopočítá `app.js` (`najdiHeslo`) stejným pravidlem jako `build.py` (`odvod_tvar`).
   Stránka Hledání (`docs/hledani.html`) čte katalog `docs/hledani/katalog.js` (knihy, kapitoly, hesla rejstříků a společný
   glosář = hesla `glosar/zaklad.yaml` použitá aspoň v jedné knize) a plné texty `docs/hledani/<kniha>.js` načítá až při dotazu
   (funguje i z `file://`). Stav je v hashi: `hledani.html#q=…&jazyk=de&stoleti=16&j=cs`, detail hesla `#heslo/<id>`;
   filtry knihovny na `index.html` obdobně `#jazyk=it&stoleti=17&raz=autor`.
5. Náhled: otevři `docs/index.html`, nebo `python -m http.server 8766 --directory docs` a http://localhost:8766/

Nová kniha: vytvoř `knihy/<id>/` se stejnou strukturou (kniha.yaml, glosar.yaml, strany/) – build ji přidá do rozcestníku.
Podrobný postup krok za krokem včetně kontrolního seznamu: [PRIDANI_KNIHY.md](PRIDANI_KNIHY.md).
Pořadí stran určuje pole `sken` (číslo snímku). V `kniha.yaml` nastav `strankovani: folio` (fol. XII r) nebo `strany` (str. 12)
a údaje o skenech (`sken.url_strana`, `sken.url_obrazek` s {sken}/{sken4}/{sken5}/{sirka}, `sken.paticka`).

Knihy: `fronsberger-1564` (Fronsperger, Kriegs Ordnung vnd Regiment, sken BSB), `lavater-1651`
(Lavater, Kriegs-Büchlein, Curych 1651; německý text z přepisu Deutsches Textarchiv, CC BY-SA 4.0), `bern-1615`
(Město Bern, Kurtzer Begriff vnd Anleitung Des Kriegs Exercitij vnd Vbung, Bern 1615; sken UB Bern / e-rara)
`solms-1559` (Reinhard hrabě ze Solmsu, Kriegsbeschreibung – Das erst bis neundt Buch, Lich 1559; sken BSB)
`ott-1530` (Michael Ott von Echterdingen, Kriegsordnung, Augsburg kolem 1530; sken BSB bsb00089558)
`wintzenberger-1588` (Daniel Wintzenberger, Beschreibung einer Kriegs-Ordnung, Drážďany 1588; sken BSB bsb00032546)
a `tartaglia-1554` (Niccolò Tartaglia, Quesiti et inventioni diverse, Benátky 1554 – **italský originál**, `jazyk: it`;
sken BSB bsb11221340; přeloženy knihy I–VI s dodatkem)
`della-valle-1528` (Battista della Valle, Vallo, Benátky 1528 – italsky; sken Getty Research Institute v Internet
Archive vallolibrocotine00dell)
a `cataneo-1574` (Girolamo Cataneo, Most briefe tables, Londýn 1574 – **anglický překlad** z italštiny, `jazyk: en`;
sken Boston Public Library v Internet Archive mostbriefetables00cata; číselné tabulky zatím jen jako obrázky)
a `ryff-1558` (Walther Hermann Ryff, Der Geometrischen Büxenmeisterey, Norimberk 1558 – kniha II Ryffovy „Architektury“,
německý převod Tartaglii: dělostřelectvo, opevňování a Turín, šiky; sken BSB bsb00087691; poznámky odkazují na
paralelní místa v `tartaglia-1554`)
a `cornazzano-1520` (Antonio Cornazzano, De re militari, Florencie 1520 – italská báseň v tercínách, originál po
tercínách, překlad prózou; sken Biblioteca Nazionale Centrale di Roma v Internet Archive bub_gb_4ZoqHCi4uhkC,
chybějící listy podle druhého exempláře a přetisku 1536 – pole `sken_jinde`)
a `lochner-1557` (Zacharias Lochner, Zwey Büchlein der gerechneten Schlachtordnung, Norimberk 1557 – tabulky
čtvercových šiků pro 1–250 praporců a 100–100 000 mužů; sken BSB bsb00032540; tabulky jako výřezy skenu s popisem,
odchylky tisku od výpočtu uvedeny v popisu)
a `dubellay-1553` (Guillaume du Bellay [připsáno; autorem je patrně Raymond de Fourquevaux], Instructions sur le
faict de la guerre, Paříž 1553 – **francouzský originál**, `jazyk: fr`; sken ETH-Bibliothek Zürich na e-rara 10007720,
id stran e-rara nejsou souvislá – `sken.id_skoky`; foliace přeskakuje listy 85–88)
a `cleve-1558` (Filip Klevský, pán z Ravensteinu, Instruction de toutes manieres de guerroyer, tant par terre que
par mer, Paříž 1558 – **francouzský originál**, `jazyk: fr`, stránkováno; sken Google Books v Internet Archive
bub_gb_qjs8AAAAcAAJ; přepis ze skenu, OCR archivu jen pomocně; německý překlad téže knihy je Devátá kniha `solms-1559`)
a `barret-1598` (Robert Barret, The Theorike and Practike of Moderne Warres, Londýn 1598 – **anglický originál**,
`jazyk: en`, stránkováno; dialog šlechtice s kapitánem v šesti knihách; mikrofilm Early English Books v Internet
Archive; strana N = sken N + 7, od str. 159 sken N + 9 (dvě skládané tabule ležení); marginálie jako poznámky,
obrazce a početní tabulky jako výřezy skenu s popisem; Barretův výklad cizích slov na konci knihy)
a `smythe-1590` (Sir John Smythe, Certain Discourses … Concerning the formes and effects of diuers sorts of weapons,
Londýn 1590 – **anglický originál**, `jazyk: en`, foliováno; obhajoba dlouhého luku a kritika „nizozemských“
válečníků; mikrofilm Early English Books v Internet Archive; nefoliovaná předmluva (Proeme) `u001r`–`u017v`
= sken 2N, fol. N r = sken 2N + 34; marginálie a čitelné rukopisné přípisky čtenáře jako poznámky)
a `chantareau-1540` (Jacques Chantereau, Le miroir des armes militaires et instruction des gens de pied – **francouzský
rukopis** kolem 1540, BnF Français 650, `jazyk: fr`, foliováno; věnovací exemplář pro Františka I. s kresbami šiků
v ozdobných rámech a skládanými tabulemi fol. 31–40; sken Gallica (f = zobrazení), přepis paleograficky z PDF,
protože Gallica blokuje automatický přístup; list N r = f 2N + 5, skládané listy N r = f 4N − 56, N v = f 4N − 55)
a `salazar-1536` (Diego de Salazar, Tratado de re militari, Alcalá de Henares 1536 – **španělský originál**, `jazyk: es`,
foliováno; dialog Gonzala Fernándeze de Córdoba („Gran Capitán“) s vévodou z Nájery v sedmi knihách, volné
přepracování Machiavelliho „Dell'arte della guerra“; sken BSB bsb10196118 (NoC-NC), přepis ze skenu, OCR BSB jen
pomocně; fol. N r = sken 2N + 5; obrazce šiků a ležení s legendou značek na fol. 18 v; španělské tvary glosáře
normalizuje build jako francouzské)
a `vega-1569` (Luis Gutiérrez de la Vega, Nuevo tractado y compendio de re militari, Medina del Campo 1569 – **španělský
originál**, `jazyk: es`, foliováno od titulu; příručka kapitána španělské pěchoty o pochodu, ubytování, strážích
a šikování tercií; BNE R/35791 (CC BY 4.0) – BNE nemá IIIF a blokuje automatický přístup, proto jsou náhledy skenů
dvoustrany z PDF uložené v `obrazky/sken-NNNN.jpg` (`url_obrazek: obrazky/sken-{sken4}.jpg`); list N r = sken N + 2,
N v = sken N + 3; přepis ze skenu nejdřív samostatně (agent `prepisovac`), OCR BNE jen pomocně),
`valdes-1589` (Francisco de Valdés, Espeio y deceplina militar, Brusel 1589 – **španělský originál**, `jazyk: es`;
dialog Londoña a Vargase o úřadu nejvyššího šikovatele; tištěné marginálie jsou poznámky „Marginálie: *…* – …“;
list N r = sken N + 2, N v = sken N + 3) a `londono-1589` (Sancho de Londoño, Discurso sobre la forma de reduzir la
disciplina militar, psáno 1568 – **španělský originál**, `jazyk: es`; přívazek téhož svazku s vlastní foliací, list
N r = sken N + 44, N v = sken N + 45). Obě knihy sdílejí sken BNE R/8454 (CC BY 4.0) a mají náhledy z PDF v `obrazky/`.
Kniha `seldeneck-1480` (Philipp von Seldeneck, Kriegsbuch – **německý rukopis** konce 15. stol., BLB Karlsruhe,
Cod. Durlach 18, fol. 78r–116r, foliováno; řády vozové hradby, přísahy, řád pěchoty, polní zřízení jízdy) se
nepřepisuje z rukopisu, ale z **kritické edice K. Neubauera** (Diss. Heidelberg 1963, digitalizace UB Bielefeld;
snímky stran v `raw/seldeneck-neubauer/`, mimo git) a ověřuje se proti rukopisu; sken BLB přes IIIF (Public Domain),
ID snímku = 2055175 + sken, prázdné listy 96v–100v se vynechávají; kresby šiků jako výřezy `obrazec-<sken>.jpg`.
Volitelné pole `titul_popisek` v `kniha.yaml` nahrazuje popisek „Titulní list“ u úvodního obrázku (rukopis bez titulu).
Kniha `lhor-1569` (Hans Lhor, Kriegs Feldbüchlin von allerlay Schlachtordnungen, Dillingen 1569 – deset knížek tabulek
čtvercových a trojúhelníkových šiků a odlamování dlouhého pochodového šiku; sken BSB bsb00024636, fol. N r = sken
2N + 13, úvod `titul`, `venovani-1…5`) má tabulky jako výřezy skenu `tabulka-<sken>.jpg` s popisem (vzor `lochner-1557`);
prázdné tištěné mřížky se vynechávají, dvě rozkládací tabule šiků jsou `priloha-2`, `priloha-3` (`obrazec-<sken>.jpg`).
Kniha `schwendi-1593` (Lazarus von Schwendi, Kriegs Discurs, Frankfurt 1593, vyd. Hans Löwenklau; sken BSB
bsb10202390) je stránkovaná: strana N = sken N + 10 (`001`–`165`); úvod `titul`, `portret` (`portret-4.jpg`), `verse`,
`venovani-1…4` (věnování Karlu st. ze Žerotína), na konci `rejstrik-1…2` a `signet` (`signet-178.jpg`). Str. 118–165 jsou
Löwenklauem připojené říšské řády ze Špýru 1570 (služební list jízdy, jezdecký soud, artikulní list knechtů).
Kniha `hohenspach-1577` (Stanislaus Hohenspach, Feldtschreiberey, Heidelberg 1577; SBB Hu 21700, PPN831996242) je
foliovaná: fol. N r = sken 2N + 19 (`001r`–`036r`), úvod `titul`, `venovani-1…10`, skládaná tabule `wachtzedel`.
Obrazový server SBB automatické dotazy odmítá, proto jsou skeny stran uloženy v knize (`obrazky/sken-NNNN.jpg`,
z PDF knihovny) a `url_obrazek` je relativní cesta; `url_strana` vede do prohlížeče SBB (`PHYS_{sken4}`; zástupné
`{sken4}`/`{sken5}` umí `url_obrazek` i `url_strana`).

Kniha `albrecht-1555` (Albrecht Pruský, Kriegsordnung, rukopis, Královec 1555; SBB Ms. boruss. fol. 441, PPN77302557X)
je přepsána přímo ze skenu (bez OCR). Má dvojí foliaci: tužkovou předsádku (`kartuse`, `exlibris`, `titul`,
`venovani-1…15`, `verse-1…12`, `rejstrik-1…6`) a inkoustovou `001r`–`213r` (fol. 1 r = sken 47; list 76 ve foliaci
chybí; dvojstrany mají id levého listu). Skeny jsou jako u Hohenspacha uloženy v knize (`obrazky/sken-NNNN.jpg`),
kresby na smíšených stranách jako výřezy `obrazky/obrazec-<sken>.jpg`. Pracovní zadání a zprávy překladu a revize
jsou v `knihy/albrecht-1555/zdroje/`.

## Web
- čtení po **kapitolách** (`#/kap/<id>`) i po **stranách tisku** (`#/strana/018r`), šipky ← → listují,
- předěl strany uvnitř kapitoly: folio, číslo skenu, levá/pravá strana, odkaz na samostatnou stranu a na sken,
- přepínač **Originál / Jen překlad** (klávesa O), světlý/tmavý režim,
- **věcný rejstřík** (`#/rejstrik`) s ukázkami vět, odkazy na kapitolu i stranu; termíny v textu vedou do rejstříku,
- **odkazy na jiné strany** (značka `[[id strany|text]]`), např. z textu na tabuli s mědirytinou – s náhledem obrázku po najetí myší,
- **hledání** v překladu i originálu bez ohledu na diakritiku,
- **PDF** (`#/tisk`): výběr kapitol nebo rozsahu stran, jen překlad / originál + překlad, tisk přes „Uložit jako PDF“.

## Verzování webu
Číslo verze je v `projekt.yaml` (pole `verze`) a zobrazuje se v patičce všech stránek. Formát MAJOR.MINOR.PATCH,
první vydaná verze 1.0.0. Po změně verze spusť `python -I nastroje/build.py`.

| Číslo | Kdy zvýšit | Příklad |
|---|---|---|
| třetí (PATCH) | opravy překladu a drobné úpravy | 1.0.0 → 1.0.1 |
| druhé (MINOR) | nová funkce webu nebo větší část ověřená člověkem | 1.0.1 → 1.1.0 |
| první (MAJOR) | nová kniha nebo zásadní přestavba | 1.1.0 → 2.0.0 |

Při zvýšení vyššího čísla se nižší nulují (1.2.3 → 1.3.0 → 2.0.0).

## Zdroje
- Fronsperger, *Kriegs Ordnung vnd Regiment*, Frankfurt a. M. 1564 (VD16 F 3130). Sken: Bayerische Staatsbibliothek
  München, 2 Polon. 9#Beibd.1, [bsb00045899](https://www.digitale-sammlungen.de/de/view/bsb00045899) (úplný sken; starší digitalizace bsb10150061 a Google Books vynechávají listy XXXVIII v–XXXIX r, LVIII v–LIX r a LXVIII v–LXIX r) – rightsstatements.org NoC-NC 1.0.
  Tentýž exemplář je v [Google Books](https://books.google.cz/books?id=7aBMAAAAcAAJ).
- Město Bern (připisováno Valentinu Friderichovi), *Kurtzer Begriff vnd Anleitung Des Kriegs Exercitij vnd Vbung*, Bern (Abraham Weerli) 1615. Sken: Universitätsbibliothek Bern, `MUE Rar alt 559`, [e-rara 2050509](https://www.e-rara.ch/bes_1/content/titleinfo/2050509) / [DOI 10.3931/e-rara-7750](https://doi.org/10.3931/e-rara-7750) – Public Domain Mark.
- Reinhard Graf zu Solms, *Dises Buch vnd Kriegsbeschreibung ... Das erst bis fünfft Buch*, Lich 1559 (VD16 R 938). Sken: Bayerische Staatsbibliothek München, Rar. 986, [bsb00085168](https://www.digitale-sammlungen.de/de/view/bsb00085168) – rightsstatements.org NoC-NC 1.0.
