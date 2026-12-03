# Glosář cornazzano-1520 – doplnění a kolize (prosinec 2026)

Podklady: návrhy hesel ve zprávách `preklad-A.md` … `preklad-P.md`, `kniha.yaml` (výchozí terminologie), skutečné
překlady u značek `{…}` ve stranách. Soubor `glosar/ROZHODNUTI.md` v projektu neexistuje, takže se vycházelo
z `GLOSAR.md`.

## Výsledek

| kontrola | předtím | potom |
|---|---|---|
| `over_glosar_odkazy.py knihy/cornazzano-1520` | 401 nefunkčních z 927 | **0 z 915** |
| `over_glosar_odkazy.py knihy/tartaglia-1554` | 243 z 1504 | 241 (nově propojeno: corni → křídlo, testudine → želva) |
| `over_glosar_odkazy.py knihy/della-valle-1528` | 185 z 1081 | 181 (Castelli → hrad, compagnia → kompanie, coraze → kyrys, elmetti → přilba) |
| `over_strany.py knihy/cornazzano-1520 --prisne` | 0 chyb, 157 varování | 0 chyb, 157 varování (žádné nové terminologické) |

U ostatních italských knih se žádný dosud propojený odkaz nepřesměroval: přibyly jen nové odkazy, které dřív nikam nevedly.

## Kolize vyřešené v knižní vrstvě (`knihy/cornazzano-1520/glosar.yaml`)

Tyto tvary mají v `it.yaml` význam z Tartaglii nebo Della Valleho. V této knize mají přednost knižní hesla:

- **squadra, squadre, squadrette** → `oddil` (oddíl); `kvadrant` se v knize vynechává (`vynechat`).
- **balestra, balestre, balestro** → nové heslo `kuse` (kuše); `balista` má v knize jen tvary *balista, baliste* (`nahradit_tvary`).
- **steccato, steccati, pallancato** → `palisada`; `kolbiste` má v knize jen *campo franco, sbarra, sbarramento*.
- **tromba, trombe** → nové heslo `trubka`; `ohniva-trouba` má v knize jen *tromba/trombe de/di fuoco*. Ve stranách zatím `{tromba}` nikde není, překladatelé ho záměrně vynechávali.
- **soldo, soldi** → `zold` (žold, vojenská služba) s knižní poznámkou; heslo `sold` (mince) se v knize vynechává.
- **botte**: heslo `rana` (výstřel) se v knize vynechává, protože tu jde o sudy nebo údery. Jediná značka `{botti}` (053r) byla odstraněna.
- **mortaro**: v textu je to kuchyňský hmoždíř (058r, 172v), nikoli dělo, proto se `mozdir` v knize vynechává. Značka v textu nebyla.
- **ponte, ponti**: homonymum s bodem kvadrantu (*ponto*) v `it.yaml`. V knize má přednost `most` (15 odkazů dřív vedlo na „bod kvadrantu“).
- **scale**: homonymum s měřítkem. V knize má přednost `zebrik` (5 odkazů dřív vedlo na „měřítko“).
- **battaglia, battaglie**: v 9 z 10 odkazů překlad zní „bitva“. Proto je v knize `strettnuti` s přepsaným `cs: bitva` a s *battaglia, battaglie, fatto d'arme*. U jediného „šiku {battaglia}“ (129v) byla značka odstraněna.
- **caualier, caualiero**: ověřeno v textu. Překladatelé je až na jedno místo překládají jako „rytíř“, proto zůstávají u `rytir`, mají knižní poznámku („i obecně ozbrojený jezdec“) a přibyl tvar *cauaglier*. Na 054r („numidských jezdců {caualier}“) byla značka odstraněna.
- **caualli**: z `jizda` se **neodebralo**. Všech 6 značek `{caualli}` ve stranách (070r, 074r, 077v, 078r, 096r, 113v) je přeloženo jako „jízda“ a v originále jde o metonymii pro jízdu. Kde caualli znamená koně, značka není. Odkazy vznikají jen ze značek, takže odebrání by 6 správných odkazů rozbilo.
- **campo, campi, hoste, hosti, oste, lhoste** → `vojsko`, s knižní poznámkou: campo = vojsko v poli i ležení, hoste = vojsko, často nepřátelské. Tvary jsou jen v knižní vrstvě, protože v jiných knihách může campo znamenat kolbiště nebo pole. Značka „kolbiště {Campo}“ na 065r byla odstraněna.
- **duce, duci, duca, duchi, imperador(e), imperatore** → nové heslo `vojevudce`. Tvary jsou jen v knižní vrstvě: *duca* je jinde vévoda a norm(*duca*) = norm(*duc.*), což je Tartagliova zkratka dukátu.
- Další knižní tvary: *principi* → `princeps`, *armata* → `lodstvo`, *sacramento* → `prisaha`, *taglia* → `vykupne`, *terra, terre* → `mesto`, *globo* → `hloucek-sik`, *orbe* → `kruh-sik`, *gatto, gatti* → `kocka` (s knižní poznámkou: obléhací střecha, nikoli dělové postavení), *scudo, scudi* → `stit` (v Tartaglii jsou scudi mince), *capi/capo di squadra, squadriere, squadreri* → nové `velitel-oddilu` (v it.yaml je *capo di squadra* desátník Della Valleho).
- Knižní přepisy poznámek: `korouhev` (stendardo = hlavní korouhev, standarta; `hledat` doplněno o „standart“), `kastelan`, `palisada`, `kolbiste`, `oddil`, `zold`, `rytir`, `vojsko`, `mesto`, `prisaha`, `vykupne`.
- Knižní hesla: `seneschal` – správce (seschalchi, 074r), `tajna-dohoda` (trattato, 157r, 158r, 160v).

## Nová hesla v `glosar/zaklad.yaml` (45) s italskými tvary v `glosar/jazyky/it.yaml`

barda (koňská zbroj), bastia (pevnůstka), bertesca, bradový kryt, estok, hastát, hlouček (šik), holenice, hrad (castello,
rocca, rocchetta), kabátec, kohorta, kondota, konetábl, kopí (lancia, lanza, hasta, lanzone …), kroužková zbroj, kruh (šik),
kuše, kušiník, kyrys, legie, loďstvo, lučištník, velitel jízdy (magister equitum), nájezd, náramenice, odvod (cerne),
oštěp (dardo, zannetta), palcát, pancíř, přilba (elmo, celata), průvodce (guida), princeps, puklíř, setník, špingarda,
stan (padiglione), štítová okenice (mantelletto), suknice přes zbroj, tiro (nováček), triár, trubka, turma,
velitel oddílu, vojevůdce, želva (testudo).

## Tvary doplněné k existujícím heslům v `it.yaml`

admirál (armiraglio), bezpečný průvod (salui condutti), buben (tamburino), cíl (bersaglo), čeledín (saccoman, galuppo),
hláska (ueletta, uelette), jízda (cauallaria, gente darme), kastelán (castellano), kompanie (compagnia), kondotiér
(conduttier, condottier …), doprovod (scorta), korouhev (stendardo, istendardo), křídlo (corno, corni, corne, ali),
kůň (corsiero), léčka (insidia, agguato, aguaito, aguaiti), loď (galeone), míle (migli), nášlapný ježek (tribuli),
obléhání (obsidione), padací mříž (saracinesca), pavéza (targa), pěchota (pedone, fante à pede/piede), pochodeň (face),
posádka (presidio), prak (fonda), ručnice (schiopetto), sekera (scure), šik (stiera, schiera quadrata), souboj
(singular battaglia), štít (targone, tarcone), stráž (guarda, guarde), střelec (scopettieri, schioppetieri),
bitva/střetnutí (fatto d'arme), tábor (alogiamenti), trubač (trombetta), útok (assalto), val (uallo, ual, vallo),
věž (torre errante), vrhací stroj (briccola), závora (rastrello), zlatý (fiorino), zvěd (spia, spione).

## Značky `{…}` odstraněné ze stran (12)

- Obecná slova bez hesla: gente (053r, 055r), botti (053r), graue armadura a leggier arma (054r, Vegetiovo „těžká/lehká
  zbroj“ = druhy vojska), zuffa (054r), caporione (160r, římský předák čtvrti – civilní úřad).
- Značky, které by po sjednocení tvarů vedly na heslo s jiným významem: caualier (054r, jezdci), Campo (065r, kolbiště),
  battaglia (129v, šik), sbarre (153v, zátarasy – ne kolbiště), segni (153v, korouhve – ne cíl).

Ve stranách se jinak nic neměnilo, úpravy jsou čistě textové. Formát souborů i konce řádků zůstaly zachovány.

## Otevřené body

- **029r „sold {soldo}“, 054v „Umění vojenské služby {soldo}“**: odkaz nyní vede na žold. Na 029r by měl i překlad znít
  „žold“ („lépe je dát dukát jemu než žold darebákovi“). To je překladová oprava a nechávám ji na kontrole.
- **campo** vede vždy na „vojsko“. 16 značek je přeloženo jako „ležení/tábor“, a ty odkazují na heslo vojsko
  s vysvětlující poznámkou. Rozlišit to značkou nelze, protože tvar originálu je týž.
- **stendardo** se překládá jako „korouhev“ (17×) i „standarta“ (6×) a obojí vede na `korouhev`. Samostatné heslo
  „standarta (římská)“ nevzniklo, protože korouhev Cornazzano tak nazývá i u kondotiérů (059r, 137r). Zvážit sjednocení překladu.
- **hoste** se překládá jako „nepřítel“ (9×) i jako „(nepřátelské) vojsko“ (10×) a vše vede na `vojsko`. Heslo „nepřítel“
  v glosáři není.
- **{squadre} 009r** je přeloženo „vojskům“ a vede na oddíl. To odpovídá významu.
- **{tromba}** ve stranách chybí a heslo `trubka` je připravené. Překladatelé mohou doplnit značky u „zvuk trubky {tromba}“ apod.
- Návrhy ze zpráv, které nevznikly: hříbě, udidlo, kování koně, cozzone, klání (giostra), vylákání (tratta), šifra
  (cifra), věnce (corona obsidionalis …), triumf/ovace, gonfalone. Ve stranách nemají značku `{…}` a nejde o opakující se
  vojenské termíny.
- Návrh „mina → podkop“: tvary caua/caue zůstávají u `mina`. Překlad používá „podkop“ i „mina“, sjednocení je na redakci.
