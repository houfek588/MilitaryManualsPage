# Revize – dávka C (fol. 39 r – 57 v, sken 41–60)

38 stran `039r` … `057v` → `stav: zkontrolovano`, `overeno_clovekem: false` (žádná strana neměla `true`).
Strany 038v a 058r jen čteny (navazují: 038v „de vanguardia en vanguardia“ na 038r přeloženo stejně jako zde; 057v „jakým“ → 058r „do něho vstoupili“).
`python -I nastroje/over_strany.py knihy/vega-1569 039r … 057v --prisne` → 38 stran, 0 chyb, 0 varování;
`python -I nastroje/over_glosar_odkazy.py knihy/vega-1569` → 546 odkazů, 0 nefunkčních.

## Přepis (`de`)
Všech 20 skenů (41–60) prohlédnuto celé, přepis porovnán řádek po řádku: **bez opravy**. Souhlasí i slova rozdělená přes hranici stran
(van-|deras 042r/v, in-|fanteria 043r/v, co-|stado 043v/044r, ca-|pitanes 044r/v, co-|mo 044v/045r, oficia-|les 045r/v,
tu-|uiere 046v/047r, for-|mado 041v/042r, or-|denados 051v/052r, acometi-|do 053r/v, cier-|ta 055v/056r, en-|traron 057v/058r –
vždy celé na straně, kde končí). Tiskové chyby (comñias, hezer, hierro, socorrro, esqurdron, vuiere, al quento, ha = a, manternan)
ponechány s poznámkami. Žádná nejistá čtení, marginálie ani vyobrazení.

## Opravy podle stran
| Strana | Změna |
|---|---|
| 039r | sporné „de vanguardia en vanguardia“ rozhodnuto: „půlzbroje setnin předvoje … v čele“ (dříve „napřed v předvoji“), poznámka přepsána souhlasně s 038r; `{tercio}`; poznámka o terciu zkrácena |
| 040r–041v | `{tercios}`/`{tercio}`, `{infanteria}` v nadpisu kap. 33; 041v „musí [jeho lidé] přijít“ |
| 042r, 042v | `{hilera}`, `{hileras}`, `{tercios}`; „primer tercio de la piqueria“ zůstává „první třetina pikenýrů“ bez odkazu (jiný význam) |
| 043r | věta „repartiendole antes que se junten por tercios“ uhlazena („přitom se ještě před spojením rozdělí po terciích“), „chtějí“ → „mají“; `{tercio}` |
| 043v–046r | `{arcabuzeria}`, `{tercio(s)}`, `{hilera(s)}`, `{sargentos mayores}` (044v), `{soldados}` (046r) |
| 046v–047v | `{tercios}`, `{arcabuzeria}`, `{hilera}`, `{frente}`; 047v poznámka k „frente a frente“ zpřesněna (arkebuzíři nastoupí u předního konce levého boku, obejdou týl, končí u předního konce pravého boku) |
| 048r | kap. 38: „lze upravit jejich počet“ → „lze to vyřešit počtem: byli-li [na bocích] sešikováni po pěti, dají se po sedmi“; poznámka (7½, rohy nepočítaje, Vega zaokrouhluje dolů) ověřena a zpřesněna |
| 048v | nadpis kap. 39 `{vanderas}`, `{maestres de campo}` |
| 049r | **věcná oprava:** „que ouiere en el tercio“ a „vna sola“ se vztahují k praporům (vanderas), ne k mistrům ležení: „Prapory mistrů ležení, které budou v terciu…“, „Je-li jen jeden [prapor] v jediném terciu“; `{tercio}` |
| 049v–050v | `{bagajes}` (nadpis kap. 40 a 050r), `{guarda}`, `{tercios}`; „která je drží ve stráži“ → „jako stráží“; poznámka k bagajes podle zadání (soumaři a povozy od obcí) |
| 051r | `{hileras}`, `{tercio}`; „udělat jedno [těleso]“ → „tvořit jeden [šik]“ |
| 051v | `{arcabuzeria}`, `{hilera}`; **nová poznámka** k „el qual ha de tener mas hileras que el primero“ (kohorta v týlu přichází bokem: 4N/3 řad místo N, tj. o N/3 víc) |
| 052r | **věcná oprava:** „la quinta parte de las que en el esquadron huuiere“ – *las* = hileras: „dají do řady [tolik mužů, kolik činí] pětina řad v šiku“ (dříve „pětina mužů v řadě“; u čtverce číselně totéž); poznámka k výpočtu přepsána (viz níže) |
| 053v, 054r, 054v | `{hileras}`, `{hilera}`; 054r odstraněn domyšlený podmět „[nejvyšší šikovatel]“ – „má se do řady sešikovat tolik vojáků, kolik jich [do řady] může postavit nepřítel“ |
| 055r, 055v | `{general}`, `{sargentos mayores}`; 055v „má se jí vyhnout v době, která [pro ni] byla určena, je-li to v jejich moci“ |
| 056r–057r | `{escaramuza}` (nadpis kap. 45), `{arcabuzeria}`, `{manga}` (056v, 057r); poznámky k manga a „la tercera“ zkráceny a zpřesněny |
| 039v, 052v, 053r, 057v | bez věcných změn (jen stav) |

`{retaguardia}` / `{vanguardia}` záměrně **bez odkazu** tam, kde jde o týl / čelo jednoho šiku (043v, 045r–v, 047v, 048r, 051v, 052v–053v), podle Salazara;
`{hilera}` u „primer tercio“ ani `{tercio}` ve smyslu „třetina hloubky“ (042r) nepoužity.

## Výpočty
- **Kap. 38 (048r):** arkebuzíři po 5 na obou bocích a v týlu; bez týlu 3 × 5 = 15 rozděleno na 2 boky = 7½ hloubky (u čtverce, rohy nepočítaje). Vega uvádí 7 – zaokrouhluje dolů, několik arkebuzírů zbude. Poznámka souhlasí.
- **Kap. 41 (051v–052r):** šik N × N. Posila N² (zdvojnásobení): Vega kohorty šířky N/3 (bok N × N/3, týl N/3 × 4N/3) = 7/9 N² → zbude 2/9 N²; přesně by strana měla vzrůst o 41 % (√2), Vega přidává 33 %. Posila N²/2: kohorty šířky N/5 = 11/25 N² místo 12,5/25 N² → zbude 3/50 N²; přesně +22 %, Vega +20 %. Příklad 45 × 45 = 2025: kohorty po 15 pojmou 675 + 900 = 1575 (zbude 450); po 9 pojmou 405 + 486 = 891 z 1012 (zbude asi 121). Vše v poznámce na 052r.

## Sporná místa (k rozhodnutí člověkem)
- **039r** „todos los coseletes de la compañia o compañias, de vanguardia en vanguardia“ → „všechny půlzbroje setniny nebo setnin předvoje v čele“. Čtení „[ty] předvoje v předvoji (= na čele)“ odpovídá dalšímu výčtu odpředu dozadu i stejnému obratu na 038r; považuji za rozhodnuté.
- **047v** „entrara el arcabuzeria, frente a frente del esquadron por el costado siniestro … hasta la vanguardia del costado diestro“ → „vejdou arkebuzíři od čela šiku na levý bok … až k čelu pravého boku“. *Frente a frente* čtu jako „v úrovni čela“ (začátek u předního rohu levého boku). Pravděpodobné, ne jisté.
- **051v** „el qual ha de tener mas hileras que el primero en la conformidad que el numero de ha quantos por hilera estauan ordenados“ – můj výklad (kohorta v týlu postupuje bokem, proto má víc řad) je v poznámce označen „patrně“.
- **055v** „Y no estando para ello se deue escusar, siendo en su mano para aquel punto que estaua señalado“ → „Nejsou-li [vojáci] k bitvě naladěni, má se jí vyhnout v době, která [pro ni] byla určena, je-li to v jejich moci“. Možné i „je-li to v jejich moci až do chvíle, která byla určena“.
- **057r** „saldra la segunda a hazer lo mesmo: y luego la tercera“ → „vyjde druhý … a potom třetí [rukáv]“. Vega popisuje jen dva rukávy (dva boky); spíš jde o třetí výpad v pořadí (zase první rukáv), možná o další oddíl. Ponecháno doslova s poznámkou.

## Návrhy do glosáře
- `lezeni` (ležení / ubytování): přidat tvary **aloxamiento, aloxar** (057v; tisk píše x, normalizace build `x` na `j` nepřevádí, proto teď bez odkazu).
- `pikenyr`: přidat tvar **piqueria** (hromadně „pikenýři“; 042r, 046v, 047r – teď bez odkazu).
- nové heslo `hlavni-voj`: cs „hlavní voj“, es *batalla*, kategorie útvary/šik, pozn „prostřední ze tří částí pochodu a šiku (vanguardia – batalla – retaguardia)“ – zatím v celé dávce bez odkazu.
- nové heslo `bok` (šiku): cs „bok“, es *costado, costados*, kategorie šik.
- `jizda`: přidat es tvar *caualleria* (048v).
- nové heslo `zaloha` (léčka): cs „záloha“, es *emboscada*, kategorie boj (048v).
- `calar las picas` = sklopit píky – zatím poznámka na 054v; případně heslo „sklopit píky“.
- `zadni-voj` / `predvoj`: zvážit `bez_odkazu` nebo samostatné heslo „týl“ / „čelo“ pro význam strany šiku (Vega užívá vanguardia/retaguardia v obou smyslech).

## Osoby a místa
V dávce žádné.
