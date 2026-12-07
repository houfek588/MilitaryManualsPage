# Překlad – dávka D (058r–076v, sken 60–79)

38 stran `chybi_preklad` → `prelozeno`, `overeno_clovekem: false`. Přepis `de` je beze změny, zjevnou chybu proti
skenu jsem nenašel.
`python -I nastroje/over_strany.py knihy/vega-1569 058r … 076v --prisne` → 0 chyb, 6 varování.
`python -I nastroje/over_glosar_odkazy.py knihy/vega-1569` → 0 nefunkčních odkazů.

Varování „nepoměr délek CS/DE“ (061r, 063r, 066r, 066v, 067r, 069r) jsou v pořádku: krátké bloky s čísly, která
`de` píše slovy („quatrocientos y setenta y siete“) a `cs` číslicemi („477“).

## Obsah
- **058r–058v, konec kap. 46:** rozpouštění šiku před ubytováním. Kapitáni arkebuzírů vycházejí v pořadí, v jakém vstoupili, pak tercia s prapory. Každý prapor odvádí svou setninu do ubytování. Následuje „Konec druhé části.“
- **059r–070v, Část třetí, kap. 47:** přehled čtvercových šiků pikenýrů o 23 až 55 zástupech (529 až 3025 mužů). Ke každému je uveden počet arkebuzírů, kteří šik lemují po bocích a v týlu po třech nebo po pěti v zástupu. Závěr (070r–070v): malé odchylky od těchto počtů pořádek nenaruší. Nejvyšší šikovatel zaokrouhlí ke stavu nejbližšímu v přehledu.
- **070v–072v, kap. 50:** rozdělování královského proviantu a válečného materiálu. Postup jde od generálního proviantmistra přes vyhlášky k národům, terciím, setninám, desátnickým oddílům a družstvům (camaradas) až ke každému vojákovi. Důstojníci dostávají příplatky (ventajas).
- **072v–074r, doslov autora:** omluva za neuhlazený styl („naše řemeslo je šikovat pěchotu, ne psát perem“) a prosba o opravu případných omylů. Následuje „Konec.“
- **074v–076v:** obsah (Tabla) a tiráž (Medina del Campo, Francisco del Canto, 1569).

## Rozhodnutí
- **Marginálie kap. 47:** v `cs` jsou „[pik. 23]“, „[ark. po 3 – 207]“, „[ark. po 5 – 345]“. Vysvětluje je poznámka u prvního výskytu na 060v (n², 9n, 15n; rohy šiku se nepočítají). Značky zůstaly na stranách, kde jsou vytištěny (061r, 068r, 069v uvnitř odstavce), podle zadání.
- **Čísla rozdělená přes hranici stran** („seyscientos y veynte | y cinco“ apod., 061r/061v, 061v/062r, 065v/066r, 066r/066v, 066v/067r, 068r/068v, 068v/069r): v `cs` je celé číslo na straně, kde číslo končí, stejně jako slova rozdělená přes hranici. Na předchozí straně zůstal jen začátek věty („Bude-li šik o“).
- **hilera** = zástup, **costados y retaguardia** = „po bocích a v týlu“ (týl bez `{}` podle sjednocení u Salazara).
- **Tabla:** položky jsou přeloženy shodně s nadpisy v textu. Kde už je přeložily jiné dávky (kap. 13–27, 32–36, stav v době práce), převzal jsem jejich znění doslova. Kap. 1–12, 28–31 a 37–46 jsem přeložil věrně sám, protože jejich nadpisy v textu zatím přeloženy nebyly. **Po dokončení dávek A–C je třeba je sjednotit s nadpisy kapitol.** Kap. 46 a 47 sedí s nadpisy 057v a 059r, kap. 50 s nadpisem 070v. Číslo listu je v `cs` odkaz na skutečnou stranu nadpisu, např. „– [[011v|fol. 11]]“. Text odkazu odpovídá tisku, u kap. 50 tedy „[[070v|fol. 72]]“ s poznámkou.
- Obsah nemá u kap. 24 přesný údaj: nadpis stojí na 29 v, obsah uvádí „30“. Kapitola tam jen začíná dole na stránce, proto bez poznámky (odkaz vede na 029v).

## Chybné součty v kap. 47 (vysvětleno poznámkami, v `cs` ponechán tisk)
| strana | tisk | správně | výpočet |
|---|---|---|---|
| 061v | ar. 5 – 325 (25 zástupů) | 375 | 15 × 25 |
| 062r | 739 pikenýrů („setecientos y treynta y nueue“) | 729 | 27² |
| 062r | ar. 5 – 425 | 405 | 15 × 27 |
| 063r | chybí marginálie „pi. 31“ a slovo „piqueros“; 961 je správně | – | 31² |
| 063v | ar. 5 – 475 | 465 | 15 × 31 |
| 063v | ar. 3 – 295 | 297 | 9 × 33 |
| 064r | ar. 3 – 325 | 315 | 9 × 35 |
| 064v | text „trecientos“ (300), marginálie 333 správně | 333 | 9 × 37 |
| 066v | text 745 („setecientos y quarenra & cinco“), marginálie 645 správně | 645 | 15 × 43 |

Další poznámka (059v): ani u menších šiků neodpovídají počty přehledu přesně slibovanému poměru „třetina arkebuzírů, dvě třetiny pikenýrů“. U větších šiků podíl arkebuzírů klesá, protože lemují jen obvod šiku.

## Tiskové chyby a vady (poznámky na stránkách)
- Foliace: 069r má v tisku „71.“ a 071r „69.“ (prohozeno; ověřeno ve skenu 71 a 73).
- 063r „arcazuzeros“, 065r/065v zdvojené „por | por“, 066v „quarenra“, 069r „de de“, 070r „dexatia“, 074r „dafecto“.
- Bez poznámky (zjevné, smysl nemění): 062v „hilera..“, 069r „fuere“ (= fueren), 076r „Capitu, 40.“.
- Obsah: „preueuir“ (kap. 2), „Calpitulo..“ (4), „arcabubuzeros“ (7), „[a?]“ (9, v nadpisu „yr ha hazer“), „ne sean“ (14), „de de“ (19), „los los“ (44), „arcahuzeros“ (45), u kap. 50 list „72“ místo 70 v.
- Kapitoly 48 a 49 v tisku nejsou. Poznámka je u nadpisu kap. 50 (070v), odkaz na ni u obsahu (076v).
- 070r: odstavec s dřevořezovou iniciálou bez nadpisu je závěrem kap. 47 (poznámka).

## Sporná místa
- **070r–070v** „ni por esso dexatia de estar a proposito para seruir | y para que por ella se entienda lo mejor y se pueda aprouechar el sargento mayor, juntando el numero a lo mas cercano.“ → „…nepřestal být způsobilý ke službě; | a [vše je tu uvedeno] proto, aby se podle toho [výpočtu] lépe porozumělo a aby z něho mohl nejvyšší šikovatel těžit, když počet zaokrouhlí k nejbližšímu [číslu].“ Věta je v tisku eliptická a „ella“ se váže nejspíš k „la cuenta“. Doplněk v závorkách je výklad.
- **059v–060r** „siendo las compañias referidas a ellas“ → „odpovídají-li jí setniny“. Jde o setniny složené podle zmíněné třetiny (poměru arkebuzírů a pikenýrů). Smysl je nejistý.
- **061r** „verna bien ordenado conforme al esquadron“ → „přijdou dobře seřazeni, jak odpovídá šiku“.
- **Kap. 44 (obsah 076r/076v)** „Como se ha de tener vigilancia si se ha de romper si estan los soldados contentos, o no“ → „Jak je třeba dávat pozor, | má-li se udeřit [na nepřítele], zda jsou vojáci spokojeni, či nikoli.“ „romper“ = vrhnout se na nepřítele, svést bitvu (podle textu kap. 44 „auiendo de dar batalla“).
- **Kap. 12 (obsah)** „para que no vayan rescatando“ → „aby [vojáci] z nich nevymáhali výkupné“. Podle textu kap. 12 („rescatando las posadas“) jde o vymáhání výkupného za neubytování.
- **Terminologie jiných dávek (k rozhodnutí):** dávka s kap. 36 překládá „al juntar de las hileras“ jako „při spojování řad“. Podle kniha.yaml je hilera = zástup a fila = řada. Do obsahu (076r) jsem kvůli shodě převzal „řad“, ale nadpis i obsah by měly mít spíš „zástupů“. Kap. 13 má „bagajes“ = „soumaři a povozy na zavazadla“, já v obsahu u kap. 2, 5 a 40 používám „zavazadla“ (podle kniha.yaml). Sjednotit při revizi.

## Ověřeno ve skenu
Skeny 61 (Fin de la parte segunda, Parte tercera, kap. 47, iniciála Y), 64 (n = 25–27, 739, 325, 425), 65 (chybí „pi. 31“, „arcazuzeros“, „hilera..“), 71 (foliace „71.“ na 069r, „de de“), 72 (závěr kap. 47, iniciála E bez nadpisu, „dexatia“), 73 (kap. 50, foliace „69“ na 071r). Přepis souhlasí. Výřezy jsem nedělal, ve scratchpadu nezůstaly obrázky.

## Návrhy do glosáře (`glosar/jazyky/es.yaml`)
| id | cs | tvary (es) | kategorie | pozn |
|---|---|---|---|---|
| zastup | zástup | hilera, hileras | šik | řada mužů za sebou do hloubky šiku (× fila = řada vedle sebe); kniha.yaml ho uvádí, glosář ne |
| tercio | tercio | tercio, tercios | útvary | španělský pěší pluk pod mistrem ležení (u Vegy i „třetina“ vojska při šikování) |
| proviant | proviant | bastimentos, bastimentos reales, mantenimientos | zásobování | kniha.yaml ho má, glosář ne; „reales“ = na královský účet |
| generalni-proviantmistr | generální proviantmistr | proueedor general | úřady | královský úředník pro zásobování vojska |
| druzstvo | družstvo (kamarádstvo) | camarada, camaradas | útvary | vojáci sdílející kvartýr a společné hospodaření, nejmenší jednotka pro dělení proviantu |
| desatnicky-oddil | desátnický oddíl | esquadra, esquadras | útvary | oddíl pod desátníkem (cabo de esquadra), asi 25 mužů |
| vyhlaska | vyhláška | vando, vando general | služba | veřejné provolání v ležení |
| priplatek | příplatek (k žoldu) | ventaja, ventajas | žold | přídavek důstojníkům a zasloužilým vojákům |
| desatnik (doplnit tvar) | desátník | cabos de esquadras | hodnosti | tvar z 071v, v glosáři je jen „cabos de esquadra“ |
| arkebuzir (doplnit tvar) | arkebuzíři | arcabuzeria | zbraně | hromadné „arcabuzeria“ (058r, obsah kap. 37) |

## Osoby a místa (rejstřík)
- Francisco del Canto, tiskař v Medině del Campo (tiráž, 076v).
- Medina del Campo („muy noble villa“), 076v.
- Němci („tudescos“), obsah kap. 26 (075v).
