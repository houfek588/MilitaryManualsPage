# Překlad – dávka A (titul, 001v – 019v; sken 3–22)

38 stran `chybi_preklad` → `prelozeno`, `overeno_clovekem: false`. Přepis `de` jsem neměnil (proti skenu jsem
zjevnou chybu nenašel; ověřeny skeny 14 a 15, tj. kap. 1–3). Kontrola: `over_strany.py … --prisne` – 38 stran,
0 chyb, 1 varování (006r blok 2: „I. y R. S.“ → „Nejjasnější a nejdůstojnější pane,“ – rozepsaná zkratka oslovení,
nepoměr délek je v pořádku). `over_glosar_odkazy.py knihy/vega-1569` – 0 nefunkčních odkazů. Strana 020r jen čtena.

## 1. Obsah
- **titul** – název, věnování kardinálu sigüenzskému (Diego de Espinosa), impresum Medina del Campo, Francisco del
  Canto 1569, „S povolením Královské rady“.
- **001v** – privilegium na 10 let (cédula 10. 10. 1569) a taxa J. Fernándeze de Herrery: 25 maravedí za nesvázaný svazek (21. 10. 1569).
- **002r** – aprobace Juana Zapaty de Cárdenas („Velemocný pane“ / „Vaše Výsost“ = Kastilská rada).
- **002v – 004v** – Královská listina (Provisión real) Filipa II.: autor sloužil mnoho let v Africe a Itálii, žádal
  privilegium na 20 let; povolení tisku podle pragmatiky (parafování rukopisu, porovnání, tasa), pokuta 10 000
  maravedí, Madrid 23. 6. 1569; podpisy členů Kastilské rady a ověření Francisca de Vallejo.
- **005r – 006r** – věnování kardinálovi: staří autoři se utíkali pod ochranu knížat, autor jako „služebník domu“.
- **006v – 011r** – předmluva čtenářům: autorovi je 60 let; dřívější spisy šikují jen pevné malé počty, on podává
  umění šikovat jakýkoli počet; ironie vůči mladým rychle povýšeným velitelům; chvála řádu (den a noc, zdraví,
  politika), ve vojsku ještě nutnějšího; „Magestad Cesarea“ a válečné rady; ohlášení tří částí; nadpis „Část první.“
- **Kap. 1** (011v) – vyhlášení odchodu setniny, připravit se na rozbřesk.
- **Kap. 2** (012r–v) – šikovatel žádá obecní úředníky o soumary (bagajes), zjistí počty od desátníků, shromáždí je
  a rozdělí po desátcích a kamarádstvech, i pro nemocné.
- **Kap. 3** (013r–v) – bubny svolávají k praporu u kvartýru praporečníka, šikovatel pohání opozdilce.
- **Kap. 4** (013v–014r) – prapor vyjde z obce, zastaví, šikovatel vyžene zbylé a vytkne jim zdržení.
- **Kap. 5** (014r–015v) – zavazadla bez nepřítele vpředu, jinak podle rozkazu; dostřel kuše před setninou,
  desátek na ochranu, sběr unavených, zastavení 2–3 dostřely před ubytováním.
- **Kap. 6** (015v–016r) – jezdci sesednou, vstup s praporem, kvartýr jen s ubytovacím lístkem (poliça).
- **Kap. 7–8** (016r–017v) – vstup setniny arkebuzírů (vpředu muži v půlzbroji s halapartnami, bubeník, pak prapor,
  bubeník, pištec, pak arkebuzíři) a setniny pikenýrů (vpředu arkebuzíři, prapor, pikenýři, vzadu desátníci
  v půlzbroji, za setninou zavazadla).
- **Kap. 9** (017v–018r) – furýr jede napřed a předá šikovateli rozpis kvartýrů.
- **Kap. 10** (018r–019r) – pořadí ubytování (kapitán, praporečník, šikovatel, hudba, kapitánův desátek, strážní
  desátek …); furýr žádá kvartýry navíc, aby mohl ušetřit chudé.
- **Kap. 11** (019r–v) – střídání stráže po desátcích: kapitánův, pak arkebuzírské, pak pikenýrské, dokola.
- **Kap. 12** (019v) – jen nadpis (text na 020r).

## 2. Terminologie a rozhodnutí
- `{}` jen u tvarů glosáře (capitan, alferez, sargento, compañia, soldado(s), vandera, atambor(es), pifaro(s),
  arcabuzeros, piqueros, coseletes, alabardas, cabo(s) de esquadra, vanguardia, retaguardia, alojamiento, ballesta,
  exercito). Bez `{}` (v glosáři chybí): caporal, esquadra, furriel, bagajes, posada, poliça, vando, hileras,
  camaradas, guardia, Generales.
- **esquadra = desátek** (oddíl desátníka, asi 25 mužů – poznámka na 012r); **caporal = desátník**.
- **bagajes**: v kap. 2–3 „soumaři“ (rekvírovaná tažná a soumarská zvířata), od kap. 5 „zavazadla“ (poznámky 012r, 014v).
- **posada = kvartýr**, **poliça = ubytovací lístek**, **alojamiento = ubytování** (s odkazem na heslo „ležení“).
- **hilera = zástup** (podle kniha.yaml); **coseletes** = „muži v půlzbroji“.
- „en vanguardia / en retaguardia“ uvnitř jedné setniny = „vpředu / vzadu“ bez `{}` (podle Salazarova pravidla
  pro „týl“); u zavazadel v kap. 5 (předvoj/zadní voj vojska) se `{}`.
- Prouision Real → „Královská listina.“; „Muy P. Señor“ → „Velemocný pane“; „vuestra Alteza“ → „Vaše Výsost“;
  „V. Illustriss. y Reuerendiss. Señoria“ → „Vaše Jasnost a Důstojnost“; „Magestad Cesarea“ → „Jeho císařské Veličenstvo“.
- Jména v `cs` v moderní podobě (Luis Gutiérrez de la Vega, Juan Fernández de Herrera, Juan Zapata de Cárdenas,
  Fuenmayor, Juan Tomás), tvary tisku v poznámkách. „Capitan fulano“ → „kapitána N.“

## 3. Sporná místa
1. **012v** „para que **ellos** repartan sin que ningun official … se empodere“ – podmět nejasný (desátníci?
   obecní úředníci?), snad za „el los reparta“. Překlad neutrálně „aby se rozdělovaly, aniž by se … zmocnil“; poznámka.
   Členění: 12 v začíná novým odstavcem „Los quales …“ podle přepisu, věcně jde o pokračování kap. 2.
2. **016v** „Si la orden fuere de tres en tres, yra el atambor **a las tres hileras**“ → „půjde bubeník při třech
   zástupech“. Lze číst i „za třetí řadou“; poznámka.
3. **018v** „DARA la mejor posada al capitan“ – podmět chybí (šikovatel, nebo furýr) → „Nejlepší kvartýr dá
   kapitánovi“ (podmět ponechán nevyjádřený); poznámka.
4. **015v** „para que se de orden en la parte que ha de entrar, siguiendo con ellos la vandera“ → „aby se vydal
   rozkaz, kudy se má vstoupit, a [zavazadla] pak pokračovala s praporem“ – vztah „con ellos“ nejistý.
5. **010r** „la Magestad Cesarea“ – v roce 1569 Filip II. není císař; přeloženo doslova, poznámka (pozůstatek
   starší verze z doby Karla V., nebo panegyrika).
6. **005v** „las tales personas serian bien miradas“ – míněna patrně díla; přeloženo volněji („budou … dobře
   přijímána“), poznámka. **006r** „la magnanimidad con que tan grandes … Principes son tractados“ – přeloženo
   „velkodušnost, jaká se projevuje u tak velkých … knížat“, poznámka s doslovným zněním.
7. **008v** „no es mucho se auentajen a los encanecidos de cinquenta, … que a menos desto, no pueden venir sus
   cosas“ → „neboť jinak by jejich věci nemohly obstát“ – ironický, syntakticky volný úsek.
8. **012r** „sabiendo de los caporales lo que cada vno de sus esquadras por cuenta les dieren“ → „kolik [soumarů]
   jim podle počtu nahlásí každý muž z jejich desátků“.
9. **019v** „rescatando las posadas“ → „aby s nimi nekupčili“ (výměna kvartýrů / vymáhání výkupného); poznámka.
10. Tiskové chyby ponechané v `de` a vysvětlené poznámkou: 004r „del de Francisco“, 004v „secretatio“, „cathoca“,
    015v „alogamiento“, 017v „ha hazer“, 017v tečka uprostřed věty („… de arcabuzeros. Yra el bagaje“).

## 4. Ověřeno ve skenu
- Sken 14 (011v, 012r) a 15 (012v, 013r): text kap. 1–3 souhlasí s přepisem včetně „para que ellos repartan“ (12 v)
  a přetaženého „si.“ na konci 12 r. Jiná místa nebylo nutné ověřovat.

## 5. Návrhy do glosáře (glosar/jazyky/es.yaml)
| id | cs | španělské tvary | kategorie | pozn. |
|---|---|---|---|---|
| furyr (existující heslo „furýr“) | furýr | furriel, furrieles | hodnosti | doplnit es tvary k existujícímu heslu; poddůstojník, který napřed obstarává ubytování a vydává lístky |
| desatnik (existující) | desátník | caporal, caporales | hodnosti | doplnit tvary k heslu desátník |
| esquadra | desátek | esquadra, esquadras | útvary | oddíl desátníka (asi 25 mužů) ve španělské setnině; nezaměňovat se šikem (esquadron) |
| bagaje | zavazadla (soumaři) | bagaje, bagajes | služba | rekvírovaná tažná a soumarská zvířata obcí i zavazadla setniny (trén) |
| posada | kvartýr | posada, posadas | ležení | ubytování vojáka v domě |
| polica | ubytovací lístek | poliça, boleta, boletas | ležení | lístek opravňující k ubytování v určeném domě |
| zastup | zástup | hilera, hileras | šik | řada mužů za sebou (do hloubky); podle kniha.yaml |
| straz | stráž | guardia, guarda, cuerpo de guardia | služba | kniha.yaml: guarda / cuerpo de guardia = stráž / hlavní stráž |
| camarada | kamarádstvo | camarada, camaradas | služba | skupina vojáků sdílející byt a stravu |
| vando | vyhláška (bubnem) | vando, bando | služba | „echar vando“ = vyhlásit rozkaz |
| general | generál | general, generales | hodnosti | 010r „excelentes Generales“ (vrchní velitelé) |

Poznámka ke `kniha.yaml`: STRUKTURA už souhlasí s tiskem (Prouision 2 v – 4 v, věnování 5 r – 6 r, předmluva
6 v – 11 r). `predsadka` ale končí 010v, ačkoli 011r obsahuje konec předmluvy. Doporučení z prepis-A.md platí dál.

## 6. Osoby a místa pro rejstřík
- **Osoby:** Luis Gutiérrez de la Vega (autor); Filip II., král španělský; Karel V. / Maxmilián II. (nepřímo,
  „Magestad Cesarea“); Diego de Espinosa, kardinál, biskup sigüenzský, předseda Kastilské rady; Juan Fernández de
  Herrera, sekretář rady; Juan Zapata de Cárdenas, posuzovatel; Francisco de Vallejo, komorní písař a sekretář;
  členové rady licenciát Morillas, licenciát Fuenmayor, licenciát Juan Tomás, Dr. Gaspar de Quiroga, licenciát
  don Antonio de Padilla (y Meneses); Francisco del Canto, tiskař; Diego de Salazar (zmíněn v poznámce 007r).
- **Místa:** Medina del Campo, Madrid, Sigüenza, Španělsko, Afrika, Itálie; z titulatury Filipa II.: Kastilie,
  León, Aragonie, obojí Sicílie, Jeruzalém, Navarra, Granada, Toledo, Valencie, Galicie, Mallorca, Sevilla,
  Sardinie, Córdoba, Korsika, Murcia, Jaén, Algarve, Algeciras, Gibraltar, Flandry, Tyrolsko.
