# Revize 2 – dávka R06 (049r–058v)

Zkontrolováno 20 stran (049r 049v 050r 050v 051r 051v 052r 052v 053r 053v 054r 054v 055r 055v 056r 056v 057r 057v 058r 058v),
všechny proti skenu bsb00045899 (skeny 105–124, včetně LVIII v = sken 124, který starší digitalizace nemá), ve 4 pásech
a sporná slova užším výřezem. Kontext 048v a 059r jen čten. Všechny strany mají `stav: zkontrolovano`, `overeno_clovekem: false`.

- `over_strany.py --prisne`: 20 stran, **1 chyba** – 056v: `drevorez-120.jpg` neexistuje (nově doplněná koncová vinětka,
  soubor podle § 1 pravidel nevytvářím, výřez doplní správce; stejně jako u `drevorez-108/114`).
- `over_glosar_odkazy.py`: v dávce 0 nefunkčních odkazů (jediný nefunkční v knize je na 010v, mimo dávku).
- Pokyny koordinátora zapracovány: *der Oberst* posuzován podle kontextu (u 4. knihy jde o pluk pěchoty → plukovník,
  nejasná místa mají poznámku: 052r, 058r); jízda se v dávce nevyskytuje (korouhev/korouhevník se neuplatní).

## Přehled změn podle stran

### Opravy přepisu `de` (podle skenu)
Tisk důsledně píše *jh-* (jhr, jhm, jhn, jhnen), *ů* (gůt, thůn, můß, darzů), *ß* v *Kriegß-*; OCR to často
normalizovalo – opraveno, kde jsem to na skenu viděl.

| Strana | Opravy `de` |
|---|---|
| 049r | *Befelchßleuth → Befelchleuth*, *můß → muß*, *Kriegßleuth → Kriegleuth* (tisk) |
| 049v | bez změn (ověřeno, *zustellen* bez kroužku) |
| 050r–051v | bez změn (ověřeno) |
| 052r | *Ihr/ihr/ihnen/ihres/ihre → Jhr/jhr/jhnen/jhres/jhre*; *Zug → Züg*; *thu → thů*; *gut → gůt* (4×); *from → fromm* (froñ); *Trommenschläger → Trommenschäger* a *Trommenschlager → Trommerschlager* (tiskové chyby ponechány podle tisku); *muß → můß* |
| 052v | *muß → můß*, *liest → ließt*, *Kriegsmann/Kriegsleuth → Kriegß-*, *ihnen/ihren → jh-*, ***Feldtsherren → Feldtherren*** |
| 053r | *Herschafft → Herrschafft* (slovo přes hranici stran), *ihr/Ihr → jhr/Jhr*, *verhüten → verhůten*, *versoldt → versöldt*, *thun → thůn*, *gut → gůt* |
| 053v | *ihr → jhr*, *gebräuchlich → gebreuchlich* |
| 054r | *muß → můß*, *ihn → jhn* (2×), *wo → wa*, *Marckten → Märckten*, *zuthun → zuthůn*, *ihm → jhm* |
| 054v | ~20 oprav: *nun → nuh* (2×), *Kriegsmann/Kriegsrecht → Kriegß-*, *schweren muß → schwören můß*, *scharpff → schärpff*, *jeden → jheden*, *Zug → Züg*, *darzu → darzů*, *sonst → sunst*, *Buch → Bůch*, *Höchsten → höchsten*, *allermeist hüte → allermeyst hůte*, *truncken heyt → trunckenheyt*, *gut(s) → gůt(s)*, *erbeuten → erbeutten* aj. |
| 055r | *gedeyet → gedeyt*, *gekopfft → geköpfft*, *baum → bäum* (2×), *bedacht → bedächt*, ***Nachdem aber auch → Nachdem ob er auch*** (tisk), *beschlaffen → beschalffen* (tisková chyba ponechána), *Kriegßmann*, *jh-*, *gůt*, *thůn*, *darzů* |
| 055v | ***verzucht → verrucht*** (2×; OCR četlo ꝛ jako z), *hůreren → hůrerey*, *schweren → schwören*, *reitzen → reytzen*, *mußt/müste → müßt/müßte*, *Herren → HErren*, *Harnisch → harnisch*, *Bůch*, *Kriegßläuffen*, *jh-*, *thůt/thůn*, *alßdann* |
| 056r | *erwechst → erwechßt*, *Kriegsman → Kriegßmann*, *Herrschafft → Herschafft* (tisk), *Hertzhafftiger → hertzhafftiger*, *inbrünstiglich → einbrünstiglich*, *blůtdurstigkeyt → blůtdürstigkeyt*, ***auß ein → auß einem***, *stuck → stück* (2×), *jh-* |
| 056v | *wider will → widerwill*, *freuenlicher → freuelicher*, *thun → thůn*, *Kriegßknechten*, *stuck → stück*, *preis → preiß*, *ihn → jhn* |
| 057r | *ES → Es* (bez iniciály, jen větší písmo), *Fußknecht → Fůßknecht* (2×), *gut → gůt*, *Man → Mann*, *lasset → lässet*, *ihr → jhr* |
| 057v | *angerufft → angerüfft*, *an gewohnlicher → ahn gewöhnlicher*, *Helt → helt*, *lasset → lässet*, *geht → gehet*, *erkiest → erkießt*, *schwort → schwört*, *vnuerzügenlich → vnuerzügentlich*, *Kriegßvolck*, *Händen → händen* |
| 058r | *zulassen → zůlassen*, *Ihr Eyd → Jhr Eyd*, *empfacht → empfächt*, *Zug → Züg*, *zuthun → zuthůn*, *Kriegßmann*, *jh-* |
| 058v | bez změn (ověřeno proti skenu 124) |

### Věcné opravy překladu a stylistika
| Strana | Změny `cs` |
|---|---|
| 049r | *Rottmeyster lauffen lassen* = „pošlou se napřed rotmistři“ (bylo „nechají se přiběhnout“); zrušena pozn. k *Bolleten* (kryje heslo glosáře) |
| 049v | *vber Söld* = přeplatek (glosář; bylo „příplatky k žoldu“); *gemustert* = „projdou přehlídkou“ (bylo „jsou přehlédnuti“); *abzelung* = odpočet [žoldu]; *soll ers erstatten* = „má“ (ne „musí“); odstraněn nepřesný odkaz `{Schilt[wacht]}`; pozn. k *Hacken gülden* přepsána (zkušební střelba o zlatý navíc, srov. hákovné) |
| 050r | *thůn vnd lassen* = „činit a nechávat“; *Knecht* u ranhojiče = pomocník (odkaz na heslo knecht byl chybný); *vbernemen* = nepředražovat; *billich* = náležitý |
| 050v | *zusprechen* = „duchovně promlouvat“ (bylo „domlouvat“) |
| 051v | nadpis „pištce a bubeníka“ s odděleným `{Pfeiffer}` `{Trommenschlagers}`; *mitlauffen* = „jít s ním“ |
| 052r | *auff ist* = „zvedá se k odchodu“; *auff Züg oder auff Wachten* = „na tažení, nebo na stráže“; [plukovníkově] bubeníkovi; nová pozn. 3 (*die Obersten*) |
| 052v | ***von dem gemeynen Mann erwölt* = „volí obec“** (bylo „volí se z prostého mužstva“ – posun smyslu); *Hackenschützen* = střelci z hákovnic; pozn. k ambasátům zkrácena (heslo glosáře existuje) s odkazem `[[010r|l. X r]]` |
| 053r | *vom gemeynen Mann* = obec; *versöldt vnd verzert* = „dostat zaplaceno a uhrazenu útratu“ |
| 053v | *Hurn vnnd Buben* = „nevěstky a pacholci“ (glosář); *Kriegßmann*; větná oprava „Se svým trénem je opatřen zadním vojem“ |
| 054r | **popis dřevořezu opraven**: levý lancknecht drží svisle ručnici s doutnákem (ne píku), v morionu s pery; pravý v plátové zbroji s kopím; nadpis „Úřad a pověření“ (sjednoceno); *für die Freunde oder Feind* = „proti přátelům, či nepřátelům“; *Zügen* = tažení |
| 054v | *war vnnd stet* = „věrně a pevně“; *einer vor dem andern bleiben* = „aby si jeden mohl být před druhým jist“; *vornen inn diesem Bůch* = „vpředu v této knize“ (ne „v úvodu“); *kistenfegen* = vymetání truhel (glosář), pozn. zkrácena |
| 055r | zrušena pozn. *gard* (kryje glosář); vlastní jméno *Aurelius* bez `{}` (osoby se hledají přes `hledat`), pozn. přečíslovány; *kurtzen vnsern zeiten* = „v naší nedávné době“; *Krieger* = bojovník |
| 055v | *verrucht* = ničemný; *bescheyden / vnbescheyden* = rozvážný / nerozvážný (bylo skromný/nevázaný); Idumejcům |
| 056r | doplněny odkazy; *Herschafft* = vrchnost |
| 056v | **doplněn blok `obrazek` `drevorez-120.jpg`** (koncová vinětka pod textem – v datech chyběla); odstraněn chybný odkaz *Befelch* → povel |
| 057r | *stath* = družina (bylo „postavení“); *zwölff Richter* = dvanáct přísedících (glosář, souladně s 058v); odstraněny odkazy *Regiment* → pluk (zde „správa“) |
| 057v | zrušena pozn. k soudní holi (kryje heslo *soudní hůl*); *malstatt* = místo soudu `{malstatt}`; odstraněn odkaz *Trommenschlaher* → buben (homonymum: buben = nástroj) |
| 058r | pozn. 1 o *Übersold* nahrazena (kryje glosář) poznámkou k *dem Obersten* (plukovník / nejvyšší polní hejtman); *Züg* = tažení |
| 058v | *peinlichen* = útrpných (glosář „hrdelní (útrpný)“); zrušen chybný odkaz *partheyen* → výprava; zrušena pozn. *vrgichten* (kryje heslo *výpověď*) |

### Doplněné odkazy `{}`
Na všech stranách doplněny první výskyty termínů glosáře (praporec, knecht, hejtman, praporečník, velitelé, šikovatel,
houf, přísaha, válečný lid, stráž, posádka, žold, vrchnost, obec, rozsudek, šik, zbraň, vojsko, městečko, tažení,
soud, veřejný řád aj.), duplicitní odkazy na totéž heslo na stránce odstraněny. Obecné *ampt* a *befelch* („úřad“,
„pověření“) neodkazuji – *Befelch* v glosáři vede na heslo *povel* (homonymum).

## Rozhodnutá stará sporná místa
1. **049v *vmb den Hacken gülden schiessen*** – ponecháno „střílí o hákový zlatý“; poznámka přepsána: patrně zkušební střelba,
   jíž si střelec z hákovnice zasloužil zlatý navíc (srov. hákovné). Výklad nejistý – ponechán i v otevřených (bod 1).
2. **050v vinětka** – rozhodnuto už dříve (blok `drevorez-108.jpg` existuje); stejně řešeno nově na 056v (`drevorez-120.jpg`).
3. **052v *Ammissaten*** – glosář už má heslo *ambasát* (Ammissaten, Ambesaten …); poznámka zkrácena. Oprava 010r je mimo dávku.
4. **053v *Hurn vnnd Buben*** – rozhodnuto podle glosáře: „nevěstky a pacholci“.
5. **055v „2.Chro. 20.“** – ponecháno podle tisku s poznámkou (odkaz patří k Jóšafatovi).
6. **057r „Die Gerichts Ordnung.“** – ponecháno „Soudní řád“, `uroven: 2` (kniha.yaml: soudní řád = úroveň 2). Nadpis je
   v tisku sázen větším písmem než kapitoly a uvádí celý oddíl o soudních úřadech.
7. **058v *Malefitz oder peinlichen sachen*** – „hrdelní čili útrpné věci“ podle glosáře (*peinlich* = hrdelní (útrpný)).
8. **054v *anwenden*** a **058v (stará čísla) *Metzge / Statt vnd Wachten / dergleichen ämpter*** – podle současného číslování
   jde o strany 060r–060v (mimo dávku); zde neřešeno, přenést do dávky R07.

## Sporná místa (k rozhodnutí)
1. **049v** *„deßgleichen wann man pflegt vmb den Hacken gülden zuschiessen/daß er die wiß auff einander zulesen“* – CS
   „…když se, jak bývá zvykem, střílí o hákový zlatý, aby je uměl jednoho po druhém vyvolávat“ + pozn. Glosář řadí
   *Hacken gülden* pod *zlatý*; ověřit v literatuře (soutěž × kvalifikační střelba pro hákovné).
2. **054r** *„es sey für die Freunde oder Feind“* – přeloženo „ať proti přátelům, či nepřátelům“ (knecht prodal kůži, slouží
   komukoli). Alternativa „ať pro přátele, či proti nepřátelům“ (dosavadní). Navrhuji ponechat nové znění.
3. **052r** *„Aber die Obersten haben gemeynlich jhre eygen Spiel“* a **058r** *„in desselben abwesen dem Obersten“* –
   přeloženo „plukovník“, s poznámkou o možném nejvyšším polním hejtmanovi.
4. **055r** *„Nachdem ob er auch nach billigkeyt sey fürgenommen“* – tisk má zřetelně *ob er*; smysl „je-li však [válka]
   podniknuta podle práva“ – snad tisková chyba za *aber*. Překlad podle smyslu, bez poznámky.
5. **056v** *„dann wo sie vntereinander zertrennet werden“* – „budou-li se mezi sebou rozsekávat“; možné i „rozdělí-li se
   (rozpadnou-li se) mezi sebou“.
6. **053v** *„dann er wird mit seinem Troß mit einem nachzug versorgt“* – „se svým trénem je opatřen a chráněn zadním vojem“.

## Nejistá čtení
- 049v *zustellen* (bez kroužku nad u, ponecháno); 052r *Züg* a 054v *darzů gerüffen*, 057v *angerüfft* – nadepsané znaménko
  nad u je drobné, mezi ů a ü nerozlišitelné; volil jsem obvyklou podobu tisku.
- 052v *Profandt* (tisk spíš *Profande*, slabý otisk) – ponecháno *Profandt*.
- 055v *Gottsförchtig* – na skenu snad *Göttsförchtig*; ponecháno.
- 055r *beschalffen*, 052r *Trommenschäger*, *Trommerschlager* – tiskové chyby ponechány.

## Hranice dávek
- 048v → 049r: 048v končí celým odstavcem, 049r začíná nadpisem – v pořádku.
- 058v → 059r: 058v končí celým odstavcem (kustoda „Sein“), 059r začíná „Sein Besoldung…“ – v pořádku.
- Uvnitř dávky ověřena dělená slova: *ver-sorge* (049r/049v), *son-der* (049v/050r), *Herr-schafft* (052v/053r), *gestolen*
  (054v/055r), *stoltz* (055v/056r), *fridlich* (056r/056v) – celá na stranách, kde končí.
- 059r (mimo dávku) má „Jeho přísaha {Eydt}“ a *peinlichen* = „trestních“; pro jednotnost s 058v zvážit „útrpných/hrdelních“.

## Návrhy do glosáře
| id | změna | de | pozn |
|---|---|---|---|
| velitele | + tvar | Befelchleuth | 049r (tisk bez -s-) |
| stan | + tvar | gezellt | 050v |
| nevesky-a-pacholci | + tvar | Hurn vnnd Buben | 053v (glosář má jen *vnd*) |
| valecny-lid | + tvar | Kriegßmanns, Kriegleuth | 054r, 049r |
| hudba | + tvar | Trommenschlaher, Trommenschläger | 057v: *Trommenschlaher* nyní vede na heslo *buben* (nástroj) – přesunout k *hudba* |
| hlidka | + tvar | Schilt (jen ve spojení „Schilt oder Scharwacht“) | dnes *Schilt* vede na *štít*; lépe vyřešit výjimkou knihy |
| vyprava | homonymum | partheyen | *partheyen* (strany sporu) vede na *výprava*; zvážit přesun tvaru nebo `bez_odkazu` |
| pluk | homonymum | Regiment | u Fronspergera často „správa“ (Schultheyssen Regiment); zvážit `bez_odkazu` nebo heslo *správa* |
| povel | homonymum | Befelch | ve 4. knize „pověření, úřad“; zvážit `bez_odkazu` |
| soud | pozn. | Kriegßrecht | doplnit „válečné právo“ |
| novy: verrucht? | – | – | není termín, jen upozornění na OCR *verzucht* |

Osoby a místa pro rejstřík (v textu, bez `{}`): Aurelianus („Aurelius“, 055r); Abraham, apoštol Pavel, David, Jóšafat,
Ezechiáš, Jozue, Amasjáš, Izrael, Idumejci (055v); Jan Křtitel, evangelista Lukáš (054v, 056v); Turek (056r);
kartuziánský mnich (054v, věcně).
