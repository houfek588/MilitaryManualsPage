# Překlad – dávka A2 (013r–022v, skeny 33–52)

Machiavelli, *Libro della arte della guerra* (Florencie 1521), závěr knihy I. Text jsem přepsal ze skenů,
tedy z náhledů 246/256 × 441 px. Každou stranu jsem rozřezal na 4 pruhy a zvětšil je 4×. Pro čtení jsem
použil i `zdroje/wikisource/02-libro-primo.txt`. Všech 20 stran má `stav: prelozeno`
a `overeno_clovekem: false`. Kontrola `over_strany.py … --prisne` hlásí 0 chyb a 0 varování.

## Přehled stran

| strana | sken | obsah |
|---|---|---|
| 013r | 33 | Začíná slovem „sapere“ (dělení *sa-/pere* z 012v). Fabrizio končí výklad o králi, který potřebuje rádce pro mír i pro válku. Cosimo prosí o pokračování. Fabrizio začíná soustavný výklad: cílem je vyhrát bitvu (giornata), a k tomu je třeba muže najít, ozbrojit, uspořádat, vycvičit, ubytovat a postavit proti nepříteli. |
| 013v | 34 | Důležitost bitvy. Pojem *deletto*, tj. odvod (lat. dilectus). Teorie podnebí podle Vegetia a její odmítnutí: každý stát má brát vojáky z vlastní země. |
| 014r | 35 | Odvod je možný jen z poddaných. Dobrovolníci jsou nejhorší lidé a jejich najímání není odvod, ale *soldare fanti*. Výjimkou je Německo („la Magna“). |
| 014v | 36 | Řada krátkých replik: brát z venkova (contado), nebo z města? Pěšáky z venkova, jezdce z měst. Věk 17–40 let, při doplňování 17 let. |
| 015r | 37 | Florentská *ordinanza* (domobrana). Cosimo shrnuje námitky odpůrců: domobrana je buď neužitečná, nebo nebezpečná svobodě. Uvádějí Římany, Benátky a francouzského krále. |
| 015v | 38 | Fabrizio vyvrací námitku nezkušenosti a donucení: navrhuje střední cestu mezi donucením a dobrovolností. |
| 016r | 39 | Porážka domobranu nevyvrací. Vlastní zbraně svobodu chrání: Řím byl svobodný 400 let, Sparta 800. Cizí zbraně jsou nebezpečnější. |
| 016v | 40 | Francesco Sforza. Benátčané a markrabě mantovský (Vicenza). Kapitán námořní a pozemní. Na straně je kustoda „non soldarono“ (konec archu b), kterou jsem vynechal. |
| 017r | 41 | Římané v punských válkách. Chyba benátského zřízení. Francouzský král. Zbraně je možné zřídit jen cestou domobrany. Třídy Servia Tullia. |
| 017v | 42 | Návrat k odvodu. Řemesla vhodná a nevhodná podle Vegetia. Jak poznat způsobilost: podle zkušenosti, nebo podle dohadu. |
| 018r | 43 | Dohad z věku, řemesla a vzhledu (Pyrrhos, Caesar, tělesné znaky podle Vegetia). Mravy. Úvod k římskému odvodu legií. |
| 018v | 44 | Odvody k okamžitému a k pozdějšímu použití. Švýcaři. Tironové a jejich učitel (Maximinus). Vojenská cvičení ve svobodném Římě. |
| 019r | 45 | Polybiův popis odvodu: 24 tribunů, losování tribus, rotační výběr po čtyřech mužích do čtyř legií. |
| 019v | 46 | Cosimova otázka, zda je lepší malý, nebo velký počet mužů v domobraně. Fabrizio začíná odpovídat ve prospěch velkého počtu (příklad Toskánska). |
| 020r | 47 | Je lepší vzít všechny a vybírat později. Domobrana lidi nezatěžuje, protože se cvičí ve sváteční dny. Platit domobranu v době míru není možné. |
| 020v | 48 | Příklad 5000 pěšáků a 10 000 dukátů měsíčně. Velký počet dává vážnost i volnost v rozhodování. |
| 021r | 49 | Rozptýlení zapsaných mužů po zemi. Cosimova námitka, že domobrana vyvolá nepokoje. Fabrizio rozlišuje nepokoje uvnitř domobrany a výtržnosti proti jiným. |
| 021v | 50 | Veřejný velitel místo stranického předáka. Velitel nemá velet ve svém rodném kraji a velitelé se mají každý rok střídat. Příklad Asýrie a Říma. |
| 022r | 51 | Římští císaři, kteří velitele nestřídali. Hadrianus, Marcus, Severus. Cosimo se omlouvá za odbočku. |
| 022v | 52 | Odvod jezdců (u Římanů 300 na legii, 600 na konzulské vojsko). Domobrana jízdy a plat na koně. **Konec knihy I**: strana končí „… si preparano.“, pod tím je prázdno (jen prosvítající rub). Kniha II začíná na 023r (sken 53, ověřeno). |

Hranice stran: 012v končí „quanto per sa-“, celé slovo „sapere“ je proto na 013r. Slova rozdělená přes
hranici stran jsem vždy přesunul celá na stranu, kde končí: „rappre-“ (013r/013v), „trouar-“ (017v/018r),
„magi-“ (018v/019r) a „sodis-“ (020r/020v). Všechny odstavce přecházející přes
hranici stran mají `pokracovani: true`. Na 022v je první blok („Et prima che io descenda …“)
pokračováním Fabriziovy repliky z 022r, a proto má také `pokracovani: true`.

## Rozhodnutí o přepisu (sjednotit s ostatními dávkami)
- **Dvě podoby „et“:** tisk má malé „&“ a velký ozdobný znak podobný „Æ/Œ“. Ten stojí skoro vždy na
  začátku věty nebo věty vedlejší, i za čárkou, např. „, Æ quando“ nebo „Æ il mio Re“. Velké verzálky tisku
  jsou přitom antikové (vzpřímené), takže ozdobný znak není kurzivní „E“, ale ligatura **Et**. Přepisuji
  ho tedy „Et“ a malý znak „&“. Kde je „et“ vysázáno písmeny, ponechávám „et“ (např. „Italia et altroue“).
  Je potřeba to sjednotit s dávkou A1 a dalšími.
- **Akcenty:** „puo“ píšu bez akcentu, protože ho na náhledu nevidím. Akcenty, které jsou vidět, ponechávám:
  è, à, ò, potestà, uerrà, condurrà, dirò, mostrerrò, annullerò.
- **Zkratky:** „Rep.“ jsem rozepsal na „Republica“ (014v, 016v, 013v). Rozepsal jsem také q̃/q̄ (questo,
  quello, quella), ꝑ (per, perche), p̃ (preparationi), vlnovku (adunque, quando, prudentemente, continuamente,
  pagamento) a „qualunq;“.
- **Číslovky** jsou v tisku římskými číslicemi s tečkami: „.xvii.“, „.xl.“, „.xxiiii.“, „.iiii.“, „.cccc.“
  a „.Dccc.“ (sic, s velkým D). Ponechal jsem je tak.
- Živé záhlaví (LIBRO / PRIMO), foliaci, signatury (c, c ij, c iij, c iiij) a kustodu na 016v jsem vynechal.

## Nejistá čtení ze skenu
- 014v „sendo huomini **aduezzi** à disagi“: čtu „aduezzi“ (latinizující *advezzi*), Wikisource má „avvezzi“.
  Může jít i o „auezzi“.
- 013v „sopperisce **l'industria**“: na náhledu to vypadá spíš jako „l'andustria“. Ponechal jsem „l'industria“.
- 016r „l'armi **forrestiere**“ se zdvojeným r (o dva řádky výš je „forestiere“). Přepsal jsem, jak je vidět.
- 016v „un **Capitano** di mare“: na náhledu to vypadá jako „Cpitano“, tedy možná tisková chyba. Přepsal jsem
  „Capitano“.
- 020v „**In modo** che nel fare questo“: na náhledu to vypadá jako „In moodo“. Přepsal jsem „In modo“.
- 022r „**Perche** i Capitani harebbero“: na náhledu to vypadá jako „Perbe“. Přepsal jsem „Perche“.
- 018r „Di quelle due prime si è **ragionato**“: na náhledu „raginato“.
- 021v „i capi si permutino **à** gouerno ad gouerno“: čtu „à“, Wikisource má „da governo a governo“.
- 019v „l'oppinione **uostra**“: písmeno může být n i u. Podle smyslu volím „uostra“.
- Apostrofy u „d'una“ (013v, 014r, 017v) a „d'altri“ (015r) nejsou na náhledu zřetelné, doplnil jsem je.
- Spojování a rozdělování slov (např. „Iquali“, „laquale“, „ilche“, „uisodisfaccia“) jsem normalizoval
  na oddělená slova, protože mezery v kurzívě na náhledu nejdou spolehlivě rozlišit.

## Rozdíly proti Wikisource (pravopis nepočítám)
- 013r „ad ordinare lo esercito“ (WS „A ordinare“).
- 014r „E si puo pure“ (WS „E' si può“).
- 017r „Seruio Tullio“ (WS „Servio Tullo“).
- 017v „Dopo questi sono i fabbri“ (WS „Dopo questa“).
- 018r „Ne mi pare superfluo“ (WS „Non mi pare“).
- 018v „tra i Suizzeri“ (WS „Svizzeri“), „Maximino“ (WS „Massimino“).
- 019v „come è uerbigratia in Toscana“ (WS bez „in“).
- 022v „i cauagli Romani“ (WS „cavalli“).

## Sporná místa překladu
1. **deletto**: překládám jako „odvod“ podle zadání. Machiavelli ale slovo výslovně staví proti „scelta“
   (výběr) jako „nome piu honorato“. V češtině ten kontrast oslabuje, proto je vysvětlený v poznámce na 013v.
2. **ordinanza**: kde jde o Machiavelliho florentskou milici, překládám „domobrana {ordinanza}“. Glosář má ale
   `ordinanza` jen u hesla **šik**, takže odkaz z `{ordinanza}` povede na nesprávné heslo. Navrhuji homonymum,
   viz níže.
3. 015r „ei puo bene essere tenuto sauio & essergli fatto torto“ → „takový člověk může být za moudrého sice
   pokládán, ale neprávem“. Význam „essergli fatto torto“ (křivdí se mu) chápu jako „pověst moudrého
   mu byla přiznána neprávem“, což odpovídá běžnému výkladu.
4. 015v „huomini che cognoschino le cose poco discosto“ → „lidé, kteří nevidí dál než na krok“ (tedy
   krátkozrací v úsudku).
5. 021v „si permutino à gouerno ad gouerno“ → „střídali z jednoho velitelství do druhého“. *Governo* je tu
   správní obvod velitele domobrany.
6. 022r „Capitani degli eserciti“ v římském kontextu překládám „velitelé vojsk“, ne „kapitáni“, a bez `{}`.
7. 016v „il Marchese di Mantoua“: v poznámce uvádím Francesca I. Gonzagu a rok 1404 jako tradiční výklad.
   Titul markraběte mají Gonzagové až od roku 1433, takže Machiavelli tu buď je anachronický, nebo myslí
   pozdější Gonzagy ve službách Benátek. Doporučuji, aby to ověřil člověk.
8. Poznámka o Franceskovi Sforzovi (016v) odkazuje na zmínku „poco fa“ v dávce A1. Pokud tam už poznámka
   je, stačí zkrátit.

## Návrhy do glosáře (`knihy/machiavelli-1521/glosar.yaml`)
| id | cs | italské tvary | kategorie | pozn |
|---|---|---|---|---|
| odvod (doplnit tvary) | odvod | deletto, deletti | organizace | lat. dilectus; Machiavelliho termín pro výběr branců z poddaných, proti „scelta“ a „soldare“ (najímání) |
| domobrana | domobrana | ordinanza, ordinanze (ve smyslu milice) | organizace | homonymum k hes. šik; florentská milice z r. 1506 (Machiavelli) a obecně vojsko z vlastních poddaných |
| vojensky-tribun | vojenský tribun | Tribuni militari, Tribuni, Tribuno | hodnosti | šest na legii, Machiavelli je přirovnává ke konetáblům |
| bitva (giornata) | bitva | giornata, giornate | boj | rozhodující střetnutí vojsk v poli; podle zadání vždy „bitva“ |
| konetabl (doplnit tvary) | konetábl | Conestaboli, connestabile, connestaboli | hodnosti | v tisku 1521 „Conestaboli“ |
| vojsko (doplnit tvary) | vojsko | esercito, eserciti | organizace | v tisku 1521 s jedním s |
| jizda (doplnit tvary) | jízda | cauagli, huomini à cauallo | jízda | florentská podoba „cauagli“ |
| contado | venkov (contado) | contado | reálie | venkovské území podřízené městu |

## Osoby a místa pro rejstřík
- Osoby: Fabrizio Colonna, Cosimo Rucellai, Hannibal (016r), Francesco Sforza (016v), markrabě mantovský
  (Francesco I. Gonzaga?, 016v), Servius Tullius (017r), Pyrrhos (018r), Caesar (018r, 022r jako
  „sangue di Cesare“), Maximinus Thrax (018v), Hadrianus, Marcus Aurelius, Septimius Severus (022r),
  francouzský král (015r, 015v, 017r), Vegetius, Polybius a Frontinus (jen v poznámkách).
- Místa a národy: Itálie, Německo („la Magna“, 014r), Toskánsko (019v), Řím, Sparta (016r), Benátky
  a Benátčané, Vicenza, Mantova (016v), Kartaginci, Řekové, Španělé (016v, 017r), Švýcaři (018v),
  Asyrská říše (021v), Francie.

## Stáhnout ve větším rozlišení
Celá dávka je na náhledech čitelná a obsah odpovídá Wikisource. Nejistá jsou jen jednotlivá písmena,
apostrofy a akcenty. Pro jistotu doporučuji tyto skeny:
- **013r–013v (sken 33, 34)**: ověřit tvar ozdobné ligatury „Et“ proti „&“. Rozhodnutí platí pro celou knihu.
- **014v (sken 36)**, ř. 3 odstavce Fabrizia o venkovanech: „aduezzi / auezzi“.
- **016r (sken 39)**, druhý řádek od konce předposledního odstavce: „forrestiere“. Dále „.Dccc.“ (malé,
  nebo velké D).
- **016v (sken 40)**, dolní třetina: „Capitano / Cpitano di mare“.
- **020v (sken 48)**, ř. 8: „In modo / In moodo“.
- **022r (sken 51)**, ř. 13: „Perche / Perbe“.
- Na všech stranách by větší rozlišení umožnilo ověřit akcenty (puo/può, fara/farà, dira/dirà) a apostrofy
  (d'una).
