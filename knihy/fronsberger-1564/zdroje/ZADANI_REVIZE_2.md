# Zadání 2. kola revize – Leonhart Fronsperger, Kriegs Ordnung vnd Regiment (Frankfurt 1564)

Kniha už prošla prvním kolem kontroly (zprávy `zdroje/kontrola/*.md`, souhrn sporných míst `SPORNA_MISTA.md`).
Všech 249 stran má `stav: zkontrolovano`. Překlad vznikl z pracovního překladu (Google Docs) a před zavedením
třívrstvého glosáře. **Druhé kolo má text dotáhnout na úroveň novějších knih edice**: věrný a plynulý překlad,
přepis `de` proti skenu, úplné odkazy do současného glosáře a rozhodnutí starých sporných míst.

## Zdroje
- `de` je z OCR BSB (`zdroje/ocr_bsb/NNNN.txt`, NNNN = číslo skenu ze strany yaml, 4 číslice) opraveného podle skenu.
- **Sken** (BSB bsb00045899, 2239 × 3725 px): stáhni rovnou výřez, procenta měří server
  (`pct:x,y,šířka,výška`; `<NNNNN>` = sken na 5 číslic):
  `curl -sL -o <tvoje-podsložka-scratchpadu>/sNNN_a.jpg "https://api.digitale-sammlungen.de/iiif/image/v2/bsb00045899_<NNNNN>/pct:0,0,100,20/1600,/0/default.jpg"`
  (celá strana: `full` místo `pct:…`). Čti po pásech asi 15–20 % výšky s malým překryvem, čísla a sporná slova
  užším výřezem. Server nezatěžuj: stahuj postupně jen to, co právě čteš, nic hromadně dopředu.
- Sloučený glosář knihy (český termín ← tvary originálu) si vypiš a hledej v něm grepem:
  `python -I nastroje/glosar_io.py knihy/fronsberger-1564 > <tvoje-podsložka-scratchpadu>/glosar.txt`. Glosář sám needituj.

## Úkol (strana po straně)
1. **Přepis `de` proti skenu** řádek po řádku: zbytky OCR (ſ, ꝛc. → etc., å/ů podle tisku, k/tz, ond → vnd, Herz →
   Herr, zdvojené nebo vypadlé řádky a slova), čísla, částky, míry, iniciály, interpunkce virgulí. Zachovej
   dobový pravopis tisku. Kustody, záhlaví a signatury archů vynech.
2. **Věrnost `cs`**: každou větu porovnej s `de`. Oprav posuny smyslu, vynechávky, přídavky, špatně pochopené dobové
   výrazy (*fromm* = zbožný/řádný, *gach* = zbrklý, *Practicken* = úklady, *ungefährlich* = přibližně, *Item* =
   Dále/Rovněž, *gebürt* = náleží, *billich* = náležité, *bescheidenheit* = rozvaha, *gemein* = obecný/obec …).
   Čísla a výpočty přepočítej.
3. **Plynulá čeština** s mírně dobovým rejstříkem; odstraň toporné kalky a zbytky strojového překladu.
   Sjednoť styl v rámci kapitoly (nepřekládej jednou archaicky a jindy hovorově).
4. **Terminologie a odkazy `{}`** podle glosáře: u každého termínu, který glosář zná, uveď tvar z tisku v `{}` při
   prvním výskytu na stránce (tvar musí přesně odpovídat textu `de`). Odkazy, které vedou na špatné heslo
   (homonymum), odstraň nebo nahraď správným tvarem. Termíny, které glosář nezná, navrhni do zprávy.
5. **Poznámky**: věcná správnost, stručnost, odkazy `[[id|fol. …]]` na jiné strany ověř. Zbytečné poznámky, které jen
   opakují heslo glosáře, zruš. Zbylé značky `{…}*` vyřeš.
6. **Nadpisy a párování**: bloky 1 : 1 s odstavci tisku, nadpisy se správnou `uroven` podle
   `kniha.yaml → poznamky_k_prekladu`; hranice strany `pokracovani: true`. Verše (`typ: verse`) mají stejný počet
   řádků v `de` i `cs`.
7. **Dřevořezy** (`typ: obrazek`): popis ověř proti skenu (co je vidět, nic nepřidávat).
8. **Stará sporná místa**: v `SPORNA_MISTA.md` a ve zprávách 1. kola (`zdroje/kontrola/`) najdi všechna sporná místa
   svých stran. Co lze rozhodnout ze skenu, kontextu nebo paralel v jiných knihách edice, rozhodni a oprav;
   co rozhodnout nelze, **přenes** do své zprávy (aby se nic neztratilo).
9. Nastav `stav: zkontrolovano` (`overeno_clovekem` zůstává `false`; strany s `overeno_clovekem: true`
   neměň) a ukládej stranu po straně (`yaml_io.dump(obj, Path)` z `nastroje/yaml_io.py`, nebo Write při
   zachování formátu).

**Hranice dávek:** zkontroluj navázání první strany na předchozí a poslední strany na následující (slovo celé na
straně, kde končí; česká věta plynule navazuje). Cizí strany needituj, nesoulad uveď ve zprávě.

## Závazná terminologie knihy (z 1. kola a glosáře)
- Oberster = **plukovník** (ale *der Oberst* bez přívlastku znamená u Fronspergera často vrchního velitele =
  nejvyššího polního hejtmana – rozhoduj podle kontextu, v nejasných případech poznámka); Oberster Feldhauptman = **nejvyšší polní hejtman**; Feldhauptman = **polní hejtman**;
  Hauptman = **hejtman** (ne kapitán); Leutenant = **poručík**; Fänderich = **praporečník**, u jízdy
  **korouhevník**; Fändlin = **praporec** (útvar; ne rota), u jízdy **korouhev** (PRAVIDLA_PREKLADU.md; odkaz
  `{Fänderich}` / `{Fändlin}` se ponechá); Profos der Reutter = profous jízdy; Rott / Rottmeister = **rota / rotmistr**; Weybel = **šikovatel**; Furier = **furýr**;
  Quartiermeister = **kvartýrmistr**; Wachtmeister = **vachmistr**; Schultheiß = **rychtář** (ne sudí);
  Profos = **profous**; Pfennigmeister = **pokladník**; Trabant = **drabant**; Doppelsöldner = **dvojžoldnéř**;
  Büchsenmeister = **puškař**; Feldmarschalck = **polní maršálek**; Kriegsrath = **válečná rada** (sbor) /
  **válečný rada** (člen).
- Knecht / Landsknecht = **knecht / lancknecht** (ne žoldnéř, sluha); Hauffen = **houf** (ne zástup; odkaz
  `{Hauffen}` vede na heslo šik, které houf zahrnuje – to je v pořádku; ve smyslu celého vojska „vojsko“);
  gewaltiger Hauffen = hlavní houf, verlorner Hauffen = ztracený houf, heller Hauffen = celý houf;
  Besatzung = **posádka**; Troß = **trén**; Artickelbrief = **artikulní list**; Schlachtordnung = **šik**;
  Profandt = **proviant**; Läger = **ležení**; Musterung / Musterplatz = **přehlídka / přehlídkové místo**.
- Měny a míry podle glosáře (zlatý, krejcar, cent = Zentner, loket …), bez metrických přepočtů v textu.

## Výstup
`python -I nastroje/over_strany.py knihy/fronsberger-1564 <id …> --prisne` – 0 chyb;
`python -I nastroje/over_glosar_odkazy.py knihy/fronsberger-1564` – 0 nefunkčních odkazů ve tvých stranách.
Zpráva `zdroje/kontrola/revize2-R<NN>.md`:
- přehled změn podle stran (zvlášť opravy přepisu `de`, věcné opravy překladu, doplněné odkazy),
- oddíl **„Rozhodnutá stará sporná místa“** (co a jak),
- oddíl **„Sporná místa (k rozhodnutí)“** – nová i přenesená nerozhodnutá, s citací a návrhem CS,
- oddíl **„Nejistá čtení“**, problémy na hranicích dávek, **návrhy do glosáře** a osoby/místa pro rejstřík.
Do odpovědi shrnutí do 10 řádků. Pracovní soubory jen ve své podsložce scratchpadu.
