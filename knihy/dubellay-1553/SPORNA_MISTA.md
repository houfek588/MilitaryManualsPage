# Sporná místa – Du Bellay, Instructions sur le faict de la guerre (Paříž 1553)

Překlad a revize: 23 dávek překladatelů (`zdroje/kontrola/preklad-A…W.md`) a 23 dávek korektury
(`zdroje/kontrola/revize-A…W.md`). Níže jsou místa, která korektura nechala k rozhodnutí člověkem, a tiskové chyby
ponechané v originále. Všechny strany mají `overeno_clovekem: false`.

## Rozhodnutí přijatá výchozím způsobem (lze změnit)

- **Název edice** „Poučení o vedení války“ je jen návrh (doslova „Pokyny o vedení války“).
- **Autor:** kniha vyšla anonymně (1548) a vydavatel ji připsal Guillaumu du Bellay; dnes se za autora považuje
  Raymond de Beccarie de Pavie, pán z Fourquevaux. V `kniha.yaml` je uvedeno obojí.
- **Velitelé:** *capitaine general / general / chef general* jako velitel francouzského vojska = „nejvyšší hejtman“,
  v antických příkladech a obecných maximách = „vojevůdce“. Hranice mezi „konkrétní radou“ a „obecnou maximou“ je
  místy subjektivní (revizoři L, M, N, T ji kladli různě).
- **lieutenant general** = „generální místodržitel“, *lieutenant du Roy* = „královský místodržitel“; samotné
  *lieutenant* ve smyslu královského zástupce (nadpis kap. II knihy II na 131r, 133v, 136v) = „místodržitel“.
- **Hodnosti legie:** *capporal* = kaprál (asi 85 mužů), *dizenier* = desátník, *cap d'esquadre* = velitel družstva,
  *chef de chambre* = velitel světnice; *sergent maieur* = nejvyšší šikovatel; *maistre de camp* = mistr ležení.
- **quartier** = „kvartýr“ i „čtvrť“ (úsek ležení) – v knize ponecháno obojí, glosář vysvětluje.
- **gaiges** = služné (odkaz vede na heslo žold).
- **Nadpisy:** kniha I (012r) ani předmluva vydavatele (004r) nemají v tisku nadpis – doplněny redakční nadpisy
  v hranatých závorkách („[První kniha]“, „[Předmluva vydavatele]“), aby obsah webu správně členil knihu. Knihy II
  a III mají tištěný nadpis („Následuje druhá / třetí kniha“).
- **Foliace:** po listu 84 následuje list 89 (text navazuje), list 200 je v tisku označen 100; dvojstrana 82 v – 83 r
  s obrazcem je jeden sken (172).

## Revize – dávka A (titul, 002r–011v)

### Dál sporná místa (k rozhodnutí člověkem)

1. **Předmluva vydavatele (004r) nemá v tisku nadpis.** Zadání ji počítá mezi nadpisy úrovně 1; vymyšlený blok
   `nadpis` bez originálu nelze založit. Návrh: řešit kotvu v buildu, nebo redakční nadpis s `de: '[Préface]'`
   rozhodnutím správce.
2. **„refusoit la lisse“ (010r)** – ponecháno „odmítla takové kolbiště“ + poznámka. Alternativa: *lisse* = lat. *lis*
   (spor, rozepře) → „odmítla takové řízení“. Výklad nejistý.
3. **Nadpisy kapitol v textu** (jiné dávky) – Table je s nimi teď v souladu, ale s předpokladem, že revize
   ostatních dávek sjednotí velitele: 113r „vrchní velitel“ a 138r „vojevůdce“ (*Chef general*) → „nejvyšší hejtman“;
   131r „místodržitel“ (*lieutenant*) – zvážit „generální místodržitel“. Pokud se nadpisy v textu ještě změní
   (stylisticky), je třeba je přenést i do obsahu 002r–003v. Stylistické návrhy pro nadpisy v textu:
   138r „co nejdéle odkládat, aby se dal do boje“ → „co nejdéle odkládat svedení boje“; 076v „jak ji je třeba
   cvičit“ → „jak je třeba ji cvičit“; 047r „seřadit … k bitvě“ → „sešikovat … k bitvě“ (jako X, XI).
4. **kniha.yaml → poznamky_k_prekladu** dosud uvádí „caporal = desátník“ a nezná „nejvyšší hejtman“ pro *general*;
   ZADANI_REVIZE má přednost (kaprál, nejvyšší hejtman) – navrhuji kniha.yaml sjednotit.

### Tiskové chyby (ponechány v `de`)

- 007r „d'une sedition en hors nous“ (snad „entre nous“); 010r „se sera son faix“ (= ce sera); 003v „Chapitre. I.“ (tečka navíc).

## Revize – dávka B (012r–023v), Du Bellay 1553

### Dál sporná místa (k rozhodnutí člověkem)

- **023r** „& si ne le recouureroyent plus, comme ils ont accoustumé, car il auroit assez des siens“ – „le“ může znamenat
  penzi (neutrálně), nebo krále („cizinci by ho už nezískávali pro sebe“). Teď je v textu „cizinci by je [penze] už znovu
  nedostávali, jak jsou zvyklí“ + poznámka.
- **018r** „une grosse bende“ (Švýcaři Karla VIII.) a **015v** „aucune bande de Turcs“ → „houf“, nikoli „rota“ (heslo
  glosáře bande = rota o 510 mužích sem velikostí nesedí). Navrhuji v těchto obecných případech „houf“ ponechat.
- **018r** „a ses gaiges“ → „ve svém žoldu“: ZADANI_REVIZE má gaiges = služné, glosář ale řadí „gaiges“ pod žold.
  Rozpor je potřeba sjednotit (viz návrh níže).
- **019v** „ceste desperance“ – tisková chyba (esperance), poznámka ponechána.

### Tiskové chyby (ponechány v `de`)

013v „estangers“ (poznámka); 019v „desperance“ (poznámka); 012v „qu'ils ne puisse“, 020v „Ils n'en prent pas“ – bez poznámky.

## Revize – dávka C (024r–035v), Du Bellay, Instructions sur le faict de la guerre

### Dál sporné (k rozhodnutí člověkem)

- **028v** „& que lon les enrollast au liure du Roy: le seruice duquel doibt estre preferé au proufit particulier“
  – věta je v tisku vsunutá za úvahu o ručení majetkem. Překlad zní „A [aby] se zapisovali do králových knih, neboť
  králova služba má mít přednost před soukromým prospěchem.“ Možné je i čtení „i kdyby to bylo na úkor jejich
  soukromého prospěchu“.
- **035v „braye de fer“** – přeloženo „železná suknice“ (s poznámkou). Alternativy: „železné spodky“ nebo
  „kroužkové bryče“. Doporučuji sjednotit s dalšími výskyty v knize (036r a dále).
- **033r „gorierin“** (tisk) a **035v „gorgerin“** – obojí „kroužkový nákrčník“. Poznámka glosářového hesla „nákrčník“
  ale popisuje plátový Ringkragen (odznak důstojníka), což pro *gorgerin de maille* nesedí.
- **027r, pozn. 1 (Tours)** – událost se nepodařilo identifikovat.
- **034v Juan de Cardona** – identita nejistá. Poznámku ponechávám opatrnou.

## Revize – dávka D (036r–048r), Du Bellay, Instructions sur le faict de la guerre

### Dál sporné (k rozhodnutí člověkem)

- 036v „qu'ils ordonnoyent par batailles“: „vojáky, jež řadili do vojů {batailles}“ (římské řady hastátů, principů a triárů). Alternativa
  je volnější „do bitevních šiků“. Druhý výskyt „ceulx qui doyuent faire le fort des batailles“ (o Francouzích) jsem nechal jako „jádro
  bitevních šiků“.
- 039v „un chef general par dessus les Capitaines, lequel sera nommé Collonnel“ jsem přeložil „společný velitel“ bez {}, protože odkaz
  {chef general} by vedl na „nejvyšší hejtman“. Pokud se má termín vyznačit, je potřeba knižní výjimka v glosáři.
- *simple ordonnance* (044r, 047r, 047v) je přeloženo „prostý šik“, kdežto *l'ordonnance* (sestava roty) na 048r „sestava“. Bylo by
  dobré sjednotit to v celé knize, např. „prostá sestava“.

## Revize – dávka E (048v–060r, sken 104–127)

### Dál sporné (k rozhodnutí člověkem)

- **048r (mimo dávku):** konec věty „dokud se 85 řad, které tvoří pět kaprálů se svými lidmi, jejich vlastní osoby i velitele družstev“ je těžkopádný. Návrh: „…dokud se 85 řad, které tvoří pět kaprálů [se svými lidmi], počítaje v to jejich vlastní osoby i velitele družstev“. Na 048v by pak stačilo „nesmrští na 42 řad“ bez „včetně,“. Obě strany by bylo třeba upravit současně.
- **050r, obrazec:** písmena C (nad) a D (pod) text nevysvětluje. Popis uvádí „snad čelo a týl“.
- **055v / 060r:** „tabourins“ = bubeníci a „harquebuziers“ v jízdní rotě = jízdní arkebuzíři. Odkaz {…} vede na heslo buben, resp. arkebuzír. Bylo by dobré doplnit tvary do hesel bubeník a jízdní arkebuzír, viz návrhy.

## Du Bellay 1553 – revize dávky F (060v–072r)

### Dál sporné (k rozhodnutí člověkem)

1. **quartier**: glosář má „kvartýr ← quartier“, proto jsem v dávce F použil „kvartýr“ (065r, 070v, 071r, 071v). Jinde v knize
   (192r, 196r, 197v, 199r) a na 072v (už revidováno) je „ubikace“ nebo „čtvrť“. Je potřeba sjednotit napříč knihou.
   Návrh: celý kvartýr útvaru = „kvartýr“, jeho čtyři díly („quatre petits quartiers“) = „čtvrti“.
2. **salade**: glosář dává „přilba“ (použito). Přesnější by bylo „šalíř“. Viz návrh hesla níže.
3. **gaiges / soulde**: podle zadání revize gaiges = „služné“ a soulde = „žold“. Ve fr.yaml jsou ale oba tvary u hesla žold,
   takže `{gaiges}` odkazuje na „žold“. To je přijatelné, jen pro informaci.
4. „grands pieces“ (65 v): „velké zesilovací pláty“ (grand'pièce, grandguard), jen pravděpodobný výklad.
5. 069r baron de Gramont: identifikace jako Jean de Gramont († 1528 před Neapolí) je pravděpodobná, ale neověřená.
6. „gendarmerie“ jsem všude převáděl jako „kyrysníci“, ne „kyrysnický sbor“, aby to bylo jednotné s 52r, 90r, 154r aj.

## Revize – dávka G (listy 72 v – 84 v, sken 152–175)

### Dál sporná místa (k rozhodnutí člověkem)

1. **Rota (bande) a heslo glosáře `rota`** – web u {bande(s)} zobrazí poznámku „Rotte – nejmenší útvar pěchoty o 6–10 mužích“, ačkoli du Bellayova bande má ~420 mužů. Navrhuji v knižním glosáři / fr.yaml přepsat pozn. hesla pro du Bellaye (viz návrhy).
2. **Heslo `stit` ← rondelle** – pozn. „Velký štít (Targe)“ neodpovídá malé okrouhlé rondelle; poznámka na 076r proto ponechána.
3. **Heslo `zaloha`** – pozn. „Halt – ukrytý oddíl“ (zálohy ve smyslu léčky) nesedí na *subsides* (podpůrné oddíly); na 084v proto bez {} a s poznámkou.
4. **081r** – „les XXIIII rangs occuperoyent en long LXX pas“: při počítání z 077v (20 řad = 60 kroků) by 24 řad dalo 72 kroků; 70 vychází jen bez rozestupu za poslední řadou. Ponecháno bez poznámky; případně doplnit.
5. **074r Decurion** u falangy přeložen „dekurion“ bez {} (heslo dekurion = velitel deseti jezdců by bylo zavádějící).

### Tiskové chyby / nesrovnalosti předlohy (vše s poznámkou v datech)

- 078v: pravý bok vyjmenovává „tierce“ navíc (šest rot); obrazec má 1. 2. 4. 7. 9.
- 078v / 082v: hloubka šiku 320 kroků v textu × „cccxv“ (315) v nadpisu obrazce.
- 079r / 082v: ztracený houf „XVI rangs“ v textu × „XVI. en front“ v obrazci.
- 080r: „de XXX rangs“ nesedí na dvě roty po 20 řadách.
- 075v: 3 600 pikenýrů / 600 halapartníků × 16 + 4 řady po 21 mužích (3 360 / 840).

## Revize – dávka H (Du Bellay 1553), listy 89 r – 100 v

### Dál sporné (k rozhodnutí člověkem)

- **093v** „C'est icy que ie dresse en aura enuiron XXV mil“ – tisková chyba; navrhuji ponechat CS „Toto [vojsko], které zde sestavuji, jich bude mít asi 25 000“ (poznámka uvádí obě možná čtení).
- **093v** „ils auoyent beaucoup de gendarmerie“ (o Římanech) – přeloženo „mnoho jízdy {gendarmerie}“; odkaz vede na heslo kyrysník. Alternativa: bez `{}`.
- **090v** „guydon“ jako hodnost = „korouhevník {guydon}“ – odkaz vede na heslo korouhev (tvar guydon je v glosáři jen u korouhve).
- **090v** „cest estre des flancs“ – tisk zřejmě bez apostrofu („cest“), v `de` „c'est“ (normalizováno, ponecháno).

## Revize – dávka I: 101 r – 112 v (sken 200–223)

### Dál sporné (k rozhodnutí člověkem)

- **111 v** „baiser la terre“ – „líbat zem“ s poznámkou (povel k pokleknutí / zalehnutí?). Alternativa „pokleknout k zemi“; nechávám doslovně.
- **112 v** *le general* – zadání připouští „vojevůdce“ v obecných úvahách; zvolil jsem „nejvyšší hejtman {general}“, protože jde o velitele cvičeného francouzského vojska (srov. 111 r, 112 r „lieutenant general“). Pokud má platit obecná úvaha, vrátit „vojevůdce“ bez `{}`.
- **113 r (mimo dávku)** nadpis kapitoly: „Comment un Chef general …“ je přeloženo „vrchní velitel“ – zakázaná varianta; navrhuji „Jak může nejvyšší hejtman {Chef general} řadit své voje …“. Nadpis „Následuje druhá kniha“ je bez tečky (de má „liure.“).

### Tiskové chyby (ponechány v `de`)

103 r „est la moindre partie“ (místo „& la moindre“); 106 v „bastillon“ (bataillon); 107 v „de la“ (de là?);
109 v „leurs premier ordre“.

## Du Bellay 1553 – revize dávky J (113 r – 125 v)

### Dál sporná místa (k rozhodnutí člověkem)

1. **117 v „les Camps de la Sancte“** – smysl přezdívky benátských vojsk nejasný; překlad doslovný „ležení Svaté“
   s poznámkou. Možná narážka na Svatou ligu (1511–1513) nebo na pomalá procesí; bez pramene nerozhodnutelné.
2. **124 v „gens de pieces“** – „vojsko sesbírané z různých kusů“ (smíšené, najaté oddíly). Alternativa: „vojsko
   z rozličných národů“.
3. **124 r „& les enuoya sur les costez“** – nejasné, koho Scipio posílá na boky (podle Livia principy a triáry,
   gramaticky spíš hastáty). Překlad ponechává dvojznačnost originálu („poslal je na boky“).
4. **122 r / 122 v rondelliers** = „štítonoši“ bez `{}` (heslo v glosáři chybí, viz návrh).

### Tiskové chyby

- 122 v „ranches“ (za „rangs“?) – v `de` ponecháno, vysvětleno poznámkou.

## Revize – dávka K (126 r – 138 v, sken 250–275)

### Sporná místa k rozhodnutí

- **130 v** „ayant les nostres couuertes“ / „marcha a tous ses bataillons couuers“. Smysl (Machiavelli, Zama) je
  „otevřené“ (s uličkami). Navrhuji ponechat „krytými“ s poznámkou. Kdyby se mělo překládat podle smyslu, pak:
  „se svými [voji] otevřenými“ / „se všemi svými šiky {bataillons} otevřenými“ a poznámku přeformulovat.
- **Obecné rady** (126 v, 127 r, 128 v): „nejvyšší hejtman“ místo „vojevůdce“, i když následuje antický příklad.
  ZADANI uvádí pro obecné úvahy „vojevůdce“ s příkladem „chef d'armée“. Já jsem rozlišoval podle tvaru tisku
  (general/chef general/capitaine general → nejvyšší hejtman, chef/capitaine → vojevůdce). Je potřeba sjednotit
  s ostatními revizory.
- **132 r / 133 v** – „lieutenant“ bez „general“ = „místodržitel“, ale ve stejném smyslu jako „generální
  místodržitel“. Případně všude psát „generální místodržitel“.

### Tiskové chyby (ponechány v `de`, vysvětleny v poznámkách)

130 r chybí tečka („uainquirent les Romains“); 130 v „couuertes / couuers“ (?); 127 v Cresus místo Kýros
(Machiavelliho omyl); 134 v „le tiers“ × „la quarte partie“; jména Escanderbeg, Staurobates, Eutholites, Perosas,
Touteuille, l'Andrian, Roberc, d'Esparrots, Paudin, Abde.

## Revize – dávka L (139 r – 151 v, sken 276–301)

### Dál sporné (k rozhodnutí člověkem)

- **Obecné „general / chef general“** v radách autora (143 r, 144 v, 145 v, 146 r, 147 r: „vojevůdce“; 148 v, 149 r: „nejvyšší
  hejtman“). Ve třetí knize ostatní dávky dávají i obecné rady jako „nejvyšší hejtman {general}“. Kdyby se mělo sjednotit
  na „nejvyšší hejtman“ všude kromě antiky, jde o 143 r „vojevůdce takto spoléhá“, 144 v „Vojevůdce se totiž nikdy nemá“,
  145 v „onomu vojevůdci“, 146 r „zmíněný vojevůdce“ a 147 r „kdyby vojevůdce neuměl“.
- **145 v „se disposent“**: možná tisková chyba za „se desprisent“ (ztrácejí vážnost). Návrh překladu zůstává.
- **147 r „ses premiers legionaires“**: poznámka je vztahuje k legiím z roku 1534, mohlo by jít i o legie navržené autorem
  v první knize. Ponecháno.

### Tiskové chyby a zvláštnosti tisku

- 143 v „s'il ne se feust amusé“: nadbytečné „ne“, opatřeno poznámkou.
- 139 r „ce faisoit“ (= se faisoit), 142 r „difficulte“ bez akcentu a 146 r „qu'il les uaincront“ jsou ponechány podle tisku.

## Revize – dávka M (152r–164r), Du Bellay, Instructions sur le faict de la guerre

### Dál sporné (k rozhodnutí člověkem)

- 163r „l'office du general qui ueult conduire seurement son armee“ a 163v „toutes les fois qu'un general ua par pais“: ponecháno
  „vojevůdce“ jako obecná úvaha. Navazuje na to 164v (jiná dávka), kde je také „vojevůdce“. Kdyby se mělo jednat o našeho velitele
  (kapitola mluví o generálním místodržiteli), bylo by třeba změnit obě dávky najednou.
- 155v „sans … s'abuser autrement“ = „nebo se nechala jinak svést“. Možné je i „nebo se jinak zdržovala“.
- 160v „flamiche ou de bignet“ = „lívance nebo koblihy“. Jde o přibližné ekvivalenty.

### Tiskové chyby (v `de` ponechány, vysvětleny v poznámkách)

152r „legions“ (za regions), 153r „aux sins“ a „harqueziers“, 155r „qu'ils enuoyoit“, 164r „Thyamemus“ (Tisamenos).

## Revize – dávka N (164v–177r, sken 327–352)

### Dál sporné (k rozhodnutí člověkem)

- **171r** „d'une grand' multitude de Francois, lesquels ne uouloyent auoir gueres raison d'eulx“: výklad je nejistý. Je možné i „kteří si s nimi nechtěli dát mnoho práce“, tj. podceňovali je. Pak by do textu patřilo „kteří je neměli za hodny většího úsilí“. Nyní je v textu „nechtěli jim přiznat skoro žádné podmínky“.
- **176r** „pour petit que leur chef general soit homme estourdy & auentureux“: přeloženo „je-li jejich vojevůdce jen trochu zbrklý a nerozvážný“. Kdyby se *chef general* mělo i v obecných úvahách překládat „nejvyšší hejtman“, týká se to i 177r.
- **Atribuce pramenů** (Frontinus I, 2 / I, 4 / I, 5, Vegetius III, 7 / 21 / 22, Plútarchos, Antonius 45) jsou určení překladatele. Nově jsem přidal jen Sertoria = Frontinus I, 5, 1. Číslování ostatních příkladů jsem neověřoval.

### Tiskové chyby (ponechány v `de`)

167r „de la consuyuir“ (za le), 169r „s'aracsta“ (za s'arresta), 170r „chergea“, 170v „lesdists“, 174v „ou ne pourroit“ (za on). Všechny mají poznámku.
Bez poznámky zůstávají 165r „tout ce qui ce faict“ (za se) a 164v „laguect“.

## Du Bellay 1553 – revize dávky O (177v–190r)

### Dál sporné (k rozhodnutí člověkem)

- **177r (dávka N, needitováno):** v `cs` zůstává zakázané „vrchní velitel“ za „un chef general (s'il est des moyennement bons)“. Jde o obecný
  výrok, proto navrhuji „vojevůdce“.
- 179r „quelques **baricanes** & fossez“: „strže“ s poznámkou (Machiavelli „grotte“). Možná je i „barikády“, ale přirozenou hradbu dává
  smysl spíš terén.
- 186v „iacoit que ce feust un faire le fault“: nové čtení se opírá o zpodstatnělé „il le faut faire“. Ověřit.
- 188v „monseigneur le Chancellier qui est auiourdhuy“: François Olivier (od 1545) je nejistý. Za válek 1542–1544 byli strážci pečeti
  Montholon a Errault. Poznámka to uvádí.
- 189v „le grand Escuyer, qui est du iourdhuy“: Galiot de Genouillac († 1546) je jen pravděpodobný.
- Tiskové zvláštnosti ponechané v `de`: 184r „susdistes“, „ses rues“; 184v „se seront“; 187v „qu'elle pourroyent“, „ains que toutes choses
  tellement conduictes“ (chybí sloveso); 189r „plusieurs bon canonniers“; 189v „moyennent“.

## Revize – dávka P: 190 v – 203 r (sken 379–404)

### Dál sporné (k rozhodnutí člověkem)

- **quartier**: glosář má *kvartýr*, překladatelé pozdějších dávek (182 v, 192 r – 199 r) psali „ubikace“. Ve své dávce jsem sjednotil na „kvartýr“ a *logis* překládám „ubytování“. Na 182 v (mimo dávku) zůstává „ubikace“.
- **193 r „luy peult encores resister“**: *luy* chápu jako dělo, resp. dělostřelbu („[hlína] dělu stěží odolá“). Může jít i o samotnou ránu (*coup*), smysl je stejný.
- **188 r – 189 v (mimo dávku)**: „vojevůdce“ pro *general* (u přísedícího) a „velitel dělostřelectva {maistre de l'artillerie}“ na 189 v neodpovídají glosáři (*zbrojmistr*). Navrhuji sjednotit při revizi dávky O.

### Tiskové chyby (ponechány v `de`)

192 r „recepura“ · 193 r „& n'estoit“ po tečce malým písmenem · 194 v „les princes de l'artillerie“ · 196 v „l'utilité“ (za l'inutilité) ·
197 r „XXXVI“ (za XVI?) · 197 v „de de la tierce“ · 198 v „ceulx qu'il auroyent faict“ · 199 v „& &“ a malé „de cecy“ ·
200 r „changeoyent“ (za chargeoyent) · list 200 označen „100“.

## Revize – dávka Q: 203 v – 216 r (sken 405–430)

### Dál sporné (k rozhodnutí člověkem)

- **213 v**, poznámka 2 o Casale Monferrato („auoit appellé les Francois … aimant mieulx son party, que celuy de
  l'Empereur“): historický kontext (válka 1536–1537?) jsem neověřil a formulace v poznámce je opatrná. Doporučuji ověřit.
- **209 v**: Gian Giacomo Medici, „markýz z Mortary“. Titul nesedí (později markýz z Marignana). Možná jde o záměnu
  autora, nebo je míněn jiný velitel.
- **214 r** „Si elle est batable d'artillerie, qu'il en ait un pourtraict“: přeloženo podmínkově („Dá-li se ostřelovat…,
  ať si opatří nákres“). Možné je i čtení jako další bod výčtu („zda se dá ostřelovat; ať si opatří nákres…“).
- **215 r** *tabourins* = osoby (bubeníci). Odkaz `{tabourins}` vede na heslo „buben“ (viz návrh níže).

### Tiskové chyby (ponechány v `de`)

213 v „cecte partie“ (= ceste), 211 r „par ces soldars mesmes“ (= ses), 214 r „ie uoy dire“ (= uay), 216 v (mimo
dávku) „ce parlement ce faict“ (= se faict).

## Revize – dávka R: 216 v – 228 v (sken 431–455)

### Dál sporné (k rozhodnutí člověkem)

- **228 v** „si elle est auant logee en fort lieu“ je přeloženo „je-li předem umístěna na pevném místě“. Možné je
  i čtení „spíše / především“ nebo „vysunuta vpřed“. Ve skenu je jasně „auãt“.
- **228 v** „en logeant la premiere legion la hault dessus en l'autre partie“: smysl zůstává nejasný. Snad jde
  o odkaz na plán ležení v knize II (první legie v horní / přední části). Ponecháno doslovně s poznámkou.
- **217 v** Lodi a Bonneval: dobytí Španěly roku 1522 je v poznámce uvedeno jako „patrně“ a není ověřeno.
  **221 r** Cremona a Lescun ani Casale nejsou datovány. Poznámky jsou opatrné a mohou zůstat, nebo je historik zpřesní.
- **216 v** „mais qu'ils soyent“ čtu jako „pokud ovšem“. Alternativa (tak to měl překladatel) je „ale [ať jim
  vyloží], že jinak budou zachováni“. Obě čtení dávají smysl, spojovací způsob ale svědčí pro „pokud“.

## Revize – dávka S (229 r – 241 v, sken 456–481)

### Dál sporné (k rozhodnutí člověkem)

- **233 v** „les enfans perduz, picquiers en certaines trouppes, & ceulx qui arment les flancs en autant“. Nyní: „ztracený
  houf – pikenýry v několika oddílech – a ty, kdo obsazují boky, v témž počtu oddílů“. Alternativa: tři složky („ztracený
  houf, pikenýry v určitých oddílech a ty, kdo obsazují boky, v témž počtu“). Rozhodne struktura legie v 1. knize (zda
  ztracený houf tvoří pikenýři).
- **232 v** hrabě ze Sancerre: poznámku jsem přepsal z Louise de Bueil (ten žil do roku 1563, a tak nemohl být „occiz“) na jeho
  bratra **Jeana de Bueil, který podle dobových zpráv padl u Hesdinu 1537**. Údaj je třeba ověřit. „Capitaine
  Haraucourt son frere“ zůstává neurčen.
- **236 r** „le Seigneur Rance contre nous … dedans Creme“: Renzo da Ceri hájil Cremu roku 1514 za Benátky, tehdejší spojence
  Francie, takže „contre nous“ nesedí. Možná jde o jinou událost nebo jinou osobu.
- **240 r** „Si tant est qu'ils uiennent par terre, ne semblablement par mer“: „ne“ chápu jako „nebo“ („ať po zemi, nebo
  po moři“). Možné je i záporné čtení („nepřicházejí-li ani po zemi, ani po moři“), smysl je obdobný.

## Revize – dávka T (242 r – 254 r, sken 482–506)

### Dál sporná místa (k rozhodnutí člověkem)

- **248 r** „Quiconque tuera ses soldars par son seul appetit, & qu'ils ne gaignent d'estre mal menez aucunement.“ –
  CS „Kdo zabije své vojáky jen ze své libovůle, ačkoli si nijak nezasloužili, aby s nimi bylo zle nakládáno.“
  Pokud jde o tiskovou chybu (battra / maltraictera), bylo by lepší „Kdo bude týrat své vojáky …“.
- **250 v** „ou bien qui prend sa derniere main“ – „vezme si zpět svůj poslední vklad“ je odhad. Jiná možnost je
  „kdo si bez svolení vítěze vezme ještě jednu (poslední) hru“, tj. vynutí si odvetu.
- **251 v** „si ces crimes n'estoyent si tres priuilegez“ – CS „tak zvláštního druhu“. Smysl může být i
  „tak zjevně vyhrazené (zvláštnímu soudu)“. Poznámka 2 to vysvětluje.
- **249 v** „ou s'il connille“ – CS „vytáčí se“ (s poznámkou). Lze zvážit „kličkuje / vyhýbá se boji“.

## Revize – dávka U (254 v – 267 r, sken 507–532)

### Dál sporná místa (k rozhodnutí člověkem)

- **263 v „cassees tout a plat, de toutes leurs ordonnances“** – přeloženo „naprosto rozpuštěny se všemi svými
  řády“. Možný je i výklad „vyškrtnuty ze všech svých řad / stavů“ (ordonnances = zařazení v ordonanci). Nechávám
  na rozhodnutí.
- **265 v „mailloté“** – výklad „ubit palicí“ (od maillet) není doložen. Jiná možnost je „zavinut (do pytle) a utopen“
  (mailloter = zavinout).
- **266 r „Galeas Bruzat“** – v `cs` je „Galeazzo Bruzat“, tedy hybridní podoba (italské křestní jméno, příjmení
  podle tisku). Zvážit, zda nepsat „Galeas Bruzat“ podle tisku. Historicky jde o Tebalda Brusatiho, což uvádí poznámka.

## Revize – dávka V (267 v – 279 v, sken 533–557)

### Dál sporné (k rozhodnutí člověkem)

- **267 v / 268 r „Et c'est touchant les faultes principales … quant aux desordres qu'ils font en tenant les champs: car ils courent le pais“**:
  překlad „A tolik o hlavních proviněních …, totiž o výtržnostech, které páchají, když jsou v poli. Běhají po kraji …“ jsem ponechal.
  Možné je i čtení s novým tématem: „Tolik k hlavním proviněním … Pokud jde o výtržnosti, které páchají v poli, [je jich nespočet]: běhají …“.
- **274 v, poznámka 1 (Langey)**: „Monseigneur de Langey qui la gouuerne auiourdhuy“ je ztotožněn s Guillaumem du Bellay (guvernér Turína 1537–1539,
  místodržitel v Piemontu do 1542). Má-li kniha vzniknout až kolem 1548 (Fourquevaux), stálo by za ověření, zda nejde o Martina du Bellay,
  který se po bratrově smrti (1543) psal pánem z Langey. Poznámku jsem neměnil.
- **272 r „mutinement“** ve výčtu Aurelianových pokynů je přeložen jako „vyvolá nepokoje“ (lat. litem = spor). Jinde v dávce je mutinement „vzpoura“.

### Tiskové chyby (ponechány v `de`, vysvětleny v poznámkách nebo zprávě překladatele)

„Aurelius“ za Aurelianus (272 v), „counoitent“ za conuoitent (279 v, ověřeno ve skenu), „& ueult dire“ za ueulx (279 r), „de ses faultes icy“
za ces (277 r), „qu'il ne meritent“ (278 r), „qu'il se trouuassent“ (278 v), „renconnent“ (269 v).

## Revize – dávka W (280 r – 292 v, sken 558–583), konec třetí knihy a celého díla

### Dál sporné (k rozhodnutí člověkem)

- **283 r „les gens de Montclou“**: osobu se nepodařilo určit. Návrh: ponechat „lidé Montclouovi“ s poznámkou, případně dohledat
  v dobových kronikách (loupeživé tlupy propuštěných aventuriérů za Františka I.).
- **280 r „le iour de Pasques“**: Velikonoce 1528 (12. 4.) Lautrec ještě táhl Apulií. Vzpouru „blízko Neapole“ nelze ověřit,
  poznámka uvádí jen data.
- **284 v „lacheté“**: změněno na „liknavost“. Kdo dává přednost doslovnému „zbabělost“, může změnu vrátit, poznámka 4 uvádí obě možnosti.
- **284 r „auec leur attirail“**: přeloženo „se vším svým vybavením“. Může jít i o dělostřelecký trén („attirail de l'artillerie“).
- **292 v „demain ou pour demain“**: ponecháno „dnes či zítra“ ve smyslu „kdykoli“.

### Tiskové chyby (ponechány v `de`, vysvětleny poznámkou)

287 r „mauudise“ (= mauuaise), 288 v „entrer en lire“ (= en lice), 279 v „counoitent“ (mimo dávku). Podle tisku jsou ponechány i
„homes“, „leurs art propre“, „qu'ils aura“, „n'aist“, „Quand leurs mettriez“, „Toutesfois que ie sorts“ a „ioinct“ s malým písmenem.
