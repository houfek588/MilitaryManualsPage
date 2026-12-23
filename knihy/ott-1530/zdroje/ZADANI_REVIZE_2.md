# Zadání 2. kola revize – Michael Ott von Echterdingen, Kriegsordnung (kolem 1530)

Kniha prošla překladem a 1. kolem korektury (zprávy `zdroje/kontrola/preklad-A…D.md`, `revize-A…D.md`, souhrn
`SPORNA_MISTA.md`). Všech 82 stran má `stav: zkontrolovano`. **Druhé kolo má text dotáhnout na úroveň nejlepších
knih edice**: přepis `de` přesně podle skenu (OCR tohoto tisku je velmi špatné), věrný a plynulý překlad, úplné
odkazy do současného glosáře a rozhodnutí starých sporných míst. Platí `PRAVIDLA_PREKLADU.md`,
`zdroje/ZADANI_AGENTUM.md` a `kniha.yaml → poznamky_k_prekladu`.

## Zdroje
- `de` je z OCR BSB (`zdroje/ocr_bsb/NNNN.txt`, NNNN = číslo skenu ze strany yaml, 4 číslice) opraveného podle skenu.
  Mapování: list [N] r = sken 2N − 1, [N] v = sken 2N.
- **Sken** (BSB bsb00089558, 2358 × 3777 px): stáhni rovnou výřez, procenta měří server
  (`pct:x,y,šířka,výška`; `<NNNNN>` = sken na 5 číslic):
  `curl -sL -o <tvoje-podsložka-scratchpadu>/sNNN_a.jpg "https://api.digitale-sammlungen.de/iiif/image/v2/bsb00089558_<NNNNN>/pct:0,0,100,20/1600,/0/default.jpg"`
  (celá strana: `full` místo `pct:…`). Čti po pásech asi 15–20 % výšky s malým překryvem, čísla a sporná slova
  užším výřezem. Server nezatěžuj: stahuj postupně jen to, co právě čteš, nic hromadně dopředu.
- Sloučený glosář knihy (český termín ← tvary originálu) si vypiš a hledej v něm grepem:
  `python -I nastroje/glosar_io.py knihy/ott-1530 > <tvoje-podsložka-scratchpadu>/glosar.txt`. Glosář sám needituj, návrhy dej do zprávy.
- **Paralela:** Fronsperger (`knihy/fronsberger-1564`, právě revidovaný ve 2. kole) z Otta přímo přebírá celé
  pasáže (posádka, dělostřelectvo, služební list zbrojmistra, artikulní list, žold). Pro sporná čtení a terminologii
  najdi paralelní místo grepem v `knihy/fronsberger-1564/strany/*.yaml` a porovnej. Fronspergerův text ale neměň
  a Ottův text podle něj neopravuj, pokud sken Otta říká něco jiného; rozdíly ve smyslu uveď ve zprávě.

## Úkol (strana po straně)
1. **Přepis `de` proti skenu** řádek po řádku: chyby OCR (švabach: ſ/f, e/c, n/u, rn/m, ů/u, ä/a, ü/ü), vypadlá
   nebo zdvojená slova a řádky, čísla, částky, míry, interpunkce virgulí. Zachovej Ottův švábský pravopis
   (ai/ay, ew/ewr, ů, V- za F-, Zeügmaister, Kriegßherr). Zkratky rozepiš (vñ → vnd, ē → en, ꝛc. → etc.).
   Kustody, signatury archů a záhlaví vynech. **Tiskové chyby nech podle tisku** a překládej podle smyslu,
   u věcně důležitých s poznámkou; tichou opravu z 1. kola vrať podle tisku. Než něco označíš za tiskovou chybu,
   ověř to ve výřezu skenu (OCR často čte špatně čísla – 100 jako 109 apod.).
2. **Věrnost `cs`**: každou větu porovnej s `de`. Oprav posuny smyslu, vynechávky, přídavky, zápory, slovesné vazby,
   špatně pochopené dobové výrazy (*fromm* = zbožný/řádný, *gebürt* = náleží, *billich* = náležité, *ungefärlich* =
   přibližně, *gemain* = obecný/obec, *Item* = Dále …). **Čísla a výpočty přepočítej**; chybu Ottova výpočtu nech a
   uveď v poznámce správnou hodnotu.
3. **Plynulá čeština** s mírně dobovým rejstříkem; odstraň toporné kalky. Zachovej tón řádů a přísah. Sjednoť styl
   v rámci kapitoly.
4. **Terminologie a odkazy `{}`** podle glosáře: u každého termínu, který glosář zná, uveď tvar z tisku v `{}` při
   prvním výskytu na stránce (tvar musí přesně odpovídat textu `de`). Odkazy na špatné heslo (homonymum) odstraň
   nebo nahraď. Termíny, které glosář nezná, navrhni do zprávy.
5. **Poznámky**: věcná správnost, stručnost, odkazy `[[id|list …]]` ověř. Poznámky, které jen opakují heslo
   glosáře, zruš.
6. **Nadpisy a párování**: bloky 1 : 1 s odstavci tisku, `uroven` podle `poznamky_k_prekladu` (1 = hlavní části:
   titul, posádka [2] r, dělostřelectvo [12] v, stav nejvyššího polního zbrojmistra [23] r, řád pěchoty [35] r,
   artikulní list [37] r; 2 = kapitoly; 3 = drobné oddíly, přísahy, sazby); hranice strany `pokracovani: true`.
   Součtové řádky na střed („5 Wägen“, „60 florin“) jsou připojené na konec odstavce za pomlčkou – drž to.
7. **Obrázky** (`typ: obrazek`): popis ověř proti skenu (co je vidět, nic nepřidávat). Chybějící výřez jen nahlas
   ve zprávě (sken, poloha v %), soubory v `obrazky/` nevytvářej.
8. **Stará sporná místa**: v `SPORNA_MISTA.md` a ve zprávách 1. kola najdi všechna sporná místa svých stran.
   Co lze rozhodnout ze skenu, kontextu nebo z Fronspergera, rozhodni a oprav; co nelze, **přenes** do zprávy.
9. Nastav `stav: zkontrolovano` (`overeno_clovekem` zůstává `false`; strany s `overeno_clovekem: true` neměň)
   a ukládej stranu po straně (`yaml_io.dump(obj, Path)` z `nastroje/yaml_io.py`, nebo Edit při zachování formátu).

**Hranice dávek:** zkontroluj navázání první strany na předchozí a poslední na následující (slovo celé na straně,
kde končí; česká věta plynule navazuje). Cizí strany needituj, nesoulad uveď ve zprávě.

## Závazná terminologie knihy
- *Oberst / Oberster* = **plukovník**; *öberst(er) Hauptman* = **nejvyšší hejtman**; u vrchního velitele celého
  vojska **vrchní velitel**. Kde *der Oberst* zjevně znamená tutéž osobu jako *öberster Hauptman* (velitel
  posádky, 002r–011r), rozhoduj podle kontextu a v nejasných případech dej poznámku; ve zprávě shrň, jak jsi
  rozhodl, aby šlo sjednotit celou knihu.
- *Kriegßherr* = válečný pán; *Zeügmaister / Zewgmaister* = **zbrojmistr** (*öberster Feld Zeügmaister* =
  nejvyšší polní zbrojmistr); *Zewgwart* = zbrojní správce; *Büchsenmaister* = **puškař**; *Artelarey* =
  dělostřelectvo; *Mundicey* = munice; *Lutinant / Locotenent* = **poručík**; *Hauptman* = **hejtman**;
  *Fendlin* = **praporec** (u jízdy korouhev), *Fendrich* = praporečník (u jízdy korouhevník); *Waybel* =
  **šikovatel**; *Profoß* = **profous**; *Schultheiß* = **rychtář**; *Pfenningmaister* = **pokladník**;
  *Quartiermaister* = kvartýrmistr; *Furier* = furýr; *Doppelsöldner* = dvojžoldnéř; *Trabant* = drabant.
- *Kriegßlewt* = válečníci; *Knecht* jako voják = **knecht / lancknecht**, jako sluha = pacholek; *Jung / Knab* =
  pachole; *Hauffen* = houf; *Besatzung* = **posádka**; *Troß* = trén; *Artickelbrief* = artikulní list;
  *Musterung* = přehlídka; *Profandt* = proviant; *Leger* = ležení; *Lerman* = poplach; *Schildwacht* = hlídka.
- Děla: *Trachen* = draci; *Schlanngen* = kulveriny (*Feldschlanngen* = polní kulveriny); *Valckon / Valckonet* =
  falkony / falkonety; *Quartana / Carthaun* = kartouna; *Scharpffmetz* = šarfmece; *Nachtigal*, *Singerin*
  podle glosáře. *Regiment* jako dokument či správa = **zřízení**, *Stat* = stav, *Ordnung* = řád; *Dreü Regiment*
  = tři pluky.
- Měny a míry podle glosáře (zlatý, krejcar, cent = Zentner …), bez metrických přepočtů v textu.

## Výstup
`python -I nastroje/over_strany.py knihy/ott-1530 <id …> --prisne` – 0 chyb;
`python -I nastroje/over_glosar_odkazy.py knihy/ott-1530` – 0 nefunkčních odkazů ve tvých stranách.
(Konzole je cp1250: v Pythonu používej `sys.stdout.reconfigure(encoding='utf-8')`.)
Zpráva `zdroje/kontrola/revize2-R<NN>.md`:
- přehled změn podle stran (zvlášť opravy přepisu `de`, věcné opravy překladu, doplněné odkazy),
- oddíl **„Rozhodnutá stará sporná místa“** (co a jak),
- oddíl **„Sporná místa (k rozhodnutí)“** – nová i přenesená nerozhodnutá, s citací a návrhem CS,
- oddíl **„Nejistá čtení“**, hranice dávky, **návrhy do glosáře**, osoby a místa pro rejstřík.
Do odpovědi shrnutí do 10 řádků. Pracovní soubory jen ve své podsložce scratchpadu.

## Dávky
- R01: titul, 002r–009v (sken 1, 3–18)
- R02: 010r–017v (sken 19–34)
- R03: 018r–025v (sken 35–50)
- R04: 026r–033v (sken 51–66)
- R05: 034r–042r (sken 67–83)
