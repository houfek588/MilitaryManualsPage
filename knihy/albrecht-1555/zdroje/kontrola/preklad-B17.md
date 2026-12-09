# Zpráva k dávce B17 – albrecht-1555: obrazce vozových hradeb 1–6

Strany: 181r, 181v, 183r, 183v, 185r, 185v, 187r, 187v, 189r, 189v, 191r, 191v (skeny 363–379; 182 v, 184 v, 186 v, 188 v, 190 v
a 192 v nejsou založeny, protože jsou prázdné). Všech 12 stran má `stav: prelozeno` a `overeno_clovekem: false`.
`over_strany.py … --prisne`: 12 stran, 0 chyb, 0 varování. `over_glosar_odkazy.py`: na stranách dávky žádný nefunkční odkaz
(zbylé 3 nefunkční odkazy jsou na 149r, 151r a 153r z jiné dávky).

## Obsah
- **181r** – nadpis oddílu „Volgen etzliche figuren … zu den wagenburgen“ (obrazce k vozovým hradbám, v rejstříku „10 figuren zu
  den wagenburgen“, fol. 181) a **první obrazec**: pochodové uspořádání 12 řad vozů (6 + 6), mezi nimi pruh 4½ provazu, vpředu
  prostranství 12½ provazu pro šik, uzavření čela řetězy. Na konci autor vysvětluje, že další obrazce kreslí jen zdvojenými
  čarami s tečkami místo malovaných vozíků.
- **181v** (dvojstrana 181 v – 182 r) – kolorovaný nákres 12 řad malovaných vozíků s odstupňovanými konci a uzavřeným čelem.
- **183r** – **druhý obrazec**: dvojitý čtverhranný uzávěr čtyřmi řadami vozů, potom obecné pravidlo, jak zjistit obvod
  (krokem koně nebo odkrokováním), jak řady vozů dělit napůl a jak předjezdci sypou chrastí, otruby nebo řezanku jako značku pro vozky.
- **183v** – nákres: čtyři řady vozů ke dvěma soustředným červeným čtvercům a ke dvěma protáhlým obdélníkům.
- **185r / 185v** – **třetí obrazec**: trojúhelníkový uzávěr se stejnou plochou jako čtverec; nákres se dvěma soustřednými trojúhelníky.
- **187r / 187v** – **čtvrtý obrazec**: dvojitý kruhový uzávěr; nákres se dvěma soustřednými kruhy.
- **189r / 189v** – **pátý obrazec**: protáhlý okrouhlý (oválný) uzávěr; nákres se dvěma soustřednými ovály.
- **191r / 191v** – **šestý obrazec**: dvojitý šestiúhelníkový uzávěr se sedmi vnitřními prostranstvími (pro tři pluky, válečného
  pána, poplachové shromaždiště, trén atd.); nákres se třemi šestiúhelníky a šesti lichoběžníkovými poli.

## Rozhodnutí o přepisu a formátu
- **Úrovně nadpisů**: „Volgen etzliche figuren … wagenburgen“ (181r) má `uroven: 1`, protože začíná nový oddíl. 180v končí
  předchozí oddíl slovy „Also seindt meines verhoffens vorgemelte figuren genugsam erklert“ a rejstřík vede fol. 181 jako
  samostatnou položku. Nadpisy „Volget die erste … sechste figur“ mají `uroven: 2`. **Pozor:** kniha.yaml uvádí 171r–199v jako
  jeden oddíl o „přeskupování šiků“. Ve skutečnosti 171r–180v obsahuje 11 obrazců přeskupování šiků a od 181r jde o vozové hradby.
  Úrovně je proto třeba sjednotit s dávkou 171r–180v.
- **Nadpis „Volget die dritte“ atd.**: slovo „figur“ je drobně připsané pod kaligrafický nadpis, takže je přepisuji jako
  „Volget die dritte figur“.
- **Členění**: 181r má dva odstavce. Hranice je před „Es sollen auch die wagen …“, kde je předchozí řádek zřetelně kratší.
  Na 183r jsou dva odstavce oddělené mezerou. Ostatní strany mají po jednom odstavci.
- **Míra „Sel“** je přeložena jako **provaz** (podle zadání; 1 provaz = 10 prutů, 1 prut = 14 stop). Přepočty 4½ a 12½ provazu
  na pruty a stopy jsou v poznámce na 181r. **Ke sjednocení:** 059v ponechává „sel“ a 069r překládá „provazec“.
- **„beschluss“** překládám jako **uzávěr** (uzavřený obvod vozové hradby), „vnterschiedt“ jako **přepážka**, „vierung“ jako
  čtyřhran, „vberlengt“ jako protáhlý, „rundung“ jako kruh, ovál, „driangel“ jako trojúhelník (glosář), „spatium“ jako prostor (bez `{}`).
- **Kresby** jsou bez písmen a popisků. Na všech nákresech od 183v jsou vozy znázorněny zdvojenými černými čarami s tečkami
  (jak říká 181r) a obvody uzávěrů jsou kresleny červeně. Úseky obvodu mezi ústími řad jsou tečkované (ověřeno ve výřezech).
  Počty vozů jsem nepočítal, protože je spolehlivě spočítat nelze.
- **Ověřené poměry v kresbách** (měřeno na skenech v px, jen orientačně, uvedeno v poznámkách a popisech):
  - 181v: vzdálenost krajních řad k vzdálenosti vnitřních řad je 425 : 150 ≈ 2,8, text dává 12½ : 4½ ≈ 2,8.
  - 183v: plocha vnějšího čtverce k ploše vnitřního ≈ 2 : 1.
  - 187v: poloměry kruhů ≈ 174 : 124 (√2).
  - 185v: vnitřní trojúhelník má přibližně stejnou plochu jako vnitřní čtverec z 183v.
  - Kresby tedy odpovídají tvrzení textu, že pás mezi čarami pojme tolik co vnitřní prostor.
- **Vodoznak**: na 181v, 183v a 189v prosvítá slabý obrys, patrně vodoznak papíru (koruna nad hlavou, zřetelný i na prázdné
  dolní části 180v). V popisech je zmíněn jako „patrně vodoznak“.

## Nejistá a sporná místa
| strana | originál | čtení / překlad | proč |
|---|---|---|---|
| 181r | „ein drey oder vier wol bas dahinten lassen“ | bas (= baß, dále) → „o nějaké tři nebo čtyři [vozy] více vzadu“ | b/d nejisté; „das“ by nedávalo smysl |
| 181r | „wol an grossen schaden“ | an = ohne → „bez velké škody“ | poznámka |
| 181r | „fortell inhelt“ | fortell = Vorteil → „výhodné postavení“ | poznámka |
| 181r | „mit ketten oben durch die leitern oder durch die fassung“ | žebřiny / rám | „fassung“ (rám či korba vozu) je významově nejisté, poznámka |
| 181r | „das allemal des einen fürmans pferdt neben des andern fürmans seinem wagen gehe“ | doslovně | nejasné, zda jde o vozy těsně za sebou v řadě, nebo o posun mezi sousedními řadami; poznámka |
| 181r | „zuuorn“ | vpředu | zuvorn = vorne |
| 183r | „vonn dem platz“ | vonn | písař píše nn |
| 183r | „der bey im laufft“ | „který běží vedle něho“ | |
| 183r | „streuchlein … kleien oder hechsel“ | chrastí … otruby nebo řezanka | |
| 189r | „Volget die fünfte“ | fünfte | ve fraktuře nadpisu je jen jedno f před t |
| 191r | „mit den inersten zweien zeilen“ | inersten (= innersten) | jen tři minimy, ponecháno podle rukopisu |
| 191r | „welche man soll hineinen lassen faren“ | hineinen = hinein | patrně písařské zdvojení; poznámka |
| 191r | „vnd mugen alle mittel pletz … vnd nachmals alle mittel pletz … beschliessen“ | vyšinutá vazba, doplněno „[obsadit]“ | poznámka |
| 191r | „Trosplatz etc. anders itzlich sunderlich abgescheiden“ | „místo pro trén atd. má být jinak každé zvlášť odděleno“ | „anders“ volně navazuje |
| 191r | „21“ pod textem | nepřepsáno | patrně značka složky nebo pozdější číslo; zmíněno v poznámce |

## Návrhy do glosáře (glosář jsem neupravoval)
| heslo (cs) | tvar | kategorie | pozn. |
|---|---|---|---|
| (nové) provaz | Sel, sel, Seil | míra | 1 provaz = 10 prutů = 140 stop (fol. 69 r); sjednotit 059v („sel“) a 069r („provazec“) |
| (nové) uzávěr (vozové hradby) | beschluss, beschlus | opevnění / vozová hradba | uzavřený obvod vozové hradby, do něhož se zavádějí řady vozů |
| (nové) přepážka (vozové hradby) | vnterschiedt, vnterschidt | vozová hradba | vnitřní dělení vozové hradby na samostatná prostranství |
| řada vozů | zeilen | vozová hradba | odkaz `{zeilen}` už funguje (normalizace), tvar by šel přidat výslovně |
| (nové) předjezdec | vorreutter | vozová hradba | jezdci, kteří sypáním značí vozkům dráhu uzávěru (183r) |
| (nové) potraviny | vitalie | proviant | lat. victualia (181r) |
| (nové) výhoda, výhodné postavení | fortell, fortel | taktika | Vorteil (181r) |

## Osoby a místa pro rejstřík
Žádná vlastní jména se v dávce nevyskytují.

## Hranice dávky
- **Před dávkou**: 180v (B16, dosud bez přepisu) končí předchozí oddíl závěrečnou větou. 181r začíná novým oddílem, nic nepokračuje.
- **Uvnitř**: každý obrazec má text na rectu a nákres na následující dvojstraně. Věty přes hranici stran nepřecházejí.
- **Za dávkou**: 193r začíná novým nadpisem „Volget die sibende figur“.
