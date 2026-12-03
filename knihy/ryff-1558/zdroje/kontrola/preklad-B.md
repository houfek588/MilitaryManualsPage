# Ryff 1558 – překlad dávky B (012r–023v; skeny 235–258)

Stav: všech 24 stran má `stav: prelozeno` a `overeno_clovekem: false`.
Kontrola: `python -I nastroje/over_strany.py knihy/ryff-1558 012r … 023v --prisne` → 0 chyb, 0 varování.

Originál vychází z OCR BSB (`zdroje/ocr_bsb/0235–0258.txt`). Každou stranu jsem porovnal se skenem (1600 px) a drobná písmena, číslice a zvláštní znaky ověřil na zvětšených výřezech. Pravopis tisku je zachován, zkratky rozepsány. Živé záhlaví, čísla listů, signatury (Ff iij …) a kustody jsem vynechal.

**Posun čísel skenů v zadání:** zadání uvádí „skeny 233–256“, ale podle vzorce list N r = sken 2N+211 i podle souborů stran má 012r sken 235 a 023v sken 258. Číslo listu XII na skenu 235 to potvrzuje. Pracoval jsem se skeny 235–258.

## Obsah stran

- **012r–017r (235–245): kniha II, věty 3–9.**
  - 012r: dokončení pomocné věty 3, kterou rozpracovala dávka A.
  - 012r–013v, věty 4–6: dráha vodorovného a zvýšeného výstřelu, tečna a oblouk, úhly přímé a zakřivené části dráhy.
  - 014r–014v, věta 7: stejně zvýšené výstřely mají podobné dráhy a jejich vzdálenosti jsou úměrné.
  - 014v–015v, věta 8: nejdelší dostřel je při 45°; argument o prostředním členu a o rohovém úhlu podle Campana, příklad se sluncem. Následuje Corollarium.
  - 016r–017r, věta 9, „poslední“: vodorovný a 45° výstřel v poměru přímé dráhy 1 : 4. Obsahuje konstrukci a algebraický výpočet „podle pravidla Coß“ (√200 − 10 ≈ 4 1/7), Corollarium a „Ende des andern Buchs“.
- **017v (246):** celostránkový dřevořez – puškař měří náměr moždíře velkým čtvercovým nástrojem.
- **018r–020r (247–251): „Grund vnd Fundament…“, „Das III. Buch des I. theils“, kapitola I.**
  - Zhotovení nového nástroje: kvadrant se 12 body po 12 minutách.
  - Dostřel podle bodů: roste do 6. bodu (45°), pak ubývá, na 12. bodě je výstřel svislý.
  - Tabulka všech dostřelů z jediného změřeného výstřelu.
  - Přirovnání k lékárníkům, kteří připravují léky podle předpisu lékařů.
- **020r–021r (251–253):** otázka, zda dělo zasáhne pevnost silněji z postavení na pahorku (vodorovně), nebo zdola z údolí (vysoko zdvižené). Příklad 60 kroků výšky a 100 kroků vzdálenosti, polemika s „nezkušenými puškaři“.
- **021r–022v (253–256): vložená nauka o vahách** (Archimédés, Jordanus):
  - váha ABC a kruh EAFB;
  - definice 1–2 (poloha rovnosti, přímka směru);
  - ustanovení 1–2: těleso je tím lehčí, čím šikmější je jeho klesání;
  - věta: vychýlené závaží je tím lehčí, čím dále je z rovnováhy, s důkazem na rozděleném kruhu.
  - Aplikace: koule z vodorovně namířeného děla je „nejtěžší“, a proto nejdřív padá do oblouku.
- **022v–023v (256–258): námitka o nestejných vzdálenostech.**
  - 20librové dělo: vodorovně 200 kroků přímé dráhy, na 6. bodě 800 kroků.
  - Přímá dráha přibývá bod po bodu až k 12. bodu (svislý výstřel); výklad, proč se „téměř přímé“ nazývá přímým.
  - Příklad 760/130 kroků: výhodnější je postavení nahoře (70 proti 40 krokům rezervy).
  - Příklad 600/150 kroků: výhodnější je postavení dole (200 proti 50). Pokračuje na 024r (116 kroků; 140 proti 684).

## Nejistá čtení ze skenu (ověřeno ve výřezech)

| strana | tisk | čtení / řešení |
|---|---|---|
| 014r | „N vnd G“ | ve skenu skutečně G, smysl žádá O – tisková chyba, s poznámkou |
| 014v | „A /“ | druhé písmeno nezřetelné, podle smyslu AI |
| 019r | číslo listu „XXI“ | ve skenu XXI, správně XIX (chyba foliace; list 21 má znovu XXI) |
| 022r, 022v | body „& ꝯ ꝝ“ | tiskař použil znaky &, obrácené c (ꝯ) a ꝝ stejně jako Tartaglia; přepsány jako &, ꝯ, ꝝ |
| 022v | „theil XV“ | ve skenu „XV“, správně XY (obrazec, Tartaglia) – ponecháno, s poznámkou |
| 022v | „wagrecht in-ston“ | OCR „fton“, ve skenu „inston“ (= instehen) |
| 023v | „200 chait“, „so schatt“ (OCR) | ve skenu jednoznačně „200 schrit“ a „50 schrit“ |
| 023r | „in den 3 puncten“ | ve skenu skutečně 3 – viz sporná místa |

## Sporná místa (DE → CS, důvod)

1. **„gleich“ = podobný (014r a dál).** „ein gleiche weg oder trib“ → „podobná dráha“. Odpovídá lat. similis a Tartagliovu „simili“, dráhy se liší velikostí. Doslovné „stejný“ by geometricky neplatilo.
2. **Chyby písmen v důkazech:**
   - 012r: „D vnnd H“ (má být D, F), „DBE“ (DBF);
   - 012v: „C GH“, „19“ (má být 29. věta);
   - 013v: „F E H“;
   - 014r: „AEHI“;
   - 016r: „bogen AG“ (AP), „AHI“;
   - 016v: „EAP“ (CAP);
   - 017r: „bogen LO“, „41 proposition des anderen buchs“ (I.41);
   - 021v: „ECE“ (ECF);
   - 022r: „NOL“ (NO, LM), „AZQ“, „theil C“ (C&), „EH ꝯ“ (&ꝯ);
   - 022v: „XV“ (XY).

   Všechny jsou ponechány v `de` a vysvětleny poznámkou. Překlad drží písmena tisku, kromě 014v (AI), kde tisk nečitelný.
3. **Eukleidovské odkazy** jsou v Campanově číslování. Na 012r je „7. věta druhé knihy“ místo V.7 a „proposition“ místo „proportion“. Ponecháno a vysvětleno.
4. **015r „gleichlicher benambsung“.** Přeloženo jako „dvojznačné (aequivoca)“, protože to žádá protiklad k „einer benambsung“. Doslova by to bylo „stejného pojmenování“, což dává opačný smysl.
5. **015v „zu gleicher zeit“.** Přeloženo podle smyslu („někdy“). Doslova znamená „zároveň“.
6. **016r „starcken schuß“.** Čteno jako „stracken“ (přímý, vodorovný výstřel).
7. **017r, výpočet podle Coß.** Text tisku je zkomolený a věta s výsledkem neúplná. Překlad je doslovný a správné řešení (x² + 20x = 100) je v poznámce.
8. **019v „kürtzer … im zehendem/dann im eilfften“.** Pořadí je v tisku obrácené, přeloženo podle tisku s poznámkou.
9. **020v „60 schrit“ / „60 schuch“; 023v „70 schuch“ místo kroků.** Tartaglia má v obou případech kroky (passa). Přeloženo podle tisku („stop“) s poznámkou. *Návrh pro člověka:* rozhodnout, zda v `cs` sjednotit na „kroků“.
10. **021v „die wag“ v prvním ustanovení.** Čteno jako „der weg“ (dráha klesání). Tartaglia: „čím méně šikmé … klesání“.
11. **023r „in den 3 puncten … dann auff den anderen puncten“.** Výčet přeskakuje krok (správně má být „na 2. bod … než na první“). Přeloženo podle tisku.
12. **023r „Geschoß“** = dělo (paralelně ke „Geschütz“), nikoli střela.
13. **023v, první odstavec** („vnnd wir auch ein gewiseren vnterschied hatten … gnugsam mercklichen“) je syntakticky neúplný, přeloženo podle smyslu.
14. **„Leger“ (020v–024r)** = stanoviště děla. Přeloženo jako „postavení“ a bez `{}`, protože glosář mapuje *Leger* → „ležení“, což by v tooltipu mátlo. Viz návrhy.
15. **„Wag“** = váha (přístroj) a „in die wag / nach der wag“ = vodorovně. Bez `{}`, protože glosářové „vahadlo“ (← *Wogen*) znamená vozové vahadlo a *wag Puluer* = „stopina“.

## Obrázky (vyříznuto do `knihy/ryff-1558/obrazky/`)

| soubor | strana | obsah |
|---|---|---|
| drevorez-235.jpg | 012r | věta 3 – kruh s tečnami, body D, F, H |
| drevorez-236.jpg | 012v | věta 4 – vodorovný výstřel a svislý pád FG–H |
| drevorez-237.jpg | 013r | věta 5 – zvýšený výstřel, úhly |
| drevorez-238.jpg | 013v | věta 6 |
| drevorez-240.jpg | 014v | věta 7 – dvě podobné dráhy AHI / ALO |
| drevorez-244.jpg | 016v | věta 9 – celostránková konstrukce 45° výstřelu |
| drevorez-246.jpg | 017v | puškař měří moždíř čtvercovým nástrojem (celá strana) |
| drevorez-247.jpg | 018r | kvadrant ABC s dělením |
| drevorez-248.jpg | 018v | dělo namířené vodorovně s nástrojem |
| drevorez-249.jpg | 019r | dělo zdvižené (body) |
| drevorez-250.jpg | 019v | dělo na 6. bodě |
| drevorez-252.jpg | 020v | ostřelování pevnosti z pahorku a z údolí |
| drevorez-253.jpg | 021r | rovnoramenná váha ABC |
| drevorez-254.jpg | 021v | kruh EAFB s vahadlem |
| drevorez-256.jpg | 022v | vychýlená váha, dělení oblouků, body X Y Z / & ꝯ ꝝ |

Všechny výřezy jsem otevřel a zkontroloval. Výřezy 236, 238 a 253 jsem kvůli okrajům ořízl znovu. Na stranách 023r a 023v obrázek není.

## Paralely s Tartagliem

| Ryff | obsah | Tartaglia |
|---|---|---|
| 012r–017r | kniha II, věty 3–9 + Corollaria | Nova scientia (1537), kniha II – v knihovně není; 9. věta = „poslední věta druhé knihy Nové vědy“, citovaná v Quesiti I, 2 (list 9 v) |
| 017v | dřevořez puškař / moždíř | – (Ryffův vlastní obraz) |
| 018r–020r | nástroj, body, minuty, tabulka, lékárníci | Quesiti I, 1 (list 5 r–7 r) |
| 020r–021r | otázka pahorek / údolí, 60 a 100 kroků | Quesiti I, 2 (list 7 v–8 r) |
| 021r–022v | váha, definice, ustanovení, věta o vychýleném závaží | Quesiti I, 2 (list 8 r–9 r) |
| 022v–023r | vodorovný výstřel je nejslabší; 200 / 800 kroků; body 1–12 | Quesiti I, 2 (list 9 r–10 r) |
| 023v | 760/130 → 70/40; 600/150 → 200/50 | Quesiti I, 2 (list 10 r–10 v) |
| 024r (další dávka) | 116 kroků, 140/684, pak dotaz 3 | Quesiti I, 2 (list 10 v) a I, 3 |

Ryff převádí rozhovor s vévodou z Urbina do souvislého výkladu bez mluvčích a vynechává jméno vévody i zkoušku ve Veroně. Rozšiřuje úvahy o lékárnících a o smyslech a rozumu a o tom, proč se dráha nazývá „přímou“.

## Terminologické rozdíly (Ryff DE ↔ Tartaglia IT ↔ zvolený CS)

| Ryff | Tartaglia | CS |
|---|---|---|
| proposition oder auffgab | propositione | věta čili úloha |
| supposition / satzung | suppositione | předpoklad / ustanovení |
| conception | communis conceptio | obecný pojem |
| Corollarium oder kurtz schliessender zusatz | correlario | důsledek {Corollarium} čili krátký závěrečný dodatek (sjednoceno s dávkou A) |
| trib | moto (violente) | pohyb (násilný) |
| gleichlich schwer Corpus | corpo egualmente graue | stejnorodě těžké těleso |
| richtung | elleuatione | náměr (u Tartaglii elevace) |
| in die wag / nach der richtschnur | aliuello, in sito della equalita | vodorovně, podle šňůry |
| gleichlich instandent / wagrecht instehen | sito della equalita | poloha rovnosti / stát vodorovně |
| lini der direction | linea della direttione | přímka směru |
| descension | decenso | klesání |
| Instrument; quadrant | squadra; quadrante | nástroj; kvadrant (čtvrtkruh) |
| punct, minut | ponto, minuto | bod, minuta |
| Büchsenmeister | bombardiero | puškař (glosář) |
| stuck Büchsen, Geschütz, Geschoß | artegliaria, colobrina, pezzo | dělo |
| Leger | luoco | postavení |
| Veste, Thurn, Maur, gemewer | fortezza, muraglia | pevnost, věž, hradba, zdivo |
| gerade lini (schießen) | linea retta, de mira | po přímce |
| bogen, krümme | curuità, declinatione | oblouk, zakřivení |
| schrit / schuch | passa | krok / stopa |
| Coß, Cenß, radix | cosa, censo, radice | neznámá, čtverec, odmocnina |
| Wag, Wagbalcken | libra, bilancia | váha, vahadlo |

## Návrhy hesel (glosář jsem neupravoval)

| id | cs | de | kategorie | pozn |
|---|---|---|---|---|
| postaveni-dela | postavení | Leger, leger, legers (jen v dělostřeleckém kontextu) | dělostřelectvo | výjimka pro ryff-1558: stanoviště děla, ne „ležení“ (Tartaglia luoco); do knižního glosáře |
| namer | náměr | richtung, gericht | dělostřelectvo | zdvih hlavně; Tartaglia elleuatione = elevace |
| bod-kvadrantu | bod | punct, puncten | dělostřelectvo | 1/12 kvadrantu = 7,5°, dělí se na 12 minut |
| minuta-kvadrantu | minuta | minut, minuten | dělostřelectvo | 1/144 kvadrantu |
| kvadrant | kvadrant | quadrant, quadranten, Instrument | dělostřelectvo | Tartagliova squadra |
| vodorovne | vodorovně | in die wag, nach der wag, wagrecht, nach der richtschnur | dělostřelectvo | Tartaglia aliuello |
| po-primce | po přímce | in gerader lini | dělostřelectvo | „přímá“ část dráhy (Tartaglia per linea retta, de mira) |
| primka-smeru | přímka směru | lini der direction | geometrie | svislice středem vah |
| klesani | klesání | descension, absteigen | geometrie | Tartaglia decenso |
| poloha-rovnosti | poloha rovnosti | gleichlich instandent, wagrecht instehen | geometrie | sito della equalita |
| vaha | váha | Wag, wagen | nástroje | přístroj k vážení; odlišit od „vahadlo“ (Wogen) |
| vahadlo-vah | vahadlo | Wagbalcken, balcken | nástroje | rameno vah |
| moždíř | moždíř | Mörser, Böler | dělostřelectvo | pokud v základním glosáři chybí *Böler* |
| coss | neznámá (Coß) | Coß, Cenß, radix | matematika | dobová algebra |

## Osoby a místa pro rejstřík

- **Eukleidés** (Základy; citován v Campanově číslování) – 012r–017r, 024r
- **Campanus z Novary** (komentátor Eukleida, bez jména: „der außleger Euclidis“) – 015r
- **Archimédés** (De aequiponderantibus / „vom Centro der schwere“) – 021v
- **Jordanus de Nemore** – jen v poznámce, jako pramen nauky o vahách (021v)
- **Niccolò Tartaglia** – jen v poznámkách (Ryff ho nejmenuje)
- Míst se dávka netýká; pevnost a věž v příkladu jsou fiktivní.
