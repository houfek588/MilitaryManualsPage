# Překlad dávky B07 – Albrecht, Kriegsordnung 1555, fol. 37 r – 45 v (skeny 119–136)

Stav: všech 18 stran (037r–045v) je přepsáno ze skenu a přeloženo, mají `stav: prelozeno` a `overeno_clovekem: false`.
`over_strany.py --prisne` hlásí 0 chyb a 0 varování. `over_glosar_odkazy.py` nehlásí v dávce žádný nefunkční odkaz.
Strany s `overeno_clovekem: true` v dávce nebyly. Skeny se čtou dobře, bez vad (chybějící, zdvojené ani prázdné listy
nejsou). Na 038v a 040v je jen slabý průsvit textu z druhé strany listu, který čtení neruší.

## Obsah
- **037r**: konec obecné přísahy všech osob dělostřelectva (pokračuje z 036v), formule přísahy se třemi zdviženými
  prsty. Nadpis „Nun volgen hernach die anderen arclarey personen …“, poručík zbrojmistra (žold 56 zl.).
- **037v–038r**: další příjmy poručíka (pachole, zbrojní koně). Povinnosti šancmistra: průzkum cest a půdy,
  postup s předvojem, šancovní koše, opevnění puškařů a stráží. Jeho žold činí celkem 80 zl.
- **038r–039v**: šancíři – 1500 mužů, jejich užitečnost, hejtman, roty po 12 mužích s rotmistrem, praporec
  s motykami a lopatami, bubeník, nářadí, celkový žold 6016 zl.
- **039v–041v**: povinnosti zbrojního správce (Zeugwart) – inventář, tajná hlášení o nedostatku, uzavírání vozů
  s prachem do vozové hradby, pořadí vozů a vozků, žold. Dále prodej podkov, pík, zbroje, ručnic a prachu (zápalného
  i střelného) za srážky ze žoldu, výdej prachu a olova střelcům před útokem a sazba za vrácené koule.
- **042r–044v**: vozmistři (Geschirrmeister) – výběr z vozků, výzvědy cest, úvozy, brody, rozebírání lafet,
  tajení cíle pochodu, převoz prachu přes vodu, volní koně (1500), slepé přehlídky koní a vozů, zákaz vozit kořist
  a „líné nemocné“ na vozech dělostřelectva.
- **045r–045v**: profous dělostřelectva – oceňování proviantu, tresty, žold, dědictví po zemřelých. Nadpis „Nun
  volgen hernach die pulverhüetter“: šest strážců prachu (oddíl pokračuje na 046r).

## Hranice dávky
- **Začátek (036v → 037r)**: věta přísahy „… das sie dem gemelten herrn getrew | vnd gewertig sein wollen …“
  pokračuje. Na 037r je proto `pokracovani: true` a český text začíná „a poslušní a že …“. Je třeba ověřit, že
  036v (zatím `chybi_original`) končí „… věrní“ nebo podobně.
- **Konec (045v → 046r)**: 045v končí uzavřeným odstavcem a 046r začíná novým odstavcem („Sie sollen auch bey tag …“).
- Uvnitř dávky přecházejí věty přes hranici stran na 037v/038r, 038r/038v, 038v/039r, 039v/040r, 040r/040v,
  042v/043r, 043v/044r a 045r/045v. Na 040r/040v je slovo rozdělené přes hranici stran (*zeugk-|schreiber*),
  celé je proto na 040v.

## Nadpisy
Nadpisy úřadů („Schantzmeisters bevelch“, „Zeugwart bevelch“, „Von der geschirmeister bevelch vnd ampt …“,
„Tax was für die kugeln …“, „Nun volget hernach des profosen …“, „Volgen hernach die schantzpauren“, „Nun volgen
hernach die pulverhüetter“) mají `uroven: 2`, stejně jako sousední dávky (036r „Artickel …“, 046r „Volgen hernach die
zeugkdiener“). Kde je nadpis v rukopisu rozdělen („Nun volgen her|nach“, „Zeugwart beve|lch“), je spojen v jeden.

## Nejistá čtení
| strana | de | čtení / důvod |
|---|---|---|
| 037r, 039v | „… etc.“ | Za odstavci stojí znak „c.“ s kudrlinkou, uprostřed věty i na 039v („vnd andern ꝛc.“). Čtu ho jako ꝛc. = etc. (souhlasí s 035r a 036r). |
| 037v | „zu holen wegen“ | Čtu jako *hohle Wege* (úvozy). Podporuje to 042r („ob die holen weg weit gnug seien“). |
| 037v | „wo der feindt wehren hin drawen“ | Smysl nejistý („kam si nepřítel troufne [postavit] obranu“). |
| 037v | „die nit lange zug haben“ | V rukopisu je spíš *mit*. Podle smyslu čtu *nit*. |
| 039r | „mit seinem zeichen“ | Psáno podobně jako *zirchen*. |
| 040r | „stellen oder beuelhen zustellen“, „in lerman oder sunst“ | Ověřeno ve zvětšeném výřezu. *lerman* = poplach. |
| 040v | „dan indert ein reutter“ | Snad *iendert* (kterýkoli). |
| 042v | „die schneller“ | Čtení i význam nejisté. Snad *Schlosser* (zámečníci), přeloženo „zámečníci“ s poznámkou. |
| 042v/043r | „bey dem ansatz auf | das aller hochst aufrichten“ | *Ansatz* asi znamená zadní část hlavně, kterou je třeba zvednout, aby voda nepronikla ke kouli a k prachu. Přeloženo „u nástavce“ s poznámkou. |
| 043v | „das gerüte pferdt“ | Snad *geruhte* (odpočatí) nebo *gerüstete* koně. |
| 044r | „kauffen beut pferdt“ | Kořistní koně. Opírá se o „beuth guther“ v následujícím odstavci. |
| 045v | „zu sandern fellen drey soldt“ | Čtení nejisté. Snad *samt andern Gefällen*. Součet (3 × 4 = 12 zl.) sedí. |

## Výpočty (vše ověřeno)
- 037r: poručík 40 zl. + 4 žoldy na 2 drabanty = 56 zl. Sedí, počítá-li se žold po 4 zl.
- 038r: šancmistr 40 + 4 (pachole) + 16 (2 drabanti) + 20 (2 zbrojní koně) = 80 zl. Sedí.
- 039v: 1500 šancířů × 4 zl. = 6000 zl. + hejtman 16 zl. = 6016 zl. Sedí.
- 045v: profous 3 žoldy = 12 zl. Sedí.
- 043v: vozmistr „wie vorgemelt viertzehen gulden“ – odkazuje na rozpočet v dřívější dávce. Částku je tam třeba ověřit.
- Ostatní částky (16, 8, 4 a 10 zl. u zbrojního správce, 2 a 1 groš a ½ groše za koule, 1 zl. srážky za zbroj,
  2 zl. příplatek na koně) jsou bez součtů.

## Terminologie
- *arclarey* → dělostřelectvo (podle kniha.yaml). Glosář tvar **nezná**, proto je bez `{}`.
- *zeug / zeugk* → „výzbroj“ (na 037v „výzbroj a děla“ {zeug}). *zeugk* není v glosáři, je bez závorek.
- *Geschirmeister / schirmeister* → vozmistr. Tvar s jedním *r* glosář nezná.
- *schantzpauren / pauren* → šancíři. *heuptman* šancířů → hejtman.
- *Zeugwart* → zbrojní správce. *zeugdiener* → zbrojní služebník. *zeugschreiber* → zbrojní písař.
  *zeug zalschreiber* → zbrojní platebník.
- *metzen* (dělo „Scharfe Metze“) je bez `{}`, protože glosářový tvar *Metzen* = měřice by vedl na špatné heslo.
  Přeloženo „metze“ s poznámkou.
- *kriegs rath* jako sbor → „válečná rada“ bez odkazu (podle kniha.yaml).

## Návrhy do glosáře (tvar → heslo)
- `Arclarey, arclarey` → dělostřelectvo (id dělostřelectva). Opakuje se ve všech dávkách; dnes nefunkční odkaz i na 046r/046v.
- `zeugk` → výzbroj a dělostřelectvo (Zeug).
- `zeugkdiener, zeug diener` → zbrojní služebník. `zeugkschreiber` → zbrojní písař.
- `geschirmeister, Geschirmeister, schirmeister` → vozmistr.
- `schantzpauren, Schantzpaurn, schantzpawr` → šancíř.
- `heuptleuth` → hejtman. `kriegsreth` → válečný rada.
- `vortzug, vortzugk` → předvoj. `veldtzugk` → tažení.
- `Rennender hauffen` → předvoj (jízdní předvoj, Rennhaufen).
- `wagenpferden, wagen ross` → tažný kůň.
- `dicken pfening` → tlustý peníz.
- `mauerbrecherin` → bořič hradeb. `Nachtigal` → slavík. `Tracken` → drak. `Basilischken` → bazilišek.
- `Kundtschafften, kundtschafften` → zvěd.
- `kuresharnisch` → zbroj (kyrysová). `Einspenig` → jednokoní jezdec.
- `pulverhutter, pulverhüetter` → strážce prachu.
- `profiandt, profiant` → proviant. `profiantmeistern` → proviantmistr.
- `malefitz hendel` → hrdelní věc.
- Nové heslo: `Metze, Metzen (Geschütz)` → „metze“ (těžké obléhací dělo). Pozor na kolizi s *Metzen* = měřice.
- Nové heslo: `Lehre / leer (Kugellehre)` → kalibrová měrka.

## Osoby a místa pro rejstřík
- Francouzský král („Der könig aus franckreich“, 043v). V roce 1555 to byl Jindřich II.
- Další osoby ani místa v dávce nejsou.
