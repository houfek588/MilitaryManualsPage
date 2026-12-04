# Lochner 1557 – překlad textových stran (titul, 002r–006r, 011v, 012r, 031r, 031v)

Všech 14 stran má originál přepsaný z OCR BSB, opravený podle skenu (skeny 5, 7–15, 26, 27, 65, 66 jsem prošel celé
a sporná místa zvětšil), dále překlad a `stav: prelozeno` (`overeno_clovekem: false`).
`over_strany.py … --prisne`: 14 stran, 0 chyb, 0 varování.

## Obsah
- **titul** ([1] r): název „Zwey Büchlein der gerechneten Schlachtordnung“ (nadpis 1), věnování „Allen Feldtherren …“
  (komu je spis určen), autor (Zacharias Lochner AM, Ingolstadt) a datum M. D. LVII.
- **002r–004v, věnování**: adresa markraběti Jiřímu Fridrichovi Braniborskému (nadpis 1). Autor vysvětluje, proč
  je třeba umět sestavit čtvercový šik, který je na všech čtyřech stranách stejně silný, a popisuje obě knihy (po
  praporcích 1–250, po stovkách mužů 100–100 000). Dál si stěžuje, že kdo neumí druhou odmocninu, sestavuje šiky
  podivně, a uvádí, že chtěl připojit i měsíční žold, ale vynechal ho „des nachtrucken halben“. Končí věnováním
  a přáním a je datováno v Ingolstadtu 18. 3. 1557. Text tvoří v tisku jediný souvislý odstavec (proto `pokracovani`
  na 002v–004v); datum a podpis jsou samostatné bloky.
- **005r Zum Leser**: prosba ke čtenáři, aby chyby v šicích opravil.
- **005v–006r Das Erste Buch / Innhalt**: popis čtyř sloupců tabulky a příklad 23 praporců = 9200 knechtů → 95 v řadě,
  175 do křídel. Na konci poznámka, že rozdělení šiku na prosté knechty, střelce z hákovnic a dvojžoldnéře se
  nepopisuje, protože ho zkušený válečník zná.
- **011v–012r Das ander Buch / Innhalt**: proč je potřeba druhá kniha (praporce nebývají plné kvůli útokům, bitvám
  a nehodám), jak je řazená (po 100 mužích, plný praporec se „vysune“ do 1. sloupce) a příklad 2000 mužů = 5 praporců,
  44 v řadě, 64 do křídel.
- **031r–031v Beschluß a tiráž**: proč tabulky končí u 100 000 mužů (větší vojsko se nevede v jednom houfu, ale
  v 5–6 houfech). Tiráž: Gedruckt zu Nürmberg / durch Gabriel Hayn.

## Ověření autorových příkladů
- 23 praporců × 400 = 9200; 95² = 9025, 9200 − 9025 = 175; 96² = 9216 > 9200 – souhlasí (poznámka na 005v a 006r).
- 2000 mužů = 5 × 400; 44² = 1936, 2000 − 1936 = 64; 45² = 2025 > 2000 – souhlasí (poznámka na 012r).
  Obě hodnoty se shodují i s vypočtenými řádky tabulek 006v (ř. 23) a 012v (ř. 2000); tabulkových stran jsem se nedotkl.

## Sporná místa
1. **004r** „wer auch wol gesint gewesen / allzeit die monatlich besoldung / auff den gemeinen Man darzu zusetzen /
   hab es aber des nachtrucken halben vnterlassen“ → „… ale kvůli tisku[^1] jsem to vynechal“. Smysl „nachtrucken“
   (dotisk? náklady na sazbu?) není jistý, vysvětluji to v poznámce.
2. **012r** „vnnd also der Lini nach gesucht / wie zuuor den feldhern / wenn man weis wie viel Knecht verhanden /
   derselbigen Summa was hundert erreicht nach gesucht / so wirdt es recht angezeigt“ → „… jako předtím. Vojevůdcům
   se to ukáže správně, když vědí, kolik je knechtů po ruce, a jejich součet, pokud dosahuje stovek, vyhledají.“
   Syntax je nejasná („den feldhern“ může patřit k „wie zuuor“). Výklad je v poznámce.
3. **004r** „So kan nun ein jegklicher“ začíná nový řádek hned po „geschech etc.“, ale bez odsazení a iniciály.
   Ponechal jsem to jako pokračování téhož odstavce (věnování je v tisku sazeno jako jediný blok).
4. **002v** „recht geuierdte“: v tisku je „gemerdte“ s poškozeným u (OCR „gemerdte“), čtu „geuierdte“. „breit“ má
   ulomené t (OCR „brei“), přepsáno „breit“.
5. **005v** – tiskové chyby „anff“ (= auff, převrácené u), „stect“ (= steet), „eim“ (= ein) jsou ponechány podle
   tisku a uvedeny v poznámce.
6. **003r** „in ein besond᷑ feldt“: zkratku s nadepsaným háčkem jsem rozepsal na „besonder“.
7. **titul**: tisk má „Feldtwebeln“, ale `kniha.yaml` → `podtitul` uvádí „Feldtweybeln“. Navrhuji v kniha.yaml opravit
   na „Feldtwebeln“ (kniha.yaml jsem neměnil).
8. **002r, pozn. 1**: zadání uvádí, že markraběti bylo v roce 1557 osmnáct let. Narodil se ale 5. 4. 1539, takže
   k datu věnování (18. 3. 1557) mu bylo 17 let. V poznámce to uvádím přesně.
9. **002r, pozn. 2**: Opolí a Ratiboř vyměnil Ferdinand I. počátkem 50. let 16. stol. (formulováno opatrně, bez přesného
   roku). Titul je v adrese i tak.
10. Pravopis: „ü“ je v tisku sazeno jako ü/ů s nezřetelným nadepsaným znaménkem. Jednotně přepisuji „ü“ (Büchlein,
    Fürst), stejně jako kniha.yaml a OCR. Mezery tisku ponechávám („Schlacht ordenung“, „beuelch haber“).

## Místa ověřená ve skenu (zvětšené výřezy)
Titul (Feldtwebeln, Fürern, rechtē → rechten, AM:), 002r (Gnediger / Genediger, Bü-|cher), 002v (geuierdte, breit,
sollē, ordenūg, anhen-|gen), 003v (Wer aber, kriegß|lewten), 004r (feindē, kön, außzug, namē, kriegßuolck), 005v (anff, stect, eim,
Lini, schlie|sen), 006r (bewehrt, wehrn, entschütten), 012r (viertzig, sechtzig), 031r–v (brechte?, vnange-|zeigt –
slovo celé na 031v).

## Terminologie a návrhy do glosáře (`knihy/lochner-1557/glosar.yaml`)
- **Feldherr**: v obecném glosáři je → „válečný pán“, kniha.yaml však předepisuje „vojevůdce“. Použil jsem „vojevůdce
  {Feldtherren}“, takže web teď odkazuje na heslo „válečný pán“. Navrhuji knižní výjimku:
  `id: vojevudce, cs: vojevůdce, de: [Feldtherr, Feldtherren, Feldherr, feldhern, Veldtherrn], kategorie: hodnosti,
  pozn: u Lochnera velitel celého vojska v poli`.
- **Quadrat / außzug des Quadraten**: obecný glosář má „Quadraten“ → „kvadrant“, což sem nepatří. Proto jsem „Quadrat“
  do {} nedával. Návrh: `id: druha-odmocnina, cs: druhá odmocnina (výpočet), de: [außzug des Quadraten, außzug des
  quadraten, Quadrat, Quadraten], kategorie: matematika, pozn: „vytažení čtverce“ – celá část druhé odmocniny dává
  počet mužů v řadě čtvercového šiku` a v knize potlačit mapování Quadraten → kvadrant.
- **Fanen**: obecný glosář → „korouhev“; použito „korouhve {fanen}“ (pěchotní prapory). Pokud má být u pěchoty
  „prapor“, je potřeba knižní výjimka.
- **Feldtschreyber** → polní písař (v glosáři chybí): `id: polni-pisar, cs: polní písař, de: [Feldtschreyber,
  Feldtschreybern, Feldschreiber], kategorie: úřady`.
- **Einfache Knecht** → prostí knechti (kniha.yaml, v glosáři chybí): `id: prosty-knecht, cs: prostý knecht,
  de: [Einfacher Knecht, Einfache Knecht], kategorie: hodnosti, pozn: knecht s jednoduchým žoldem, na rozdíl od
  dvojžoldnéře`.
- **feldt / veldt (sloupec tabulky)** a **Lini (řádek tabulky)**: v glosáři nejsou, použity v {} jako termíny knihy.
  Návrh: `id: sloupec-tabulky, cs: sloupec, de: [feldt, veldt, feld]` a `id: radek-tabulky, cs: řádek, de: [Lini,
  lini]`, kategorie: matematika, s poznámkou o významu v Lochnerových tabulkách. Pozor na kolizi s „Feld“ = pole.
- **vbertrettung / vbertretung** → postup, přírůstek (po praporci, po stu mužích); zatím vysvětleno poznámkou na 003r.
- **G. F. V. H.** (Genediger Fürst vnd Herr) → milostivý kníže a pane; vysvětleno poznámkou na 003v.
- **gemeiner Man** (004r) jsem přeložil jako „prostý voják“ bez {}, protože obecný glosář ho mapuje na „obec“.

## Osoby a místa pro rejstřík
- Osoby: Zacharias Lochner (autor, AM, Ingolstadt); Jiří Fridrich Braniborsko-Ansbašský (Georg Friedrich,
  1539–1603); Gabriel Hayn/Heyn (tiskař, Norimberk).
- Místa: Ingolstadt; Norimberk (Nürmberg); Braniborsko; Štětín (Stetin); Pomořansko; Kašuby; Vendové (Wenden);
  Slezsko; Krnov (Jegerndorff); Opolí (Oppeln); Ratiboř (Ratwern); Rujána (Rügen).
