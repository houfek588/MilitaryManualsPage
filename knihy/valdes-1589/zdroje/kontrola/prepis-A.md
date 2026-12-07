# Přepis – dávka A (titul, 1 v – 11 v), Valdés 1589

Režim: přepis ze skenu (`obrazky/sken-0003.jpg` … `sken-0014.jpg`), `chybi_original` → `chybi_preklad`, pole `cs`
nevyplněno. OCR BNE jen pomocně. Kontrola: `python -I nastroje/over_strany.py knihy/valdes-1589 titul 001v … 011v --prisne`
→ 22 stran, 0 chyb, 22 varování („poznámka bez odkazu v textu“ – marginálie a poznámky čekají na značky `[^n]`
v překladu).

## Přehled stran
| strana | sken | obsah | bloky |
|---|---|---|---|
| titul | 3 R | titul v orle (Valdés; Londoñův Discurso; Brusel, Velpius 1589; Con Priuilegio) | nadpis 1 + 4 odst. |
| 001v | 4 L | „Priuilegio.“ – Brusel 15. 5. 1586, podpisy S. de Grimaldi, I. de Witte | nadpis 1 + 6 odst. |
| 002r | 4 R | nadpis „Espeio y deceplina militar, par manera de vn Dialogo militar …“, intitulace Filipa II., začátek licence | nadpis 1 + 2 odst. |
| 002v | 5 L | konec licence (Madrid 18. 4. 1578), podpisy rady | 2 odst. |
| 003r | 5 R | věnování Fadriquemu Álvarezovi de Toledo (Deventer 20. 10. 1571), podpis | nadpis 1 + 3 odst. |
| 003v | 6 L | nadpis dialogu, „Interlocutores. Londoño. Vergas.“, první promluvy | nadpis 1 + 3 odst. |
| 004r–004v | 6–7 | úvodní zdvořilosti, žádost o výklad úřadu sargento mayor | 2 + 2 odst. |
| 005r–005v | 7–8 | etymologie „sargento“, definice úřadu, dva druhy mužů ve vojsku | 1 + 3 odst. |
| 006r–007r | 8–9 | čtyři vlastnosti velitelů (+ aritmetika jako pátá), teorie a praxe | 4 + 4 + 6 odst. |
| 007v–008v | 10–11 | antika neměla sargento mayor; příklady (Alexandr, Lucullus, Caesar, Cortés, Alba u Jemgumu), definice šiku | 2 + 1 + 2 odst. |
| 009r–009v | 11–12 | tři části úřadu a tři části vojenství; čtyři druhy šiků | 4 + 5 odst. |
| 010r–010v | 12–13 | další tvary šiků; quadro de gente (odmocnina) | 4 + 5 odst. |
| 011r–011v | 13–14 | quadro de terreno podle Tartaglii (×2401, ÷1000), druhý způsob (÷21) | 1 + 1 odst. |

Hranice stran souhlasí s již přepsanou stranou 012r („platica destos dos dichos primero …“, kustoda „platica“ na 11 v).

## Struktura a zásadní rozhodnutí proti OCR
- Nadpisy úrovně 1 jen podle zadání (titul, Priuilegio, nadpis na 2 r, věnování, nadpis dialogu). Podpisy, „Y firmado“ = samostatné odstavce.
- **Iniciály:** D (2 r, „Don Philippe“ – zmíněno poznámkou), A (3 r) – OCR i zadání ji vynechávají: text zní **„A importunacion de algunos amigos …“** (iniciála A je samostatná předložka, ne součást slova), M (3 v, „Meior“).
- 2 r má v nadpisu tisku „del **Maestro** de Campo“ (zadání uvádí „Maestre“) – přepsáno podle tisku.
- Věnování: tisk má „**Senor**, **Senoria**“ bez vlnovky (ověřeno zvětšením; OCR je „opravuje“ na Señor) – ponecháno podle tisku, i v nadpisu („Senor“ místo „Señor“ ze zadání).
- 3 v: jméno „Vergas.“ stojí na samostatném řádku nad první promluvou – připojeno na začátek odstavce („Vergas. Meior que …“).
- Promluva přes hranici stran = `pokracovani: true` i tam, kde předchozí strana končí krátkým řádkem (4 v → 5 r, 7 v → 8 r); kde tisk uvnitř promluvy začíná nový řádek po krátkém řádku, je samostatný blok bez zkratky mluvčího (8 v „Iulio Cesar …“, 9 r „La tercera parte …“, 10 r „En otras occasiones …“, 10 v „Llamaremos …“ a „Y pues prosupose …“).
- Slova rozdělená přes hranici stran přesunuta celá na stranu, kde končí: con-sejo (2 r/2 v), Ter-cio (5 r/5 v), sol-dados (6 r/6 v), autori-dad (6 v/7 r), Sar-gento (7 r/7 v), per-fecto (11 r/11 v). Kustody („tan“, „obli-“, „Y co-“, „en“, „En“, „con-“, „el“, „pone“, „como“, „mucho“, „ense-“, „platica“, „AL IL-“) vynechány.
- Spojena slova rozestavená v tisku: queria des → queriades (2 r), discurriesse des → discurriessedes (4 v); rozdělena sázená dohromady: deman-do → de mando (6 r), sea de → se a de (11 r), enuanguardia → en uanguardia (10 v), deformar → de formar (7 r).
- „y a | vn otra mas“ (7 r, dělení na konci řádku) → „avn“.
- Zkratka „Sarg. ma.“ (10 r) ponechána; jiné zkratky (tildy) rozepsány.

## Nečitelná a nejistá místa
- **009v, blok 5:** „otros, de[nečitelné] algunos dellos“ – inkoustová skvrna a značka čtenáře zakrývají 1–2 písmena (OCR „ddft“; snad „destos“, nebo jen „de“).
- 008v: „que **para** embaxadores“ – v tisku „pa a“ s poškozeným r (čtení jisté podle smyslu).
- 008v marginálie: „Iulio Cesar en Francia y **[Eluecia?]**“ (tisk „Elucçia“).
- 008r marginálie: „vuieron victorias“ – první písmeno poškozené („cuieron“) → [vuieron?] uvedeno v poznámce.
- 010r marginálie 3: „que se an de vsa los esquadrones“ (snad „vsar“); marginálie 4: „**[Donde?]** batalla esquadron de gran frente …“ (tisk „D.ade“).
- 011v marginálie (sloupec výpočtu): 13. číslo „2[1?]“.
- 7 r: „hallariansè“ – čárka nad e v tisku (ponecháno).
- 9 r: „arribá“ s čárkou (ponecháno); interpunkce za „suffra“ a „frente“ (10 r) nezřetelná.

## Tiskové chyby ponechané v `de` (k vysvětlení v poznámkách překladu)
„esta concedid“ (1 v), „pour Don Alonso“, „par manera“, „par la gracia“ (francismy), „se trayga el nuestro consejo“, „esta forme a el“ (2 v), „Toleda“, „bue mouido“, „seruico“, „he hecho que“ (3 r), „me digays,) aun“, „mando“ (3 v), „estoj“, „soyos vos“ (4 r), „pares de gran necessidad“ (4 v), „come en“ (5 r), „tertio“, „pauco“ (5 v), „declararlos las“, „tam noble“ (6 r), „vercer“ (6 v), „Gregos“ (7 r), „egaño“, „soldador“ (marg.), „thesferatos“ (marg.) (7 v), „innnmerables“, „innumerabiles“ (8 r), „Hernan Aluarez de Toledo“ (= Fernando), „rio Amasio“ (8 v), „acomedito“, „offreserse“ (10 r), „vsuria“, „hazeiz“ (10 v), „Tartalla“, „Sargento major“ (11 r), „viente“, „tos“, „peude“, „loz“, „cinquante“, „cincquenta“ (11 v).

## Výpočty (ověřeno)
- 10 v: √1600 = 40, √2500 = 50.
- 11 r (Tartaglia): 49² = 2401; 1600 × 2401 = 3 841 600; ÷ 1000 = 3841; řada 61 (61² = 3721 ≤ 3841 < 62²); 1600 ÷ 61 = 26 řad, zbývá 14 – vše souhlasí.
- 11 v: 1600 ÷ 21 = 76 zb. 4; √76 → 8 zb. 12; 56 v řadě × 24 řad = 1344; 12 × 21 + 4 = 256; 27 řad × 59 = 1593, zbývá 7 – souhlasí.

## Vady a zvláštnosti exempláře
- Bez chybějících či zdvojených listů; foliace 2–11 souhlasí s id stran, signatury A 2, B, B 2, B 3, C, C 2, C 3.
- Rukopisné zásahy čtenáře (nepřepsány): vlastnický přípis „Sum Bonauenturæ Vulcanij …“ na titulu (Bonaventura Vulcanius), „Debe ser Vargas“ u „Vergas“ (3 v), „ay“ pod „no ya para que“ (10 v), podtržení (1 v, 4 r, 9 r, 9 v), skvrna 9 r (text čitelný) a 9 v (viz výše).
- Razítka BNE (titul, 2 r) a razítko s monogramem na okraji (2 r, 11 r).
- Dřevořezy/vyobrazení: žádné ilustrace; jen orla titulu, ozdobné lišty (2 r, 3 r, 3 v) a ozdobné iniciály D, A, M (nevyřezávají se, zmíněny poznámkami).

## Osoby a místa (pro poznámky překladatele)
Roger Velpius (tiskař, Brusel), S. de Grimaldi, I. de Witte (sekretáři), Filip II., Juan Fernández de Herrera (komorní sekretář), licenciáti a doktoři Kastilské rady (Fuenmayor, Juan Tomás, Francisco de Villafañe, Francisco de Avedillo, Aguilera, Covarrubias), Fadrique Álvarez de Toledo (komtur Calatravy), Deventer, Sancho de Londoño, Alonso de Vargas („Vergas“), Cicero (Pro Murena), Livius, Vegetius, Alexandr Veliký a Dareios, Lucullus proti Tigranovi a Mithridatovi, Caesar, Hernán Cortés a Moctezuma, vévoda z Alby a Ludvík Nasavský (Jemgum na Emži 1568), Niccolò Tartaglia; Rýn, Frísko, Berberie.

## Návrhy pro glosář
Žádné nové – vyskytují se jen termíny ze seznamu v `kniha.yaml` (sargento mayor, maestre/maestro de campo, coronel, capitan general, capitan, alferez, sargento, cabo de esquadra, tercio, compañia, bandera, esquadron, hilera, frente, vanguardia/retaguardia, pica, arcabuzero, moxquetero, guardia, centinela). K úvaze: „quadro de terreno“ / „quadro de gente“ (čtverhranný šik podle plochy / podle počtu mužů), „esquadron prolongado“, „esquadron de gran frente“, „rayz quadra“.
