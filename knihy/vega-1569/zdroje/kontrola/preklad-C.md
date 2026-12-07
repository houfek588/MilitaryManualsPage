# Překlad – dávka C (fol. 39 r – 57 v, sken 41–60)

38 stran `039r` … `057v`, stav `chybi_preklad` → `prelozeno`, `overeno_clovekem: false`. Přepis `de` ponechán beze změny
(namátkou ověřen proti skenu 54 a 59 – souhlasí). Strany 038v a 058r jen čteny (058r už přeložila dávka D; konec 057v
„jakým“ navazuje na její „do něho vstoupili“).
`python -I nastroje/over_strany.py knihy/vega-1569 039r … 057v --prisne` → 38 stran, 0 chyb, 0 varování;
`python -I nastroje/over_glosar_odkazy.py knihy/vega-1569` → 0 nefunkčních odkazů.

## Obsah
- **Kap. 31 (039r–039v)** – šikování tercia, má-li pikenýry v půlzbroji i holé píky: vpředu půlzbroje setnin předvoje
  a hlavního voje, uprostřed holé píky všech setnin, vzadu půlzbroje zadního voje.
- **Kap. 32 (040r–040v)** – denní střídání předvoje, hlavního a zadního voje mezi tercii i setninami.
- **Kap. 33 (041r–042r)** – pochod pěchoty po terciích není nebezpečný: nepřítel v šiku ji nedostihne včas, a spěchá-li, přijde v nepořádku.
- **Kap. 34 (042r–042v)** – prapory v první třetině pikenýrů (při 45 mužích v řadě v 15. řadě), všechny v jedné řadě.
- **Kap. 35 (042v–045v)** – každé tercio třikrát hlubší než široké; tercio předvoje se zastaví, tercio hlavního a zadního voje
  přitáhnou podél jeho boků; kapitáni a šikovatelé hlídají, aby před řadu praporů prošel správný počet řad.
- **Kap. 36 (045v–046r)** – přebývající vojáci se doplní do řad dřív, než se šik obloží arkebuzíry.
- **Kap. 37 (046v–047v)** – arkebuzíři vyjdou z pikenýrů, obejdou šik od čela levého boku přes týl k čelu pravého boku.
- **Kap. 38 (048r–048v)** – nejsou-li arkebuzíři v týlu potřeba, prohloubí se boky z 5 na 7, nebo se volní arkebuzíři použijí jinak (průzkum, záloha).
- **Kap. 39 (048v–049v)** – prapory mistrů ležení na pravém a levém kraji, střídání den po dni.
- **Kap. 40 (049v–050v)** – zavazadla (trén) na pochodu podle toho, odkud hrozí nepřítel, se setninou arkebuzírů jako stráží.
- **Kap. 41 (050v–052v)** – zvětšení šiku: zúžení řad, dvě kohorty (podél boku a napříč týlem) po třetině, resp. pětině šířky řady.
- **Kap. 42 (052v–053v)** – čtverhranný šik může obrátit čelo na kteroukoli stranu bez otáčení, stačí přenést prapory.
- **Kap. 43 (054r–054v)** – proti přesile stejně široké čelo jako nepřítel; síla je v prvních 5–6 řadách.
- **Kap. 44 (055r–056r)** – zjistit náladu vojska před bitvou; bitvě se vyhnout, nebo vojáky povzbudit (žold, příklady).
- **Kap. 45 (056r–057r)** – šarvátka arkebuzírů: rukávy (mangas) z boků šiku se střídají ve střelbě.
- **Kap. 46 (057v →)** – rozpuštění šiku k ubytování (pokračuje na 058r).

## Terminologická rozhodnutí
- **hilera = řada** (muži vedle sebe), ne „zástup“, jak uvádí `kniha.yaml`. Doklady: „si fueren por hilera quarenta y cinco,
  yran las vanderas a las quinze hileras“ (042r–v; šíře 45, prapory v 15. řadě), „las vanderas en vna hilera“, „tantos soldados
  por hilera … que no los puedan ceñir por la frente“ a „la ventura y fuerça en las primeras cinco o seys hileras“ (054r–v).
  Vysvětleno poznámkou na 042r. **Dávka B dělá totéž (poznámka „Proto řada, ne zástup“), dávka D (kap. 47) překládá hilera
  jako „zástup“ – nutné sjednotit** (v čtverci kap. 47 je to číselně jedno, ale „arkebuzíři po pěti v zástupu“ vs. „v řadě“).
  `{hilera}` nepoužito (není v glosáři).
- **tercio** = „tercio“ (neutrum: tercia, terciu, v terciích, tercií), bez `{}` (není v glosáři). V kap. 29–38 třetina šiku
  (předvoj / hlavní voj / zadní voj) – poznámka na 039r; v kap. 39 útvar mistra ležení – poznámka na 049r; „el primer tercio
  de la piqueria“ (042r) = „první třetina pikenýrů“.
- **retaguardia** jako zadní strana jednoho šiku = „týl“ bez `{}` (podle Salazara); jako zadní voj (část pochodu) = „zadní voj {retaguardia}“.
- **batalla** = hlavní voj (bez `{}`); **picas secas** = holé píky (bez `{}`, poznámka 039r); **coseletes** = pikenýři v půlzbroji / půlzbroje.
- **manga** = „rukáv“ (poznámka 056v); **calar** = sklopit píky (poznámka 054v); **bagajes** = zavazadla (poznámka 050r);
  **cohortes** = kohorty `{cohortes}` (poznámka 045v, že nejde o římskou kohortu).
- „sargentos mayores“ (044v, 055v) bez `{}` – tvar v glosáři chybí.

## Sporná místa
- **039r** „todos los coseletes de la compañia o compañias, de vanguardia en vanguardia“ → „všechny půlzbroje setniny nebo setnin
  předvoje napřed v předvoji“ – doslova „od předvoje k předvoji“, smysl nejistý (poznámka).
- **043r** „ha de ser ordenado cada vno por si … repartiendole antes que se junten por tercios“ → „… a ještě než se [jeho části] spojí,
  rozdělí se po terciích“ – výklad, že i samostatný šik se staví ze tří částí (poznámka).
- **047v** „entrara el arcabuzeria, frente a frente del esquadron por el costado siniestro“ → „vejdou arkebuzíři od čela šiku na levý bok“
  – „frente a frente“ nejasné (poznámka).
- **048r** „si eran ordenados a cinco meterlos a siete“ – přesně by vycházelo 7½ (poznámka, Vega zaokrouhluje).
- **051v–052r** zvětšení šiku kohortami: pravidlo je jen přibližné (třetina řady dá asi 7/9 přírůstku místo celého, pětina asi 11/25
  ≈ polovinu) – ověřeno výpočtem, poznámka na 052r. „meteran por hilera la quinta parte de las que en el esquadron huuiere“ →
  „dají do řady pětinu toho počtu, kolik [mužů v řadě] má šik“.
- **055v** „Y no estando para ello se deue escusar, siendo en su mano para aquel punto que estaua señalado“ → „Nejsou-li [vojáci]
  k bitvě naladěni, má se jí v ten okamžik, který byl určen, vyhnout, je-li to v jejich moci“.
- **057r** „saldra la segunda … y luego la tercera“ – třetí rukáv, ač Vega mluví jen o dvou bocích (poznámka).
- Nadpis kap. 36 (045v) končí v tisku čárkou, nadpisy kap. 38 a 46 bez tečky, kap. 45 končí bez tečky – v `cs` jednotně s tečkou.

## Tiskové chyby (v `de` ponechány, vysvětleny poznámkou)
039r comñias; 043r hezer; 045r hierro (= yerro); 052r socorrro; 052v esqurdron, vuiere; 042v al quento; 056v/057r ha (= a);
057r manternan (= mantendran).

## Ověřeno ve skenu
Sken 54 (051v–052r: kohorty, „quinta parte“, „socorrro“) a sken 59 (056v–057r: manga, „la tercera“, „mãternan“, konec bez tečky) – přepis souhlasí.
Vady skenu žádné (foliace a signatury souvislé, viz prepis-C.md).

## Návrhy do glosáře (glosar/jazyky/es.yaml nebo knihy/vega-1569/glosar.yaml)
- `rada` (řada): přidat tvary **hilera, hileras** (pro Vegu; u jiných španělských autorů může hilera znamenat zástup – proto spíš
  do knižního glosáře vega-1569) a opravit `kniha.yaml` → `poznamky_k_prekladu` „hilera = zástup“.
- `nejvyssi-sikovatel`: přidat tvar **sargentos mayores**.
- nové heslo `rukav`: cs „rukáv“, es *manga, mangas*, kategorie jednotky, pozn „oddíl arkebuzírů vysílaný z boku šiku pikenýrů ke střelbě a šarvátce“.
- nové heslo `tercio`: cs „tercio“, es *tercio, tercios*, kategorie jednotky, pozn „španělský pěší pluk pod mistrem ležení; u Vegy též třetina šiku (předvoj, hlavní voj, zadní voj)“.
- nové heslo `hole-piky`: cs „holé píky“, es *picas secas*, kategorie jednotky / zbraně, pozn „pikenýři bez půlzbroje, stojí uvnitř šiku“.
- nové heslo `sarvatka`: cs „šarvátka“, es *escaramuza, escaramuzas*, kategorie boj.
- `kohorta`: doplnit pozn o novověkém užití (Vega: oddíl, který se připojuje k šiku).
- `zavazadla` / `tren`: tvary *bagaje, bagajes*; `hlavni-voj`: *batalla* (jen ve smyslu části pochodu – možná raději bez odkazu).

## Osoby a místa
V dávce žádné.
