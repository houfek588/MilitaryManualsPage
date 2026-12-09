# Revize R08 – Albrecht, Kriegsordnung 1555, fol. 46 r – 54 v (skeny 137–154)

Všech 18 stran jsem prošel proti skenu (výřezy ×2) a nastavil jim `stav: zkontrolovano` (`overeno_clovekem` zůstává `false`).
`over_strany.py --prisne`: 0 chyb, 1 varování (050v blok 10 – krátká položka „Potom vozy s trámy.“, nepoměr délek je v pořádku).
`over_glosar_odkazy.py`: v knize 0 nefunkčních odkazů.

## Opravy přepisu `de`
| strana | oprava |
|---|---|
| 046v, 047r, 047v, 048r, 051r | **hauptman → heuptman** (celkem 12×, vč. heuptmans, heuptleuthen, fusheuptleuthen). Ve skenu je zřetelně „eü“ jako v „beuelich“, shoduje se to s 037r a 039r. Odkazy `{}` jsem upravil podle nového tvaru. |
| 046v | Rott → **Roth** (2×). |
| 047v | veldtleger → **Veldtleger** (velké V podle rukopisu). |
| 049r | zuntstrick → **zintstrick** (shoda s „Zintstrick“ na 028v). |
| 049v | basilischken → **Basilischken**; gefess → **gefes**; „die Wagen mit den Radt…“ (velké W). |
| 050r | Hierbey → **Hirbey**; handtroren → **handtrorn**. |
| 050v | zielscheitern → **silscheitern** (dlouhé ſ jako v „scheitern“, srov. „Silscheitern“ na 029r). |
| 052r | Der Buchssenmeister prouitt → **Der Buchsenmeister prouit**; buchssen → **Buchsen** (odst. 2). |

Čísla jsou ověřena ve skenu: 36, 360, 144, 60, 60, 18 zl.; 3005 osob, 516 vozů, 3606 koní, 3 Sel 9 Rutten, 44078½, 131664½;
1500 / 500 / 6000 / 2250 / 61875 / 4 Sel; 193539½; „.6. Sel .2. Rutten“; 7 Sel 2 Rutten; 992, 155, 183, 123, 117½, 16, 2½ hundert.
Všechno souhlasí s přepisem.

## Opravy překladu a terminologie
- **Provazec**: „sel/sely/selů“ jsem nahradil tvary „provazec/provazce/provazců {Sel}“ s `{Rutten}` (048r, 048v, 052v). „Pravé čtvercové prostranství“ jsem sjednotil na **„řádné čtvercové prostranství“** jako na 028r a ve 20 dalších stranách.
- **Vrácené odkazy** (glosář je nyní zná): zeugkdiener, zeugkmeister / veldt zeugkmeisters, zeugk, gschutz, gewaltigen hauffen, veldtzugk / veldtzug,
  schantzpauren / Schantzpauren, gefass / gefes / gefessen, handlanger, martiren / martir, feldtschlangen, Nachtigal, Basilischken, ladtschauffeln,
  hagelgeschos, hellebarten, sturmleittern, schloss / Schloss, vrtheil, veldtmarschalchs / feldtmarschalch, kriegsrethen, wundtartzt, einspeniger,
  Futtermarschalch, Ritterschafft, hohen emptern, henckers, obrigkeit, taghut, herschafft, hurt, amptleuthen, verehrung, kriegsleuth, Summa Summarum.
- **Odstraněné odkazy**: `{zunt pulver}` (049r) vedl na heslo „střelný prach“, překlad ale zní „zápalný prach“ (viz návrhy). Dvě poznámky jsem vypustil, protože je nahrazuje heslo glosáře (046v gefass – lafeta, 054v Futtermarschalch).
- **Věcné opravy**:
  - 049r: přidané „rychle hodit mosty“ jsem opravil na „hodit mosty“.
  - 048v: „přidavači“ jsem nahradil termínem pomocníci u děla {handlanger}.
  - 047v: přeformuloval jsem „man findt manchen / wolt er einem biderman gleich sein / er wer vier oder funffeltig“ na „kdo by musel být čtyř- nebo pětijediný, kdyby chtěl obstát jako poctivec“ a „seltzam Regiment vnd gugrefur“ na „počínají si tak podivně a tropí takové bláznovství“. „zuentlauffen oder zuentreiten“ je nově „utéci pěšky nebo ujet na koni“.
  - 047r: „beschissen“ jsem vystihl jadrněji („ošulit“).
  - 046r: „gros oder klein hans“ je nyní „velký, nebo malý Hans“ s poznámkou.
  - 052r: „verehrung“ je nově čestný dar.
  - 050v: „halben gefessen“ jsou poloviny lafet (sjednoceno s 029r), „obersten“ vyšší velitelé.
- **Poznámky**:
  - 048r: nové poznámky 3 a 4 s ověřením součtů (viz níže).
  - 052v: nové poznámky 3 a 4 o plochách.
  - 050r: „zangen kolen“ jsou kleště a uhlí (srov. 030r).
  - 048v: u „enckeln“ jsem doplnil možné čtení „Angeln“.
  - 051v: u „abentessen“ jsem doplnil alternativní výklad.
  - 054v: nová poznámka ke čtení „rumormeister“.

## Ověření souhrnů (zadání R08)
**131 664½ zl. (048r) – SOUHLASÍ:** 87 586 zl. (žold k dělům, 028r) + 44 078½ zl. = 131 664½ zl.

**193 539½ zl. (052v) – SOUHLASÍ:** 131 664½ + 61 875 (vozová hradba, 048v) = 193 539½ zl. Odhad 6000 zl. „ostatních nákladů“ (048v) v součtu není.

**44 078½ zl. (048r) – nelze přesně sestavit, rozdíl asi 150 zl. (0,3 %):**
- Počet vozů souhlasí: soupis na 028v–030v dává 45 + 88 + 71 + 32 + 280 = **516**.
- Počet koní souhlasí: 516 × 4 = 2064 tažných, k tomu 1500 volných (043r) a 42 jezdeckých koní úředníků (zbrojmistr 6, písaři, pokladník a ranhojič 4, zbrojní služebníci 24, vozmistři 8). Celkem **3606**.
- Peníze:

| položka | zl. |
|---|---|
| služné úředníků a řemeslníků 035v–047r (zbrojmistr se štábem 363, poručík 80, šancmistr 80, zbrojní správce 38, 8 vozmistrů 144, profous 16, strážci prachu 36, zbrojní služebníci 360, zvedači 144, tesaři 60, kováři 60, koláři a vozaři 60, bednáři 18) | 1459 |
| 1500 šancířů s hejtmanem (039v) | 6016 |
| 3564 koní po ortu denně (7½ zl. měsíčně) | 26 730 |
| vozoví pacholci 3 na 8 koní = 1336½ × 7½ | 10 023¾ |
| **celkem** | **≈ 44 228¾** (rukopis 44 078½) |

Rozdíl nelze přičíst žádné jednotlivé položce. Počet osob podle tohoto modelu vychází asi na 2990 (rukopis 3005). Podrobně to uvádí poznámka 3 na 048r.

**Plochy (052v; 1 provazec = 10 prutů):**
- dělostřelectvo 6 provazců 2 pruty = 62 prutů (3844 □ prutů)
- vozová hradba 4 provazce = 40 prutů (1600 □ prutů)
- součet ploch 5444 □ prutů, tj. strana asi **73,8 prutu (7 provazců 4 pruty)**
- rukopis uvádí **7 provazců 2 pruty = 72 prutů (5184 □ prutů)**, tedy asi o 5 % méně

Ani údaj 6 provazců 2 pruty se z dílčích ploch sestavit nedá. Čtverce 15 druhů děl (018v–028r) dávají 2933 □ prutů, prostranství osob a vozů z 048r (39 prutů) 1521 □ prutů. Dohromady je to 4454 □ prutů, tj. strana asi 66,7 prutu. Autor plochy patrně jen odhadoval (srov. nesoulad u kartoun na 021v). Obojí je v poznámkách na 052v.

## Sporná místa (k rozhodnutí)
1. **heuptman × hauptman**: v dávce jsem všude přepsal na „heuptman“ podle skenu. Doporučuji projít i ostatní dávky, protože B08 psala „hauptman“ systematicky.
2. **051v „darumb bestet er aber sein abentessen“**: překlad „riskuje tím svou večeři“ (rčení: jde na vlastní nebezpečí). Alternativa: „bestellt er … sein abentessen“ = smí odejít jen pro večeři. Návrh: ponechat s poznámkou.
3. **047v klení „pots tufft / schwert dufft / gots kreisch / schwert kraut“**: ponecháno v původní podobě s poznámkou. „schwert“ = schwört (přísahá), „potz“ je eufemismus za „Gottes“. Výklad tufft = Taufe (Boží křest) je pravděpodobný, ale nejistý.
4. **044 078½ zl.**: rozdíl asi 150 zl. proti rekonstrukci. Rozhodnout, zda poznámku ponechat v této podobě („nelze přesně sestavit“).
5. **053r–054v**: úroveň 1 u „Volget der Ritterschafft vnd Reisigen Stadt vnd regiment“ odpovídá ZADANI_REVIZE (053r). Do STRUKTURY v kniha.yaml zatím 053r doplněn není (návrh z B08 trvá).

## Nejistá čtení
- 046r „gehn lassen“ (rukopis spíš „gegn“): čteno gehn.
- 047v „vorgehuttet“, „proueit“ (= profeit).
- 048r „vorampten“ / 052v „verampten“ (= verämpten, osoby v úřadu).
- 048v „mit enckeln“ (snad Angeln).
- 049v „lohnselen / lohnegeln“.
- 050v „lonstangen“.
- 051r „verredenlich“ (= verräterlich?).
- 052r „fron“ (rukopis „fröni“?).
- 052v „schantzwoll“ (vlna, nebo Schanzwellen).
- 054v „rumormeister“ (písmo „rinnermeister“) a „Schlachtmeister“ (spíše „Schlactmeister“).

U všech je poznámka na straně.

## Hranice dávky
- 045v → 046r: 046r začíná novým odstavcem („Sie sollen auch …“) se zdobnou iniciálou, navázání je v pořádku.
- 051r → 051v: věta přes hranici („… vnd zuuor der | zeugkmeister …“), 051v má `pokracovani: true`, v pořádku.
- 054v → 055r: 055r začíná novým odstavcem („Was aber mer amptstragende personen …“), v pořádku.

## Návrhy do glosáře (glosář jsem neupravoval)
- **zápalný prach** ← doplnit tvar „zunt pulver“. Tvar se teď normalizuje na „střelný prach“ (kolize Zündpulver v obou heslech), proto jsem odkaz na 049r odstranil.
- **poloviční kartouna** ← „halben Cartaunen“; **poloviční kulverina** ← „halben schlangen“; **moždíř** ← „halben martiren“.
- **vahadlo** ← „silscheitern“, „Silscheitern“ (029r, 050v).
- **nabiják** ← „setzkolben“, „ansetzkolben“ (ověřit, zda existuje heslo).
- **vozné / vozy** ← „wagenburgkwagen“ → vozová hradba.
- Nová hesla:
  - kolář ← Radtmacher, Radmacher
  - vozař ← schirmacher, Schirrmacher
  - bednář ← fasbinder, putner, Butner
  - platnéř ← platner, platnern
  - hráč na tympány ← herbancker, herbanckern
  - bitevní mistr ← Schlachtmeister (nejisté)
  - propuštění ← vrlaub
- „Edleuth / Edel“ (šlechtic) a „Cantzley“ (kancelář) zatím nemají heslo; nejsou nutné.

## Osoby a místa
Žádná vlastní jména (jen rčení „gros/klein hans“, „federhans“, „bruder veit“ na 047v; „im gantzen reich“ = Svatá říše římská, 048r).
