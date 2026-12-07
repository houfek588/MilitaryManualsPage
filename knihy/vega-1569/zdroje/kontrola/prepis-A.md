# Přepis – dávka A (titul, 001v – 019v; sken 3–22)

Režim přepisu: 38 stran `chybi_original` → `chybi_preklad`, `overeno_clovekem: false`, pole `cs` nevyplněno.
Text je přepsán ze skenů `obrazky/sken-0003.jpg` … `sken-0022.jpg`. OCR BNE (`ocr_bne.txt`) sloužilo jen pomocně;
v úvodních listech je velmi slabé, protože dvoustrany slévá do jednoho řádku. Kontrola
`over_strany.py … --prisne`: 38 stran, 0 chyb, 0 varování. Stranu 020r jsem jen četl, needitoval jsem ji.

## 1. Mapování skenů a foliace
- **Mapování platí:** list N r = sken N + 2 (pravá polovina), list N v = sken N + 3 (levá polovina). Ověřeno
  signaturami: A ij = 2 r (sken 4), A iij = 3 r (sken 5), A iiij = 4 r (sken 6), B = 9 r (sken 11),
  B ij = 10 r, B iij = 11 r, C = 17 r (sken 19), C ij = 18 r, C iij = 19 r, „C iii“ = 20 r (sken 22).
  Dále tištěnou foliací 33 = sken 35, 38 = sken 40, 61 = sken 63. Archy A a B mají po 8 listech (A = fol. 1–8,
  B = fol. 9–16), což odpovídá A–I⁸.
- Sken 3 vlevo je přední předsádka bez textu (štítek BNE „R / 35791“, tužkou „R.941058“), nejde o stranu tisku.
- **Foliace je vytištěna až od fol. 33 r** (živé záhlaví „De remilitari. 33.“). Listy 1–32 čísla nemají.
  Ověřil jsem záhlaví pravých stran na skenech 13–24, 30–39: 29 r–32 r jsou ještě bez čísla, 33 r–37 r
  číslo mají. Číslování listů 1–32 v edici je tedy odvozené (počítá se od titulního listu) a s tištěnou foliací
  od fol. 33 souhlasí. Na 19 r (sken 21) je dole vpravo pozdější ruční číslo tužkou „19“, které rovněž souhlasí.
- Vady: 20 r má **chybnou signaturu „C iii“** místo „C iiij“. Na 20 r je utržený dolní pravý roh, text tím
  ale poškozený není. Na mnoha stranách prosvítá rub. Chybějící ani zdvojené listy jsem nenašel.

## 2. Struktura dávky (odchylky od `kniha.yaml` – navrhuji opravit popis STRUKTURA)
| Strany | Obsah |
|---|---|
| titul (sken 3) | nadpis úr. 1 (NVEVO Tractado …), dedikace, impresum, „Con licencia del Real consejo.“ |
| 001v | privilegium (10 let, cédula 10. 10. 1569) a taxa Juana Fernándeze de Herrery (25 maravedí za svazek, Madrid 21. 10. 1569) + podpis |
| 002r | aprobace: nadpis úr. 1 „Muy P. Señor.“, text, podpis Iuan Zapata de Cardenas |
| 002v – **004v** | Prouision Real (nadpis úr. 1 „Prouision Real.“ podle živého záhlaví), datum 23. 6. 1569, podpisy rady, ověření Francisca de Vallejo |
| **005r – 006r** | věnování: nadpis úr. 1 „ILLVSTRISsimo y Reuerendiss. Señor.“, podpisové formule, Luys Gutierrez de la Vega |
| 006v – 011r | „Del Auctor a los lectores.“ (nadpis úr. 1) |
| **011r** | konec předmluvy + tištěný nadpis části **„PARTE Primera.“** (úr. 1; živé záhlaví levých stran „Parte primera“) |
| **011v** – 019v | kap. 1–12 (nadpisy úr. 2) |

- `kniha.yaml` uvádí Prouision „2 v – 4 r“ a věnování „4 v – …“. **Ve skutečnosti Prouision končí na 4 v**
  (sken 7 vlevo) a věnování začíná na 5 r.
- **Kap. 1 nezačíná na 11 r, ale na 11 v** (sken 14 vlevo). Na 11 r je konec předmluvy a „PARTE Primera.“.
  Seznam `predsadka` v `kniha.yaml` končí 010v; 011r ale ještě obsahuje předmluvu. Doporučuji zvážit, zda
  011r do předsádky přidat. Do `kniha.yaml` jsem nezasahoval.
- Kapitoly v dávce: 1 (11 v), 2 (12 r), 3 (13 r), 4 (13 v), 5 (nadpis 14 r, text 14 v), 6 (15 v),
  7 (nadpis 16 r, text 16 v; zbytek 16 r je prázdný), 8 (17 r), 9 (nadpis 17 v, text 18 r), 10 (nadpis 18 r,
  text 18 v), 11 (19 r), 12 (nadpis 19 v, text 20 r). Nadpisy jsou přepsané celé i s označením
  („Capitulo Primero De la orden …“, „CAP. 2. …“, „CAPIT. 3. …“).
- Návaznost: 019v končí nadpisem kap. 12. Na 020r začíná nový odstavec „HA se de tener mucho auiso …“ (iniciála H),
  takže `pokracovani` tam nebude potřeba.

## 3. Zásady přepisu (pro překladatele a další dávky)
- **Dělení slov** jsem sjednotil podle Salazara 1536 (tisk tu slova často slévá): de la, de los, de las, en el,
  en la, en ella, en vn, a los, con que, por cierto, si no (podmínka; „sino“ = ale ponecháno).
  **Ponechal jsem stažené tvary** del, dello, della, desto, destos, destas, sobrello. Příklonná zájmena jsou
  oddělená jako v tisku (ha se, echar se ha, apear se han, dando les, recibiendo los, auiendo les, hazer los,
  sobrelleuar los, aprouechar se, seguir se). Tak je tisk sází i uprostřed řádku: „MANDAR se ha“, „ver lo hazer“.
- **Rozepsané zkratky:** q̃ → que, đ → de, ꝑ → per / para (ꝑsona, ꝑa), ꝓ → pro (ꝓseguir), nr̃o / nr̃a / nr̃os →
  nuestro / nuestra / nuestros, mr̃s → marauedis, tilda → n/m (capitã, cõpañia, licẽcia, Flãdes, aliẽde,
  qualq̃er → qualquier). Ponechal jsem &, &c., V. I. y R. S., de la M., D., El licen.
- **Iniciály** jsou doplněné do slova podle sazby: COncede, YO Iuan, YO HE VIsto, DON PHElipe, LOS SABIOS,
  PARECIENdome, DEL aposento, LA noche, POR la mañana, YA que, MANDAR se ha, COMO llegue, SI La compañia,
  EN LA compañia, ANTES que, DARA, LLEGADA.
- **Slova rozdělená přes hranici stran** jsou celá na straně, kde končí: im-|pression (4r → 4v), compen-|dio
  (5v → 6r), deffe-|ctuoso (8v → 9r), sar-|gento (13r → 13v), vande-|ra (13v → 14r), pique-|ros (14v → 15r
  i 17r → 17v), cosele-|tes (16v → 17r), po-|sadas (18v → 19r), es-|quadra (19r → 19v). Kustody („deffe-“ na 8 v,
  „tes“ na 16 v) jsem vynechal. **„si.“ na 12 r není kustoda**, ale přetažený konec řádku („menester para si.“),
  protože 12 v začíná „Los quales“.
- **Členění odstavců:** tisk odstavce neodsazuje, konec poznáš podle krátkého posledního řádku. Podle toho jsem
  rozdělil 10 r („… perdicion de muchos reynos.“ / „Lo qual conociendo …“) a 14 v („… delante la vandera.“ /
  „Esto se entiende …“). **Nejisté:** 12 v „Los quales mandara juntar …“ jsem založil jako nový odstavec
  (bez `pokracovani`), protože 12 r končí „para si.“ na samostatném dokončovacím řádku. Významově může jít
  o pokračování téže věty.
- **Podpisy rady pod Prouision (4 v)** jsou jeden odstavec, jména jsou čtená po řádcích zleva doprava
  a oddělená středníkem: „D. Cardinalis Sigun.; El licenc. Morillas; El licen Fuen Mayor; El licen. Iuan Thomas;
  El D. Gaspar de Quiroga; El li. Don Anto. de Padilla“. Tečky za zkratkami jsem ponechal, koncové tečky za
  celými jmény vypustil. „Cardina-|lis“, „Fuen-|Mayor“ a „An-|to.“ jsou v tisku rozdělené mezi dva řádky
  sloupce bez spojovníku.

## 4. Nečitelná a nejistá místa
- `[nečitelné]`: žádné. Text dávky je na skenu celý čitelný.
- Nejistá čtení: jen členění odstavců na 12 v (viz výše). Ostatní místa jsem ověřil zvětšením.

## 5. Tiskové zvláštnosti ponechané v `de` (k poznámce překladatele)
- 001v × 003v: privilegium je „por diez años“. Autor žádal „por veynte años“ (3 v, v textu žádosti), nejde
  tedy o rozpor, ale stojí za poznámku.
- 002r: aprobace má oslovení „Muy P. Señor.“ (Muy Poderoso Señor), text ale oslovuje „vuestra Alteza“.
  Aprobace je adresovaná královské radě / panovníkovi.
- 004r: „firmado al fin **del de** Francisco de Vallejo“. Nadbytečné „đ“ po „del“ (čekalo by se „de Francisco“
  nebo „del dicho“); ponecháno.
- 004v: „**secretatio**“ (= secretario), „**cathoca** Magestad“ (= catholica; slabika vypadla na konci řádku
  „catho-|ca“), „Dada en madrid a. xxiij. dias del mes de Iunio, Año. M. D. lxjx.“ (interpunkce podle tisku).
- 006r: „Criado de. V. I. y R. S.“ (tečka za „de“ podle tisku), samostatný řádek „I. y R. S.“.
- 002v: „Secilias“, „Mallorcas“, „Algezira“ podle tisku.
- 015v: „**alogamiento**“ (jinde alojamiento). 017v: „se ha de yr **ha** hazer alojamiento“ (= a hazer).
  013v: „recogan“. 012r: „aliende“ (= allende).
- Prouision je datovaná 23. 6. 1569, cédula privilegia 10. 10. 1569 a taxa 21. 10. 1569.

## 6. Osoby (pro poznámky překladatele)
- D. Cardinalis Sigun. = kardinál **Diego de Espinosa**, biskup sigüenzský (Seguntinus), předseda Kastilské rady
  (adresát věnování). Lic. Morillas, Lic. Fuenmayor, Lic. Juan Tomás, Dr. **Gaspar de Quiroga** (pozdější
  generální inkvizitor, arcibiskup toledský a kardinál), Lic. Don Antonio de Padilla (ověřit) jsou členové
  Kastilské rady.
- Francisco de Vallejo, escribano de cámara / secretario. Juan Fernández de Herrera, secretario del consejo
  (taxa). Juan Zapata de Cárdenas, cenzor (aprobace). Tiskař Francisco del Canto, Medina del Campo.

## 7. Vyobrazení a ozdoby
- **Dřevořezy ani vyobrazení s obsahem v dávce nejsou**, a proto jsem nezaložil žádný blok `obrazek`.
- Dřevořezové ozdobné iniciály (květinové, v rámečku): Y (2 r, **první**; podle ZADANI ji má překladatel zmínit
  poznámkou na 002r), D (2 v), L (5 r), P (6 v), D (11 v), L (12 r), P (13 r), Y (13 v), M (14 v), C (15 v),
  S (16 v; tmavší, jiný typ), E (17 r), A (18 r), D (18 v), L (19 r), H (20 r). Na 1 v jsou dvě prosté dvouřádkové
  iniciály C a Y.
- Fleurony a ozdůbky: tiskařský křížek a lístek na titulu, liliový fleuron před nadpisem věnování (5 r),
  dva aldinské lístky u nadpisu předmluvy (6 v), lístek pod textem na 11 r a 17 v, liliový fleuron u nadpisu
  kap. 1 (11 v). Nápisy v nich nejsou. Na titulu je razítko „BIBLIOTECA NACIONAL / RAROS“.

## 8. Návrhy hesel do glosáře (chybí v `glosar_io.py knihy/vega-1569`)
| id | cs | španělské tvary | kategorie | pozn. |
|---|---|---|---|---|
| furriel | furýr | furriel | hodnosti | podle kniha.yaml je aposentador = furýr; furriel jede napřed a obstarává ubytování (18 r) |
| caporal | desátník | caporal, caporales | hodnosti | synonymum k cabo de esquadra (12 r, 12 v) |
| esquadra | desátek (četa desátníka) | esquadra, esquadras | útvary | pozor na odlišení od esquadron = šik |
| bagaje | zavazadla (trén) | bagaje, bagajes | služba | podle kniha.yaml; u Vegy i „tažná / soumarská zvířata“ (bagajes repartidos) |
| posada | kvartýr | posada, posadas | ležení | podle kniha.yaml |
| poliça | ubytovací lístek | poliça | ležení | „tome posada sin lleuar poliça“ (16 r) = boleta |
| vando | vyhláška (bubnem) | vando, echar vando | služba | 11 v, 19 r |
