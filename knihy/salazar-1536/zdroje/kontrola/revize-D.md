# Revize – dávka D (fol. 32 r – 42 v, sken 69–90)

Revidováno všech 22 stran (`032r` … `042v`), všechny mají `stav: zkontrolovano`, `overeno_clovekem: false`.
Přepis `de` porovnán se skenem BSB po třetinách (1400 px) na všech textových stranách; obrazce na 039v/040r
prohlédnuty celé i ve výřezu. `over_strany.py --prisne`: 0 chyb, 2 varování (velikost `obrazec-84.jpg` 732 kB a
`obrazec-85.jpg` 665 kB – ponecháno kvůli čitelnosti drobných značek; případně jen pro tyto dva soubory spustit
optimalizaci). `over_glosar_odkazy.py`: 0 nefunkčních odkazů. Strany 031v a 043r jen čteny – navazují správně
(031v končí „Epaminonda que“, 043r začíná „enemigo“).

## Plošné úpravy (všechny strany)
- **Mluvčí** v `de` převedeni na „(El duque.)“ / „(Gran capitan.)“ (21 promluv na 032v, 033v, 034r, 034v, 035r, 036r,
  036v, 040v); `cs` „Vévoda:“ / „Velký kapitán:“ beze změny.
- **Hodnosti podle ZADANI_REVIZE:** „nejvyšší kapitán“ → **generální kapitán** {capitan general} (035r, 035v, 036r, 039r,
  041r, 042v; 034v); „polní mistr“ → **mistr ležení** {Maestro del campo}; „vrchní šikovatel“ → **nejvyšší šikovatel**
  {sargento general} (036r); „velitel bataillonu“ (cabo de batalla) → **velitel oddílu** {cabo(s) de batalla}
  (034v, 035r, 036r, 038v).
- **Zbroj/zbraně:** coseletes „korzety“ → **půlzbroje** (032r); rodelas „kulaté štíty“ → **okrouhlé štíty** (033r, 034v,
  038r); „5 řad píkami“ → „5 řad pík“ (033v, 034v, 038r); doplněny odkazy {gente darmas}, {coseletes}, {cuernos},
  {caua}, {dardos}, {estradiotes}, {estandartes}, {trompetas}, {pifaros}, {atambores}, {cabo de diez}, {capitania},
  {valladares}, {infanteria}.
- retaguarda ve smyslu týlu jednoho šiku → „týl“ bez `{}` (041v); v smyslu voje ponecháno „zadní voj“ (033v opraveno
  z „vzadu“ na „v zadním voji“).
- carruaje → „vozy“ bez `{}` (039r, dříve „vozový trén“).
- `¶` odstraněn z „fin del libro tercero.“ (036r).
- **Poznámky** zrušené, protože termín vysvětluje glosář nebo byly nadbytečné: vallestas/vallesteros (032v, 037v),
  gente darmas (032r, 035r), capitania (032v), capitan general (034v), cabos/cabo de batalla/cabo de diez (034v, 035r,
  038v), trompetas (035v), estradiotes (038r). Ostatní zkráceny a přečíslovány.

## Věcné opravy přepisu (`de`)
| Strana | Oprava |
|---|---|
| 032r | „si a ellos que dizen“ → **„si a essos que dizen“** (sken) |
| 037r | „Canas, y Mario“ → „Canas y Mario“ (čárka v tisku není) |
| 038v/039r | **kustoda**: 038v končila „…las doze destas .xvj. pieças de“ – „ças de“ pod textem je kustoda, slovo „pie-ças“ patří celé na 039r (ta už začínala „pieças dartilleria“, text byl tedy zdvojený). 038v nyní končí „.xvj.“, `cs` „12 z těchto 16“ a 039r `cs` začíná „kusů dělostřelectva…“ |
| 039r | „ternan .c.lx. pasos“ → **„.c. y lx. pasos“** (tisk „c.y lx.“); odstraněny čárky, které tisk nemá („compañia y ayuda“, „tres mil de cauallo y seys mil“, „dos puntas y dos mil“, „onze mil de cauallo y .xxiiij.“, „batallon y el otro y el batallon“, „esperar y estar“, „quadro y cada“, „esquinas y el de en medio“, „carruaje y desarmados“, „forma y orden“) |
| 040v | **doplněno chybějící „de“** na konci strany („enemigos franceses, de don-|de resulto“ – „de“ stojí v tisku na 40 v, na 41 r začíná „de resulto“ jako konec slova „don-de“); odstraněny přidané čárky („Romanos y Carthagineses“, „virtud y fuerça“, „principes y los contrarios“, „lados y otras“, „ordenes o les“, „turbe y espante“, „modos y mañas“, „Rufo y Acilio“, „machos y mulas“) |
| 041r | „exercito, y los mandase“ → „exercito y los mandase“ |

Pozor pro další revize: překladatel dávky D místy doplňoval čárku před „y“, kde tisk nemá virguli (nejvíc na 039r a
040v, kde je virgulí v sazbě málo). Na ostatních stranách jsem při čtení po třetinách odchylku nenašel, systematicky
po čárkách jsem ale neprocházel.

## Věcné opravy překladu (`cs`)
- 032r: přestavěna věta „y son pocas: por que…“ (zásahů je málo proto, že pěchota si lehá…); poznámka k „caça“ zpřesněna.
- 032v: „my ho nemůžeme zmocnit“ → „my se ho nemůžeme zmocnit“; „při šikování bitevního šiku“ → „při šikování k bitvě“.
- 033r: neúplné „dejme tomu, že…“ napojeno („– i proti tomu je snadný lék“); „činí je snadno zmatitelnými“ → „a tak se
  [vojsko] snadno uvede ve zmatek“.
- 033v: „zavazují k jediné šťastné či nešťastné náhodě“ → „vsazují na jediný první nápor a na jediný osud“;
  „5 řad Švýcarů, kteří v bataillonu víc nebojují“ → „(víc jich v bataillonu nebojuje)“.
- 034v: „boky jsou z lidí, kteří jsou lidé“ → „boky tvoří lidé, a ne zdi“; 034v začátek – odstraněn nesprávný
  `{picas}` u slova, které na této straně odpovídá „estraordinarias“.
- 035r: „ostatní by mohl každý mít s devízou…“ přeformulováno; batallones y batallas = „bataillony i menší bataillony“ (pozn.).
- 036r: „když se dalo do pohybu zbytek vojska“ → „při náporu zbytku vojska“ (apretar).
- 036v: „aby se jí podle ní daly dát“ → „aby mu podle ní bylo možné dát“.
- 037r: „poraženi od Marka Regula“ → „Markem Regulem“; „nechat se celé vojsko srazit“ → „nechat celé vojsko udeřit zároveň“.
- 037v: „Scipio však snadno sešikoval“ → „sešikoval … snadněji“ (mas facilmente); věta o Hannibalových pomocných
  sborech přestavěna (byla gramaticky neúplná); „panovníkem“ → „monarchou světa“.
- 041v: „zabiti od svých i od nepřátel“ → „svými i nepřáteli“.
- 042r: „vynálezy“ (inuenciones) → „úskoky“; „podle rozkazu“ (por orden) → „spořádaně“.

## Obrazce 84 a 85 (039v, 040r)
Výřezy jsou celé (celá tisková plocha; na 040r jsou 4 děla u hřbetu useknutá už ve skenu). Popisy přepsány:
- terminologie (generální kapitán, velitel oddílu, plukovník bataillonu), odkazy na legendu [[018v]];
- značka u arkebuzírů není gotické „B“, ale **gotické (rotundové) „A“** – patrně kyrysníci (hombres darmas);
  „♥“ je rotundové **„v“** v podobě srdíčka – patrně kušiníci (vallesteros); „ll“ patrně lehcí jezdci; vše s „patrně“;
- rozvržení: na 039v levý a prostřední sloupec čtverce, ústřední bataillon = prostřední bataillon pravého sloupce
  039v (nad, pod a vlevo od něho po 4 dělech, další 4 u hřbetu na 040r = 16 podle textu);
- skupina generálního kapitána na 040r: koruna, „ll“ 4 × 7 a „A“ 4 × 4 (podle textu 1000 jezdců), dva bloky „o“
  4 × 5 (snad pěší stráž), korouhvička Guyon del general, dvě trubky.

## Sporná místa k rozhodnutí
1. **032r „no se le puede dar tanta caça“** – přeloženo „takový náměr“ podle Machiavelliho („bassezza“); snad
   zkomolené „baxeza“. Ponecháno s poznámkou.
2. **034r/035r/035v „batallas“ jako útvar o 500 mužích** – překladatel dává „bataillony“ / „menší bataillony“
   (s poznámkou), ZADANI pro „batalla“ uvádí šik / hlavní voj / bitvu. Návrh: buď ponechat „(menší) bataillon“, nebo
   sjednotit na „šik“ v celé knize; rozhodnutí ovlivní i dávky C a E (Machiavelliho battaglia).
3. **038v „el batallon queda saldo“** – „pevný“ (it. saldo), případně tisková chyba za „saluo“. Ponecháno.
4. **039r součty** („onze mil de cauallo, y .xxiiij. mil infantes“, „600 pasos“) – z vyjmenovaných oddílů nevyplývají;
   poznámky ponechány. Zrušil jsem doplněk „2000 [jezdců] ze dvou prostředních“ – tisk neříká, o jaké muže jde.
5. **039r „aqui en la plana, o tras la plana siguiente“** – přeloženo „zde na stránce či na následující stránce“;
   doslova „za následující stránkou“ (obrazec je na 39 v – 40 r).
6. **036r slíbený obrazec bitvy** (konec 3. knihy) v tisku chybí – poznámka překladatele ponechána.
7. **Iniciála 036r** čtena jako „Y“ (sloupek ve tvaru Y vedle vousatého muže) – po prohlédnutí skenu souhlasím.
8. Tiskové chyby ponechané v `de` s poznámkou: tener/temer, deuer (032v), conpelea (033v), impotencia (035v), vanas
   (036r), contrarios/desocupados (040v), „acometidos de los Carthagineses“ (041v), Creso (041r).
   Poznámka na 035v opravena: tisk má **„Tucidides“**, ne „Lucidides“.

## Návrhy do glosáře (glosar/jazyky/es.yaml – needitováno)
| id | cs | tvary | kategorie | pozn |
|---|---|---|---|---|
| mimoradne-piky (nové) | mimořádné píky / mimořádní pikenýři | picas estraordinarias, picas extraordinarias | utvary | ZADANI chce bez `{}`; heslo jen kvůli rejstříku a pozn. (Machiavelliho picche estraordinarie) |
| stitonos (nové) | štítonoš | enrodelados, rodeleros, escudados | zbrane | ZADANI bez `{}` – stačí jako `bez_odkazu`/pozn. |
| loket (doplnit tvar) | loket | codo, codos | miry | 033v „nueue codos“ – délka píky; kastilský loket asi 42 cm |
| korouhvicka / korouhev | korouhev | guyon del general | prapory | v legendě i v obrazci 85 |
| barrera (nové?) | bariéra, závora | barrera | opevneni | 033v „hazer vna barrera a vna fortaleza“ |
| mistr-lezeni (pozn.) | – | – | – | doplnit španělský význam: „maestre de campo – důstojník pověřený ležením a šikováním, od 1534 velitel terciu“ (stávající pozn. je o francouzském maistre de camp) |

Tvar „Maestro del campo“ (s velkým M) a „capitan General“ odkazují správně (validátor je přijal).

## Osoby a místa (beze změny proti zprávě překladatele)
Viz `preklad-D.md`; doplnit jen Tulla Hostilia (041r) a Mettia Fufetia (jen v poznámce).
