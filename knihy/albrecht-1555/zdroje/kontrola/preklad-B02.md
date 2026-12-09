# Zpráva k dávce B02 – albrecht-1555: rýmovaná předmluva a rejstřík

Strany: verse-1 až verse-12 (skeny 27–38, fol. [11] r – [16] v), rejstrik-1 až rejstrik-6 (skeny 39–44, fol. [17] r – [19] v).
Všech 18 stran je ve stavu `prelozeno`, `overeno_clovekem: false`. `over_strany.py … --prisne`: 0 chyb, 0 varování.
`over_glosar_odkazy.py`: na stranách dávky nezůstal žádný nefunkční odkaz `{…}`.

## Obsah
- **verse-1–12 – rýmovaná předmluva** („Hernach volget fast der gantze Jnhalt dises buchs …“, kaligrafická fraktura, 300 veršů
  ve dvojverších). Obsah: válka jen na obranu a k potrestání bezpráví (příklad Gedeona), náklady války, potřeby dělostřelectva,
  dobří hejtmani, zvědové, utajení záměrů, kázeň a výběr šikovatelů a praporečníků, tresty pro buřiče, spravedlnost mezi
  válečníky, volba místa k bitvě, polní děla a jízda, šlechta v předních řadách, křídla, bezpečí vojevůdce, ústup a
  zakopání, vozová hradba, obléhání a útok, šetření nebránících se, výzva ke čtení dějin. Končí na verse-12 třemi verši.
- **rejstrik-1–6 – rejstřík** („Volget ein kurtzer inhalt vnd bericht …“): 98 položek s čísly listů, jako `seznam`.
  V `cs` má každá položka odkaz `[[NNNr|…]]` a „fol. N“. Úplný seznam je níže.

## Rozhodnutí o přepisu a formátu
- **Verše**: rukopis nemá oddělené sloky. Dvojverší jdou bez přerušení přes všechny strany, proto je na každé stránce jeden blok
  `odstavec` (verše oddělené `\n`). Bloky verse-2 až verse-12 mají `pokracovani: true`, protože báseň je jeden souvislý celek
  bez mezer mezi slokami. Na hranicích verse-1/2, 10/11 a 11/12 pokračuje přes stránku i věta. Český překlad je prozaický,
  ale verš po verši, takže počet řádků DE a CS je shodný.
- **Koncové virgule veršů** přepisuji jako „/“. Bez koncového znaménka jsou dva první verše verse-1 a poslední verš verse-12. Kde písař napsal tečku (verse-3 „wachen.“, verse-6 „ringen.“, verse-12 „lehr.“), je přepsána tečka.
  „ꝛc“ v nadpisu předmluvy je přepsáno jako „etc.“; zdobný závěrečný tah po „ehr“ (verse-12) nepřepisuji.
- **u se znaménkem**: písař píše obloučkové / dvojčárkové znaménko nad u nejednotně a stejně pro u-oblouček i přehlásku.
  Podle kniha.yaml (ů → u, ü → ü) přepisuji „ü“ jen tam, kde jde o přehlásku (müh, für, darüber, müssen, büchsen, stück,
  fürnembsten), jinak „u“ (zu, gut, thut, darumb, kumbt, leut, beuelich). Znaménka nad o/a: „ö/ä“ (gröslich, bös, mänlich).
  Kde znaménko nevidím, píšu podle skenu bez něj (mogen, horen, bose).
- **Zkratky**: nosovková čárka rozepsána (ersten, Summa, Summari, prouiant ← prouiāt), `herꝛ` → herr.
- **Rejstřík**: tečkové vodítko nepřepisuji, „fol:“ ponechávám jen u prvních dvou položek, kde je v rukopisu napsané.

## Nejistá čtení a sporná místa
| strana | originál | čtení / překlad | proč |
|---|---|---|---|
| verse-2 | „Es sei den eim herren“ | eim (= einem) | m/n v minuskulích nejisté; dativ odpovídá smyslu |
| verse-2 | „Den nutz vnd der groste schatz“ | nutz | první písmeno vypadá jako m („mütz“), čtu n + u-oblouček |
| verse-2 | „Den das ist gar ein grosser gebrust / der kriegt zu schaden vnd verlust“ | „Neboť to je veliký nedostatek / a kdo tak válčí, přijde ke škodě a ztrátě.“ | syntax volná, „der“ může být i vztažné (poznámka na straně) |
| verse-4 | „schaft man neit“ | neit = nichts | rýmová forma |
| verse-4 | „vnd vmb des herrn eigen gut kriegen“ | „a nesahají po pánově vlastním statku“ | „kriegen“ = válčit i získat; poznámka |
| verse-6 | „so wach man platz vnd die gelegenheit gar eben“ | wach – „ať pečlivě sleduje“ | čtení jisté, smysl nejistý (snad chyba za „wäg“); poznámka |
| verse-8 | „er mag er noch mer als eine geben“ | „může jich svést ještě více než jednu“ | druhé „er“ snad chyba za „ir“; poznámka |
| verse-10 | „nu souil stacker schloss vnd stedt gemacht“ | nu = nun (nejisté, snad „mit“); stacker = chyba za starcker | poznámka |
| verse-11 | „man wer mit werhaft in der that“ | „ať se bojuje zbraní jen v boji samém“ | smysl nejasný; poznámka |
| rejstrik-2 | „Notschlangen“ | těžké kulveriny | iniciála N/R kaligraficky podobná („Rotschlangen“ by nedávalo smysl) |
| rejstrik-2 | „Basilisckus“ | bazilišek | písař píše „-sckus“ |
| rejstrik-3 | „Die andern arclarey personen mit iren vnd beuelichen“ | doplněno „úřady“ | písař vynechal slovo; poznámka |
| rejstrik-3 | „Puluerhütter 45“ | 45 | druhá číslice slabá, podobná sedmičce psané jako „ꝛ“; poznámka |
| rejstrik-4 | „Mass dardurch alle figuren … verjunget seindt“ | Mass (měřítko) | iniciála podobná W/N; smysl „Maß“ jasný |
| rejstrik-5 | „Mas der Sel vnd rutten“ | Sel = Seil? (provaz) | poznámka |

Všechna čísla listů v rejstříku jsem ověřil dvakrát ve výřezu ×3 sloupce čísel (sken 41) nebo ve výřezech ×2 (ostatní skeny).

## Odkazy na listy, které v edici nejsou
- **fol. 76** („Ein figur des gantzen Feldtzugs“): list 76 ve foliaci chybí. Skeny 196 a 197 (75 v, 77 r) jsou prázdné
  a obrazec celého tažení v rukopisu není (ověřeno ve skenech 195–198). Odkaz vede na nejbližší následující stranu **077v**.
  Je to poznámka na rejstrik-5.
- **fol. 77** („Wie man sich mit vortheil legern …“): 77 r je prázdná, kapitola „Dieweil man nun …“ začíná na 77 v. Odkaz
  vede na **077v**.
- **fol. 208** („Bericht des Türkischen Keisers Schlachtordnung“): 208 r je pravá polovina dvojstrany 207v (plán třetího
  ležení). Zpráva „Bericht – Nachdem dan in disem buche …“ začíná na fol. 209 r (sken 406). Odkaz vede na **209r**,
  vysvětleno v poznámce na rejstrik-6.
- Všechna ostatní id (001r–203r) existují.

## Terminologická rozhodnutí
- „Stadt vnd Regiment“ → „stav a zřízení“ (Stadt = Stand; glosář: stav ← stadt). V kniha.yaml je stejný nadpis
  na 001r / 015r volně parafrázován jako „řád …“. **Ke sjednocení s dávkami B03 a B04** (nadpisy na 001r, 015r, 035r).
- „Regiment“ ve významu útvaru („Der Ritterschaft / Reisigen / fusknecht Regiment“, „alle drei Regiment“) → „pluk“.
  Patří sem i dělostřelectvo jako jeden ze tří „Regiment“. „Ritterschaft“ → „rytířstvo“.
- „Hauffen“ → „houf“ podle kniha.yaml, bez `{}`, protože glosář má Hauffen/hauff pod heslem **šik**. To je rozpor
  s kniha.yaml (Haufen = houf), viz návrhy.
- „Kriegsrath / Krigsrath“ (sbor) → „válečná rada“ bez odkazu, podle kniha.yaml.
- „geschoss“ ve verších → střelba / děla (verse-3), „puluer vnd geschoß“ → prach a střelivo.
- „stürmen / sturm“ → útočit / útok (✗ šturm). „knecht“ → knecht (voják) ve verse-7, ale „vil knecht“ u zbrojmistra
  (verse-3) → pacholci (pomocníci).
- „Mortir oder morser“ → „mortiry neboli moždíře“ (glosář obojí vede jako moždíř).

## Návrhy do glosáře (glosář jsem neupravoval)
| heslo (id/cs) | nový tvar | pozn. |
|---|---|---|
| dělostřelectvo | Arclarey, arclarey, arclarei, Arclarei | základní tvar tohoto rukopisu, v glosáři chybí (kniha.yaml ho uvádí) |
| šik / houf | Hauffen, hauffen, hauff | v kniha.yaml Haufen = houf, glosář je má pod „šik“ – rozhodnout; pro Albrechta navrhuji knižní heslo „houf“ |
| šarfmece | scharffe metzen | rejstrik-2 |
| bazilišek | Basilisckus | rejstrik-2 |
| pokladník | Pfeningmeisters, Pfeningmeister | rejstrik-3 |
| šancíř | Schantzpaurn | rejstrik-3 |
| stopa | werkschuchs, werkschuch | rejstrik-5 |
| proviant | profiant | rejstrik-6 |
| blida | bleiden | verse-11 |
| žebřík (útočný) | leittern | verse-11 |
| zvěd / zprávy od zvědů | kuntschaft, kuntschafft | verse-4, verse-10 (ve smyslu zpravodajství) |
| (nové) rytířstvo | Ritterschaft, Ritterschafft | těžká šlechtická jízda jako jeden ze tří „Regiment“ |
| (nové) míra / provaz | Sel (Seil?) | rejstrik-5, ověřit v textu na fol. 69 |

## Osoby a místa pro rejstřík
- Gedeon (rukopis „Gedion“), soudce Izraele – verse-2.
- Izrael („kinder von Jsrahel“) – verse-2.
- Římané („Römern“) – verse-3.
- turecký císař („Türkischer Keiser“, tj. osmanský sultán) – rejstrik-6.

## Hranice dávky
- Před dávkou: venovani-15 (fol. [10] r, B01, zatím bez přepisu). [10] v není založena (prázdná). verse-1 začíná novým
  nadpisem, nic nepokračuje.
- Uvnitř: báseň běží souvisle přes verse-1 až verse-12. Věty pokračují přes hranici stran verse-1 → 2
  („missfelt / Es sei den …“), verse-10 → 11 („die wehr zerreiss / Mit geschütz …“) a verse-11 → 12 („geschlecht getzirt /
  das ir nicht mer vergessen wirt“).
- Za dávkou: rejstrik-6 končí rejstřík. 001r (B03) začíná novým oddílem.

## Úplný seznam kapitol podle rejstříku (pro další dávky)
Čísla = původní foliace, odkaz = id strany v edici.

| fol. | odkaz | originál | překlad |
|---|---|---|---|
| 1 | 001r | Stadt vnd Regiment einer gantzen besatzung der schlösser | Stav a zřízení celé posádky hradů |
| 1 | 001r | Was die fünff wesentlichen stück einer ieden besatzung sein | Jakých pět podstatných součástí má každá posádka |
| 1 | 001r | Was in der besatzung die trostlichste zuuersicht sey | Co je v posádce nejspolehlivější oporou |
| 3 | 003r | Artickelbrief vnd eid aller personen in der besatzung. | Artikulní list a přísaha všech osob v posádce |
| 4 | 004r | Wieuil notwendiger personen in ein besatzung gehoren | Kolik nezbytných osob patří do posádky |
| 5 | 005r | Weibs personen so in einer besatzung vonnothen sein | Ženy, jichž je v posádce zapotřebí |
| 5 | 005r | Wie es in der besatzung mit dem geschütz gehalten wirdt | Jak se v posádce zachází s děly |
| 7 | 007r | Wie man den Krigsrath besetzen soll | Jak se má obsadit válečná rada |
| 7 | 007r | Wie man die wach besetzen soll | Jak se má obsadit stráž |
| 10 | 010r | Wo man aus gedrangter noth aufgeben mus | Když je třeba se z tísnivé nouze vzdát |
| 11 | 011r | Wie man mit ehren abziehen soll | Jak se má se ctí odtáhnout |
| 13 | 013r | Der kriegsleuth prouiant | Proviant válečníků |
| 15 | 015r | Stadt vnd Regiment der arclarey | Stav a zřízení dělostřelectva |
| 17 | 017r | Wie der Krigsrath besetzt sol werden | Jak má být obsazena válečná rada |
| 18 | 018r | Alles grobe geschütz mit iren namen auch darbey raum vnd platz zubehorung vnd vnkosten | Všechna těžká děla s jejich jmény, k tomu místo a prostor, příslušenství a náklady |
| 18 | 018r | Das erste geschlecht die scharffe metzen | První druh: šarfmece |
| 19 | 019r | Das ander geschlecht Basilisckus | Druhý druh: bazilišek |
| 19 | 019r | Das dritte geschlecht Nachtigallen | Třetí druh: slavíci |
| 20 | 020r | Das viert geschlecht Singerin | Čtvrtý druh: zpěvačky |
| 21 | 021r | Das fünft geschlecht Cartaunen | Pátý druh: kartouny |
| 21 | 021r | Das sechste geschlecht Grosse feurbüchsen | Šestý druh: velké ohnivé moždíře |
| 22 | 022r | Das sibendt geschlecht grosse Mortir oder morser | Sedmý druh: velké mortiry neboli moždíře |
| 23 | 023r | Das acht geschlecht Notschlangen | Osmý druh: těžké kulveriny |
| 23 | 023r | Das feldtgeschütz vnd das neunte geschlecht seindt feldschlangen | Polní děla; devátým druhem jsou polní kulveriny |
| 24 | 024r | Das zehende geschlecht halbe Cartaunen | Desátý druh: poloviční kartouny |
| 25 | 025r | Das eilfte geschlecht halbe schlangen | Jedenáctý druh: poloviční kulveriny |
| 25 | 025r | Das zwelfte geschlecht halbe mortir oder morser | Dvanáctý druh: poloviční mortiry neboli moždíře |
| 26 | 026r | Das dreitzehende geschlecht kleine feuerbüchsen | Třináctý druh: malé ohnivé moždíře |
| 26 | 026r | Das viertzehende geschlecht kleine mortir | Čtrnáctý druh: malé mortiry |
| 27 | 027r | Das fünftzehende geschlecht falkonet | Patnáctý druh: falkonety |
| 28 | 028r | Summa aller stück in meinem anschlag | Souhrn všech kusů v mém rozpočtu |
| 28 | 028r | Alle munition wagen zu allem vorgemeltem geschütz | Všechny vozy s municí ke všem výše uvedeným dělům |
| 30 | 030r | Alle schifbrucken mit iren wagen | Všechny lodní mosty s jejich vozy |
| 31 | 031r | Taffel zu dem grossen geschütz darin angetzeigt wirt zu einem ieden stück auch summa der stück wieuil sie raum vnd platz müssen haben | Tabulka k těžkým dělům, v níž je ke každému kusu i k jejich součtu uvedeno, kolik místa a prostoru potřebují |
| 35 | 035r | Des obersten zeugmeisters Stadt vnd Regiment auch wie derselbig gehalten sol werden | Stav a zřízení nejvyššího zbrojmistra, též jak má být dodržováno |
| 35 | 035r | Des Zeugmeisters bestallung | Služební list zbrojmistra |
| 36 | 036r | Artickel darauf der oberste Zeugmeister bestelt vnd schweren soll | Artikuly, na něž je nejvyšší zbrojmistr přijímán do služby a na něž má přísahat |
| 36 | 036r | Pfeningmeisters oder Zalschreibers der arclarei eid den er dem krigsherren schweren sol | Přísaha pokladníka neboli platebníka dělostřelectva, kterou má odpřisáhnout válečnému pánovi |
| 37 | 037r | Die andern arclarey personen mit iren vnd beuelichen | Ostatní osoby dělostřelectva s jejich úřady a povinnostmi |
| 37 | 037r | Des Zeugmeisters leutenampt | Zbrojmistrův poručík |
| 37 | 037r | Schantzmeisters beuelich | Povinnosti šancmistra |
| 38 | 038r | Schantzpaurn | Šancíři |
| 39 | 039r | Zeugwarten beuelich | Povinnosti zbrojního správce |
| 41 | 041r | Taxt so vor die geschossenen kugel wirt gegeben | Sazba, která se platí za vystřelené koule |
| 42 | 042r | Der geschirmeister beuelich vnd ampt | Povinnosti a úřad vozmistrů |
| 43 | 043r | Ledige oder vbrige pferdt zu der arclarey in tieffen wegen vorzuspannen | Volní neboli nadbyteční koně při dělostřelectvu k přípřeži na hlubokých cestách |
| 45 | 045r | Profosen der arclarei ampt vnd beuelich | Úřad a povinnosti profousa dělostřelectva |
| 45 | 045r | Puluerhütter | Strážce prachu |
| 46 | 046r | Die zeugdiener | Zbrojní služebníci |
| 46 | 046r | Der schneller beuelich | Povinnosti zvedačů |
| 48 | 048r | Alle verampte personen der Arclarei | Všechny osoby s úřadem při dělostřelectvu |
| 48 | 048r | Summari des gantzen vnkostens der arclarei | Souhrn celkových nákladů dělostřelectva |
| 48 | 048r | Der vbrige vnkosten der arclarei | Ostatní náklady dělostřelectva |
| 48 | 048r | Wagenburg wagen sampt iren kosten vnd raum | Vozy vozové hradby i s jejich náklady a prostorem |
| 49 | 049r | Wie man das geschütz in ordnung füren soll | Jak se mají děla vézt v pořádku |
| 51 | 051r | Die freiheit der arclarey | Výsady dělostřelectva |
| 51 | 051r | Des Zeugmeisters freiheit vnd prouiant | Výsady a proviant zbrojmistra |
| 52 | 052r | Büchsenmeister freiheit vnd prouiant | Výsady a proviant puškařů |
| 52 | 052r | Schantzmeisters prouiant | Proviant šancmistra |
| 52 | 052r | Summa aller vnkosten auf die arclarey auch wagenburg wagen vnd aller irer zubehorung | Souhrn všech nákladů na dělostřelectvo, též na vozy vozové hradby a na všechno jejich příslušenství |
| 52 | 052r | Summa alles raums vnd platz der arclarei mit aller irer zubehorung | Souhrn veškerého prostoru a místa dělostřelectva se vším jeho příslušenstvím |
| 53 | 053r | Der Ritterschaft Regiment | Pluk rytířstva |
| 53 | 053r | Die empter sampt iren namen in der Ritterschaft Regiment | Úřady s jejich názvy v pluku rytířstva |
| 55 | 055r | Summa des gantzen vnkostens auf der Ritterschafft Regiment | Souhrn celkových nákladů na pluk rytířstva |
| 55 | 055r | Der Reisigen wagen vnd irem vnkosten | Vozy jízdy a jejich náklady |
| 55 | 055r | Summa des vnkostens sampt den wagen auff einen monat der Reisigen Regiment | Souhrn nákladů pluku jízdy i s vozy na jeden měsíc |
| 55 | 055r | Raum vnd platz der Reisigen sampt iren wagen | Prostor a místo jízdy i s jejími vozy |
| 56 | 056r | Die taffel der Reisigen | Tabulka jízdy |
| 59 | 059r | Mass dardurch alle figuren vnd hauffen verjunget seindt | Měřítko, v němž jsou všechny obrazce a houfy zmenšeny |
| 60 | 060r | Der fusknecht Regiment | Pluk pěchoty |
| 61 | 061r | Artickel darauf die obersten bestelt sollen werden | Artikuly, na něž mají být přijímáni plukovníci |
| 61 | 061r | Aller vnterheuptleut bestallung | Služební listy všech podřízených hejtmanů |
| 63 | 063r | Der vnterheuptleuth besoldung | Žold podřízených hejtmanů |
| 63 | 063r | Die gemeinen vber vnd doppel soldt so auf ein fendlein gehn | Obvyklé přeplatky a dvojité žoldy, které připadají na jeden praporec |
| 64 | 064r | Des gantzen Regiments vbersöldt | Přeplatky celého pluku |
| 64 | 064r | Eydt der musterherren | Přísaha přehlídkových komisařů |
| 65 | 065r | Die andern Regiments personen | Ostatní osoby pluku |
| 65 | 065r | Summa des vnkostens der fusknecht Regiment auf ein monat lang | Souhrn nákladů pluku pěchoty na jeden měsíc |
| 65 | 065r | Raum vnd platz der fusknecht Regiment | Prostor a místo pluku pěchoty |
| 65 | 065r | Summa des vnkostens auf alle drei Regiment | Souhrn nákladů na všechny tři pluky |
| 65 | 065r | Summa des gantzen raums der dreier Regiment meines vberschlages | Souhrn celého prostoru tří pluků podle mého propočtu |
| 66 | 066r | Artickelbrief darauf alle kriegsleut schweren sollen | Artikulní list, na který mají přísahat všichni válečníci |
| 69 | 069r | Tafeln der fusknecht / darin man findet raum vnd platz / auch wieuil in ein glidt / vnd wieuil glider hindereinander | Tabulky pěchoty, v nichž se najde prostor a místo, též kolik jich patří do jedné řady a kolik řad za sebou |
| 69 | 069r | Mas der Sel vnd rutten / auch die leng meines werkschuchs | Míra provazu a prutů, též délka mé stopy |
| 73 | 073r | Wie die drei Regiment beisamen im feldtzug ziehen sollen / vnd zum ersten alle empter | Jak mají tři pluky táhnout společně na tažení, a nejprve všechny úřady |
| 76 | 077v | Ein figur des gantzen Feldtzugs | Obrazec celého tažení |
| 77 | 077v | Wie man sich mit vortheil legern / vnd im leger halten soll | Jak se výhodně utábořit a jak si v ležení počínat |
| 78 | 078r | So man vor Stedt / schlösser oder wider den feind ziehen wil | Když se chce táhnout před města, hrady nebo proti nepříteli |
| 79 | 079r | Ordnung zum treffen | Šik ke střetnutí |
| 81 | 081r | Wie man sich halten soll / so eine schlacht gewunnen wirt | Jak si počínat, když je bitva vyhrána |
| 82 | 082r | Alle profiant | Veškerý proviant |
| 83 | 083r | Alle fütterung | Veškerá píce |
| 85 | 085r | 42 figuren der Schlachtordnung mit sampt iren berichten | 42 obrazců šiků spolu s jejich výklady |
| 171 | 171r | 11 figuren dardurch alle geuierte ordnung vnd hauffen verendert mögen werden in andere formen | 11 obrazců, jimiž lze všechny čtverhranné šiky a houfy přeměnit v jiné tvary |
| 181 | 181r | 10 figuren zu den wagenburgen / wie man die ordentlich einfüren sol / vnd beschliessen / mit Jren berichten | 10 obrazců k vozovým hradbám: jak se mají řádně zavádět a uzavírat, s jejich výklady |
| 201 | 201r | Tafel zu den wagenburgen wieuil man wagen zu einem ieden raum vnd beschlus haben mus | Tabulka k vozovým hradbám: kolik vozů je třeba na každý prostor a uzávěr |
| 203 | 203r | Dreierlei figurn der leger mit wagenburgen beschlossen vnd vnderschieden | Trojí obrazce ležení uzavřených a rozdělených vozovými hradbami |
| 208 | 209r | Bericht des Türkischen Keisers Schlachtordnung | Zpráva o šiku tureckého císaře |
