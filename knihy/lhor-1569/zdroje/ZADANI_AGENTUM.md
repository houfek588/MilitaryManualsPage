# Společné zadání pro agenty – Hans Lhor, Kriegs Feldbüchlin von allerlay Schlachtordnungen (Dillingen 1569)

Projekt: `C:\Projects\RT\MilitaryManuals` (Windows; Python spouštěj `python -I`, v Pythonu nastav
`sys.stdout.reconfigure(encoding='utf-8')`; soubory zapisuj v UTF-8). Kniha: `knihy/lhor-1569`.
Nejdřív přečti: `PRAVIDLA_PREKLADU.md` a `knihy/lhor-1569/kniha.yaml` (hlavně `poznamky_k_prekladu` –
struktura, tabulky, závazná terminologie). Glosář: `python -I nastroje/glosar_io.py knihy/lhor-1569`.
Vzor hotové tabulkové knihy: `knihy/lochner-1557` (např. `strany/006v.yaml`, `007r.yaml`, `titul.yaml`).

**Disk C: je téměř plný** – skeny stahuj jen do vlastní podsložky scratchpadu, v šířce nejvýš 1400 px nebo jako
výřezy, a po použití je hned maž. Velké obrázky (plné rozlišení rozkládacích tabulí) nestahuj celé.

## Kniha
Početní příručka: titul, věnování Sebastianu Schertlinovi von Burtenbach (podepsáno Hanns Lhor), deset „Büchlin“
(knížek) – každá krátký výklad + tabulky – závěrečné verše a příloha se dvěma rozkládacími tabulemi šiků.
Tisk je foliován: **list N r = sken 2N + 13, N v = sken 2N + 14**; id strany `002r` = fol. 2 r (sken 17).
Úvod: `titul` (sken 7), `venovani-1` … `venovani-5` (skeny 9–13 = [2] r – [4] r). Konec: `114r` (sken 241,
verše), `priloha-1` (sken 247), `priloha-2` (sken 252), `priloha-3` (sken 255).

| Knížka | výklad (id) | tabulky (skeny) | obsah |
|---|---|---|---|
| 1 | 001r–001v | 17–66 | čtvercový šik: z daného počtu knechtů (50–50 000 po 50) kolik do řady a kolik zbude do křídel |
| 2 | 027r–027v | 69–79 | čtvercový šik obráceně: chci-li N v řadě (9–224), kolik knechtů potřebuji; nic nezbývá |
| 3 | 034r–035r | 85–134 | trojúhelníkový šik: z počtu knechtů (50–50 000) kolik do první řady, kolik zbude do křídel; 035r = ukázka trojúhelníku z 300 mužů (tečky) |
| 4 | 061r–061v | 137–152 | trojúhelníkový šik obráceně: chci-li N v první řadě (10–316), kolik knechtů potřebuji |
| 5–10 | 070r–072r (společný výklad), nadpisy 070r, 079r, 086r, 093r, 100r, 107r | 159–169, 173–183, 187–197, 201–212, 215–226, 229–239 | dlouhý (pochodový) šik po 2, 3, 4, 5, 6, 7 vedle sebe: v kolikáté řadě odlomit a kolikrát, aby vznikl čtvercový šik (81–50 000 mužů) |

Sloupce tabulek jsou nadepsány 1.–4.: **Fendle** (praporce po 400 knechtech, číslo jen u násobků 400) |
**Knecht** (počet knechtů) | **Glid** (řada) | **Flügel** (knížky 1 a 3: zbytek do křídel; v knížkách 2 a 4 je
4. sloupec prázdný) / **Mal** (knížky 5–10: kolikrát odlomit; v tisku vypadá jako „Mall“).

Sken (BSB, nativní šířka 1776 px):
`curl -s -A "Mozilla/5.0 (edition research)" -o <podsložka>/sNNN.jpg "https://api.digitale-sammlungen.de/iiif/image/v2/bsb00024636_00NNN/full/1400,/0/default.jpg"`
(celé id má 5 číslic: `bsb00024636_00017`). Výřez v nativních souřadnicích:
`…/bsb00024636_00NNN/<x>,<y>,<w>,<h>/<šířka>,/0/default.jpg`. Rozkládací tabule 252 (8745 × 2511 px) a 255
(8406 × 2397 px) čti po výřezech (např. 1500 × 700 px textového pásu nahoře). Náhled celé tabule je v
`obrazky/obrazec-252.jpg` a `obrazec-255.jpg` (2400 px). OCR: `zdroje/ocr_bsb/0NNN.txt` (= sken; švabach,
u textu použitelné, u tabulek nepoužitelné).

## A) Textové strany (překladatel) – stav `chybi_original` → `prelozeno`
- Originál přepiš z OCR **opraveného podle skenu**: dobový pravopis (vnd/vnnd podle tisku, Büchlin, Fendlin,
  geuirte, quatrirte, Driangel, getailet), zkratky rozepiš (vñ → vnnd, ꝛc. → etc., ū → un, d → der podle
  smyslu), signatury (A ij, B iij), kustody a čísla listů vynech, iniciály doplň do slova (I → In disem …);
  slovo rozdělené přes hranici stran patří celé na stranu, kde končí. Odstavce 1 : 1 podle tisku. Ornamenty
  (vinutý pletenec) nepřepisuj ani nepopisuj.
- Nadpisy: úroveň 1 = název na titulu, adresa věnování, nadpis každé knížky („Das erst Büchlin von quatrirten
  Schlachtordnungen.“, „Volgen hernach die andern sechs Büchlin …“, „Das ander Büchlin / wann jr 3. neben
  einander gehn …“ atd.), nadpis přílohy; úroveň 2 = „Das erst Büchlin / wann jr zwen neben einander gehn …“
  na 070r (pod úrovní 1 „Volgen hernach …“) a „Volgen hernach drey ander Schlachtordnungen“ na `priloha-2`.
- Překlad věrný, čtivý, terminologie podle `kniha.yaml` (Fendlin = praporec, Knecht = knecht, Schlachtordnung =
  šik, quatrirte / geuirte Schlachtordnung = čtvercový šik, drieckete Schlacht / Driangel = trojúhelníkový šik /
  trojúhelník, Glid = řada, Flügel = křídlo, linie (v tabulce) = **sloupec** – Lhor říká „linie herab“ =
  sloupec, Mal = kolikrát, lange Zug = dlouhý pochodový šik / tažení, abbrechen = odlomit (rozdělit pochodový
  šik), Feldoberster = polní hejtman (podle glosáře), General = generál, Hauptman = hejtman, Beuelchshaber = velitel,
  Fenderich = praporečník, Kriegsuolck = válečný lid). `{Termín z tisku}` jen u termínů glosáře, při prvním
  výskytu na stránce, tvar přesně podle `de`.
- Poznámky (krátké, věcné): Sebastian Schertlin von Burtenbach (1496–1577, landsknechtský vojevůdce, Lhor se
  na 072r odvolává na jeho svědectví), Sebald Mayer (tiskař v Dillingen), **ověř výpočtem autorovy příklady**
  (1250 mužů → 35 v řadě, 25 do křídel; 21 v řadě → 441; 300 v trojúhelníku → 24 v první řadě; 27 v první
  řadě → 378; 3025 mužů po 5 → odlomit v 55. řadě 11krát; 8281 po 7 → v 91. řadě 21krát) a nesrovnalost stručně
  uveď (např. 24 + 23 + … + 1 = 300 sedí; 27 → 378 sedí; prověř to). Poznámky `[^n]` jen v `cs`.
- `035r` (sken 83): nahoře text?, pod ním trojúhelník z teček – blok `obrazek` se souborem `obrazec-83.jpg`
  (výřez stáhni z IIIF v šířce ~1000 px, ulož do `knihy/lhor-1569/obrazky/obrazec-83.jpg`, quality 78) a
  český `popis` (ukázka trojúhelníkového šiku z 300 mužů: 24 v první řadě, v každé další o jednoho méně).
- `priloha-2`, `priloha-3`: první blok `obrazek` (`obrazec-252.jpg` / `obrazec-255.jpg`) s popisem celé tabule
  (kolik šiků, co je černé = vlastní houf, červené = nepřítel, značky N° 1–3); pak texty nad šiky jako
  odstavce v pořadí zleva doprava (nadpis „Volgen hernach drey ander Schlachtordnungen“ jako nadpis úrovně 2).
  Text místy překrývají přeložené pruhy papíru – nejisté čtení označ `[?]` a uveď ve zprávě.
- Zpráva `zdroje/kontrola/preklad-<dávka>.md`: sporná čtení, terminologická rozhodnutí, výsledky ověření
  příkladů, návrhy hesel glosáře.

## B) Tabulkové strany (popis tabulek) – stav `chybi_original` → `prelozeno`
Strany už obsahují blok `obrazek` se souborem `tabulka-<sken>.jpg` (výřez sazby, 900 px, v `knihy/lhor-1569/obrazky/`)
a prázdný `popis`. Čísla se **nepřepisují**. Úkol:
- Prohlédni výřez (nástrojem Read na obrázek; kde je číslo nejisté, stáhni výřez skenu ve větším rozlišení) a
  přečti **první a poslední řádek** tabulky (sloupec Knecht; v knížkách 2 a 4 i Glid; praporce jen pokud
  jsou na straně uvedeny). Ověř, že výřez obsahuje celou tabulku (žádný ořezaný řádek nebo sloupec) – vadný
  výřez nahlas ve zprávě (nepřepisuj ho).
- Popis (vzor Lochner `006v`, `007r`), jedna věta, bez zbytečností:
  - **první strana tabulek knížky**: „Tabulka první knížky (fol. 2 r): 50–1000 knechtů (praporce 1–2).
    Sloupce 1.–4.: Fendle = počet praporců (po 400 knechtech, uveden jen u násobků 400), Knecht = počet
    knechtů, Glid = kolik jich přijde do jedné řady čtvercového šiku, Flügel = kolik jich zbude do křídel.
    Čísla nejsou přepsána.“ – význam sloupců přizpůsob knížce (viz tabulka výše a výklad na stranách knížky,
    OCR `zdroje/ocr_bsb/` skenů 15–16, 67–68, 81–82, 135–136, 153–157);
  - **další strany**: „Tabulka první knížky (fol. 2 v): 1050–2000 knechtů. Sloupce mají týž význam jako na
    [[002r|první straně tabulek]]; čísla nejsou přepsána.“ (v knížkách 2 a 4: „… 18–28 knechtů v první řadě,
    tj. 324–784 knechtů …“; v knížkách 5–10 i „(po dvou vedle sebe)“ atd. v názvu knížky: „Tabulka páté knížky –
    po dvou vedle sebe (fol. 74 r): …“).
  - Odchylky: chybějící/zdvojený řádek, zjevná tisková chyba v pořadí čísel, prázdné řádky na konci, text
    vytištěný mimo tabulku (např. konec knížky) – stručně do popisu nebo do poznámky; text mimo tabulku přepiš
    jako blok `odstavec` (de/cs) za obrázek.
- Název knížky v popisu: první, druhá, třetí, čtvrtá knížka; knížky 5–10 = „první až šestá knížka o dlouhém
  šiku“ podle tisku (Das erst … sechst Büchlin, wann jr zwen / 3. / 4. / 5. / 6. / 7. neben einander gehn) –
  piš „Tabulka knížky o dlouhém šiku po třech vedle sebe (fol. 80 r): …“ (konzistentně v celé dávce).
- Zpráva `zdroje/kontrola/tabulky-<dávka>.md`: přehled rozsahů po stranách (sken, id, první–poslední),
  nesrovnalosti, nejistá čtení, vadné výřezy.

## Výstup (obojí)
- Edituj jen strany své dávky; po každé straně ulož. Pomocné soubory jen ve **vlastní podsložce scratchpadu**.
- Po dokončení: `python -I nastroje/over_strany.py knihy/lhor-1569 <id …> --prisne` – 0 chyb.
- Glosář needituj – návrhy hesel do zprávy. Do odpovědi shrnutí do 10 řádků.
