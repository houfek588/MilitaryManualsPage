# Knihy edice

Katalog knih v `knihy/` (45 knih) se zvláštnostmi jednotlivých vydání a skenů a seznam zdrojů originálů s licencemi.
Obecnou strukturu projektu popisuje [README.md](README.md), postup přidání knihy [PRIDANI_KNIHY.md](PRIDANI_KNIHY.md).
Údaje o knize a skenu jsou závazně v `knihy/<kniha>/kniha.yaml` – při přidání knihy doplň i tento přehled.

## Katalog

- `fronsberger-1564` (Fronsperger, Kriegs Ordnung vnd Regiment, sken BSB)
- `lavater-1651` (Lavater, Kriegs-Büchlein, Curych 1651; německý text z přepisu Deutsches Textarchiv, CC BY-SA 4.0)
- `bern-1615` (Město Bern, Kurtzer Begriff vnd Anleitung Des Kriegs Exercitij vnd Vbung, Bern 1615; sken UB Bern / e-rara)
- `solms-1559` (Reinhard hrabě ze Solmsu, Kriegsbeschreibung – Das erst bis neundt Buch, Lich 1559; sken BSB)
- `ott-1530` (Michael Ott von Echterdingen, Kriegsordnung, Augsburg kolem 1530; sken BSB bsb00089558)
- `wintzenberger-1588` (Daniel Wintzenberger, Beschreibung einer Kriegs-Ordnung, Drážďany 1588; sken BSB bsb00032546)
- `tartaglia-1554` (Niccolò Tartaglia, Quesiti et inventioni diverse, Benátky 1554 – **italský originál**, `jazyk: it`;
  sken BSB bsb11221340; přeloženy knihy I–VI s dodatkem)
- `della-valle-1528` (Battista della Valle, Vallo, Benátky 1528 – italsky; sken Getty Research Institute v Internet
  Archive vallolibrocotine00dell)
- `cataneo-1574` (Girolamo Cataneo, Most briefe tables, Londýn 1574 – **anglický překlad** z italštiny, `jazyk: en`;
  sken Boston Public Library v Internet Archive mostbriefetables00cata; číselné tabulky zatím jen jako obrázky)
- `whitehorne-1573` (Peter Whitehorne, Certaine wayes for the ordering of Souldiours in battelray, Londýn 1573 – **anglický originál**, `jazyk: en`;
  dodatky k Whitehornovu překladu Machiavelliho Umění válečného: šiky, pevnosti, ledek a prach, děla, miny a ohňová díla, plovací pás a zprávy světly; sken Boston Public Library v Internet Archive
  certainevvayesfo00whit, svázáno s `cataneo-1574`) je foliovaná: list N r = sken 2N + 3 (`002r`–`017v`), od 18 r 2N + 5 (`018r`–`052r`), snímky 39 a 40 jsou
  zdvojený dvojlist. Švabach, OCR archivu nepoužitelné. Šiky a receptury převádějí `tartaglia-1554`, rozprava o dělostřelectvu Machiavelliho Rozpravy II, 17, ledek a prach patrně Biringuccia.
  Tabulka 23 receptur prachu na listech 31 r – 32 v je jen jako obrázek.
- `ryff-1558` (Walther Hermann Ryff, Der Geometrischen Büxenmeisterey, Norimberk 1558 – kniha II Ryffovy „Architektury“,
  německý převod Tartaglii: dělostřelectvo, opevňování a Turín, šiky; sken BSB bsb00087691; poznámky odkazují na
  paralelní místa v `tartaglia-1554`)
- `cornazzano-1520` (Antonio Cornazzano, De re militari, Florencie 1520 – italská báseň v tercínách, originál po
  tercínách, překlad prózou; sken Biblioteca Nazionale Centrale di Roma v Internet Archive bub_gb_4ZoqHCi4uhkC,
  chybějící listy podle druhého exempláře a přetisku 1536 – pole `sken_jinde`)
- `lochner-1557` (Zacharias Lochner, Zwey Büchlein der gerechneten Schlachtordnung, Norimberk 1557 – tabulky
  čtvercových šiků pro 1–250 praporců a 100–100 000 mužů; sken BSB bsb00032540; tabulky jako výřezy skenu s popisem,
  odchylky tisku od výpočtu uvedeny v popisu)
- `dubellay-1553` (Guillaume du Bellay [připsáno; autorem je patrně Raymond de Fourquevaux], Instructions sur le
  faict de la guerre, Paříž 1553 – **francouzský originál**, `jazyk: fr`; sken ETH-Bibliothek Zürich na e-rara 10007720,
  id stran e-rara nejsou souvislá – `sken.id_skoky`; foliace přeskakuje listy 85–88)
- `cleve-1558` (Filip Klevský, pán z Ravensteinu, Instruction de toutes manieres de guerroyer, tant par terre que
  par mer, Paříž 1558 – **francouzský originál**, `jazyk: fr`, stránkováno; sken Google Books v Internet Archive
  bub_gb_qjs8AAAAcAAJ; přepis ze skenu, OCR archivu jen pomocně; německý překlad téže knihy je Devátá kniha `solms-1559`)
- `barret-1598` (Robert Barret, The Theorike and Practike of Moderne Warres, Londýn 1598 – **anglický originál**,
  `jazyk: en`, stránkováno; dialog šlechtice s kapitánem v šesti knihách; mikrofilm Early English Books v Internet
  Archive; strana N = sken N + 7, od str. 159 sken N + 9 (dvě skládané tabule ležení); marginálie jako poznámky,
  obrazce a početní tabulky jako výřezy skenu s popisem; Barretův výklad cizích slov na konci knihy)
- `smythe-1590` (Sir John Smythe, Certain Discourses … Concerning the formes and effects of diuers sorts of weapons,
  Londýn 1590 – **anglický originál**, `jazyk: en`, foliováno; obhajoba dlouhého luku a kritika „nizozemských“
  válečníků; mikrofilm Early English Books v Internet Archive; nefoliovaná předmluva (Proeme) `u001r`–`u017v`
  = sken 2N, fol. N r = sken 2N + 34; marginálie a čitelné rukopisné přípisky čtenáře jako poznámky)
- `vegetius-1529` (Flavius Vegetius Renatus, Vier bücher der Ritterschafft, Augsburg 1529 – **raně novohornoněmecký
  překlad** antické „Epitoma rei militaris“ věnovaný Maxmiliánovi I., nefoliováno; list [N] r = sken 2N − 1; asi
  polovina stran jsou celostránkové dřevořezy strojů (`drevorez-<sken>.jpg`); „Ritter“ = voják (miles),
  „Wagenburg“ = ležení (castra) – knižní glosář přemapovává; na konci přídavek o puškařství a ohňostrojích)
- `barwick-1594` (Humfrey Barwick, A Breefe Discourse, Concerning the force and effect of all manuall weapons of fire,
  Londýn asi 1594 – **anglický originál**, `jazyk: en`, foliováno; odpověď na Smythe 1590 a Rogera Williamse
  v osmnácti rozpravách, obhajoba palných zbraní proti luku; mikrofilm Early English Books v Internet Archive;
  text z ručního přepisu **EEBO-TCP A05277** (CC0) rozděleného po snímcích do `zdroje/tcp/NNNN.txt`; úvod `u002r`–`u007r`
  = sken 2N − 2, fol. N r = sken 2N + 12, za skládanou tabulí `tab-01` (sken 66, na mikrofilmu složená) 2N + 14)
- `smythe-1595` (Sir John Smythe, Instructions, Obseruations, and Orders Mylitarie, Londýn 1595 – **anglický
  originál**, `jazyk: en`, stránkováno; praktické pokyny k výcviku a šikování pěchoty a jízdy a k odvodu a zbrojení
  domobrany; vydání 1595 = archy tisku 1594 s novým titulem a rozšířeným věnováním; text z přepisu **EEBO-TCP
  A12568** (vydání 1594) po snímcích v `zdroje/tcp/NNNN.txt`, věnování `venovani-1`–`25` (sken 2–26) přepsáno ze
  skenu; strana N = sken N + 35, po přeskočeném číslování 111 → 124 strana N = sken N + 23)
- `chantareau-1540` (Jacques Chantereau, Le miroir des armes militaires et instruction des gens de pied – **francouzský
  rukopis** kolem 1540, BnF Français 650, `jazyk: fr`, foliováno; věnovací exemplář pro Františka I. s kresbami šiků
  v ozdobných rámech a skládanými tabulemi fol. 31–40; sken Gallica (f = zobrazení), přepis paleograficky z PDF,
  protože Gallica blokuje automatický přístup; list N r = f 2N + 5, skládané listy N r = f 4N − 56, N v = f 4N − 55)
- `machiavelli-1521` (Niccolò Machiavelli, Libro della arte della guerra, Florencie 1521 – **italský originál**,
  `jazyk: it`, foliováno od titulu, první vydání; dialog Fabrizia Colonny s mladými Florenťany v sedmi knihách,
  obrazce šiků a ležení s vysvětlivkami značek na 115 v; text přepsán z náhledů Real Academia de la Historia,
  Madrid, 2/3441 (malé, `raw/machiavelli-1521/rah`) a celý zkontrolován na exempláři BNCF Firenze (Teca Digitale,
  CC BY-NC 4.0), jehož snímky ukazuje web (`obrazky/bncf-NNNN.jpg`, sken = pořadí snímku BNCF, odkaz na snímek přes
  `{erara_id}` se `zaklad_id: 4084922`); exemplář BNCF má složku i svázanou dvakrát: list N r = sken 2N + 8
  (N ≤ 72), 2N + 24 (N ≥ 73); OCR není, pomůckou je moderní text Wikisource v `zdroje/wikisource/`; španělské
  zpracování téhož díla je `salazar-1536`)
- `salazar-1536` (Diego de Salazar, Tratado de re militari, Alcalá de Henares 1536 – **španělský originál**, `jazyk: es`,
  foliováno; dialog Gonzala Fernándeze de Córdoba („Gran Capitán“) s vévodou z Nájery v sedmi knihách, volné
  přepracování Machiavelliho „Dell'arte della guerra“; sken BSB bsb10196118 (NoC-NC), přepis ze skenu, OCR BSB jen
  pomocně; fol. N r = sken 2N + 5; obrazce šiků a ležení s legendou značek na fol. 18 v; španělské tvary glosáře
  normalizuje build jako francouzské)
- `vega-1569` (Luis Gutiérrez de la Vega, Nuevo tractado y compendio de re militari, Medina del Campo 1569 – **španělský
  originál**, `jazyk: es`, foliováno od titulu; příručka kapitána španělské pěchoty o pochodu, ubytování, strážích
  a šikování tercií; BNE R/35791 (CC BY 4.0) – BNE nemá IIIF a blokuje automatický přístup, proto jsou náhledy skenů
  dvoustrany z PDF uložené v `obrazky/sken-NNNN.jpg` (`url_obrazek: obrazky/sken-{sken4}.jpg`); list N r = sken N + 2,
  N v = sken N + 3; přepis ze skenu nejdřív samostatně (agent `prepisovac`), OCR BNE jen pomocně)
- `valdes-1589` (Francisco de Valdés, Espeio y deceplina militar, Brusel 1589 – **španělský originál**, `jazyk: es`;
  dialog Londoña a Vargase o úřadu nejvyššího šikovatele; tištěné marginálie jsou poznámky „Marginálie: *…* – …“;
  list N r = sken N + 2, N v = sken N + 3)
- `londono-1589` (Sancho de Londoño, Discurso sobre la forma de reduzir la disciplina militar, psáno 1568 –
  **španělský originál**, `jazyk: es`; přívazek téhož svazku s vlastní foliací, list N r = sken N + 44, N v = sken N + 45).
  Valdés i Londoño sdílejí sken BNE R/8454 (CC BY 4.0) a mají náhledy z PDF v `obrazky/`.
- `eguiluz-1595` (Martín de Eguíluz, Milicia, discurso, y regla militar, Antverpy 1595 – **španělský originál**,
  `jazyk: es`, foliováno; úřady od vojáka po generálního kapitána, výpočty a nákresy šiků, smiřování sporů). OCR ani
  přepis neexistuje, `de` je přepis ze skenu. Obrázky stran načítá web z Euskal Memoria Digitala (jen asi 570 × 768 px;
  12 stran nasnímáno dvakrát, převod drží pole `sken`), výpočty a šiky jsou výřezy `obrazec-<sken>.jpg`. Revize četla
  hlavně z druhého exempláře (Biblioteca Foral de Bizkaia, PDF 400 dpi v `raw/`, mimo git; 001r = strana PDF 10, dál
  po jedné): exempláře se místy liší opravami sazby během tisku. Marginálie jsou poznámky „Marginálie: *…* – …“.
- `seldeneck-1480` (Philipp von Seldeneck, Kriegsbuch – **německý rukopis** konce 15. stol., BLB Karlsruhe,
  Cod. Durlach 18, fol. 78r–116r, foliováno; řády vozové hradby, přísahy, řád pěchoty, polní zřízení jízdy) se
  nepřepisuje z rukopisu, ale z **kritické edice K. Neubauera** (Diss. Heidelberg 1963, digitalizace UB Bielefeld;
  snímky stran v `raw/seldeneck-neubauer/`, mimo git) a ověřuje se proti rukopisu; sken BLB přes IIIF (Public Domain),
  ID snímku = 2055175 + sken, prázdné listy 96v–100v se vynechávají; kresby šiků jako výřezy `obrazec-<sken>.jpg`.
  Volitelné pole `titul_popisek` v `kniha.yaml` nahrazuje popisek „Titulní list“ u úvodního obrázku (rukopis bez titulu).
- `vlcek-1490` (Václav Vlček z Čenova, Naučení, jak šikovat jízdní, pěší i vozy, po roce 1490 – **český originál**,
  `jazyk: cs`, stránkováno; pole `cs` je převod do dnešní češtiny; text podle prvního vydání F. Palackého
  v Časopise společnosti vlastenského Museum v Čechách 1828, sv. 2: str. 3–11 Palackého úvod, 12–24 Naučení, 25–28 čtyři
  listy z roku 1478; strana N = sken N; snímky NDK se neukládají, web je načítá ze serveru Krameria podle mapy
  `sken.id_snimku` (zástupný znak `{id_snimku}`); předloha `raw/vlcek_01.pdf`)
- `lhor-1569` (Hans Lhor, Kriegs Feldbüchlin von allerlay Schlachtordnungen, Dillingen 1569 – deset knížek tabulek
  čtvercových a trojúhelníkových šiků a odlamování dlouhého pochodového šiku; sken BSB bsb00024636, fol. N r = sken
  2N + 13, úvod `titul`, `venovani-1…5`) má tabulky jako výřezy skenu `tabulka-<sken>.jpg` s popisem (vzor `lochner-1557`);
  prázdné tištěné mřížky se vynechávají, dvě rozkládací tabule šiků jsou `priloha-2`, `priloha-3` (`obrazec-<sken>.jpg`).
- `schwendi-1593` (Lazarus von Schwendi, Kriegs Discurs, Frankfurt 1593, vyd. Hans Löwenklau; sken BSB
  bsb10202390) je stránkovaná: strana N = sken N + 10 (`001`–`165`); úvod `titul`, `portret` (`portret-4.jpg`), `verse`,
  `venovani-1…4` (věnování Karlu st. ze Žerotína), na konci `rejstrik-1…2` a `signet` (`signet-178.jpg`). Str. 118–165 jsou
  Löwenklauem připojené říšské řády ze Špýru 1570 (služební list jízdy, jezdecký soud, artikulní list knechtů).
- `kirchhof-1602` (Hans Wilhelm Kirchhof, Militaris disciplina, Frankfurt 1602; sken HAB Wolfenbüttel 240.30 Quod. (2),
  diglib.hab.de/drucke/240-30-quod-2s) je přepsána přímo ze skenu (OCR neexistuje) a stránkovaná: strana N = sken N + 12
  (`001`–`266`, díly od str. 1, 53 a 217); úvod `titul`, `ctenari`, `venovani-1…4` (hrabatům ze Solmsu), `predmluva-1…6`,
  na konci `rejstrik-1…9`. Obrázky stran HAB načítá web přímo (`…/NNNNN.jpg`, 1024 px); jediný výřez je viněta na str. 52.
- `gheyn-1608` (Jacob de Gheyn, Waffenhandlung, Haag 1608; KB Den Haag 36 D 1, sken Early European Books v Internet Archive)
  je obrazová příručka: 14 textových stran a 117 mědirytin, tisk nemá čísla stran. Text `titul`, `predmluva-1…2`,
  `vyklad-rucnice-1…4`, `vyklad-musketa-1…4`, `vyklad-pika-1…4` je přepsán ze skenu (OCR nepoužitelné); každá rytina je
  samostatná strana `rucnice-01…42`, `musketa-01…43`, `pika-01…32` (sken = 15, 103, 193 + 2k; sken = strana PDF − 1).
  Obrázky rytin nejsou výřezy skenu, ale kolorované otisky nizozemského vydání 1607 z Rijksmusea (NG-2016-65-2 až 118,
  volné dílo); sken haagského exempláře načítá web z Internet Archive.
- `williams-1590` (Sir Roger Williams, A Briefe discourse of Warre, Londýn 1590 – **anglický originál**, `jazyk: en`,
  stránkováno; popis španělského vojska ve Flandrech, srovnání zbraní, opevnění a obrana Sluis 1587; na knihu odpovídá
  `barwick-1594`; sken **prvního vydání** (STC 25732.5, 62 stran) z mikrofilmu Early English Books v Internet Archive,
  strana N = sken N + 7; `de` sleduje první vydání, `zdroje/tcp/NNNN.txt` je přepis **druhého vydání** „Newly perused“
  (EEBO-TCP A15466, 56 stran) rozdělený podle stran prvního – liší se pravopisem a jednotlivými slovy; druhý snímek téže
  sazby (`…_williams-sir-roger_1590`, snímek = sken + 2) je ostřejší)
- `styward-1581` (Thomas Styward, The Pathwaie to Martiall Discipline, Londýn 1581 – **anglický originál**, `jazyk: en`,
  stránkováno `001`–`167`; úřady vojska, artikule pole, výcvik setniny, šiky 100–2000 mužů, pochod, ležení, bitva) má
  předsádku `titul`, `erb`, `venovani-1…3`, `ctenari-1…2`, `verse`, devět skládaných tabulí `tab-01…09` a na konci
  `obsah-1…4`. Tabule posouvají převod na sken, úplný je v `sken.poznamka`. `de` sleduje **první vydání** (STC 23413,
  mikrofilm Early English Books v Internet Archive), `zdroje/tcp/NNNN.txt` je přepis **druhého vydání** 1582 (EEBO-TCP
  A13122), přetištěného stranu po straně, ale s jinými slovy a čísly; strany 22, 23, 167, předmluvy a obsah v něm
  chybějí. Druhý exemplář prvního vydání (`…_the-pathwale-to-martiall_styward-thomas_1581`, jen do str. 122) je čistší
  a má opravy sazby během tisku; z něj jsou výřezy šiků `obrazec-<strana>.jpg` a většina tabulí. Dva výřezy (067, 073) mají
  okolní text zakrytý tónem papíru, tabule jsou složené ze dvou půlek.
- `cicogna-1567` (Giovan Matteo Cicogna, Il primo libro del trattato militare, Benátky 1567 – **italský originál**, `jazyk: it`,
  foliováno `001r`–`065v`; tabulky pochodových šiků, nošení píky, 28 obrazců šiků s návodem ke složení, italští zbrojíři)
  má předsádku `titul`, `portret`, `venovani-1…4`, `spinelli-1…2`, `odpoved`, `obsah-1…3` a na konci `errata`. Sken = číslo
  IIIF snímku od 0; list N r = 2N + 14, od listu 37 je posun menší, protože na snímcích **chybějí strany 36v, 37v, 38v a 62v**.
  Ty mají `sken_jinde` a text z druhého vydání (Benátky 1583, IA `gpl_1738065`, list N r = 2N + 19). Foliace v tisku je místy
  chybná. Obě OCR jsou slabé, `de` je přepsáno ze skenu. IIIF archivu odmítá větší šířku, než má snímek (chyba 403).
- `cataneo-1571` (Girolamo Cataneo, Modo di formare con prestezza le moderne battaglie, Brescia 1571 – **italský originál**, `jazyk: it`;
  rozhovor o výpočtu a rychlém sestavení šiku, 43 obrazců, tabulky poměrů) je jiný spis než `cataneo-1574`, týká se ale téže látky.
  Foliováno `001r`–`030v`, úvod `titul`, `venovani-1…4`, `obsah`, na konci `kolofon`. Listy 16, 20 a 23 jsou skládané tabule jen
  s lícem; list 23 má v tisku mylně číslo 20 a ve skenu je vevázaný za listem 20, proto má `sken: 56` (řazení za 22 v) a `sken_jinde`
  na snímek 51. Sken N r = 2N + 9, u listů 21 a 22 2N + 11. OCR archivu je použitelné, ale plete číslice (3 za 5 nebo 7).
- `mora-1570` (Domenico Mora, Il soldato, Benátky 1569/1570 – **italský originál**, `jazyk: it`; čtyři knihy o vojákovi a velitelích,
  šikování pěchoty, pevnostech a obléhání, obrazce šiků z písmen a dřevoryty pevností) je titulní vydání: text vytiskl 1569 Griffio (tiráž na
  s. 254), Giolito k němu 1570 přidal nový úvod. Strany `001`–`254`, úvod `titul`, `venovani-1…2`, `porcacchi-1…8`, `obsah-1…3`, `jezdec`.
  Sken strany N = N + 20. Strany 128 a 152 mají v tisku čísla 120 a 251, kapitola XII druhé knihy číslo XI, čísla stran v obsahu často nesedí.
- `ferretti-1577` (Francesco Ferretti, Della osservanza militare, 2. rozšířené vydání, Benátky 1577 – **italský originál**, `jazyk: it`; deset
  „rozprav“ o úřadech od prostého vojáka po generálního kapitána a deset „úvah“ o průzkumu, šarvátce, pevnostech a čtyřech tvarech šiku) je stránkovaná.
  Strana N = sken N + 38 (`001`–`057`), po druhém úvodu N + 44 (`059`–`126`); strana 058 chybí, číslo mají v tisku jen listy čtenářům. Úvod `titul`, `verse`,
  `venovani-1…4`, `ctenari-1…4`, `obsah-1…2`, `rejstrik-1…23`; mezi knihami `ctenari2-1…3`, `venovani2-1…3`. Tisk má chybná čísla na stranách
  34, 57, 124 a 125. Pět dřevorytů je v `obrazec-<strana>.jpg`. Z Ferrettiho opisoval `styward-1581` (a přes něj `garrard-1591`), pravidla šiků bere z `tartaglia-1554`.
- `amboise-1552` (Michel d'Amboise, L'art & Guidon de la guerre, Paříž 1552 – **francouzský originál**, `jazyk: fr`; přes 250 krátkých kapitol rad
  pro hejtmany a druhá kniha o válečných zákonech a trestech) je přetisk *Le Guidon des gens de guerre* (Paříž 1543) bez jména autora a bez původních
  úvodních textů; starý název zůstal v záhlaví a na začátku textu. Foliovaná: list N r = sken 2N + 11, N v = 2N + 12 (`001r`–`111v`), úvod `titul`
  a `ctenari-1…5`; listy 36 a 83 mají v tisku chybná čísla XXXI a LXXIII. Hlavní předlohy: Frontinus, Vegetius (`vegetius-1529`), Digesta 49.16.
  Vyobrazení nemá, jen iniciály. Totožný exemplář je černobíle v Internet Archive (číslo snímku o 1 vyšší).
- `isaba-1594` (Marcos de Isaba, Cuerpo enfermo de la milicia española, Madrid 1594 – **španělský originál**, `jazyk: es`,
  dokončil a vydal Miguel Guerrero de Caseda) je přepsána ze skenu exempláře sevillské univerzitní knihovny v Internet Archive;
  OCR archivu je špatné a slouží jen jako pomůcka. Foliace, `sken` = číslo snímku od 0: list N r = 2N + 32 do listu 99 r (230), od 99 v (235)
  a 100 r (236) N r = 2N + 36, protože snímky 231–234 jsou vložené výstavní lístky. Vlastní errata knihy (strana `errata`) se
  nepromítají do `de`, jen do `cs` a poznámek.
- `junghans-1611` (Adam Junghans von der Olnitz, KriegsOrdnung, zu wasser vnd Landt, Kolín 1611; úřady, artikulní list, soudy,
  soupis Armady 1588, šiky, cvičení, vzory přehlídkových a výplatních rejstříků) je stránkovaná: strana N = sken N + 24
  (`001`–`185`), úvod `titul`, `venovani`, `predmluva-tiskare-1…6`, `predmluva-1…12`, na konci `rejstrik` (sken 210). Tisk má chybná
  čísla stran (37 jako 78, 129 jako 117). Ohňostrojné předpisy (s. 122–128) jsou přeložené, ale bez nezávislé revize, viz
  `SPORNA_MISTA.md`.
- `garrard-1591` (William Garrard, dokončil Robert Hitchcock, The Arte of Warre, Londýn 1591 – **anglický originál**, `jazyk: en`;
  šest knih řazených podle hodností od vojáka po generála, výcvik a šiky, ležení, dělostřelectvo, pevnosti a rozpočet zásob posádky)
  je stránkovaná `001`–`078` a `081`–`368` (strany 79 a 80 nikdy nevyšly), úvod `titul`, `venovani-1…3`, `opravy`, `ctenari-1…2`,
  na konci skládané tabule `tab-01…07`. Čísla 85, 88, 163, 166 a 167 jsou v tisku chybná. Převod na sken se mění od N + 5 do N + 21,
  protože mikrofilm má zdvojené snímky a tabule vložené mezi stranami; úplný je v `sken.poznamka`. Text vychází z EEBO-TCP A01504
  (`zdroje/tcp/NNNN.txt`, NNNN = sken), mezery jsou dočtené ze skenu. Velké části jsou převzaté ze Stywarda, Du Bellaye a Cicogny,
  které v edici jsou také; srovnání pomáhá u porušených vět (viz `SPORNA_MISTA.md`).
- `hohenspach-1577` (Stanislaus Hohenspach, Feldtschreiberey, Heidelberg 1577; SBB Hu 21700, PPN831996242) je
  foliovaná: fol. N r = sken 2N + 19 (`001r`–`036r`), úvod `titul`, `venovani-1…10`, skládaná tabule `wachtzedel`.
  Obrazový server SBB automatické dotazy odmítá, proto jsou skeny stran uloženy v knize (`obrazky/sken-NNNN.jpg`,
  z PDF knihovny) a `url_obrazek` je relativní cesta; `url_strana` vede do prohlížeče SBB (`PHYS_{sken4}`; zástupné
  `{sken4}`/`{sken5}` umí `url_obrazek` i `url_strana`).
- `albrecht-1555` (Albrecht Pruský, Kriegsordnung, rukopis, Královec 1555; SBB Ms. boruss. fol. 441, PPN77302557X)
  je přepsána přímo ze skenu (bez OCR). Má dvojí foliaci: tužkovou předsádku (`kartuse`, `exlibris`, `titul`,
  `venovani-1…15`, `verse-1…12`, `rejstrik-1…6`) a inkoustovou `001r`–`213r` (fol. 1 r = sken 47; list 76 ve foliaci
  chybí; dvojstrany mají id levého listu). Skeny jsou jako u Hohenspacha uloženy v knize (`obrazky/sken-NNNN.jpg`),
  kresby na smíšených stranách jako výřezy `obrazky/obrazec-<sken>.jpg`. Pracovní zadání a zprávy překladu a revize
  jsou v `knihy/albrecht-1555/zdroje/`.

## Zdroje

Originály podle roku vzniku. Licence skenu je u každé knihy v `kniha.yaml` (`sken.licence`, na webu `sken.paticka`);
podmínky institucí platí pro skeny a náhledy, ne pro český překlad.

- `vlcek-1490` – Václav Vlček z Čenova, *Naučenj ku králi Wladislawowi, kterak se magj ssikowati gjzdnj, pěssj, i wozy*,
  po roce 1490, ed. František Palacký, Časopis společnosti vlastenského Museum v Čechách 2, 1828, sv. 2, s. 3–28. Sken:
  Národní knihovna ČR, [Národní digitální knihovna](https://kramerius5.nkp.cz/uuid/uuid:0bb0af90-8bd0-11dd-a3b6-000d606f5dc6)
  – volné dílo (tisk); kopie snímků jen pro nekomerční, vědecké, studijní a osobní užití, proto se v projektu neukládají.
- `seldeneck-1480` – Philipp von Seldeneck, *Kriegsbuch*, rukopis, jihozápadní Německo, konec 15. století. Sken:
  Badische Landesbibliothek Karlsruhe, Cod. Durlach 18, [titleinfo 1609781](https://digital.blb-karlsruhe.de/blbhs/content/titleinfo/1609781)
  – Public Domain Mark 1.0. Text podle kritické edice K. Neubauera (Diss. Heidelberg 1963; digitalizace UB Bielefeld,
  urn:nbn:de:0070-disa-7889463).
- `cornazzano-1520` – Antonio Cornazzano, *De re militari*, Florencie, dědicové Filippa di Giunta, 1520. Sken:
  Biblioteca Nazionale Centrale di Roma, 68.11.C.45 (Google Books, Internet Archive),
  [bub_gb_4ZoqHCi4uhkC](https://archive.org/details/bub_gb_4ZoqHCi4uhkC) – Public Domain Mark 1.0.
- `della-valle-1528` – Battista della Valle, *Libro continente appertenentie ad capitanii* (Vallo), Benátky, Piero
  de Ravani, 1528. Sken: Getty Research Institute, 9928375040001551 (Internet Archive),
  [vallolibrocotine00dell](https://archive.org/details/vallolibrocotine00dell) – volné dílo.
- `ott-1530` – Michael Ott von Echterdingen (připisováno), *Kriegsordnung*, [Augsburg, Silvan Otmar, kolem 1530]
  (VD16 O 1451). Sken: Bayerische Staatsbibliothek München, Res/2 A.lat.b. 788#Beibd.1,
  [bsb00089558](https://www.digitale-sammlungen.de/de/view/bsb00089558) – Public Domain Mark 1.0.
- `machiavelli-1521` – Niccolò Machiavelli, *Libro della arte della guerra*, Florencie, dědicové Filippa di Giunta,
  16. 8. 1521 (Edit16 CNCE 28762). Sken: Biblioteca Nazionale Centrale di Firenze, Teca Digitale BNCF00004084922,
  [Teca Digitale](https://teca.bncf.firenze.sbn.it/ImageViewer/servlet/ImageViewer?idr=BNCF00004084922) – CC BY-NC 4.0;
  přepis původně podle Real Academia de la Historia, Madrid, 2/3441,
  [Biblioteca Digital RAH](https://bibliotecadigital.rah.es/es/consulta/registro.do?id=44667) – Public Domain Mark 1.0.
- `salazar-1536` – Diego de Salazar, *Tratado de re militari*, Alcalá de Henares, Miguel de Eguía, 1536 (BV001489751).
  Sken: Bayerische Staatsbibliothek München, Res/2 App.mil. 35, [bsb10196118](https://www.digitale-sammlungen.de/de/view/bsb10196118)
  – rightsstatements.org NoC-NC 1.0.
- `chantareau-1540` – Jacques Chantereau, *Le miroir des armes militaires et instruction des gens de pied*, rukopis,
  kolem 1540. Sken: Bibliothèque nationale de France, Français 650 (Gallica),
  [btv1b10509400n](https://gallica.bnf.fr/ark:/12148/btv1b10509400n) – digitalizace © BnF, nekomerční užití volné
  s uvedením „Source gallica.bnf.fr / BnF“.
- `amboise-1552` – Michel d'Amboise, *L'art & Guidon de la guerre*, Paříž, Jean Réal pro Arnoula L'Angeliera, 1552 (USTC 39132). Sken: Bayerische
  Staatsbibliothek München, Sc.mil. 1 m, [bsb10208620](https://www.digitale-sammlungen.de/de/view/bsb10208620) – NoC-NC 1.0; OCR knihovny
  v `knihy/amboise-1552/zdroje/ocr_bsb/`. Údaje o autorovi a vydáních: R. Cooper, *Camenae* 25 (2020),
  [PDF](https://saprat.fr/wp-content/uploads/2023/03/camenae-25-7-cooper.pdf).
- `dubellay-1553` – Guillaume du Bellay (připisováno; patrně Raymond de Fourquevaux), *Instructions sur le faict de
  la guerre*, Paříž, Michel de Vascosan, 1553. Sken: ETH-Bibliothek Zürich, Rar 7952,
  [e-rara 10007720](https://www.e-rara.ch/zut/content/titleinfo/10007720) / [DOI 10.3931/e-rara-30978](https://doi.org/10.3931/e-rara-30978)
  – Public Domain Mark.
- `tartaglia-1554` – Niccolò Tartaglia, *Quesiti et inventioni diverse*, Benátky, 1554 (BV010857339). Sken: Bayerische
  Staatsbibliothek München (exemplář Staats- und Stadtbibliothek Augsburg, 4 Phys 215),
  [bsb11221340](https://www.digitale-sammlungen.de/de/view/bsb11221340) – Public Domain Mark 1.0.
- `albrecht-1555` – Albrecht Pruský, *Kriegsordnung*, rukopis, Královec 1555. Sken: Staatsbibliothek zu Berlin –
  Preußischer Kulturbesitz, Ms. boruss. fol. 441, [PPN77302557X](http://resolver.staatsbibliothek-berlin.de/SBB000144D000000000)
  – Public Domain Mark 1.0.
- `lochner-1557` – Zacharias Lochner, *Zwey Büchlein der gerechneten Schlachtordnung*, Norimberk, Gabriel Hayn, 1557
  (VD16 L 2245). Sken: Bayerische Staatsbibliothek München, Sc.mil. 233 p,
  [bsb00032540](https://www.digitale-sammlungen.de/de/view/bsb00032540) – Public Domain Mark 1.0.
- `cleve-1558` – Filip Klevský, *Instruction de toutes manieres de guerroyer, tant par terre que par mer*, Paříž,
  Guillaume Morel, 1558. Sken: Google Books (exemplář augustiniánského konventu v Mnichově) v Internet Archive,
  [bub_gb_qjs8AAAAcAAJ](https://archive.org/details/bub_gb_qjs8AAAAcAAJ) – volné dílo.
- `ryff-1558` – Walther Hermann Ryff, *Der Geometrischen Büxenmeisterey*, Norimberk, Gabriel Heyn, 1558 (VD16 R 4002).
  Sken: Bayerische Staatsbibliothek München, Res/2 A.civ. 162, [bsb00087691](https://www.digitale-sammlungen.de/de/view/bsb00087691)
  – Public Domain Mark 1.0.
- `solms-1559` – Reinhard Graf zu Solms, *Dises Buch vnd Kriegsbeschreibung ... Das erst bis neundt Buch*, Lich 1559
  (VD16 R 938). Sken: Bayerische Staatsbibliothek München, Rar. 986, [bsb00085168](https://www.digitale-sammlungen.de/de/view/bsb00085168)
  – Public Domain Mark 1.0.
- `fronsberger-1564` – Fronsperger, *Kriegs Ordnung vnd Regiment*, Frankfurt a. M. 1564 (VD16 F 3130). Sken: Bayerische
  Staatsbibliothek München, 2 Polon. 9#Beibd.1, [bsb00045899](https://www.digitale-sammlungen.de/de/view/bsb00045899)
  (úplný sken; starší digitalizace bsb10150061 a Google Books vynechávají listy XXXVIII v–XXXIX r, LVIII v–LIX r
  a LXVIII v–LXIX r) – rightsstatements.org NoC-NC 1.0. Tentýž exemplář je v [Google Books](https://books.google.cz/books?id=7aBMAAAAcAAJ).
- `lhor-1569` – Hans Lhor, *Kriegs Feldbüchlin von allerlay Schlachtordnungen*, Dillingen, Sebald Mayer, 1569
  (VD16 L 1474). Sken: Bayerische Staatsbibliothek München, Res/4 Mil.g. 92,
  [bsb00024636](https://www.digitale-sammlungen.de/de/view/bsb00024636) – Public Domain Mark 1.0.
- `vega-1569` – Luis Gutiérrez de la Vega, *Nuevo tractado y compendio de re militari*, Medina del Campo, Francisco
  del Canto, 1569. Sken: Biblioteca Nacional de España, R/35791,
  [BNE Digital](https://bnedigital.bne.es/bd/es/card?id=d448f909-4c11-4a73-8d11-f1a0bafdfbdc) – CC BY 4.0 (atribuce BNE).
- `cataneo-1574` – Girolamo Cataneo, *Most briefe tables …*, Londýn, William Williamson pro Johna Wighta, 1574. Sken:
  Boston Public Library, Rare Books Department (Internet Archive),
  [mostbriefetables00cata](https://archive.org/details/mostbriefetables00cata) – volné dílo.
- `whitehorne-1573` – Peter Whitehorne, *Certaine wayes for the ordering of Souldiours in battelray*, Londýn, William Williamson pro Johna Wighta, 1573
  (ESTC S492274). Sken: Boston Public Library, Rare Books Department (Internet Archive),
  [certainevvayesfo00whit](https://archive.org/details/certainevvayesfo00whit) – volné dílo; přepis ze skenu, OCR z archivu v `knihy/whitehorne-1573/zdroje/ocr_ia/`.
- `hohenspach-1577` – Stanislaus Hohenspach, *Kurtzer vnd notwendiger bericht der Feldtschreiberey*, Heidelberg,
  Jacob Müller, 1577 (VD16 H 4322). Sken: Staatsbibliothek zu Berlin – Preußischer Kulturbesitz, Hu 21700,
  [PPN831996242](http://resolver.staatsbibliothek-berlin.de/SBB0001A8C700000000) – Public Domain Mark 1.0.
- `wintzenberger-1588` – Daniel Wintzenberger, *Beschreibung einer Kriegs-Ordnung*, Drážďany, Gimel Bergen, 1588
  (VD16 W 3555). Sken: Bayerische Staatsbibliothek München, Sc.mil. 233 b,
  [bsb00032546](https://www.digitale-sammlungen.de/de/view/bsb00032546) – Public Domain Mark 1.0.
- `londono-1589` a `valdes-1589` – Sancho de Londoño, *Discurso sobre la forma de reduzir la disciplina militar*,
  a Francisco de Valdés, *Espeio y deceplina militar*, Brusel, Roger Velpius, 1589 (jeden svazek). Sken: Biblioteca
  Nacional de España, R/8454, [BNE Digital](https://bnedigital.bne.es/bd/es/card?id=8f59af0f-c354-441b-9e9c-3417acb854bf)
  – CC BY 4.0 (atribuce BNE).
- `eguiluz-1595` – Martín de Eguíluz, *Milicia, discurso, y regla militar*, Antverpy, Pedro Bellero, 1595. Sken: Fundación
  Sancho el Sabio Fundazioa, Vitoria-Gasteiz, [Euskal Memoria Digitala 043742](https://euskalmemoriadigitala.sanchoelsabio.eus/handle/10357/19)
  – CC BY-NC-SA 3.0; kontrolní exemplář: Biblioteca Foral de Bizkaia,
  [b11204734](https://liburutegibiltegi.bizkaia.eus/handle/20.500.11938/69925) – Public Domain Mark 1.0.
- `smythe-1590` – Sir John Smythe, *Certain Discourses … Concerning the formes and effects of diuers sorts of weapons*,
  Londýn, Richard Johnes, 1590 (STC 22883). Sken: mikrofilm Early English Books v Internet Archive,
  [bim_early-english-books-1641-1700_certain-discourses-c_smythe-sir-john_1590](https://archive.org/details/bim_early-english-books-1641-1700_certain-discourses-c_smythe-sir-john_1590)
  – volné dílo.
- `vegetius-1529` – Flavius Vegetius Renatus, *Vier bücher der Ritterschafft*, Augsburg, Heinrich Steiner, 1529
  (VD16 V 466). Sken: Bayerische Staatsbibliothek München, 2 A.lat.b. 377#Beibd.1,
  [bsb10140682](https://www.digitale-sammlungen.de/de/view/bsb10140682) – rightsstatements.org NoC-NC 1.0.
- `barwick-1594` – Humfrey Barwick, *A Breefe Discourse, Concerning the force and effect of all manuall weapons of
  fire*, Londýn, [E. Allde?] pro Richarda Oliffe, [1594?] (STC 1542, ESTC S101056). Sken: mikrofilm Early English
  Books v Internet Archive, [bim_early-english-books-1475-1640_a-breefe-discourse-conce_bavarick-h_1594](https://archive.org/details/bim_early-english-books-1475-1640_a-breefe-discourse-conce_bavarick-h_1594)
  – volné dílo; přepis [EEBO-TCP A05277](https://github.com/textcreationpartnership/A05277) – CC0 1.0.
- `smythe-1595` – Sir John Smythe, *Instructions, Obseruations, and Orders Mylitarie*, Londýn, Richard Johnes, 1595
  (STC 22885). Sken: mikrofilm Early English Books v Internet Archive,
  [bim_early-english-books-1475-1640_instructions-obseruatio_smythe-sir-john_1595](https://archive.org/details/bim_early-english-books-1475-1640_instructions-obseruatio_smythe-sir-john_1595)
  – volné dílo; přepis [EEBO-TCP A12568](https://github.com/textcreationpartnership/A12568) (vydání 1594) – CC0 1.0.
- `schwendi-1593` – Lazarus von Schwendi, *Kriegs Discurs*, Frankfurt nad Mohanem, 1593 (VD16 S 5074). Sken: Bayerische
  Staatsbibliothek München, Res/4 Mil.g. 161, [bsb10202390](https://www.digitale-sammlungen.de/de/view/bsb10202390)
  – Public Domain Mark 1.0.
- `kirchhof-1602` – Hans Wilhelm Kirchhof, *Militaris Disciplina, Das ist: Kriegs Regiments Historische vnnd außführliche
  Beschreibung*, Frankfurt nad Mohanem, 1602. Sken: Herzog August Bibliothek Wolfenbüttel, 240.30 Quod. (2),
  [diglib.hab.de/drucke/240-30-quod-2s](https://diglib.hab.de/drucke/240-30-quod-2s/start.htm) – volné dílo (tisk);
  podmínky užití digitalizace viz diglib.hab.de.
- `gheyn-1608` – Jacob de Gheyn, *Waffenhandlung von den Rören, Musquetten vndt Spiessen*, Haag, prodej Robert de Baudous
  v Amsterdamu, 1608 (STCN [85008198X](https://data.cerl.org/stcn/85008198X); privilegium datováno 1610). Sken: Koninklijke
  Bibliotheek, Den Haag, 36 D 1 (Early European Books, ProQuest) v Internet Archive,
  [ned-kbn-all-00001253-001](https://archive.org/details/ned-kbn-all-00001253-001) – volné dílo (tisk), snímky se neukládají.
  Obrázky rytin: Rijksmuseum, Amsterdam, NG-2016-65-2 až 118 (*Wapenhandelinghe*, Haag 1607,
  [data.rijksmuseum.nl](https://data.rijksmuseum.nl/)) – Public Domain Mark 1.0.
- `williams-1590` – Sir Roger Williams, *A Briefe discourse of Warre*, Londýn, Thomas Orwin, 1590 (STC 25732.5). Sken:
  mikrofilm Early English Books v Internet Archive,
  [bim_early-english-books-1475-1640_a-briefe-discourse-of-wa_williams-sir-roger_1590_1](https://archive.org/details/bim_early-english-books-1475-1640_a-briefe-discourse-of-wa_williams-sir-roger_1590_1)
  – volné dílo; opora přepisu [EEBO-TCP A15466](https://github.com/textcreationpartnership/A15466) (2. vydání, STC 25733) –
  CC0 1.0.
- `styward-1581` – Thomas Styward, *The Pathwaie to Martiall Discipline*, Londýn, Thomas East pro Mylese Jenyngse, 1581
  (STC 23413). Sken: mikrofilm Early English Books v Internet Archive,
  [bim_early-english-books-1641-1700_the-path-waie-to-martial_styward-thomas_1581](https://archive.org/details/bim_early-english-books-1641-1700_the-path-waie-to-martial_styward-thomas_1581)
  – volné dílo; výřezy obrazců a kontrola čtení podle druhého exempláře
  [bim_early-english-books-1475-1640_the-pathwale-to-martiall_styward-thomas_1581](https://archive.org/details/bim_early-english-books-1475-1640_the-pathwale-to-martiall_styward-thomas_1581);
  opora přepisu [EEBO-TCP A13122](https://github.com/textcreationpartnership/A13122) (2. vydání, 1582) – CC0 1.0.
- `cicogna-1567` – Giovan Matteo Cicogna, *Il primo libro del trattato militare*, Benátky, Giovanni Bariletto, 1567. Sken:
  Biblioteca Nazionale Centrale di Roma, digitalizace Google, Internet Archive
  [bub_gb_lcBbCwuETQgC](https://archive.org/details/bub_gb_lcBbCwuETQgC) – Public Domain Mark 1.0; strany 36v, 37v, 38v a 62v
  podle vydání Benátky, Camillo Castelli, 1583 (The George Peabody Library), Internet Archive
  [gpl_1738065](https://archive.org/details/gpl_1738065) – volné dílo.
- `cataneo-1571` – Girolamo Cataneo, *Modo di formare con prestezza le moderne battaglie di picche, archibugieri, et cavalleria*,
  Brescia, Vincenzo Sabbio pro Francesca a Pietra Mariu Marchettiovy, 1571. Sken: Getty Research Institute, Internet Archive
  [mododiformarecon00cata](https://archive.org/details/mododiformarecon00cata) – volné dílo; přepis ze skenu, OCR z archivu
  v `knihy/cataneo-1571/zdroje/ocr_ia/`.
- `mora-1570` – Domenico Mora, *Il soldato*, Benátky, Giovanni Griffio, 1569, vydané s novým úvodem u Gabriela Giolita de' Ferrari, 1570.
  Sken: Getty Research Institute, Internet Archive [ilsoldato00mora](https://archive.org/details/ilsoldato00mora) – volné dílo; přepis
  ze skenu, OCR z archivu v `knihy/mora-1570/zdroje/ocr_ia/`.
- `ferretti-1577` – Francesco Ferretti, *Della osservanza militare*, Benátky, Camillo a Rutilio Borgominieri, 1577. Sken: Bayerische Staatsbibliothek
  München, exemplář Staatliche Bibliothek Passau, S nv/Mg (b) 1, [bsb11343774](https://www.digitale-sammlungen.de/de/view/bsb11343774) – NoC-NC 1.0;
  OCR knihovny v `knihy/ferretti-1577/zdroje/ocr_bsb/`.
- `isaba-1594` – Marcos de Isaba, *Cuerpo enfermo de la milicia española*, Madrid, Guillermo Druy, 1594. Sken: Biblioteca de la
  Universidad de Sevilla, A Res. 10/5/07, v Internet Archive ([ARes10507](https://archive.org/details/ARes10507), Public Domain Mark 1.0);
  přepis ze skenu, OCR z archivu v `knihy/isaba-1594/zdroje/ocr_ia/`.
- `junghans-1611` – Adam Junghans von der Olnitz, *KriegsOrdnung, zu wasser vnd Landt*, Kolín nad Rýnem, Wilhelm Lützenkirchen, 1611.
  Sken: Bayerische Staatsbibliothek München, exemplář Staatliche Bibliothek Regensburg, 999/Philos.2265,
  [bsb11111013](https://www.digitale-sammlungen.de/de/view/bsb11111013) – NoC-NC 1.0; OCR knihovny v `knihy/junghans-1611/zdroje/ocr_bsb/`.
- `garrard-1591` – William Garrard, *The Arte of Warre*, Londýn, pro Rogera Warda, 1591 (STC 11625; ESTC S105703). Sken: mikrofilm
  Early English Books 1475–1640 v Internet Archive,
  [bim_early-english-books-1475-1640_the-arte-of-warre_garrard-wm_1591](https://archive.org/details/bim_early-english-books-1475-1640_the-arte-of-warre_garrard-wm_1591)
  – volné dílo; přepis [EEBO-TCP A01504](https://github.com/textcreationpartnership/A01504) – CC0 1.0.
- `barret-1598` – Robert Barret, *The Theorike and Practike of Moderne Warres*, Londýn, 1598 (STC 1500; ESTC S100498).
  Sken: mikrofilm Early English Books 1475–1640 v Internet Archive,
  [bim_early-english-books-1475-1640_the-theorike-and-practik_barret-robert_1598](https://archive.org/details/bim_early-english-books-1475-1640_the-theorike-and-practik_barret-robert_1598)
  – volné dílo.
- `bern-1615` – Město Bern (připisováno Valentinu Friderichovi), *Kurtzer Begriff vnd Anleitung Des Kriegs Exercitij
  vnd Vbung*, Bern (Abraham Weerli) 1615. Sken: Universitätsbibliothek Bern, `MUE Rar alt 559`,
  [e-rara 2050509](https://www.e-rara.ch/bes_1/content/titleinfo/2050509) / [DOI 10.3931/e-rara-7750](https://doi.org/10.3931/e-rara-7750)
  – Public Domain Mark.
- `lavater-1651` – Hans Conrad Lavater, *Kriegs-Büchlein*, Curych, 1651. Přepis a snímky: Deutsches Textarchiv
  (exemplář Herzog August Bibliothek Wolfenbüttel, A: 83.1 Quod. (3)),
  [lavater_kriegsbuechlein_1659](https://www.deutschestextarchiv.de/book/show/lavater_kriegsbuechlein_1659) – **CC BY-SA 4.0**
  (týká se přepisu, z něhož vychází německý text edice).
