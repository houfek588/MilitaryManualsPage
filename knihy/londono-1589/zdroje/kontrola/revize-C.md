# Revize – dávka C (fol. 23 r – 33 v), Londoño 1589

Režim: `prelozeno` → `zkontrolovano`, 22 stran, `overeno_clovekem: false` (beze změny).
Postup: u každé strany přepis `de` porovnán se skenem (sken 67–78, obě poloviny strany zvětšené ×2), vždy místa `[?]`
a místa ze zpráv `prepis-C.md` / `preklad-C.md`, čísla. Potom věrnost a plynulost `cs`, terminologie podle
`ZADANI_REVIZE.md` a poznámky.
Kontrola: `over_strany.py … 023r–033v --prisne` → 22 stran, 0 chyb, 1 varování (028v blok 6, úlomek „El numero y la
calidad de los enemigos, los generos de las“ / „Počet a jakost nepřátel, druhy“, poměr délek je přirozený);
`over_glosar_odkazy.py knihy/londono-1589` → 0 nefunkčních odkazů.
Hranice stran: 022v → 023r (*sie-|mpre*) i 033v → 034r navazují. Na 033v je kustoda „Que“ a 034r začíná novým statutem
bez `pokracovani`, což je správně.

## Přehled změn po stranách
| strana | přepis | překlad / terminologie / poznámky |
|---|---|---|
| 023r | sken souhlasí | `{Presidios}` (místo „(presidios)“), `{soldados}` přesunut na první výskyt |
| 023v | sken souhlasí | `{presidio}` |
| 024r | sken souhlasí | „je sráženo“ → „upadá“ (*se deprime*) |
| 024v | sken souhlasí | beze změny |
| 025r | **`[especien?]` → `[especiaen?]`**: na skenu za „especi-“ stojí dvě čtenářem přeškrtnutá písmena (asi „ae“) a „n“ s nadepsaným „al en“ | „ucházejí se o milost [zvláště]“ → „o zvláštní milost“; poznámka 1 upravena |
| 025v | sken souhlasí | věta o pochodu přeformulována: „[nepříteli] se častěji naskytne příležitost porazit je na pochodu“ (dříve „porazit je [nepřítel]“), `{Exercito}`; „vpád“ → „nájezd“ (*incurso*) |
| 026r | sken souhlasí | „celá neprůchodná; … se má lid seřadit“ → „všelijak neschůdná; … má lid jít seřazen“ |
| 026v | sken souhlasí | „suchá a [nebo] bažinatá“ → „suchá, či bažinatá“; `{fossos}` |
| 027r | sken souhlasí | poznámka 2 (placas de arma) zkrácena. Odkaz `{placas de arma}` nefunguje (tvar v glosáři není), proto bez `{}` |
| 027v | sken souhlasí | `{trinchea}`, `{fosso}`; poznámka 1 zkrácena (šanec vysvětluje glosář); *officiales* = řemeslníci, doplněno „(officiales)“ |
| 028r | sken souhlasí | `{trinchea}` |
| 028v | sken souhlasí | `{trinchea}` |
| 029r | sken souhlasí | *ministros inferiores* = „nižší činitelé“ (dříve úředníci); poznámka 2 bez tvrzení „el General = generalissimo“ |
| 029v | sken souhlasí | „mistři ležení {Maestres de campo} zvaní generální“; `{trincheas}`; poznámka 2: „generální mistr ležení“ (dříve „nejvyšší mistr ležení“) |
| 030r | sken souhlasí | `{furrieres}` + `{aposentadores}`, `{Auditores}`, `{bastimentos}`; poznámka o auditorovi zrušena (vysvětluje glosář). Odkaz `{plaças de arma}` nefunguje, proto bez `{}` |
| 030v | sken souhlasí; „Esta“ bez odsazení, takže `pokracovani` zůstává | *officiales* = důstojníci (dříve úředníci) |
| 031r | sken souhlasí | `{prouehedores}`, *Vehedores generales* = „generální veedoři {Vehedores}“ (dříve „generální vrchní dozorci (veedores)“), „barachelech {Barracheles}“ (dříve „barrachelech“ bez odkazu), `{Auditores}`; poznámka o barachelovi zrušena (vysvětluje glosář), poznámky 1 a 3 zkráceny |
| 031v | sken souhlasí | „barachelech“; *ministros mayores y menores* = „vyšší i nižší činitelé“; dělení věty přes stranu podle tisku: „… Řekl Gómez“ / „Manrique královně …“ (*Dixo Gomez* / *Manrrique*) |
| 032r | sken souhlasí (obě strofy po 9 verších) | první řádek bez „řekl“ (patří na 31 v) |
| 032v | sken souhlasí | „nepřestává milovat bližního“ → „nemá v nenávisti bližního“ (*no desama*); podmět „samy pak utrácejí výplaty“ |
| 033r | sken souhlasí | „Otro si“ = „Dále:“ (podle ZADANI a dávky D), `{Capitanes generales}`, `{exercito}` |
| 033v | sken souhlasí | 3× „Dále:“; *official* = „kdo je důstojníkem, ať ztratí svůj úřad“; `{camaradas}` (poznámka o kamarádstvu zrušena, vysvětluje glosář), `{motines}`, „společnou zásobu (despensa)“; duplicitní `{soldados}` odstraněn; poznámky přečíslovány |

Celkem: 1 oprava přepisu (025r), asi 15 věcných nebo stylistických úprav překladu, asi 25 doplněných nebo opravených
odkazů `{}`, 4 poznámky zrušené (duplicitní s glosářem), 6 poznámek zkrácených nebo opravených.

## Sporná místa (ES + CS + důvod)
- **025r** „pretenden merced [especiaen?] officios“ → „ucházejí se o zvláštní milost v podobě úřadů“. Tištěné znění
  je zčásti přeškrtnuté čtenářem. Čtu „especiaen“ (= especial en); jistota není.
- **023r** „la del gouernador, o Capitan de guerra si y no seria compatible“ → „kdežto pravomoc guvernéra … ano; a
  nebylo by slučitelné“. Jde o elipsu, ponecháno podle překladatele.
- **024r** „para hauer mandado echar el tal vando en lugar de dar autoridad al mandato se la quita“ → „čekání na to,
  až on vydání takové vyhlášky nařídí, rozkazu autoritu nedodalo, nýbrž ji odňalo“. Volnější výklad, smysl odpovídá
  kontextu (zvláštní vyhlášky vydávají nižší velitelé).
- **027v** „placa particular donde esten sus mercadores, y officiales“ → „kupci a řemeslníci (officiales)“. Tady
  nejde o důstojníky (ZADANI: official = důstojník), ale o řemeslníky při tržišti.
- **030v** „mas ligera y mas pessada“ → „nejrychlejší a nejtěžší“. Snad záměrný paradox „nejlehčí a nejtěžší“;
  ponecháno s poznámkou.
- **032v** „no es de marauillar que los inferiores le permiten“ → „dovolují si totéž“ (snad za „le imiten“).
- **031v / 032r** „Dixo Gomez | Manrrique“: věta je rozdělena podle tisku („Řekl Gómez“ / „Manrique královně …“).
  Kdyby redakce dala přednost celé větě na 32 r, stačí „Řekl“ přesunout.
- **030v** začíná „Esta autoridad“ bez odsazení. Na skenu ověřeno, `pokracovani: true` ponecháno.

## Návrhy do glosáře
| heslo | doplnit tvary / pozn | důvod |
|---|---|---|
| poplachove-shromazdiste | `placa de arma`, `placas de arma`, `plaças de arma` | tisk 27 r, 27 v, 30 r; tvary nyní nefungují, proto stojí bez `{}` |
| tercio | `tertio` | 27 r „a cada tertio o regimiento“ |
| sikovatel | `sargentos menores` (případně) | 28 v „Sargentos mayores y menores“ |
| metator (nové, antika) | cs: metátor; `metator`, `metatores`, `Metator general`; pozn.: římský vyměřovač tábora (Vegetius II,7); Londoño ho ztotožňuje s generálním mistrem ležení | 29 v – 30 v |
| praefectus-castrorum (nové, antika) | `Prefecto castrorum`; pozn.: velitel tábora (Vegetius II,10), u Londoña obdoba generálního kapitána dělostřelectva | 30 v |
| protofyzik (nové, úřady) | `Protophisico`; pozn.: vrchní lékař vojska | 30 r |
| uredici-zoldu (nové) | `officiales del sueldo`; pozn.: veedor, contador, pagador | 31 r, 33 r; nyní bez odkazu |
| ordenanca | k `ordenanças` u Londoña (29 r, 29 v, 33 r) případně `bez_odkazu` v knižním glosáři | kolize s heslem domobrana |

## Osoby a místa (beze změny proti `preklad-C.md`)
Scipio Africanus; Xerxés, Dareios, Mithridatés VI.; Marcus Petreius, Lucius Afranius, Pompeius (Ilerda / Lleida,
Dyrrhachium / Durrës); Hannibal (Alpy, Piemont); Cicero; Gómez Manrique, Isabela Kastilská; Vergilius (citát).
