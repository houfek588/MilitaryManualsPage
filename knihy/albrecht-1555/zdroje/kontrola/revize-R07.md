# Revize R07 – Albrecht, Kriegsordnung 1555, fol. 37 r – 45 v (skeny 119–136)

Všech 18 stran (037r–045v) je zkontrolováno proti skenu (výřezy ×2, řádek po řádku). Mají `stav: zkontrolovano` a `overeno_clovekem` je dál `false`.
`over_strany.py --prisne`: 0 chyb, 0 varování. `over_glosar_odkazy.py`: 0 nefunkčních odkazů.
Strany s `overeno_clovekem: true` v dávce nebyly. Členění odstavců odpovídá rukopisu a nadpisy (všechny úroveň 2) jsou v pořádku.

## Opravy přepisu `de`
| strana | bylo | opraveno podle skenu |
|---|---|---|
| 037r | `N. monat`, `ins zeugmeisters beiwesen`, `die anderen arclarey`, `viertzig gulden` | `N monat`, `ins zeugkmeisters`, `die andern`, `vierzig` |
| 037v | `schantzpauren`, `desterbas` | `schantzpaurn`, `dester bas` |
| 038r | `mangeln solte` | `mangeln soll` |
| 038v | `ein Rott nach der anderen` | `nach der andern` |
| 039r | `auff sein kosten` | `auf sein kosten` |
| 040r, 040v | `zundtstrick`, `zundtpulver` | `zuntstrick`, `zuntpulver` (rukopis má *zunt-*, glosář tvar zná) |
| 040v | `pfennigmeister` | `pfeningmeister` |
| 041r | `helmlein` (2×) | `helmlin` |
| 042v | `die man durch die furt kumbt` | `bis man durch die furt kumbt` (oprava i v cs: „utopí dřív, než se projede brodem“) |
| 043r | `zundtlocher` | `zuntlocher` |
| 043v | `vire gulden` | `vier gulden` |
| 045v | `die hutter mit zeitlichem feur` | `die hüetter` |

## Věcné opravy překladu `cs`
- **040r**: *durch die quartir vnd zeugmeister* je zkrácená složenina (*Quartier- und Zeugmeister*). Přeloženo „kvartýrmistr a zbrojmistr“ (dříve „kvartýr a zbrojmistr“), doplněna poznámka.
- **037v**: *wo der feindt wehren hin drawen*, dříve „kam by nepřítel mohl soustředit obranu“. Nově „kam míří obrana nepřítele“ (drawen = drohen), poznámka upravena. *platz vnd malstadt* = „prostor a bojiště“ (podle zadání malstadt = bojiště).
- **037v, 041v**: *metzen* = **šarfmece** (dříve „metze“). Je bez odkazu, protože tvar *Metzen* vede v glosáři na měřici. Poznámka to vysvětluje.
- **043r**: *bis er wider von landt faren mag* = „dokud se zase nemůže pohnout z místa“ (dříve „po pevné zemi“; srov. 044r *nit von landt kumen*).
- **043v**: *gerüte pferdt* = „připravení koně“ (dříve „odpočatí“). Poznámka upozorňuje, že nejde o zbrojné koně. Doplněna poznámka k žoldu 14 zl. (viz níže). *wagenpferdt* je sjednoceno na „tažní koně“, totéž na 044r (*wagen ross*).
- **044v**: *der von den feinden sein schaden empfangen het* = „kterému ublížili nepřátelé“ (dříve „utrpěl úraz od nepřátel“).
- **045r**: věta o oceňování proviantu přeložena přesněji („zařídit u dělostřelectva, aby se [proviant] ocenil a povolil k prodeji“). Odkaz `{kriegsrecht}` odstraněn: vedl na heslo *soud*, tady jde o válečné právo.
- **045v**: *in den andern zweien Regimenten* = „v ostatních dvou plucích {Regimenten}“. Poznámka odkazuje na řády jízdy a pěchoty (053r, 060r). Poznámka k *zu sandern fellen* uvádí obě možná čtení.
- **037r**: *seiner herschafft vnd obrigkeit* = „svému panstvu a vrchnosti“. **038v**: „reverz“ změněno na „revers“ (glosář).
- **040v**: *wieuil denselben heuptman* = „kolik tomu kterému hejtmanovi“ (dříve „těm hejtmanům“).

## Terminologie a odkazy (vráceny podle ZADANI_REVIZE)
- `{arclarey}` je doplněn při prvním výskytu na všech stranách, kde se dělostřelectvo vyskytuje.
- Doplněné odkazy: `{geschirmeistern}/{geschirmeister}/{Geschirmeister}`, `{schantzpaurn}/{schantzpauren}/{Schantzpaurn}`, `{zeugk}`, `{kriegsreth}`, `{hauffen}`, `{Basilischken}`, `{Nachtigal}`, `{Tracken}`, `{Kartaunen}`, `{mauerbrecherin}`, `{ernholdt}` (herold), `{Einspenig}`, `{kuresharnisch}`, `{lerman}`, `{wagenpferden}`, `{wagen ross}`, `{zeugkdienern}`, `{profiandt}`, `{profiantmeistern}`, `{malefitz hendel}`, `{pulverhüetter}`, `{Regimenten}`.
- Poznámky, které jen opakovaly heslo glosáře, jsou odstraněny: vozmistr (042r), herold a jednokoní jezdec (041r), slavík a drak (041v), poplach (040r), hrdelní věc (045r). Číslování poznámek je přečíslováno.
- Bez odkazu zůstávají *Rennenden hauffen* (tvar se nenaváže), *kundtschafften* (vedl by na „svědectví“, ne na zvědy), *gerüte pferdt* (glosář ho řadí ke zbrojnému koni, tady jde o tažné koně) a *quartir* na 040r (jde o kvartýrmistra).

## Výpočty
- 037r 56 zl., 038r 80 zl., 039v 6016 zl. a 045v 12 zl. jsou přepočítány a sedí.
- **043v, žold vozmistra 14 zl.** („wie vorgemelt viertzehen gulden“): v předchozím textu ani v rozpočtu tato částka **není**. Hledal jsem v obsahu oddílu 015r, v rozpočtu děl a vozů 016r–030v a v řádech úřadů 035r–043v. Vozmistři se jinde jmenují jen v obsahu 015r. 14 zl. měsíčně dostává puškař (019r, 019v). Odkaz písaře je nepřesný, v textu ponechán a vysvětlen v poznámce [^3].
- K uvážení: 042r jmenuje „v mém rozpočtu“ 8 vozmistrů a 043r počítá jednoho vozmistra na 200 tažných koní. Rozpočet 028r ale uvádí 8058 koní, což by dalo asi 40 vozmistrů. Osm vozmistrů zhruba odpovídá 1500–1600 volným koním. Nesoulad předlohy jen uvádím, poznámku jsem nepřidal.

## Hranice dávky
- **036v → 037r**: věta přísahy navazuje: „… das sie dem gemelten herrn getrew | vnd gewertig sein wollen …“, česky „… že budou zmíněnému pánu věrní | a poslušní a že …“. 037r má `pokracovani: true`. 036v (cizí dávka) končí na skenu slovem „getrew“ (v yaml „getreu“). Navrhuji tam sjednotit na „getrew“ podle skenu, sám jsem 036v neupravoval. Na 036v je ještě nepřepočítané čtení „besten“ (poznámka tamního překladatele).
- **045v → 046r**: 045v končí uzavřeným odstavcem a 046r začíná novým odstavcem. V pořádku.
- Uvnitř dávky je slovo *zeugk|schreiber* správně celé na 040v (040r končí „seinem“). Ostatní věty přecházející přes hranice stran navazují.

## Sporná místa (k rozhodnutí)
1. **043v** „wie vorgemelt viertzehen gulden“: odkaz na neexistující dřívější údaj (viz Výpočty). Nechat jen poznámku, nebo ověřit v moderní edici (Bömelburg a kol. 2006)?
2. **045v** „zu sandern fellen drey soldt“: v cs je „i s jinými poplatky[^1]“. Alternativa je „ve zvláštních případech“ (*zu sondern Fällen*). Navrhuji ponechat, nebo dát do hranatých závorek: „[snad i s jinými příjmy]“.
3. **037v** „wo der feindt wehren hin drawen“ = „kam míří obrana nepřítele“ (výklad drawen = drohen).
4. **042v** „die schneller“ (snad *Schlosser*, přeloženo „zámečníci“ s poznámkou). V glosáři existuje „Schneller Zeugmeyster“ u jiné knihy. Úplně nevylučuji, že jde o pomocnou funkci dělostřelectva.
5. **045v** *Regimenten* = „pluky“. Jde o tři složky vojska (dělostřelectvo, jízda, pěchota). Pokud se dá přednost „zřízením“, je třeba změnit i odkaz.

## Nejistá čtení
| strana | de | poznámka |
|---|---|---|
| 037r | `vberfiren` | Na skenu je „vberfir-|ren“ (možná *vberfirren*). Ponecháno. |
| 037v | `bey tag oder nacht` | Koncové *t* není jisté (snad „nach“). Ponecháno „nacht“. |
| 037v, 042r | `an den encken` | Možná „vencken/rencken“. Ponecháno podle smyslu (Enge). |
| 039r | `mit seinem zeichen` | Psáno spíš „zirchen“. Doplněna poznámka [^2]. |
| 041r, 042r | `gemandt / gemant oder gerost` | Druhé slovo se dá číst i „getrost“. Ponecháno „gerost“ (= geroßt). |
| 041r | `knie puckeln` (1. výskyt) | Možná „pucklen“. |
| 042v | `die schneller` | viz sporná místa |
| 043v | `das gerüte pferdt`, `die mangel` | „gerüte“ je zřetelné, význam nejistý. „die“ i „dis“ jsou možné. |
| 045v | `zu sandern fellen` | Čtení je zřetelné, nejistý je význam. |

## Návrhy do glosáře
- `kriegsrecht` (*gebrauch vnd kriegsrecht*) dnes vede na heslo **soud** (tvar *Kriegßrecht*). Pro tuto knihu navrhuji dát ho do `bez_odkazu`, nebo založit heslo **válečné právo**.
- `gerüte pferdt` je v hesle **zbrojný kůň**, na 043v ale jde o připravené tažné koně. Navrhuji tvar z hesla odebrat (je doložen asi jen zde).
- `kundtschafften` se dnes váže na **svědectví**. V Albrechtovi (037v, 042v) znamená zvědy, takže navrhuji knižní výjimku na **zvěd**.
- `Rennenden hauffen` (skloňovaný tvar) jako **předvoj**, doplnit vedle „Rennender hauffen“.
- Nové heslo `metzen, Metzen (dělo)` jako **šarfmece**, ošetřené proti kolizi s měřicí (knižní výjimka).
- `Lehre / leer` (kalibrová měrka), `quartirmeister` / `quartir … meister` jako kvartýrmistr, `zeugwart schreiber` jako písař zbrojního správce. Jsou nepovinné.
- Osoby pro rejstřík: Jindřich II., francouzský král („Der könig aus franckreich“, 043v).
