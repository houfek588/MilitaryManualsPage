# Přepis – dávka C (fol. 101r–108v, sken 215–230)

Zdroj: Neubauerova edice, tištěné s. 96–110 (`raw/seldeneck-neubauer/n100.jpg` – `n114.jpg`); kontrola hranic stran,
odstavců, nadepsaných písmen a kreseb proti rukopisu BLB (IIIF 2055390–2055405). Všech 16 stran převedeno na
`stav: chybi_preklad`, `overeno_clovekem: false`, pole `cs` nevyplněno.
`python -I nastroje/over_strany.py knihy/seldeneck-1480 101r … 108v --prisne`: 0 chyb, 0 varování.

## Přehled stran

| Strana | Neubauer | Obsah (stručně) | Bloky |
|---|---|---|---|
| 101r | s. 96 z. 1 – s. 97 z. 9 („gegen“) | **začátek 6. části** (doplněný nadpis); dopis otce synovi Friedrichovi (bratr mu ukázal synův dotaz, jak „bestellen ein felt“, komu kořist, slova k praporci); první řeč k jízdě | nadpis + 2 |
| 101v | s. 97 z. 9 – s. 98 z. 4 („zu“) | ohlášení nebezpečí, řeč o pořádku na pochodu, prosba o poslušnost, chvíle na odpověď, smíření rozhádaných | 6 (1. pokračuje) |
| 102r | s. 98 z. 4 – z. 33 | smír mezi rozhádanými; předání korouhve (banner), zdvořilé odmítnutí a opětovná prosba; kdy korouhev odevzdat | 5 (1. pokračuje) |
| 102v | s. 98 z. 33 – s. 99 z. 26 („hauffen“) | rozvinutá / svinutá korouhev; slavnostní předání; vyvolávání jmen do řad vpravo a vlevo od korouhve; kníže bez velení; předvojová a paličská korouhev | 8 (1. pokračuje) |
| 103r | s. 99 z. 26 („zu dem ersten“) – s. 100 z. 21 | hejtman střelců a dělení střelců; zvláštní hejtmani pro pachole (knaben) – pomoc sraženým pánům; jací mají být | 4 (1. pokračuje) |
| 103v | s. 100 z. 22 – s. 101 z. 14 („sich“) | svolání; řeč o záměru (boj, průchod nepřátelskou zemí); poslušnost hejtmanům; potřeba znamení | 4 |
| 104r | s. 101 z. 14 – s. 102 z. 6 („vns“) | znamení (dubové listí), pokřik „Burgunde“, heslo „vnser liebe fraw“, tajné heslo „der tegen“ / „das schwertt“; řeč o kořisti | 4 (1. pokračuje) |
| 104v | s. 102 z. 6 – z. 33 („irn“) | dělení kořisti (P. Marii nejlepší kůň, sv. Jiří nejlepší zbroj, hejtmanům staré právo); zdvižení paží; předjezdci, boční „oͤrtterer“; střelci; pachole před šikem | 6 (1. pokračuje) |
| 105r | s. 102 z. 33 – s. 103 z. 29 („aus“) | vyrazit ve jménu sv. Jiří; odpověď na otázky o kořisti; co je „staré právo“ hejtmanovo (zajatci, dobytek), podíl střelců | 6 (1. pokračuje) |
| 105v | s. 103 z. 29 – s. 104 z. 24 („zu“) | podíl střelců (berani, beránci); rozhodčí výrok mezi šlechtou a střelci; kořist korouhevníkovi; kráva průvodci; „rennkwe“ | 4 (1. pokračuje) |
| 106r | s. 104 z. 24 – s. 105 z. 31 | „rennkwe“ – původ názvu; v Itálii (welsch) a „danidenn“ jiný zvyk; kde mají jet pachole se zbraní pánů | 6 (1. pokračuje) |
| 106v | s. 105 z. 32 – s. 106 z. 28 | komu svěřit korouhev / praporec; čest řad, špice, hejtmanů; poslušnost; obhlídka nepřítele | 8 |
| 107r | s. 107 z. 1 – z. 29 („hauff“) | nejvyšší hejtman má vše obhlédnout sám; konec odpovědí; pomocník k řazení více houfů; počty řad: 1000 koní | 5 |
| 107v | s. 107 z. 29 – s. 108 z. 25 | řady za korouhví vždy o dva širší; zbytek jízdy „glider-weiß“; 200 a 100 koní | 3 (1. pokračuje) |
| 108r | s. 108 z. 26 – s. 109 z. 25 | velcí páni s vlastní družinou mimo houf; stanoviště pána za houfem, posílání rozkazů přes známé posly | 2 |
| 108v | s. 109 z. 26 – s. 110 z. 24 („vill“) | pán zasahuje se svou družinou a vrací se; dohled na váhavé a utíkající; hejtman se nemá řadit do houfu | 4 |

## Hranice stran – soulad s rukopisem
- První a poslední slova všech 16 stran jsem porovnal se snímky rukopisu. Shodují se se značkami `//` u Neubauera,
  **s jednou výjimkou:**
- **102v/103r:** Neubauer má marginálii „103r“ u s. 99 z. 26 („meher hauffenn, so orden ynen den gresten hauffen zu
  dem“), ale **bez značky `//`**. Fol. 102v v rukopisu končí „…andere meher hauffenn. So orden yn den grest hauffen“,
  fol. 103r začíná „zu dem ersten yglichenn noch seiner zall…“. Rozhodl rukopis: 102v končí „hauffen“, 103r začíná
  „zu dem ersten“ (`pokracovani: true`).
- 106v: marginálie „106v“ u s. 105 z. 32 bez `//` (začátek řádku a odstavce „Jtem du begerst…“) – odpovídá rukopisu.
- 107r: marginálie „107r“ u s. 107 z. 1 (začátek Neubauerovy strany) – odpovídá rukopisu („Dorumb geburt…“).
- Hranice uprostřed věty (`pokracovani: true` na následující straně): 101v („gegen//den“), 102r („zu//handelnn“),
  102v („geben.//Man mags“), 103r (viz výše), 104r („sich//zu zeychenn“), 104v („vns//dan“), 105r („irn//hauptman“),
  105v („aus//jglicher“), 106r („zu//treybenn“), 107v („hauff//als“). 108v končí „so vill“, 109r (dávka D) začíná
  „acht“. Žádné slovo není rozděleno přes hranici stran.

## Odstavce – soulad s rukopisem
- Ve většině případů odstavce u Neubauera odpovídají rukopisu 1 : 1.
- **102v „Man mags auch fligen lossen…“:** u Neubauera pokračuje odstavec „Vnd wiltu jme das banner…“ (za `//` na témže
  řádku); v rukopisu začíná fol. 102v velkým M na novém řádku. Ponecháno podle Neubauera (`pokracovani: true`).
- **105v „Dornoch, so es zu dergleychenn sachenn…“:** u Neubauera uvnitř odstavce, v rukopisu nový řádek s větším D.
  Ponecháno podle Neubauera.
- **108r „Derselb furst oder hauptman soll…“:** u Neubauera stojí na začátku nové strany (s. 109), takže z edice nelze
  poznat, zda jde o nový odstavec; v rukopisu pokračuje na témže řádku za „…bey jm hab |“. **Sloučeno** do jednoho
  odstavce s „Jtem wo gros fursten…“.
- **107r „Dorumb geburt…“:** začátek Neubauerovy strany; v rukopisu nový odstavec s velkým D (předchozí strana končí
  přeškrtnutou pasáží) → samostatný blok bez `pokracovani`.
- **103v** začíná novým odstavcem („So du das felt…“) bez `pokracovani` – stejně v rukopisu.

## Nadpisy
- **101r:** 6. část („polní zřízení jízdy“) začíná v rukopisu i u Neubauera bez nadpisu, rovnou oslovením „Friderich
  von Seldenneck…“ (v rukopisu velká iniciála F). Podle zadání vložen nadpis úrovně 1 v hranatých závorkách
  s Neubauerovým názvem části: `[Feldbestellung der Reiterei]` (Neubauerův obsah s. 6 a přehled s. 65:
  „Philipp von Seldenecks 'Feldbestellung der Reiterei' (101r–111r)“). Pro překladatele: připojit poznámku, že nadpis
  je doplněný. Jiné nadpisy v dávce nejsou.

## Kresby
- Žádné. Všech 16 stran rukopisu (sken 215–230) obsahuje jen text; blok `obrazek` ani soubor `obrazec-*` nevznikl.

## Konvence přepisu (k sjednocení s ostatními dávkami)
- **Pomlčky:** Neubauer píše na stroji pomlčku i spojovník jako „-“. Ponechal jsem jeho znak „-“ (stejně jako dávky A
  a D; dávka B má u 094r–096r „–“ – správce může sjednotit). Mezery u pomlček jsem jen normalizoval
  („solle - , das“ → „solle -, das“; „beutt - , so“ → „beutt -, so“; „werenn - , sehe“ → „werenn -, sehe“;
  „rucken.- Vnd“ ponecháno). Spojovníky uprostřed řádku ponechány („aus- vnd“, „vor- vnd“, „dem- oder“,
  „glider-weiß“). Dělení slov na konci řádku odstraněno (ver-trawst, furder-lichen, felthaupt-man …).
- **Uvozovky** u pokřiku a hesel v 104r ponechány jako u Neubauera: `'Burgunde'`, `'vnser liebe fraw'`, `'der tegen'`,
  `'das schwertt'`.
- Dvojité mezery strojopisu (gethon  werdenn, frawenn  vnd, detht  oder, ehe  dan) sjednoceny na jednu.

## Nadepsaná písmena a nejistá čtení
- **103r „wörde“:** Neubauer píše „ö“; v rukopisu je nad o dvojtečka (dvě tečky) → ponecháno „ö“.
- **104v „oͤrtterer“:** u Neubauera „e“ nad „o“ → `oͤ` (o + U+0364).
- **108r „angaͤtt“:** u Neubauera „e“ nad „a“ → `aͤ` (a + U+0364).
- **103v „acht“ (pferdts acht) a „feindt“ (die feindt werden vns besehen):** Neubauer má nad „h“ a nad „i“ perem
  dopsaná znaménka; jde o ruční opravu přepsaného úhozu (rukopis má prosté „acht“, „feindt“) → přepsáno bez znaménka.
- **103v „mit uns handeln“:** Neubauer zde výjimečně píše „uns“ (jinde vždy „vns“); ponecháno podle edice, zřejmě
  překlep strojopisu.
- **105r „soll“** (bestellenn soll): poslední „l“ ve strojopisu vypadá jako „i“ („soli“) – přepsáno „soll“.
- **107v „auch“, „zweyhundert“; 108r „theyll“, „hauptman“:** u Neubauera drobné tečky / čárky nad „c“, „y“, za „n“ –
  považuji za náhodné stopy (jinde se nevyskytují), nepřepsány.
- **104v „aht“** (vnd auch aht vff die vor- vnd nochtraber): Neubauer uvádí, že rukopis má na tom místě číslici 8
  (tj. „acht“ = pozor); ponecháno „aht“.
- Místa `[nečitelné]` ani `[slovo?]` v dávce nejsou.

## Položky aparátu (vlastními slovy, Neubauer) – po stranách
**101r**
- „bruder“ = Hans von Seldeneck (bratr adresáta; srov. 114v).
- Za „harnischt“ je v rukopisu škrtnuto „nit“.
- „vff wen das velt zu bescheydenn … sey“ = komu má připadnout kořist (z tažení).
- „am fueklichstenn“: rukopis má „anfueklichstenn“ (Neubauer opravil).
- „dessenn gelert“ = protože vás tomu naučil.
- „jm Nyderlanndt“: rukopis „jm nyder landt“ (psáno odděleně).
- Za „richten“ připsáno na okraji (snad jinou rukou) „da heb an“ (= zde začni) – na snímku rukopisu viditelné.

**101v**
- Před „freundt“ (Liebenn herrenn, freundt …) škrtnuto „vnd“.
- „veindt“: rukopis „vendt“ (opraveno).
- „anzunemen“: rukopis „ane zunemen“ s přeškrtnutým „e“.

**102r**
- „dengenen“: rukopis „den genen“ (= denjenigen, těm).
- Před „gebenn“ (des banner gebenn) škrtnuto „be“.
- „etc.“ – zkratka stojí v dalším textu často bez významu na konci oddílu.

**102v** – bez aparátu.

**103r**
- „freunden“ (den freunden kunt zu hilff komen) dopsáno v rukopisu na okraji.
- „soln“: rukopis „sol“.
- „alter“: zkratka pro „-er“ nejistá (nad „t“ slabý zpětný tah).

**103v**
- Před „beuel“ škrtnuto „befehe“.
- „furnemen“ (one beuel … furnemen) je třeba doplnit na „jcht furnemen wurd“ (něco by podnikl).

**104r**
- „Burgunde etc.“ – „etc.“ zde patrně jen zdůrazňuje pokřik.

**104v**
- „gleyche beutt“ dopsáno dodatečně na konec řádku a začátek dalšího.
- „aht“ = v rukopisu číslice 8.
- „bestellenn“: předpona „be-“ vložena dodatečně.
- Za „gebenn“ (jglichem bescheyd gebenn) škrtnuto „werden“.

**105r**
- „Nun“ (Nun hastu): rukopis „Num“.
- „man“ (warumb man jn diser landartt) v rukopisu chybí – doplnil Neubauer.
- „ob mer“ opraveno v rukopisu z původního „ob jr“.
- Před „dan“ (nit meher dan einß) škrtnuto „das“.

**105v**
- „ein mos, das jch jcz vnbericht bin; aber also jst es die gestalt“ = míra, kterou teď neznám; ale je to takto.
- „solch“ (solch erkentnis): původně „solchs“, „s“ škrtnuto.
- „plunder“: rukopis „plumder“.
- „- oder so man …“: „man“ vloženo dodatečně.
- Před „stap“ škrtnuto „sp“.

**106r**
- „gegenn dem dorff“ = od vesnice pryč.
- „eyn jglicher verordenter“: rukopis „eynen jglichen verordenten“, což nedává smysl (opraveno).
- „warten“: rukopis „wart“.

**106v**
- „schicklicheytt“: v rukopisu za „schick-“ škrtnuta písmena „he“, za slovem škrtnuto „zu“.
- Za „verleurt vill“ jsou dole na 106v **čtyři řádky přeškrtnuté křížem** („Nun hostu deiner frog aller gancz
  bescheydt, sovill jch dessenn wissenn hab. Vnd nochdem jch dir hieuor angezeygt hab, wie du die hauffen orden vnd
  schicken solt: wo du dan meher dan ein hauffen zu orden“) – škrtnutý text se znovu objevuje uprostřed 107r. Na snímku
  rukopisu zřetelné; do `de` nepatří.

**107r**
- Za „das er“ škrtnuto „das“.
- „du“ (wan du eynen grossenn) vloženo dodatečně.

**107v**
- „jn glider-weiß“: rukopis „jn glider weiß“ = po řadách.
- „wie du dan sigst, ein recht gestalt gewintt“ dopsáno v rukopisu na okraji (na snímku s odkazovou značkou).
- „mit dem banner“ (vier glider mit dem banner) – míněno asi „vor dem banner“ (srov. 107r dole).
- „gleych hinden vnd hinden“ = stejně vzadu a (úplně) vzadu.

**108r**
- Před „dornoch“ (dornoch du vill jm feld host) má rukopis navíc „jn der ordenung“ – nesmyslné opakování, Neubauer
  vypustil.
- „vnd ob der hauffenn eyner“: rukopis „vnd ob sich der hauffenn eyner“; „intreffenn“ není zvratné (Neubauer „sich“
  vypustil).
- Před „dete“ (heyssenn dete) škrtnuto „detenn“.
- „bey jme hott“: rukopis „bey jne hott“.
- „dethe“: rukopis „dethenn“, podmětem je však „der her“.

**108v**
- „vnd wo er, - das …“: „das“ v rukopisu chybí (doplnil Neubauer); vloženou větu je třeba rozvést: „vnd wo er (sehe),
  das …“.
- Překlad Neubauera k „dan er soll alwegenn auch etlich bey jm verorden mit einer anzall, die vff denselbenn warten“:
  má mít u sebe určeno několik (velitelů), každého s určitým počtem (jezdců), kteří jsou jim podřízeni.
- „geordentenn thonn“: před „thonn“ má rukopis „jmand“, podmětem je však „die zu seynem hauffenn geordentenn“ (čti:
  „ob die zu seynem hauffenn geordentenn sich aus dem hauffen thonn … wolten“); Neubauer „jmand“ vypustil. Totéž před
  „flihenn“.
- „sich hinttren“ opraveno v rukopisu z „sich hinttern“; význam tedy ne „bránit“, ale „otálet, zdráhat se“.

## Sporná místa pro překladatele (DE + důvod; CS zatím není)
- **101r** „ob man ein bewtte gewone, wem das best pferd, schwert vnd harnischt …“ – „bewtte gewone“ = zda se získá
  kořist; následuje výčet otázek syna; souvětí je velmi dlouhé, rozdělit.
- **101r** „das euch zu thonn wolle anstunde … vnd das jr solche gnad von gott … von mir hett“ – otcův obrat; „vnn zu
  thun schuldig“ = „a jsem povinen [to] učinit“ (vnn = vnd).
- **102r** „bis jnn jglichs wider gewarsam“ – smysl nejasný (asi „dokud každý zase nebude v bezpečí / doma“).
- **104v** „oͤrtterer“ – jezdci jedoucí po stranách průvodu („Ort“ = kraj, okraj); „vor- vnd nochtraber“ =
  předjezdci a zadní jezdci (vortraber / nochtraber).
- **105r/105v** „der hauptleutten jr alte recht“ – nárok hejtmana na zajatce a dobytek; „deß der rutt vnd die sach
  jst“ = ten, komu patří vláda (rutt = Rute, prut / velení?) a věc – vhodné ověřit v Neubauerově glosáři.
- **105v** „rennkwe“ – „předjezdecká kráva“ odměna tomu, kdo první dobude stádo (106r vysvětluje název).
- **106r** „jn welschenn vnd danidenn jm land“ – v Itálii (welsch) a „tam dole v zemi“ (asi jižní země / Nizozemí?);
  nejasné, poznámka.
- **107v** „mit dem banner“ – podle Neubauera míněno „vor dem banner“ (viz aparát).
- **108r** „do so vill an gelegen jst“ – u Neubauera „do so“ psáno o půl řádku výš (dodatečně vepsáno); text beru jako
  „do so vill an gelegen jst“ = na němž tolik záleží.

## Návrhy hesel glosáře (id, cs, německé tvary, kategorie, pozn.)
- `korouhev` – doplnit tvary **banner, bannerß** (glosář má Panier, Fahne; v této části stále „banner“) – útvar/znamení.
- `předvojová korouhev` – doplnit **rennfelein, renfelein** (glosář má Rennfänlin, Rennfendlin).
- `paličský praporec` – doplnit **brennfelein** (glosář má Brenfanen, Brennfanen).
- `špice` – **spicz, spiczenn** (čelo klínovitého šiku jízdy), šik.
- `řada` (nové?) – **glid, glide, glider, glitt, glyd** (řada / „článek“ šiku jízdy), šik; pozn.: Glied = řada vedle
  sebe jedoucích jezdců.
- `pachole` – doplnit **knabe, knabenn** (jízdní pachole nesoucí pánovu zbroj a kopí).
- `přilba` – doplnit **hauptharnisch, hauptharnasch** (glosář má Hauptharnischen).
- `heslo` – má Losung; doplnit **losung, heimlich losung**; nové `pokřik` – **geschrey** (válečný pokřik „Burgunde“);
  `znamení` – **zeychen** (dubová ratolest).
- `kořist` (nové?) – **beutt, beut, bewtte** (kořist, rozdělení kořisti); služba/žold.
- `boční jezdec` (nové) – **oͤrtterer** (jezdci po stranách pochodujícího zástupu), služba.
- `předjezdec` / `zadní jezdec` (nové) – **vortraber, nochtraber, trabenn** (hlídky před a za zástupem), služba.
- `střelec` – doplnit **schuczenn, schuczen** (Neubauerův pravopis „cz“).
- `jízda` – doplnit **reysigen, reutterey**.
- `vojsko / zástup` – **zeuck, zeug** (tažení, jízdní zástup na pochodu) – podle smyslu.
- `hejtman` – doplnit **hauptmanschafft** (hejtmanství), **felthauptman** (polní hejtman).

## Osoby a místa
- **Friderich von Seldenneck** – syn autora, adresát dopisu (101r).
- **bruder** – podle Neubauera Hans von Seldeneck, Friedrichův bratr (srov. 114v).
- **Nyderlanndt** (101r) – Nizozemí, kde Friedrich zřejmě sloužil.
- **sant Jorg / Jorgen** (104v, 105r) – sv. Jiří, patron rytířstva; jemu připadá nejlepší zbroj z kořisti.
- **vnser liebe fraw** (104r, 104v, 105r) – Panna Marie; heslo a nejlepší kůň z kořisti.
- **Burgunde** (104r) – válečný pokřik (zřejmě z burgundských válek).
- **welsch land** (106r) – Itálie / románské země.
