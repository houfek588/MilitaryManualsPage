# Sporná místa – Stanislaus Hohenspach, Feldtschreiberey (Heidelberg 1577)

Text přepsán z OCR Staatsbibliothek zu Berlin (PPN831996242, `zdroje/ocr_sbb.txt`) opraveného podle skenu: 4 dávky
překladu (`zdroje/kontrola/preklad-H1.md` … `preklad-H4.md`) a 4 dávky revize (`revize-R1.md` … `revize-R4.md`,
závazné sjednocení v `zdroje/ZADANI_REVIZE.md`). Všechny strany mají `overeno_clovekem: false`.

## Rozhodnutí přijatá výchozím způsobem (lze změnit)

- **Skeny jsou uloženy v edici** (`obrazky/sken-NNNN.jpg`, 83 souborů, ~20 MB, vytaženy z PDF knihovny v šířce
  1000 px): obrazový server SBB automatické dotazy odmítá (HTTP 429) a stabilní přímé adresy snímků nedává. Odkaz
  „samostatná strana“ vede do prohlížeče SBB (`PHYS_NNNN`).
- **Rozsah:** titul, věnování tiskaře Jacoba Müllera z Güglingen rytíři Clausi von Hattstatt (listy [2] r – [6] v),
  text fol. 1 r – 36 r a skládaná tabule Wachtzedel (`wachtzedel`, sken 94). Rub titulu (znak knihovny), prázdné
  listy a 36 v vynechány.
- **Český název** „Krátká a potřebná zpráva o polním písařství“ je jen návrh.
- **Společný glosář – nová hesla:** polní písař (Feldschreiber), hejtmanský písař (Hauptmans schreiber),
  přehlídkový písař (Musterschreiber; tvar přesunut z hesla písař), přehlídkový rejstřík (Muster Register; přesunut
  z hesla přehlídka), rotní rejstřík (Rottregister), tolar (Thaler), kvitance (Quittung), hákovné (Hackengelt),
  běžné (Lauffgelt). Další tvary ke stávajícím heslům (mj. Lauffer → běžci, Paßwort → průvodní list, Transerier →
  pokladník, Marcadanter → markytán). Přesuny tvarů se týkají i starších knih – kontrola odkazů hlásí 0 chyb.
- **Knižní glosář:** Feldherr / Feldtherr = vojevůdce.
- **Terminologie:** Wachtzedel = strážní lístek (u Hohenspacha písařův rozpis stráží po rotách), Paßport =
  průvodní list, Rottzedel = rotní lístek (bez odkazu, glosář heslo nemá), Trommenschlager / Pfeiffer jednotlivě =
  bubeník / pištec bez odkazu.
- **Zápis vzorů:** polovinové znaménko tisku = „ʒ“ v `de`, „½“ v `cs`; římské číslice malými písmeny (j, ij).
  kr. = krejcar; kurz tolaru 68 kr. je jen odvozený z výpočtu (v poznámkách „patrně“).
- **Nejednotný tvar vzorů:** rejstříky na listech 10 r – 15 v jsou zapsány jako `seznam`, od listu 16 dál jako
  `tabulka` (sloupce přeplatek | jméno | zbraň | částka). Obsah je úplný; sjednocení je jen vzhledové – rozhodni.
- **Tiskové chyby** v `de` ponechány a vysvětleny v poznámkách: 025v „fl. 61. kr. 27.“ (správně 61 zl. 2 kr.) a
  srážka 50 zl. 58 kr. (přepočet 51 zl. 28 kr.); 027r 39 korun = „60 fl. 24 kr.“; 017r „Hacken 7“ × souhrn 5 na
  020v; 018v „Anno 1560“ × jinde 1566; chybné součty na 010v, 011r, 012v, 013v; kurz tolaru 62 kr. (025v) × 68 kr.
  (026v).
- **Wachtzedel:** tabule přepsána podle výřezů (31 jmen); odchylky jmen proti výpisům na 030v / 031v jsou v poznámce.

## Revize R1 – titul, věnování 1–10, fol. 1 r – 5 v

### Sporná místa (k rozhodnutí)

1. **001v – částky běžného „3. kr.“, „2. kr.“ vs. „1. Kro.“ a „30. cr.“** – tisk jasně *kr.*; jako krejcary jsou nepřiměřeně
   malé (běžné bývalo kolem 1 zl.), možná koruny. V cs ponecháno „kr.“ s vysvětlující poznámkou 3. Návrh: ponechat.
2. **003v „ins rot Register“** – přeloženo „rotní rejstřík {Register}“, poznámka uvádí i doslovné „červený rejstřík“.
   Návrh: ponechat; až se v dalších dávkách objeví *Rottregister*, sjednotit odkazem.
3. **titul „rechtem Feldschreiber“** – sken čte *rechtem* (zdobné písmo), `kniha.yaml` → `podtitul` má „rechten“.
   Návrh: v kniha.yaml opravit na „rechtem“ (needitováno, mimo dávku).
4. **venovani-5 „beschemet“, venovani-2 „angeben“** – tiskové chyby za *bescheinet* / *angehenden*, ponecháno v de,
   vysvětleno poznámkou. Bez změny.
5. **004v „dem Commissari Musterherren / oder jhrem Schreiber“** – *Commissari* je italský plurál a *jhrem* plurál,
   ale člen *dem* singulár; v cs singulár „komisaři“ (shodně s „Wils der Commissari“). Možné i „komisařům“.
6. **kniha.yaml** – `poznamky_k_prekladu` stále uvádí Wachtzedel = „strážní cedule“, Paßport = „pas“ a tiskaře
   „z Göppingen“; platí glosář a ZADANI_REVIZE (strážní lístek, průvodní list, Güglingen). Navrhuji kniha.yaml sjednotit.

## Revize R2 – Hohenspach, Feldtschreiberey (006r–015v, skeny 31–50)

### Sporná místa (k rozhodnutí)

1. **008r „Transerirer“** (dříve „Transcrirer“). Čtení e/c je ve švabachu na hraně, rozhodl jsem pro „e“ (stejný tvar jako v -er). Pokud člověk na skenu vidí „c“, vrátit.
2. **011r „Furierer“** je ve stavu praporce podruhé (10 v „Furirer. j“). Druhá položka může být zkomolený vůdce (Führer). Ponecháno podle tisku, rozpor je v poznámce. Navrhuji nechat.
3. **010v součet 25:** pokud je značka u furýra jen skvrna, součet sedí. Rozhodnout ze lepšího skenu (originál SBB).
4. **008v „ein jungen passieren / so ist er wol im bund“**: výklad „nechá mu projít pachole jako knechta“ je nejistý (v poznámce).
5. **009v „so wil ich an jhnen nachgesetztes …“**: „an jhnen“ zůstává nejasné, překlad to obchází.
6. **015v / 016r – formát řádků střelců:** 015v má `seznam` „H. — jméno“, 016r (jiná dávka) `tabulka` se sloupcem „H. –“. Doporučuji sjednotit v revizi 016r, buď na seznam podle 005r a 015v, nebo naopak.

## Revize R3 – Hohenspach 1577, strany 016r–025v (skeny 51–70)

### Sporná místa (k rozhodnutí)

1. **Kurz tolaru na 025v** – tištěná srážka *fl. 50. kr. 58* sedí přesně s tolarem po 62 kr. (a 026r ji svou výplatou 61 zl. 2 kr. potvrzuje), rota střelců na 026v vychází s 68 kr. (68 kr. odpovídá i říšskému kurzu 1566). Poznámka nyní říká „nesoulad je v předloze, tištěná částka vyjde s 62 kr. nebo bez jedné píky“. Návrh: ponechat; v hesle `tolar` uvádět 68 kr. jen jako „patrně“.
2. **„im schiessen“ (021r)** – přeloženo „při vysypávání peněz“ s poznámkou o nejistotě. Možný i význam „při přepočítávání/odsouvání mincí“ (DWB *geld schieszen*). Návrh CS beze změny.
3. **„Hk.“ (017r)** – výklad k. = *kranck* ponechán jako nejistý.
4. **Furierer × Führer (023r/023v)** – ponecháno podle tisku s poznámkou.
5. **Tabulka × seznam ve vzorech** – tato dávka (016r–018r, 025v) zapisuje listy rejstříku jako `tabulka` (značka | jméno | přeplatek), dávka H2 (010r–015v) jako `seznam` („— Jméno. j“). Obojí odpovídá kniha.yaml; pro jednotný vzhled webu by se mělo rozhodnout pro jedno (návrh: `tabulka`, tisk má sloupce). Také 015v (H2) má v `cs` ještě „ʒ“ a u součtů tečky – sjednotí revize R2.
6. **„Van Walther“ (017v)** × kustoda „Von“ na 017r – drobná nesrovnalost tisku, ponecháno „Van“ podle sazby strany.

## Revize R4 – Hohenspach, Feldtschreiberey (026r–036r, wachtzedel)

### Sporná místa (k rozhodnutí)

1. **031r „also die erst Wacht“** – diktát šikovatele stojí v tisku až za nadpisem k druhé stráži („Der Veldweibel saget weiter … zeuch mir ander Rotten auß“). Přeloženo „Tak [zní] první stráž.“; možné i „tedy [jako] první stráž“ (druhá stráž má stejné složení). Poznámka uvádí obě čtení.
2. **031r „so auff den Führer warten sollen“** × legenda 30 r „F. den Furirer“ – ponecháno „vůdce {Führer}“ s poznámkou (podle ZADANI_REVIZE: drž tisk).
3. **027r „ließ ich erstlich den Rottmeister“** – překlad „vyvolám“ (= *lis/lese ich*, srov. „verlißt“ 32 r); alternativa *lassen* („nechám [vstoupit]“). Ponecháno podle překladatele.
4. **027r „vnd theils gleich aus“** – „rozdělte si to hned mezi sebou“; „rovným dílem“ nedává smysl, protože srážky jsou u každého jiné.
5. **034r „Die vbung bringt erfahrnuß.“** – samostatný řádek za datem; podle sazby spíš heslo/průpovídka v místě podpisu (poznámka „nejspíš“). Mohla by to být i autorova vsuvka k čtenáři.
6. **026v žold 100 zl.** – nový rozklad (10 × 5 zl. × 2) předpokládá, že hákový zlatý dostávají všichni; značky H. v tomto vzoru přitom znamenají vydanou hákovnici (25 r), ne přiznané hákovné (28 v). Výsledek sedí přesně, proto ponecháno bez „patrně“, ale formulováno jako „odpovídá“.

### Nejistá čtení

- wachtzedel „Martin Mel“ – na skenu „Martun“ (ulomené i); přepsáno „Martin“.
- 026r „Sixt Saur … 1. fl. / 20. kr.“ – na dvou řádcích; čteno jako jedna částka (1 zl. 20 kr.), stejně jako u Heinricha Langa na 25 v.
