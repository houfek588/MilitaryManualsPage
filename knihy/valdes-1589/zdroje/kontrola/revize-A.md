# Revize – dávka A (titul, 1 v – 11 v), Valdés 1589

Režim: korektura `prelozeno` → `zkontrolovano` (22 stran; `overeno_clovekem` zůstává `false`). Přepis `de` porovnán
se skeny 3–14 (všechny strany celé, marginálie a čísla vždy, zvětšené výřezy u 8 v, 10 r, 11 r). Kontroly:
`over_strany.py … --prisne` → 22 stran, 0 chyb, 0 varování; `over_glosar_odkazy.py knihy/valdes-1589` → 0 nefunkčních
odkazů (660).

## Přehled oprav
| strana | přepis (`de`) | překlad / terminologie | poznámky / marginálie |
|---|---|---|---|
| titul | – | `{Maestre del Campo}` doplněn | – |
| 1 v | – | – | pozn. 1: brabantské privilegium je sázeno antikvou (ne kurzívou); vypuštěna zmínka o podtržení čtenáře |
| 2 r | – | beze změny | – |
| 2 v | – | – | pozn. 2: „firmado al fin del de Iuan Fernandez“ není nadbytečné „de“ (= podepsaný na konci od J. F.), opraveno |
| 3 r | – | beze změny | – |
| 3 v | – | „Mnohé [vaše] záležitosti“ (jde o Londoñovy záležitosti) | – |
| 4 r | – | „sino la que de vuestras muchas virtudes iamas os puede faltar“ → „než společnosti vašich mnohých ctností, která vám nikdy nemůže chybět“ (dříve posunutý smysl) | – |
| 4 v | – | „perjudicar“ = ukřivdit (místo „uškodit“) | pozn. 1 zkrácena |
| 5 r | – | „que cada dia se hazen“ = „k nimž … dochází každý den“ | – |
| 5 v | – | beze změny | – |
| 6 r | – | `{Maistre del campo}` doplněn | – |
| 6 v | – | první věta rozdělena a uhlazena („Proto si zoufají…“) | – |
| 7 r | – | „ha de tener buenos successos“ = „nutně dosáhne dobrých úspěchů“ | pozn. 1 zkrácena (technické údaje přepisu) |
| 7 v | – | `{phalanges}` doplněn | – |
| 8 r | – | beze změny | – |
| 8 v | **„Concluio“ → „Conclujo“** (tisk má j), **„pequeño“ → „peqneño“** (obrácené u v tisku, jako „innnmerables“ 8 r) | `{moxqueteros}` doplněn | pozn. 1 a 6 doplněny o tato čtení, pozn. 3 bez zdvojeného roku |
| 9 r | – | poslední věta „Šiky jakožto nejpřednější částí začnu a ukážu vám, jakým způsobem…“ (dříve kostrbatě „Těmito šiky … vám začnu ukazovat“) | pozn. 6 bez zmínky o podtržení |
| 9 v | – | `{quadros de terreno}`, `{quadros de gente}`; „šiky čtvercové co do plochy / co do mužstva, protáhlé [a] o velkém čele“; „en general juyzio“ = „před soudem celého vojska“ | pozn. 2 sjednocena, pozn. 3 bez podtržení |
| 10 r | – | „cunea triangular“ = jeden tvar „trojúhelníkový klín“ (ne „klínové, trojúhelníkové“); „en tal caso … que si quereys“ = „V určitém případě … kdežto kdybyste“; `{quadro de terreno}`; „o velkém čele“ | marginálie 3 a 5 sjednoceny |
| 10 v | – | `{quadro de terreno}`, `{uanguardia}`, `{quadro de gente}`, „šik čtvercový“ | marginálie 2 a 3 sjednoceny |
| 11 r | – | `{quadro de terreno}`, `{Sargento major}` | pozn. 2 zpřesněna (Tartagliovo pravidlo ×49 ÷21 = Valdésův druhý způsob; ověřeno v edici Tartaglia 1554, 46 r – 46 v) |
| 11 v | – | „multiplicando tos que sobraren“ = „zbytek [po vytažení odmocniny] se vynásobí 21“; plynulejší slovosled výpočtu; „o velkém čele“ | pozn. 1: rozměry 7 × 3 stopy podle Tartaglii (odvolává se na Vegetia) |

## Sjednocení terminologie s dávkou B
- **de gran frente** = **šik o velkém čele** (dávka B, 12 r a 14 v, už zkontrolováno); v dávce A bylo „se širokým čelem“ –
  převedeno na 9 v, 10 r, 11 v (text i marginálie).
- **quadro de gente / de terreno** = **šik čtvercový co do mužstva / co do plochy** při prvním výskytu na straně s odkazem
  (jako 12 v – 14 r); „čtverec co do plochy“ v dalším textu téže strany ponechán (podle ZADANI_REVIZE).
- Mluvčí, oslovení, Maestre/Maistre/Maestro de campo, Sargento major, uanguardia, moxqueteros, phalanges – odkazy podle
  seznamu „Nové odkazy“ ze zadání doplněny. „Sarg. ma.“ (10 r) a „prolongado(s)“ bez `{}` (glosář tvar nezná).

## Výpočty (ověřeno znovu)
- 10 v: 40² = 1600, 50² = 2500 (marginálie 1600 · 40 · 2500 · 50 dvakrát).
- 11 r: 49² = 2401; 1600 × 2401 = 3 841 600; ÷ 1000 = 3841; ⌊√3841⌋ = 61 (61² = 3721); 1600 = 26 × 61 + 14. Marginálie
  ve skenu: 1600 · 2401 · 49 · 3841600 · 1000 · 3841 · 61 · 1600 · 61 · 26 · 14 (2 ve 2401 je špatně vytištěná, čtení jisté).
- 11 v: 1600 = 76 × 21 + 4; 76 = 8² + 12; 8 × 7 = 56, 8 × 3 = 24 (24 × 56 = 1344); 12 × 21 + 4 = 256; 27 × 59 = 1593, zbývá 7.
- Napojení 11 v → 12 r: „… y mas teniendo la | platica destos dos dichos primero“ – kustoda „platica“ souhlasí, `cs`
  „zvláště když má [člověk] | praxi v obou výše řečených [druzích]“ navazuje.

## Sporná místa (ES – CS – důvod)
- 3 v „me digays,) aun (si bien me acuerdo)“ – „abyste mi pověděl, a co jste mi (pokud se dobře pamatuji) … i slíbil“ –
  nadbytečná závorka, snad poškozené „y“ (beze změny).
- 4 v „no poderse formar el esquadron en tiempo, y pares de gran necessidad“ – „a to i ve chvílích velké nouze“ – „pares“
  snad „partes“/„pasos“ (beze změny).
- 8 r marginálie „cuieron victorias“ – tisk má zřetelně „c“, v `de` ponecháno „vuieron“ s poznámkou; lze zvážit přepis
  „cuieron“ podle tisku a vysvětlení v poznámce.
- 8 v marginálie „[Eluecia?]“ – tisk „Eluccia“/„Elucçia“, nezřetelné; smysl Helvécie.
- 10 r marginálie „[Donde?] batalla …“ – ve zvětšení „D.ade batal-la“; možné „Dada batalla“ (při svedené bitvě) – smysl stejný.
- 10 r „pelea mas gente en la auanguardia“ – přeloženo „vpředu {auanguardia}“ (předek šiku, ne předvoj vojska); odkaz vede
  na heslo předvoj – k úvaze, zda odkaz ponechat (stejně 10 v „vpředu {uanguardia} i vzadu {retaguardia}“).
- 2 v „Francisco Auedillo“ – v `cs` „Francisco de Avedillo“ (ustálená podoba jména radního); tisk „de“ nemá.

## Nejistá čtení
9 v „de[nečitelné] algunos“ (skvrna a značka čtenáře, ověřeno ve skenu 12 – nečitelné zůstává), 11 v marginálie „2[1?]“,
10 r marginálie „vsa los“ (snad „vsar“). Jinak přepis proti skenu bez nálezů.

## Návrhy do glosáře
| id | cs | tvary ES | kategorie | pozn |
|---|---|---|---|---|
| protahly-sik | protáhlý šik | esquadron prolongado, prolongado, prolongados | jednotky | úzké čelo, velká hloubka (Němci, Švýcaři); obrácený šik o velkém čele (12 r) |
| sik-o-velkem-cele | šik o velkém čele | esquadron de gran frente, de gran frente | jednotky | čelo nejvýše třikrát širší než hloubka (12 r); pro španělskou pěchotu v bitvě (10 r) |
| nejvyssi-sikovatel (tvar) | – | Sarg. ma., Sarg. mayor | – | zkratka tisku 10 r, 36 r |
| odmocnina | druhá odmocnina | rayz quadra, rays quadra | výpočty | k šikům čtvercovým (10 v – 11 v) |
| nováček (tvar) | nováček (tiro) | bisoño, bisoños | – | 7 v „soldados bisoños“ |

## Osoby a místa (rejstřík)
Beze změny proti `preklad-A.md`.
