# Přepis – dávka D (34 r – 44 v)

Režim: přepis ze skenu (`sken-0078` – `sken-0089`), OCR BNE jen pomocně. Všechny strany jsou převedeny ze stavu
`chybi_original` na `chybi_preklad`, `overeno_clovekem: false`, pole `cs` zůstává nevyplněné. Výsledek
`over_strany.py … --prisne`: 22 stran, 0 chyb, 0 varování.

## Přehled stran
| strana | sken | obsah | bloky |
|---|---|---|---|
| 034r | 78 R | ubytování v kostelích, svatokrádež, násilí na ženách, zabíjení bezbranných, zpověď | 4 |
| 034v | 79 L | přestup do jiné setniny, noc mimo ležení, hra o zbraně a o šaty | 5 |
| 035r | 79 R | zbraně u přehlídky, příplatky arkebuzírů, úcta k úředníkům žoldu, cizí plaça, napadení důstojníka | 7 (1. pokr.) |
| 035v | 80 L | rvačky s důstojníky, poslušnost vůči vyšším, soudní úředníci, tuláci bez žoldu, kříže a červené pásky | 6 |
| 036r | 80 R | špehové, motiny (zápis jmen, plakáty), srocení, buřičské plakáty, ochrana proviantu | 5 (1. pokr.) |
| 036v | 81 L | mlýny a vesnice, tržiště, hra s jinými národy, hygiena ležení, mršiny | 6 (1. pokr.) |
| 037r | 81 R | stany mimo ležení, staré spory, výzvy na souboj, quadrillas, tasení zbraně důstojníkem | 8 (1. pokr.) |
| 037v | 82 L | rozdělování rvačky, prapory na stráži, hlídka (centinela), poplach | 6 (1. pokr.) |
| 038r | 82 R | falešný poplach, svolání bubnem, opuštění řady, zbraně v šiku, zavazadla, rozkazy | 4 |
| 038v | 83 L | výzvědy, souboj, šarvátka, kapitulovaná místa, výpady (correrias), saco mano, křik v šiku | 8 |
| 039r | 83 R | ticho v šiku; Homér latinsky (5 veršů) a španělsky (začátek 10 veršů) | 4 (1. pokr.) |
| 039v | 84 L | konec španělských veršů; Homér o křiku Trójanů (4 + 6 veršů); zákaz křiku v boji; Karel V. | 6 (1. verse pokr.) |
| 040r | 84 R | Homér o jeřábech (6 lat. veršů), začátek 9 šp. veršů | 4 (1. pokr.) |
| 040v | 85 L | konec veršů; hněv na nepřítele; zákaz drancování padlých; kořist na hromadu | 4 (1. verse pokr.) |
| 041r | 85 R | závěr řádu: kázeň nemá stát jen na strachu (Sallustius), trestat a odměňovat | 2 (1. pokr.) |
| 041v | 86 L | povyšování podle zásluh (praporečník, šikovatel, desátník), příplatky | 1 (pokr.) |
| 042r | 86 R | závist u dvora, dřívější praxe povyšování, zbožnost současných vojáků | 3 |
| 042v | 87 L | Scipio u Numantie, Metellus, Marius; vlastnosti Španělů | 3 (1. pokr.) |
| 043r | 87 R | snadnost reformy, sláva vévody, Lakedaimoňané a Římané, Cato | 1 (pokr.) |
| 043v | 88 L | Cato, autoři o vojenství (Frontinus, Vegetius, Aelianus, Valturius), „Inchiridion“; mandát z 11. ledna | 2 (1. pokr.) |
| 044r | 88 R | závěr, datum „En Liera a ocho de Auril, 1568. años.“, podpis | 6 (1. pokr.) |
| 044v | 89 L | tiskařská značka Rogera Velpia | obrazek |

Kontrola návaznosti: 033v končí úplným odstavcem („… so pena de ser priuado del officio.“, kustoda „Que“), proto
34 r začíná bez `pokracovani`. Každá strana navazuje na kustodu předchozí. Žádný list nechybí ani není zdvojený.
Slova rozdělená přes hranici stran jsem dal celá na následující stranu: „perdi-|ere“ (34 v/35 r: kustoda „perdi-“,
na 34 v končí „la palabra“), „tiem-|pos“ (39 v/40 r), „contem-|placiones“ (41 r/41 v), „Illustris-|sima“
(43 v/44 r).

## Struktura a rozhodnutí
- **Odstavce:** Tisk odsazuje začátky odstavců. Několik nařízení „Que …“ je ale v tisku sázeno uvnitř jednoho
  odstavce (34 r, 36 r, 38 r). Ty nechávám v jednom bloku podle sazby.
- **Odstavce bez odsazení:** Řádek začínající na levém okraji po krátkém řádku s tečkou beru jako nový odstavec.
  Týká se to „De mas que la ropa …“ (34 v), „Pues como Carlo quinto …“ (39 v) a na 42 r „Y la inuidia …“ a „Por lo
  qual …“. Na 42 r je takových odstavců bez odsazení více, proto jsem ve stejném duchu rozdělil i 34 v a 39 v.
- **Verše** (39 r – 40 v): latinské citáty z Homéra (latinský překlad Iliady: 5 + 4 + 6 veršů) a jejich španělské
  převody (10 + 6 + 9 veršů) jsou bloky `verse`, každá verze zvlášť. Desetiverší přechází z 39 r (6 veršů) na
  39 v (4 verše) a deveteroverší ze 40 r (4 verše) na 40 v (5 veršů). Pokračující blok na další straně má
  `pokracovani: true`.
- **Podpis na 44 r:** Je rozdělen na tři odstavce podle řádků tisku: „D. V. Excellencia Illustrissima“,
  „B. L. manos, su seruidor y hechura“, „Don Sancho de Londoño.“. „D.“ a „B. L.“ jsem nerozepisoval
  (= „De“, „Besa las manos“).
- **Excellencia / Excellentia (k sjednocení):** Zkratky „V. Exc^tia Ill^ma“ / „V. Ex^tia Ill^ma“ (43 r 2×,
  podpis 44 r) jsem podle zadání rozepsal jako „V. Excellencia Illustrissima“, stejně jako dávka A.
  Na 43 v a 44 r ale tisk píše slovo celé jako **„Excellentia“** (s *t*). Tam ho přepisuji tak, jak je v tisku.
  Zadání tvrdí, že tisk na 44 r píše „Excellencia“, což nesedí. Také horní index „tia“ zkratky ukazuje na
  -tia. Doporučuji správci rozhodnout, zda zkratky rozepisovat jako „Excellentia“ (v celé knize).
- **Antikva:** Strany 43 v a 44 r jsou sázeny antikvou, ne kurzívou jako zbytek textu. Na přepis to nemá vliv.
- **Slova rozdělená mezerou** jsem spojil: „es tendiesse“ → „estendiesse“ (36 v), „de safie“ → „desafie“
  (37 r), „con lo ores“ → „con loores“ (42 r), „de ramar“ → „deramar“ (41 v), „in vierno“ → „invierno“ (40 r;
  *v* ponecháno podle tisku). Slova slitá v tisku jsem rozdělil: „Contornarse“ → „Con tornarse“, „aun monton“
  → „a un monton“, „auer“ → „a uer“, „esforçado“ → „es forçado“, „empriſion“ → „em prision“ (34 r, *m*
  ponecháno).
- „alavando“ (39 r, *v* na začátku řádku po zalomení „a la-|vando“) vs. „alabando“ (40 r) – podle tisku.

## Opravy proti OCR (výběr)
OCR BNE je slabé: dlouhé ſ čte jako f/l/í, tildy vynechává, slévá obě strany dvoustrany. Všechno jsem četl ze
skenu. Tildy jsem rozepsal (cõ, quãdo, tiẽpo, cõpañia, deuẽ, sargẽtos, vergũçosamẽte → vergunçosamente,
qñ → quando, Cap^es → Capitanes, Mag^d → Magestad).

Kde OCR selhalo nejvíc:
- „ningü íblda, do“ → „ningun soldado“;
- „po rajalto“ → „por asalto“;
- „aía volütad“ → „a la voluntad“;
- „exerí^^citOjO“ → „exercito, o“;
- „fuCapkanviftay cófirma» daporelmacftredecampo“ → „su Capitan vista y confirmada por el maestre de campo“;
- „deftierré délas“ → „destierren de las“.

## Nejistá čtení a pravděpodobné tiskové chyby (ponechány v `de`)
- 34 r „por **tempo** preciso“: v tisku „tẽpo“ (tilda bez *i*). Rozepsáno doslova, nejspíš tisková chyba za „tiempo“.
- 34 r „mate muger **nino** viejo“: na skenu nevidím tildu, ponecháno „nino“ (= niño).
- 34 r „porque **y si** por su amonestacion“: podle tisku.
- 34 v „sin licencia … **mu de** compañia“: v tisku „mu de“, nejspíš chyba za „mude de compañia“.
- 35 r „al que passare, y“: interpunkce za „passare“ je poškozená (čárka nebo dvojtečka), přepsáno jako čárka.
- 36 r „**incuria** en la misma pena“ („incu-|ria“): nejspíš chyba za „incurra“ nebo „incurria“.
- 37 r „la corruption del ayre no **done** mas que los enemigos“: v tisku „do ne“, smysl asi „dañe“.
- 37 r „en el exercito o **presicio**“: tak čtu sken, nejspíš chyba za „presidio“.
- 37 v „Que ningun soldado **dexo** la centinela“: v tisku „dexo“, čtenář ho rukou opravil, smysl „dexe“.
- 37 v „echaren **dos mano** a las espadas“, „cosas **incusables**“ (čtenář připsal „es“), „la arma sea **falso**“:
  podle tisku.
- 38 r „en scrito“ (2×, také 34 v) a „requisiere“, 37 r „requiziere“: podle tisku.
- 40 r „creeron“ (= creerian), „cabeças“: podle tisku.
- 40 v „deudos amigos, **haziendo** y por sus honrras“: v tisku „haziendo“, čtenář přepsal na „haziendas“, což
  dává lepší smysl.
- 41 v „merezca la ginetta la vandera“: podle tisku.
- 42 r „los **Reges**“: čtenář připsal „y“ (= Reyes). Dále „esperanca“ bez cedilly, „formidolosà“ s akcentem
  a „y no solo **lo** acuden“ (smysl asi „no acuden“), vše podle tisku.
- 42 v „gouernando **[Albino?]**“: písmena jsou slitá (čte se i „Altuino“). Smysl: Aulus Postumius Albinus, jehož
  vojsko v Africe převzal Metellus.
- 43 r „se **anadirian**“ (bez tildy?), „las generales“, „Degnando se“, „offresceran“ (čtenář vepsal *i*),
  „difficillissima“: podle tisku.
- 43 v „é yo dexado … algunas e toccado“: první *e* s akcentem, ponecháno.
- 44 r „encaminelo [skvrna] Dios“: tmavá skvrna, text není zakrytý.

Místa `[nečitelné]`: žádná.

## Rukopisné přípisky exempláře BNE (nepřepsány)
Na okrajích je čtenářovo číslování nařízení (10–72) a hesla (alojar, confesion, espia …). V textu jsou
podtržení a závorky. Čtenář také opravoval do textu: „so“ před „pena“ (37 v), „es“ u „incusables“ (37 v),
křížek u „dexare“ (37 v), „as“ u „haziendo“ (40 v), „en“ u „cresce el animo“ (40 v), „y“ u „Reges“ (42 r) a *i*
v „offresceran“ (43 r). Na horním okraji 42 v je latinský přípisek („… disciplina militaris inter Hispanos“).
Text tisku nikde není zakrytý.

## Vyobrazení
- **44 v – tiskařská značka Rogera Velpia** (`obrazky/obrazec-0089.jpg`, 370 × 450 px, JPEG kvalita 85, výřez
  z levé poloviny `sken-0089.jpg` bez razítka BN a bez zvětšení). Na značce je dvouhlavý orel se svatozářemi
  a s ukřižovaným Kristem na hrudi v oválu s opisem „+ SVB VMBRA. ALARVM. TVARVM. PROTEGE NOS.“ („Ve stínu
  svých křídel nás ochraňuj“, Ž 17,8). Ovál je v kartuši s andílky, vázou, ženskými hlavami a maskou. Opis
  jsem dal do `de` bloku `obrazek`, český `popis` je doplněn.
- Na 44 r prosvítá značka z rubu, není to vyobrazení této strany.
- Pravá polovina skenu 89 je zadní přídeštěk s čárovým kódem BN, nepatří k žádné straně.

## Pro překladatele: osoby a místa
- Homér (Ilias v latinském překladu): 39 r – 40 r.
- Karel V. („Carlo quinto Emperador“): 39 v.
- Sallustius: 41 r.
- Scipio Africanus a Numantie, Metellus v Africe ([Albino?]), Gaius Marius, „Legiones Silanas“ (porážka
  M. Iunia Silana od Kimbrů), Kimbrové, Teutoni, Galie: 42 v.
- Lakedaimoňané a Římané, Cato starší: 43 r.
- Frontinus („Frontinio“), Vegetius, Aelianus („Eliano“), Roberto Valturio, „Inchiridion“ (= enchiridion): 43 v.
- Lier („Liera“), 8. dubna 1568; mandát vévody z 11. ledna („los onze de Henero passado“): 43 v – 44 r.
