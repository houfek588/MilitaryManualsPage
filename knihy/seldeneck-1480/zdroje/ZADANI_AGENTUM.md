# Společné zadání pro agenty – Philipp von Seldeneck, Kriegsbuch (rukopis BLB Karlsruhe, Cod. Durlach 18)

Projekt: `C:\Projects\RT\MilitaryManuals` (Windows; Python spouštěj `python -I`, v Pythonu nastav
`sys.stdout.reconfigure(encoding='utf-8')`; soubory zapisuj v UTF-8). Kniha: `knihy/seldeneck-1480`.
Nejdřív přečti: `PRAVIDLA_PREKLADU.md`, `knihy/seldeneck-1480/kniha.yaml` (hlavně `poznamky_k_prekladu`) a přehled
glosáře `python -I nastroje/glosar_io.py knihy/seldeneck-1480`.

Práce probíhá ve dvou krocích: **1. přepis** (agent `prepisovac`, strany `chybi_original` → `chybi_preklad`,
pole `cs` se nevyplňuje) a **2. překlad** (agent `prekladatel`, `chybi_preklad` → `prelozeno`).

## Zdroj: rukopis + Neubauerova edice
Originál je **rukopis z konce 15. století** (bastarda, několik písařů) – sám o sobě se spolehlivě číst nedá.
Text proto **přepisujeme z kritické edice**: Kurt Neubauer, *Das Kriegsbuch des Philipp von Seldeneck vom Ausgang
des 15. Jahrhunderts*, Diss. Heidelberg 1963 (strojopis). Rukopis slouží ke kontrole členění, hranic stran,
nadpisů, kreseb a sporných čtení.

- **Neubauer:** snímky stran `raw/seldeneck-neubauer/nNNN.jpg` (NNNN = strana PDF, 1500 px na šířku; **strana
  PDF = tištěná strana + 4**). Edice textu je na tištěných s. 66–122 = `n070.jpg` – `n126.jpg`. Otevři Readem;
  na drobnosti si vyřízni a zvětši část strany (PIL `crop` + `resize`) do **své podsložky scratchpadu**.
  Úplné PDF: `raw/1037994.pdf` (261 stran, bez textové vrstvy) – stačí snímky.
- **Uspořádání Neubauerovy strany:** vlevo na okraji **foliace rukopisu** („78r“, „79v“ …) u řádku, kde nová
  strana rukopisu začíná; **v textu značka `//`** přesně v místě začátku nové strany rukopisu; vlevo čísla řádků
  (5, 10, 15 …); pod čarou **kritický aparát** (poznámky k číslům řádků: „Hs.: …“ = čtení rukopisu, opravy,
  škrty, vpisky jinou rukou, „B.“ = basilejský originál přísahy). Úvodní ediční zásady (s. 64–65, `n068`–`n069`):
  zkratky rozepsány, velká písmena jen na začátku věty a u vlastních jmen, slova dělena a interpunkce podle
  moderního úzu, přehláska u `u` vypuštěna; i/j/y, u/v/w, cz/tz, zdvojené souhlásky, nadepsaná písmena a „etc.“
  ponechány.
- **Rukopis (BLB, IIIF):** snímek strany stáhni do své podsložky scratchpadu:
  `curl -s -A "Mozilla/5.0 (edition research)" -o <soubor>.jpg "https://digital.blb-karlsruhe.de/i3f/v20/<2055175+sken>/full/1400,/0/default.jpg"`
  (plné rozlišení 2754 × 3888: `full/full`; výřez: `<x>,<y>,<w>,<h>/<šířka>,`). Mezi požadavky dej krátkou
  pauzu; při chybě opakuj po několika sekundách. Po použití snímky maž (disk C: má málo místa).
- Strany jsou kostry (`stav: chybi_original`, `bloky: []`), pole `id`, `list`, `strana`, `sken` neměň.
  Strany: `078r` … `096r` (sken 169–205) a `101r` … `116r` (sken 215–245); **96v–100v jsou prázdné a nemají
  strany**. Sken = pořadí snímku v manifestu BLB, ID snímku = 2055175 + sken.

## Přepis (krok 1)
- **`de` = text Neubauerovy edice**, slovo od slova a znak od znaku, **včetně jeho pravopisu, malých písmen
  a interpunkce** (jtem / Jtem, vnnd, vff, dz, wagenburg, hauptman …). Nevynechávej, nemodernizuj, neopravuj podle
  vlastního čtení rukopisu.
- **Nepřepisuj:** čísla řádků, foliaci na okraji, značku `//`, odkazy na aparát, záhlaví a čísla stran edice.
- **Hranice stran:** text mezi dvěma značkami `//` patří na jednu stranu rukopisu (číslo listu je na okraji).
  Na prvním řádku každé strany **ověř podle snímku rukopisu**, že začíná stejnými slovy (první a poslední slova
  strany porovnej vždy). Nesouhlasí-li, rozhoduje rukopis – uveď to ve zprávě.
- **Odstavce** podle Neubauera (ten přebírá členění rukopisu; odstavce v rukopisu typicky začínají „Jtem“).
  Odstavec přes hranici stran: na další straně `pokracovani: true`. Slovo rozdělené přes hranici stran patří celé
  na stranu, kde končí.
- **Nadepsaná písmena:** o nad u → `ů` (u s kroužkem), e nad a / o / u → `aͤ`, `oͤ`, `uͤ` (kombinující e, U+0364),
  jiná nadepsaná písmena podobně kombinujícími znaky; pokud si nejsi jist, co strojopis ukazuje, podívej se do
  rukopisu a uveď to ve zprávě.
- **Nejisté čtení strojopisu** (slabý úhoz, přepsaný znak): rozhodni podle rukopisu a kontextu; zbývající
  nejistotu označ `[slovo?]` a uveď ve zprávě.
- **Nadpisy:** nadpis rukopisu (u Neubauera samostatný řádek, často s poznámkou v aparátu „Überschrift“)
  = blok `nadpis`. Úroveň 1 = začátek každé ze sedmi částí (viz `kniha.yaml`, STRUKTURA), úroveň 2 = nadpisy
  uvnitř části. **Začíná-li část bez nadpisu**, vlož na její začátek nadpis úrovně 1 v hranatých závorkách
  podle Neubauerova názvu části (např. `de: '[Eid der Kriegsknechte]'`) – překladatel k němu připojí poznámku, že
  nadpis je doplněn. Jiné nadpisy nevymýšlej.
- **Seznamy / výčty** (jména hejtmanů, rozdělení vozů, počty) podle Neubauera jako `odstavec`, nebo `seznam`, je-li
  v edici zřetelně řádkový výčet.
- **Kritický aparát:** do `de` ho nepiš. **Do zprávy** zapiš ke každé straně stručně (česky, vlastními slovy)
  věcně důležité položky: emendace (rukopis má X, Neubauer tiskne Y), škrty a vpisky jinou rukou, mezery
  v rukopisu, rozdíly proti basilejskému originálu přísahy, které mění smysl. Pravopisné drobnosti vynech. Tyto
  položky použije překladatel do poznámek.
- **Autorská práva:** Neubauerův edovaný text přebíráme (ochrana vědeckých edic vypršela). Jeho **aparát,
  komentář, úvod a glosář se nesmí kopírovat doslova** – jen stručně a věcně převyprávět s odkazem „(Neubauer)“.
  Snímky Neubauerovy práce se na web nedávají.

## Kresby z rukopisu
- Rukopis obsahuje kresby (šiky, vozové hradby a jejich sestavy – např. 95r, 95v, 96r; zkontroluj každou stranu
  dávky na snímku rukopisu). Každou kresbu vyřízni z IIIF v plném rozlišení (oblast `<x>,<y>,<w>,<h>`, šířka
  výstupu nejvýš 1400 px), ulož jako `knihy/seldeneck-1480/obrazky/obrazec-<sken>.jpg` (druhá na téže straně
  `obrazec-<sken>-2.jpg`), JPEG kvalita 85.
- Na místo kresby v toku textu vlož blok `typ: obrazek`, `soubor: obrazec-….jpg` a `popis:` – věcný český popis
  (co kresba znázorňuje, rozmístění, popisky a písmena v kresbě s jejich čtením podle Neubauera nebo rukopisu).
  Popisky, které Neubauer přepisuje jako text, patří do `de` souvisejícího odstavce, jak je má edice.
- Ozdobné iniciály a čmáranice na okraji nevyřezávej.

## Rozhodnuto po přepisu (závazné pro překlad)
- Přepis všech 68 stran je hotový (zprávy `zdroje/kontrola/prepis-A…D.md` – **přečti zprávu své dávky**: položky
  Neubauerova aparátu po stranách, rozdíly proti basilejskému originálu, sporná místa, osoby). `de` měň jen při
  zjevné chybě proti Neubauerovi / rukopisu a uveď to ve zprávě. Pomlčky „ - “ v `de` ponech (Neubauer), v `cs`
  piš „–“.
- **Nadpisy:** 78r – nadpis dopsaný jinou rukou („Philips von Seldenneck etc. verzaychenus der ordenung“) – v `cs`
  „Philipp ze Seldenecku atd. – sepsání řádu“ (smysl: soupis řádu vozové hradby) + poznámka (Neubauer: dopsáno
  jiným písařem). Doplněné nadpisy v hranatých závorkách (101r `[Feldbestellung der Reiterei]`, 111v
  `[Ordnung für große Heere und Schlachten]`) přelož také v hranatých závorkách („[Polní zřízení jízdy]“, „[Řád
  pro velká vojska a bitvy]“) + poznámka „Nadpis doplněn podle členění K. Neubauera; rukopis nadpis nemá.“
  Názvy částí: 2. řád vozové hradby, „Válečná přísaha spříseženců“ (87v), „Přísaha válečných pacholků“ (91v),
  „Válečný řád pěších vojsk“ (94r) – nadpisy z `de` přelož věrně, tyto názvy jen jako vodítko.
- **Adresát:** od 101r píše otec synovi **Friedrichovi** (Friderich von Seldenneck), na 114v zmíněn bratr Hans,
  který text zapsal. Neubauerův rodokmen: Philipp doložen 1460–1532, † 1534; syn Friedrich je jmenován
  v posledních dvou částech (před 1494). Oslovení „du / dir / dein“ = **tykání** („ty“, „tvůj“), „jr / euch“ =
  vykání podle `de`.
- **„Jtem“** na začátku odstavce = „Dále“ (u krátkých výčtových odstavců smíš vynechat; ne „Item“).
- **Terminologie (sjednocení):** hauff / hauffen / hauffenn = **houf** (odkaz `{hauffen}` apod. vede na heslo šik –
  to je v pořádku); ordenung = šik / sestava / řád podle smyslu (odkaz jen tam, kde jde o bitevní šik);
  **spis / spissenn: u pěchoty (94r–96r) = píka s odkazem; u jízdy (od 101r) = kopí BEZ `{}`** (tvar vede na píku);
  banner / panner = korouhev; venlein / fenlein / venlen = praporec; rennfelein = předvojová korouhev; glid /
  glider / glitt = řada (mužů); **zeil = řada vozů** (nové heslo), zeilfurer = vůdce řady; schliesflugel =
  uzavírací křídlo, rennflugel = předvojové křídlo (nová hesla); flugel = křídlo; spicz = špice; schuczen =
  střelci; wagenburgk = vozová hradba; wagenburgkmeister = **mistr vozové hradby** (jiné heslo než vozmistr =
  wagenmeister); zeug ve vozové hradbě = vozy, výstroj a děla (odkaz `{zeug}` smí být), **zeuck / zeug u jízdy =
  voj / průvod bez `{}`**; reysig = jízdní, reysiger zewck = jízda; eydegenossenn = spříseženci (nové heslo);
  beutt / bewtte = kořist (nové heslo); flegel = cep (nové heslo); heͤrschreier = vojskový herold (heslo herold);
  verlornn schuczenn = ztracení střelci (heslo ztracený houf); nochtraber / vortraber = zadní / přední jezdci;
  oͤrtterer = krajní jezdci (bez `{}`); rennkwe = „předjezdecká kráva“ (vysvětli poznámkou podle 106r).
- **Falešné shody glosáře – NIKDY neodkazuj:** jme (= ihm), thon / thonn (tun), woll (wohl), halten, schlagen,
  recht (právo, ne soud – odkaz jen u skutečného soudu), zehenn (deset), kernn, han, krafft, ler, wel, lauffen,
  basten, stat, maß, schaff(en), pessem, gassenn, stein, strick, troffen, mitteln, gang, horn, wirt.
- **Čísla:** římské číslice v `de` (iij hundertt, xlv) v `cs` arabsky. 81v: 12 000 (Neubauerova oprava, rukopis
  1200) + poznámka; 86v „funffzehen“ = 15 přelož doslova + poznámka (správně 16). Součty vozů a mužů ověř.
- **Basilejský originál přísahy (87v–91r):** do poznámek jen rozdíly, které mění smysl (chybějící přísahy,
  „sto mužů“ před a za korouhví, 1. osoba v B., „vorhüten“ – předvoj apod.), stručně a vlastními slovy.
- **111v** (Čechy, Polsko, Prusy, Rakousy): poznámka, že autor odkazuje na středoevropskou praxi vozových hradeb
  (husitská tradice) – věcně, bez spekulací. **116r** rady pro jezdce (muškátový ořech, kubeby, česnek, bertram,
  pálenka): poznámka k názvům.

## Překlad (krok 2)
- Věrný, čtivý (plynulost „středně“ – dlouhá souvětí řetězená „vnnd“ / „jtem“ rozděl na věty). Text je věcný,
  předpisový; „Jtem“ na začátku odstavce = „Dále“ / „Také“ (nebo vynech, kde to zní lépe – jednotně v dávce).
  Vynechané nutné doplnění do [hranatých závorek].
- Terminologie podle `kniha.yaml` a glosáře (`glosar/jazyky/de.yaml`); vzory v edici: **Solms 1559**
  (`knihy/solms-1559` – vozová hradba, jízda), **Fronsperger 1564** (`knihy/fronsberger-1564`), **Ott 1530**
  (`knihy/ott-1530`). Jde o vojenství 2. pol. 15. století – vozová hradba navazuje na husitskou taktiku, takže
  česká slova té doby jsou vítaná: **Haufe = houf** (odkaz `{haufen}` smí vést na heslo šik), **Wagenburg =
  vozová hradba**, **Wagenmeister = vozmistr**, **Hauptmann = hejtman**, **Gleve / Glene = kopí** (jízdní
  jednotka – rytíř s družinou; při prvním výskytu poznámka), **Spieß = kopí / píka** podle smyslu, **Schütz =
  střelec**, **Armbrust = kuše**, **Büchse = dělo / puška** podle smyslu (**Hakenbüchse = hákovnice,
  Tarrasbüchse = tarasnice, Steinbüchse = kamenné dělo**), **Büchsenmeister = puškař**, **Rennfahne = předvojová
  korouhev**, **Panier / Banner = korouhev**, **Fähnlein = praporec**, **Vorhut / Nachhut (Hinterhut) = předvoj /
  zadní voj**, **Spitz = špice**, **Reisige = jízda / jízdní pacholci**, **Fußvolk / Fußknechte = pěchota / pěší
  pacholci**, **Knecht = pacholek** (válečný pacholek), **Eid = přísaha**, **Eidgenossen = spříseženci** (Švýcaři;
  při prvním výskytu poznámka), **Marschalk = maršálek**, **Profos = profous**, **Trabant = drabant**, **Wacht =
  stráž**, **Lager / Feldlager = ležení**. Výchozí návrhy lze po přepisu upřesnit (oddíl „Rozhodnuto po přepisu“).
- `{Termín z edice}` **jen u termínů glosáře** (hodnosti, útvary, zbraně, šik a jeho části, vozová hradba,
  služba, ležení, žold), při prvním výskytu na stránce, tvar **přesně podle `de`** (tj. malými písmeny, jak je má
  Neubauer – glosář tvary porovnává bez ohledu na velikost písmen). Kontroluj
  `python -I nastroje/over_glosar_odkazy.py knihy/seldeneck-1480` a nefunkční odkazy na svých stranách oprav nebo
  odstraň (glosář needituj; chybějící pojem navrhni do zprávy).
- Čísla v `cs` arabsky; počty vozů, mužů a koní ověř (součty). Míry a měny ponech (Schuh = stopa, Rute = prut …).
- **Poznámky** (`[^n]` jen v `cs`): osoby a místa, reálie vojenství 15. stol. (vozová hradba, švýcarská
  přísaha, kopí jako jednotka), emendace a důležitá čtení z Neubauerova aparátu (stručně, vlastními slovy,
  „(Neubauer)“), doplněné nadpisy, nejasná místa. Stručně. Poznámky obsahující „: “ piš v YAML jako blok `|-`.
- Překladatel nastaví `stav: prelozeno`, kontrolor `stav: zkontrolovano`; `overeno_clovekem` zůstává `false`.

## Výstup
- Edituj jen strany své dávky; stranu před a za dávkou jen čti.
- Pomocné soubory a obrázky jen ve **vlastní podsložce scratchpadu**; ukládej stranu po straně (při přerušení
  se pokračuje od první strany, která ještě nemá cílový stav).
- Po dokončení: `python -I nastroje/over_strany.py knihy/seldeneck-1480 <id …> --prisne` – 0 chyb.
- Zprávu ulož do `knihy/seldeneck-1480/zdroje/kontrola/<prepis|preklad|revize>-<dávka>.md`: přehled stran
  (obsah stručně, rozsah na Neubauerových stranách), **položky aparátu po stranách** (u přepisu), nesoulady
  hranic stran nebo odstavců s rukopisem, kresby (soubor, popis), nejistá čtení, sporná místa (DE + CS + důvod),
  návrhy hesel (id, cs, německé tvary, kategorie, pozn), osoby a místa. Do odpovědi vrať shrnutí do 10 řádků.
