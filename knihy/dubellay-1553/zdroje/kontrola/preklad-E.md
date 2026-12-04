# Překlad – dávka E (048v–060r, sken 104–127)

Všech 24 stran má originál přepsaný z OCR e-rara, opravený podle skenu, a překlad. Mají `stav: prelozeno` a `overeno_clovekem: false`.
`over_strany.py --prisne`: 0 chyb, 0 varování. Strany 048r a 060v jsem jen četl. 048r je zatím `chybi_original`.

## Obsah
- **048v–053r (kniha I, kap. VII, pokračování)** – jak se rota řadí ze sestavy po pěti zdvojováním řad.
  - 048v–049r: první forma, 20 řad po 21 mužích, v nichž je každá řada jedno družstvo. Halapartníci jsou ve 4 prostředních řadách.
  - 049v–050r: druhá forma, ve které každé družstvo stojí v jednom zástupu (20 na čele × 21 do hloubky).
  - 050v–052r: výcvik ve vracení na stálá místa v šiku a v obratech. Dále úloha ztraceného houfu a boků.
  - 052r–053r: řazení rot již existujících francouzských legií po 1000 mužích (24 řad po 25).
- **053v–054v**: obrana velkého počtu velitelů (přirovnání k opěrám zdi). Dnešní zneužívání velitelů a praporů. Prapory a hudba podle Machiavelliho (dórská a frygická tónina).
- **055r–056r**: bubny a trubky. Pochod rot ke generální přehlídce. Omezení zavazadel (koně, čeledíni, stany). Kázeň na pochodu.
- **056v**: dřevořezový plán ležení celé legie (660 × 660 kroků).
- **057r–058r**: ležení jedné roty (240 × 35 kroků, 7 míst). Placení hostitelům. Furýr a mistr ležení. Dohled plukovníka a profouse, odpovědnost hejtmana za škody.
- **058r–059v**: rozvrh ležení legie. Plukovníkův čtverec 40 kroků, čtyři ulice 60 kroků, čtyři pole po 240 krocích, volný pruh 60 kroků u příkopu, 12 rot ve dvou polích.
- **059v–060r: kap. VIII** „Comment c'est qu'il fauldroit adiouter certain nombre de gendarmerie auec chacune legion“. Ke každé legii mají patřit dvě jízdní roty (100 kyrysníků, 100 lehkých jezdců, 50 stradiotů nebo jinetů, 50 jízdních arkebuzírů). Postup od arkebuzíra ke kyrysníkovi.

## Obrazce (nové soubory v `obrazky/`)
- `obrazec-105.jpg` (049r) – šik 20 × 21 (p, h, X, P).
- `obrazec-107.jpg` (050r) – šik 20 zástupů, s písmeny C, D a Q.
- `obrazec-113.jpg` (053r) – šik 24 × 25, s „*P*“.
- `obrazec-120.jpg` (056v) – plán ležení legie s nápisy. Nadpis nad dřevořezem jsem zapsal jako `nadpis` úrovně 3.

Význam písmen text nevysvětluje. Z výpočtů vyplývá: P = velitel družstva, X = velitel světnice, p = pikenýr, h = halapartník. Q (050r) je patrně praporečník, „*P*“ (053r) patrně místo praporů. C a D nad a pod obrazcem na 050r jsou nejasné.

## Terminologie (sladěno s kap. V na 038v, kterou přeložila jiná dávka)
Původně jsem psal capporal = desátník, cap d'esquadre = velitel čety, officiers = úředníci. Po porovnání s 038v jsem to sjednotil takto:
- capporal = **kaprál** (heslo `desatnik` má „kaprál“ v `hledat`),
- cap d'esquadre = **velitel družstva**, esquadre = **družstvo**,
- chef de chambre = **velitel světnice**, chambree = **světnice**,
- dizenier = **desátník** (054r),
- enfans perduz = **ztracený houf** (038v má „ztracenci“, jiné dávky mají obojí – je třeba sjednotit),
- membres = **hodnostáři** (038v má bez závorky „členové“ – rozhodnout),
- officiers = **důstojníci**,
- maistre de camp / du camp = **mistr ležení**,
- monstre (generale) = **(generální) přehlídka**,
- tranchee / fossez = **příkop**,
- guet = **stráž**,
- uiuandiers = **markytáni**,
- estradiots ou geneteres = **stradioti nebo jinetové**,
- ordonnances = **ordonance**, kompanie ordonancí (060r).

## Sporná místa
1. **048v, začátek.** „…tant que les LXXXV rangs que les V capporals font eulx & leurs caps d'esquadre com-|prins, reuiennent a XLII“. Slovo „comprins“ jsem dal celé na 048v. CS začíná „včetně, nesmrští na 42 řad“. Překladatel 048r by měl skončit zhruba „…dokud se 85 řad, které tvoří pět kaprálů i se svými veliteli družstev“. Po dokončení 048r je třeba návaznost zkontrolovat.
2. **049v.** „rang“ tu znamená zástup (file), ne řadu: „XXI rang, a XX homes de front“. Překládám „řada“ podle glosáře a vysvětluji to poznámkou.
3. **049v.** „seruira icelle de garder le doz“. Zájmeno „icelle“ je gramaticky nejasné. Překlad: „bude krýt týl“.
4. **054v.** „le son Dorique, & le son Phrygien: l'un qui eschauffoit … l'autre qui les appaisoit“. Machiavelli (Arte della guerra II) má dórskou = stálost, frygickou = zuřivost. Autor účinky zřejmě zaměnil. Uvedeno v poznámce.
5. **054v.** „qu'en un camp y ait plusieurs corps“ – „camp“ zde znamená vojsko, ne ležení. Přeloženo „vojsko“, bez {camp}.
6. **056v, plán ležení.** Nápis „Tranchees larges de lx. pas“ se podle textu (059r) týká volného pruhu 60 kroků mezi příkopem a poli. Ulice jsou na plánu „longues de ccc. pas“, text (058v) má 310 kroků. Rozdíl je jen zaokrouhlení, uvedeno v poznámce.
7. **060r.** „chacune bande deuroit estre de C homes d'armes … diuisees en C homes d'armes, en C cheuaulx legers, en L estradiots … & en L harquebuziers“. Rota „o 100 kyrysnících“ má tedy celkem 300 koní. Vysvětleno v poznámce, v textu ponecháno.
8. **060r.** Tisk má „pourueu que cecy ce face“ (místo „se face“). Tvar tisku jsem ponechal bez poznámky.
9. **057r.** „Laquelle longueur …“ navazuje na řádek „La forme de leur camp sera telle.“ na 056r. Mezi ně je vložen plán ležení legie (056v). Na 056r je k tomu poznámka.

## Ověřeno ve skenu (opravy OCR)
- 048v: „Ces XLII rangs“ (OCR XIII).
- 050v: „soubdainement“ (OCR soubdamement).
- 052v: „XCVI“ (OCR XCCVI).
- 054r: „tienne“, „dizeniers“.
- 054v: „Iasiē“ → Iasien.
- 056r: „a la file“ (OCR fide).
- 058r: „XL pas“ (OCR XI).
- 058v: „LX pas“ dvakrát (OCR IX).
- 059r: celé slovo „distance“ přesunuto z 058v („distā-|ce“).
- 057v: „seront deputez expres-|sement“ – slovo jsem dal celé na 058r.

Kustody („lesquels“, „uallets“, „ce que“, „corps“, „plus“), živá záhlaví a signatury (G, G ij, H …) jsou vynechány.

## Návrhy do glosáře (glosar/jazyky/fr.yaml, případně nová hesla v zaklad.yaml)
| id | cs | fr tvary | kategorie | pozn |
|---|---|---|---|---|
| (nové) velitel-druzstva | velitel družstva | cap d'esquadre, caps d'esquadre | velitele | Velí družstvu (esquadre) o 20 mužích + sám; 4 pod kaprálem. |
| (nové) druzstvo | družstvo | esquadre | jednotky | 2 světnice po 10 mužích + velitel. |
| (nové) velitel-svetnice | velitel světnice | chef de chambre, dizenier | velitele | Velí světnici 9 mužů; synonymum dizenier. |
| (nové) svetnice | světnice | chambree, chambre | jednotky | Desítka sdílející stan a koně. |
| (nové) ztraceny-houf | ztracený houf / ztracenci | enfans perduz | jednotky | Lehká pěchota zahajující boj (pikenýři a arkebuzíři). Sjednotit volbu. |
| (nové) mistr-lezeni | mistr ležení | maistre de camp, maistre du camp | velitele | Vybírá místo ležení, rozděluje čtvrti a opevnění. |
| (nové) hodnostari | hodnostáři | membres | velitele | Poručík, praporečník, šikovatel roty atd. pod hejtmanem. Případně „členové“. |
| (nové) stradiot | stradiot | estradiot | zbrane/jednotky | Lehký jezdec balkánského původu. |
| (nové) jinet | jinet | genetere | jednotky | Španělský lehký jezdec. |
| (nové) ordonance | ordonanční kompanie | ordonnances, compagnies d'ordonnance | jednotky | Stálé jízdní kompanie francouzského krále (1445). |
| desatnik | – | doplnit capporal? (norm zdvojená písmena řeší) | – | Pozor: heslo kryje capporal (kaprál) i dizenier (desátník), v Du Bellayovi jde o dva různé stupně. Doporučuji dizenier přesunout k velitel-svetnice. |
| arkebuzir | – | **harquebuzier** (tisk má z – nemapuje se) | – | |
| zold | – | **soulde** | – | |
| prehlidka | – | **monstre**, monstre generale | – | |
| furyr | – | **fourrier** | – | |
| straz | – | **guet** | – | |
| prikop | – | **tranchee**, fossé | – | |
| bagaz (zavazadla) | – | **bagaige, bagage** | – | |
| basta | – | **bastion** | – | |
| markytan | – | **uiuandier, viuandier** | – | |
| sikovatel | – | **sergent de bande** | – | |

## Osoby a místa pro rejstřík
- Římané (Romains), Francie / francouzské legie (zřízeny 1534).
- Machiavelli (nejmenován, předloha pasáže o hudbě 054r–055r).
- Hudební módy: dórský, frygický, aiolský, iónský (Iasien), lýdický.
