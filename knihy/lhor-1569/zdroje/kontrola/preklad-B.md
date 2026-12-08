# Překlad – dávka B (Lhor 1569)

Strany: 061r, 061v, 070r, 070v, 071r, 071v, 072r, 079r, 086r, 093r, 100r, 107r, 114r, priloha-1, priloha-2, priloha-3
(16 stran, všechny `stav: prelozeno`, `overeno_clovekem: false`). Originál přepsán z OCR BSB, každá strana porovnána se
skenem (1000–1100 px, sporná místa výřezy); rozkládací tabule 252 a 255 čteny z výřezů textových pásů v plném rozlišení.
`over_strany.py --prisne`: 0 chyb; 1 varování (070v, viz Terminologie).

## Obsah
- **061r–061v** – čtvrtá knížka (trojúhelníkový šik obráceně): kolik mužů je potřeba pro N mužů v přední řadě
  trojúhelníku (10–316); příklad 27 → 378; do křídel nic nezbývá.
- **070r** – nadpis šesti knížek o dlouhém polním tažení + nadpis první z nich (po dvou vedle sebe).
- **070v–072r** – společný výklad: jak pochodový šik po 2–7 vedle sebe odlomit v N-té řadě a díly postavit vedle
  sebe, aby vznikl čtvercový šik; význam sloupců 1.–4. (praporce, počet, řada, „Mal“ = kolikrát); příklady 3025 po pěti
  a 8281 po sedmi; po vzniku šiku hejtman / praporečník přeskupí nejlépe vyzbrojené do předních řad; odvolání na
  svědectví Sebastiana Schertlina („Schärtle“).
- **079r, 086r, 093r, 100r, 107r** – nadpisy knížek 2–6 o dlouhém šiku (po 3, 4, 5, 6, 7 vedle sebe), pod nimi ornament
  (nepřepsán).
- **114r** – závěrečné sedmiveršové napomenutí (zůstaň u houfu, neběhej za kořistí, nesvlékej ženy).
- **priloha-1** – nadpis přílohy (nepřítel je ve všech šicích vyznačen červeně).
- **priloha-2** – tabule 1: nadpis „Volgen hernach drey ander Schlachtordnungen“ (úr. 2), tři šiky: čtverec se čtyřmi
  „rohy“, čtyři čtverce po 100 proti 400, trojúhelníky na čtyřech stranách nepřítele.
- **priloha-3** – tabule 2: trojúhelník 325 proti čtverci 576; čtverec 256 postavený na roh, který se proti 961 rozevře
  (N° 1–3).

## Ověření příkladů autora
| příklad | výpočet | výsledek |
|---|---|---|
| 27 v první řadě trojúhelníku → 378 (061r) | 27·28/2 = 378 | sedí |
| rozsah 10–316 v řadě, „přes 50 000“ (061r) | 316·317/2 = 50 086 | sedí |
| 3025 po pěti → odlomit v 55. řadě 11krát (071r) | 55² = 3025; 605 řad / 55 = 11 dílů × 5 = 55 | sedí (11 = počet dílů, odlomení fakticky 10) |
| 8281 po sedmi → v 91. řadě **21krát** (071v–072r) | 91² = 8281; 1183 řad / 91 = **13** dílů × 7 = 91 | **nesedí** – tabulka (sken 233, fol. 110 r) má u 8281 správně 91 / 13; 21 je chyba textu (poznámka na 072r) |
| 576 proti trojúhelníku 325 (priloha-3) | 24² = 576; 25·26/2 = 325 | sedí, přední řada 25 ≥ 24 |
| 961 proti 256 (priloha-3) | 31², 16² | čtverce |
| 400 proti 4 × 100 (priloha-2) | 400 [čteno „40[0]“] | konzistentní s textem |
Příklady z jiných dávek (1250 → 35/25; 21 → 441; 300 → 24) nejsou v mé dávce; mimochodem tabulka 229 (fol. 108 r) má
441 → 21 v řadě po sedmi.

## Sporná místa a čtení
1. **070v „Haupt general“** – rozděleno na konci řádku bez spojovníku; přepsáno „Hauptgeneral“, přeloženo „vrchní generál“
   (poznámka). Alternativa: „hejtman, generál“.
2. **071v „ein klärere auffürung“** – OCR „auffüs rung“; ve skenu „auffů-|rung“ (Aufführung = výklad). Ověřeno výřezem.
3. **071v „in derselben linien“** – „linien“ tu podle smyslu = řádek tabulky (jinak sloupec); poznámka.
4. **072r „Slachtordnungen“** – tisková chyba ponechána. „gestreng vnd oberst Herr Sebastian Schärtle“ = Schertlin
   (poznámka s odkazem na [[venovani-1]]).
5. **061r** – nadpis v tisku „Das viert büchlin“ (ne „vierdt“, malé b); „driecke-|ten“ = „driecketen“ (ověřeno výřezem).
6. **priloha-2** – přeložené pruhy papíru zakrývají písmena; doplněno v [ ]: „d[e]n“, „[d]arumb“, „d[ie] [?]“, „auß [de]r“,
   „[di]se“, „Schlachordnun[g k]an“, „d[ie z]al [?]“, „40[0]. [M]ann“, „dara[uß]“, „quatriert[e Sch]lachten“, „[v]nd“,
   „de[m F]eindt“, „se[in] [?] sollen“, „s[i]ch“, „nützlic[hs]ten“, „die [o]rte [?]“. Nejistá: „die zal“, „sein sollen“,
   „orte“ (možná jiné slovo).
   - Věta „ist sehr nützlich gegen den Feindt zu handlen sind schädlich“ je v tisku neúplná; doplněno „[rohy] jsou [mu]
     škodlivé“ (poznámka).
7. **priloha-3** – výklad druhého šiku je sázen ve dvou blocích vedle sebe a **řádky přecházejí z levého bloku do
   pravého** (OCR je čte odděleně) – spojeno do jednoho odstavce. Konec 4. řádku „in die mit“ + 5. řádek „in vier glider
   stehen“ → snad „in die mit[te]“, označeno [?]. „werde[n]“, „solle[n]“, „Sch[l]acht“, „m[i]t“ – zakryto falcem.
   **Popisky N° 1–3 na tabuli jsou v opačném pořadí než v textu** (text: N° 1 výchozí čtverec, N° 3 hotový šik; tabule:
   N° 3 = čtverec na roh s červenou čarou, N° 1 = rozevřený houf u nepřítele) – uvedeno v poznámce a popisu.
8. Ručně dopsané číslo listu na skenu 185 vypadá jako „50“, na 199 „57“ – jde o tužkové číslování exempláře, ne o tisk;
   neovlivňuje id.

## Terminologie
- **Feldoberster** (070v) přeložen „nejvyšší polní hejtman“ podle `kniha.yaml` a zadání; sloučený glosář má Feldoberster →
  „polní hejtman“ → over_strany dává 1 VAROVÁNÍ. Návrh: výjimka v `knihy/lhor-1569/glosar.yaml`, nebo sjednotit
  zadání na „polní hejtman“.
- **Hauffen / Hauff** – glosář mapuje na „šik“, zadání na „houf“; v textu „houf“ (114r, přílohy, 070v), validátor nevaruje.
- **Kriegßman** (114r) – „válečník“ (zadání); glosář jej řadí pod „válečný lid“.
- **langen zug / zůg** – „dlouhý pochodový šik“; samotné „zug“ = „pochodový šik“ (glosář: tažení). „Feldzůg“ (070r) = „polní tažení“.
- **Mal / Mall** – „kolikrát“ (= počet dílů, na které se pochodový šik rozdělí); vysvětleno v pozn. na 071v.
- **linien** – sloupec (výjimka 071v: řádek).

## Návrhy do glosáře (knižní glosář lhor-1569)
| id | cs | de | kategorie | pozn |
|---|---|---|---|---|
| driangel | trojúhelník (trojúhelníkový šik) | Driangel, Driangeln, Triangel, driecketen Schlacht, driecket | taktika | šik tvaru trojúhelníku: v první řadě N mužů, v každé další o jednoho méně (N·(N+1)/2 mužů) |
| quatrirte-schlacht | čtvercový šik | quatrirt, quatrierte Schlacht, quatrierten Schlacht, geuirte / geuierten Schlachtordnung, Quatrat, quadrat | taktika | šik se stejným počtem mužů v řadě jako řad |
| linie-tabulky | sloupec | linien, linie | ostatní | v tabulkách Lhora sloupec („linie herab“), výjimečně řádek |
| mal | kolikrát | Mal, Mall, mal | ostatní | 4. sloupec knížek 5–10: počet dílů odlomených z pochodového šiku |
| abbrechen | odlomit (pochodový šik) | abbrechen, brichst ab | taktika | rozdělit dlouhý pochodový šik na díly o daném počtu řad a postavit je vedle sebe |
| langer-zug | dlouhý pochodový šik | langen zug, langen zůg, langen Feldzůg | taktika | kolona po 2–7 vedle sebe |
| fortel | výhoda | fortel | ostatní | Vorteil – výhodný postup, fígl |
| hauptgeneral | vrchní generál | Hauptgeneral | hodnosti | |
| feldoberster (výjimka) | nejvyšší polní hejtman | Feldoberster | hodnosti | podle kniha.yaml; řeší varování 070v |
| kriegspersonen | válečníci | Kriegspersonen | osoby | |

## Rejstřík
- Osoby: **Sebastian Schertlin von Burtenbach** (tisk „Sebastian Schärtle“, 072r; 1496–1577).
- Místa: žádná.
