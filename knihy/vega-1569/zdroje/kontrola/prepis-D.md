# Přepis – dávka D (058r–076v, sken 60–79)

Režim přepisu: 38 stran `chybi_original` → `chybi_preklad`, pole `cs` se nevyplňovalo, `overeno_clovekem: false`.
Text je přepsán ze skenů `obrazky/sken-0060.jpg` – `sken-0079.jpg`. Marginálie a čísla jsem četl ze zvětšenin
a každé přepočítal. OCR BNE jsem použil jen pro orientaci.
`python -I nastroje/over_strany.py knihy/vega-1569 058r … 076v --prisne` → 0 chyb, 0 varování.

## Přehled stran
| strana | sken | obsah |
|---|---|---|
| 058r | 60 R | konec kap. 46 (pokr. „entraron en el …“ – slovo „en-/traron“ z 057v přesunuto sem) |
| 058v | 61 L | konec kap. 46, „Fin de la parte segunda.“ + ozdobná viněta (fleuron) |
| 059r | 61 R | nadpis části „Parte tercera.“ (úr. 1), CAPI. 47 (úr. 2), iniciála Y („YA SE HA tratado“) |
| 059v–060r | 62 | úvod kap. 47 (bez marginálií) |
| 060v–069v | 63–72 | tabulka šiků 23–55 zástupů (marginálie pi./ar.) |
| 069v–070v | 72–73 L | „Y ansi en este numero …“, závěrečný odstavec kap. 47 s iniciálou E („EN ESTE NVmero“), CAPIT. 50 (úr. 2), iniciála E („EN EL exercito“) |
| 071r–072v | 73 R–75 L | kap. 50 (rozdělování proviantu) |
| 072v–074r | 75 L–76 R | doslov autora (iniciála B, „BIEN tengo entendido …“), „Fin.“ + ozdobná viněta |
| 074v | 77 L | nadpis „Tabla de los capitulos que se contienen en este tractado.“ (úr. 1) + seznam kap. 1–10 |
| 075r | 77 R | seznam kap. 11–22 (položka 22 pokračuje) |
| 075v | 78 L | seznam (pokr.) kap. 22–33 (položka 33 pokračuje) |
| 076r | 78 R | seznam (pokr.) kap. 33–44 (položka 44 pokračuje) |
| 076v | 79 L | seznam (pokr.) kap. 44–47, 50 + tiráž („Fue impresso … Francisco del Canto año de. 1569.“) |

**Prázdné strany:** v dávce žádné, text mají všech 38 stran. Pravá polovina skenu 79 je prázdná předsádka, ne list
knihy, a nemá ani vlastní id, proto jsem pro ni nic nezakládal.

## Zásadní zjištění (pro správce a překladatele)
1. **Kapitoly 48 a 49 v tisku nejsou.** Po CAPI. 47 (059r) následuje přímo CAPIT. 50 (070v). Stejně číslují i text,
   i obsah („Capitu. 47 … 59.“ → „Capi 50 … 72.“). Text i signatury (H ij … K iij) na sebe plynule navazují,
   takže nejde o chybějící list, ale o přeskočené číslování v tisku. Zadání dávky uvádí „kap. 47–50“, ve skutečnosti jsou to jen kap. 47 a 50.
2. **Chybná foliace:** 069r má v tisku „71.“ a 071r má „69.“ (čísla jsou prohozená). Pole `id`/`list` jsem neměnil.
3. **Obsah vs. text:** kap. 50 je v obsahu uvedena na „72“, ve skutečnosti začíná na 70 v. Kap. 46 (57) a kap. 47 (59)
   sedí.
4. **Volný odstavec bez nadpisu:** odstavec „EN ESTE NVmero …“ (070r) má dřevořezovou iniciálu, ale nemá
   nadpis kapitoly. Je to závěr kap. 47. Nadpis jsem nevymýšlel.

## Marginálie kap. 47 – kontrola výpočtů
Platí: pikenýři = n² (n zástupů po n mužích), arkebuzíři „ar. 3“ = 3 × 3n = 9n (tři strany šiku – boky a týl –
bez rohů, hloubka 3), „ar. 5“ = 5 × 3n = 15n. Výsledek kontroly:

| n | pikenýři (text) | ar. 3 (text / marg.) | ar. 5 (text / marg.) | nesoulad |
|---|---|---|---|---|
| 23 | 529 ✓ | 207 / 207 ✓ | 345 / 345 ✓ | – |
| 25 | 625 ✓ | 225 / 225 ✓ | **325 / 325** | správně 375 (15 × 25) |
| 27 | **739** („setecientos y treynta y nueue“) | 243 / 243 ✓ | **425 / 425** | 27² = 729; 15 × 27 = 405 |
| 29 | 841 ✓ | 261 / 261 ✓ | 435 / 435 ✓ | – |
| 31 | 961 ✓ | 279 / 279 ✓ | **475 / 475** | **chybí marginálie „pi. 31“** (063r); správně 465 |
| 33 | 1089 ✓ | **295 / 295** | 495 / 495 ✓ | správně 297 (9 × 33) |
| 35 | 1225 ✓ | **325 / 325** | 525 / 525 ✓ | správně 315 (9 × 35) |
| 37 | 1369 ✓ | **„trecientos“** / 333 ✓ | 555 / 555 ✓ | text je neúplný (jen „trecientos“), marginálie 333 je správně |
| 39 | 1521 ✓ | 351 / 351 ✓ | 585 / 585 ✓ | – |
| 41 | 1681 ✓ | 369 / 369 ✓ | 615 / 615 ✓ | – |
| 43 | 1849 ✓ | 387 / **38[7?]** | **745** („setecientos y quarenra & cinco“) / 645 ✓ | text 745 má být 645; poslední číslice marginálie 387 je téměř setřená |
| 45 | 2025 ✓ | 405 / 405 ✓ | 675 / 675 ✓ | – |
| 47 | 2209 ✓ | 423 / 423 ✓ | 705 / 705 ✓ | – |
| 49 | 2401 ✓ | 441 / 441 ✓ | 735 / 735 ✓ | – |
| 51 | 2601 ✓ | 459 / 459 ✓ | 765 / 765 ✓ | – |
| 53 | 2809 ✓ | 477 / 477 ✓ | 795 / 795 ✓ | – |
| 55 | 3025 ✓ | 495 / 495 ✓ | 825 / 825 ✓ | – |

Údaje „pi. n“ na okraji vždy souhlasí s textem („tocan por hilera a …“). V `de` zůstal tisk beze změny a chyby má
vysvětlit poznámka v `cs` (krok 2).

**Umístění marginálií u odstavců přes hranici strany:** značku jsem dal na začátek bloku na té straně, kde je
na okraji skutečně vytištěná, aby text odpovídal skenu:
- 061r „[ar. 5 – 345] trecientos y quarenta …“ (odstavec „Y si fueren“ začíná na 060v),
- 068r „[ar. 3 – 441] arcabuzeros fueren …“ (odstavec začíná na 067v „Y si los“),
- 069v „[ar. 3 – 495] arcabuzeros fueren …“ (odstavec začíná na 069r „Y si los“).
Pokud má značka stát striktně na začátku odstavce, stačí ji přesunout do posledního bloku předchozí strany.

## Opravy a rozhodnutí proti OCR / při přepisu
- Rozepsané zkratky: tildy (ordẽ → orden, dociẽtos → docientos, cõ → con, yrã → yran, quãtas → quantas, dõ de → donde,
  cõtienen → contienen), q̃ → que, piq̃ros → piqueros, esq̈dron → esquadron, ſ → s (aſsi → assi, animoſsidad → animossidad).
- Iniciály doplněné do slova: YA SE HA (059r), EN ESTE NVmero (070r), EN EL (070v), BIEN (072v). „SI el esquadron“
  v tabulce šiků je velké S přes dva řádky, nejde o dřevořez.
- Slova rozdělená přes hranici stran jsou celá na straně, kde končí: en|traron (058r), tre|cientos (061r, 066r),
  sete|cientos (062r), qua|trocientos (067r, 069r), arcabu(ze)|ros (068r, 069v), cin|quenta (068v), bastimen|tos
  (071r), pelo|tas (072r), hier|ra (074r), v obsahu incouuenien|te (076r).
- Rozdělení slov podle smyslu (tisk má sazbu stísněnou): „enel“ → „en el“, „aquantos“ → „a quantos“, „aproposito“ →
  „a proposito“, „noue | cientos“ → „nouecientos“, „quatro | cientos“ → „quatrocientos“, „ſino fueren“ → „si no
  fueren“ (obsah kap. 38). Na 059v je „a | ya cuenta“ (přes konec řádku bez spojovníku) přepsáno jako „aya cuenta“ (= haya).
- 061r „o al ferez q̃“ → „o alferez que“. Mezera uvnitř slova je zjevná sazební chyba, nejde o „al alferez“.
- 072r „espuertas‘ palas“ → „espuertas, palas“ (posunutá čárka).
- 071r „y dè“: tisk má nad e čárku (gravis), ponechal jsem ji podle zadání.
- 064r „cin( o“ (poškozená litera) → „cinco“.
- Vynechané signatury (H ij, H iij, H iiij, I, I iij, I iiij, K, K ij, K iij), živá záhlaví a kustoda „yo“ (072v).
- 061r „Y en esta orden los metera …“ je samostatný odstavec. Začíná nový řádek po krátkém řádku, ale bez odsazení.

## Ponechané tiskové chyby (v `de` beze změny, k poznámce v `cs`)
- 062v „por hilera..“ (dvojitá tečka)
- 063r „arcazuzeros“ (= arcabuzeros)
- 065r/065v „yran tres por | por hilera“ (zdvojené „por“ přes hranici stran, nejde o kustodu)
- 066v „quarenra“ (= quarenta)
- 069r „yran de de tres en tres“
- 070r „dexatia“ (= dexaria)
- 074r „dafecto“ (= defecto)
- Obsah: „preueuir“ (kap. 2, = preuenir), „Calpitulo.. 4.“, „arcabubuzeros“ (kap. 7), „ne sean“ (kap. 14, = no sean),
  „de de passar“ (kap. 19), „Capitu, 40.“ (čárka místo tečky), „los los soldados“ (kap. 44), „arcahuzeros“ (kap. 45)
- Rozdíly mezi obsahem a nadpisy v textu (např. kap. 46 „huuiere“ v textu × „ouiere“ v obsahu) jsem nesjednocoval.

## Nejistá čtení
- 066r marginálie „[ar. 3 – 38[7?]]“: třetí číslice je setřená, 387 vychází z textu na 066v („y ochenta y siete“) i z výpočtu.
- 074v obsah kap. 9 „se ha de yr [a?] hazer alojamiento“: mezi „yr“ a „hazer“ je poškozené místo se stopou písmene
  (OCR „ahazer“).
- `[nečitelné]`: žádné.

## Vyobrazení
- Dřevořezy ani ilustrace v dávce nejsou. Bloky `obrazek` jsem nezakládal.
- Ozdobné viněty (fleurony) na 058v (pod „Fin de la parte segunda.“) a 074r (pod „Fin.“) a malé fleurony kolem
  nadpisu „Parte tercera.“ (059r) jsou typografická ozdoba, nevyřezával jsem je.
- Dřevořezové iniciály: Y (059r), E (070r), E (070v), B (072v). Nevyřezával jsem je.
- Na 076v (sken 79) je razítko BNE „Biblioteca Nacional – Raros“, není součástí tisku.

## Návrhy hesel glosáře (pro krok 2)
| id (návrh) | cs | španělské tvary | kategorie | pozn. |
|---|---|---|---|---|
| bastimentos | proviant | bastimentos | zásobování | v kniha.yaml už je (bastimentos = proviant), v es.yaml jsem heslo nenašel |
| proueedor-general | generální proviantmistr | proueedor general | úřady | 071r |
| camarada | družstvo (kamarádstvo) | camarada, camaradas | útvary | nejmenší jednotka pro rozdělování proviantu, 071v–072r |
| vando | vyhláška | vando, vando general | služba | „echarse ha vando general“, 071r |
| ventaja | příplatek k žoldu | ventajas | služba | 072v |

## Osoby a místa
- Francisco del Canto, tiskař v Medině del Campo (tiráž, 076v). Rok v tiráži je 1569 (OCR mylně „1560“).
- Medina del Campo („muy noble villa“).
