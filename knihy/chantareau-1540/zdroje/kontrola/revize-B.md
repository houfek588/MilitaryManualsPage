# Revize – dávka B (008r–013v, sken 21–32)

Každá strana porovnána se snímkem z PDF (strana PDF = sken + 2) a `cs` s `de` větu po větě. Všech 12 stran má
`stav: zkontrolovano`, `overeno_clovekem: false`. `over_strany.py … --prisne`: 12 stran, 0 chyb, 0 varování.
`over_glosar_odkazy.py`: na stranách dávky žádný nefunkční odkaz. Dočasné snímky jsou smazané.

## Přehled oprav

| Typ | Počet | Kde / co |
|---|---|---|
| Přepis `de`: kapitály U → V podle rukopisu | 17 | nadpisy AVX LIEVTENANS (008v), AVX SERGENS DE BATAILLE (009r), AVX PORTENSEIGNES (010v), AVX SERGENS DE BENDE (011v), AVX CAPS D'ESQVADRES (012r); VOVS (008v, 009r, 010v, 011v, 012v); AV partir (009v), AV matin (010r); QVANT (009v, 010v, 012v) |
| Legenda 013r | 1 | znak ◊ → ◇ (v `de` i `cs`) podle Sjednocení; legenda sedí se snímkem (◇ obrnění, p pikenýři, a halapartníci, o arkebuzíři, A prapory); poznámka 3 shrnuje legendu pro celý rukopis |
| Věcné opravy překladu | 9 | 008r „ou y puissiez auoir honneur“ = podnik, „při němž“ můžete získat čest (ne „nebo o [příležitosti]“); „auec nombre de voz gens“ = s částí svých lidí; „faictes vostre charge“ = veďte útok (ne výpad); 008v „le temps est que“ = doba žádá; 009r „honneur n'y soit surpris“ = neutrpěla úhonu; „quel nombre de gens il ha“ = kolik lidí má [každý hejtman] (ne „on sám“); 009v „les receuoir a vostre honneur“ = přivítat je se ctí; 011v „phifres ne tabourins“ = pištci ani bubeníci (osoby, podle Sjednocení); 012r „celles“ = naslouchací hlídky rozestavené toho dne; 012v „a failly a son guet“ = zanedbá svou stráž |
| Terminologie podle Sjednocení | 6 | aduenue = přístup (010r, 2×); armer = obložit (013r, 2×: „obložit předek a konec“, „šiky obkládat [střelci]“); appoinctez = dvojžoldnéři (011v), apoinctemens = přídavek k žoldu (009r, 012r); doplněno `{mot du guet}` (010r), `{limasson}` (013r, 013v), `{Lieutenant du Roy}` (009r) |
| Odstraněné nefunkční `{…}` (tvar není v glosáři) | 13 | embuscade (008r), embuscades (013r), lieutenantz du Roy, Lieutenantz, Coronnal (009r), Coronnal, coronnalle (010r), coronnal (011r), Coronnal, sergens des bendes, appoinctez (011v), escadre, chefz de chambre (012r), squadre (012v); zdvojený `{front}` vedle `{fronc}` (009v) |
| Stylistika | ~10 | drobné úpravy slovosledu a vazeb (008r, 008v, 010v, 011r „držet dům otevřený“, 012v) |
| Poznámky | 10 | 009v pozn. 5 přepsána (stížnost se týká svěřování ochrany dělostřelectva cizím pěším, ne obsluhy); 009r pozn. 1 = jednorázové vysvětlení dvojžoldnéřů v dávce; 009r pozn. 3 a 013r pozn. 2 zkráceny (glosář má hesla šikovatel bitvy, šnek); 009v pozn. 4 (comme la gelee) zpřesněna; zkráceny 008r/4–6, 008v/1, 008v/3, 012r/1–2 |
| Párování, úplnost | 0 | bloky odpovídají odstavcům rukopisu; nic nechybí; hranice stran (007v → 008r „… combien ilz | ont“, 011v → 012r „et en ce cas“) sedí se snímky |

## Sporná místa k rozhodnutí člověkem

1. **009v „comme la gelee“**: „ne vous est baillé le gouuernement de l'artillerie comme la gelee“. Ve zvětšeném snímku
   se čte jednoznačně, smysl ale nejasný. CS: „se vám dnes dělostřelectvo nesvěřuje do správy ‚comme la gelee‘“
   (ponecháno v originále s poznámkou). Mohla by to být chyba písaře při opisu, obrat není jinde doložený. Návrh:
   ponechat, dokud se nenajde paralela.
2. **009v „gouuernement de l'artillerie … estranges nations sont preferees“**: chápu to jako ochranu (střežení)
   dělostřelectva v ležení, kterou dostávali raději cizí pěší (Švýcaři, lancknechti), protože navazuje na
   „si voz bandes sont ordonnées pour la garder“. Překladatel to v poznámce chápal jako cizince v obsluze děl. Opraveno
   na první výklad, potvrdit.
3. **011r „seruiez de voyle aux Souldards“**: CS „být vojákům plachtou“ (voile). Obraz je nejistý, možná i
   „závojem“ (= krytem). Ponecháno s poznámkou.
4. **008r „vng fort dessus l'aesle de vostre retraicte“**: CS „silný bod“, poznámka uvádí i výklad „silný oddíl“.
5. **013r „comme l'on doibt armer bataillons“**: CS „jak se mají šiky obkládat [střelci]“, podle nadpisů obrazců
   („Armez de arquebusiers sus les helles“). Kdyby šlo o obrnění (gens armez), bylo by „[obrněnými muži]“.
6. **009r „lieutenantz du Roy“**: CS „královští místodržitelé“. V 009r stojí množné „tous lieutenantz du Roy“,
   proto ne „generální místodržitel“ (to je jen u jednotného čísla „le Lieutenant du Roy“, 009r, 010r).

## Nejistá čtení
Žádná nová. Ponechané písařské tvary: „contententement“ (010r), „reduyre / redure“ (013r), „puissez“ (011v, 012v),
„vielle“ (012r), „recepuez“ (008v), „san question“ (010r), „afin qui“ (007v, dávka A).

## Návrhy do glosáře (glosar/jazyky/fr.yaml – doplnit tvary, pak lze `{…}` vrátit)

| heslo (id) | doplnit tvary | kde v dávce |
|---|---|---|
| zaloha | embuscade, embuscades | 008r, 013r (+ 006v) |
| plukovnik | coronnal, Coronnal | 009r, 010r, 011r, 011v |
| plukovnicky-prapor (nové) | cs „plukovnický prapor“, tvary coronnalle, enseigne coronnelle; kategorie prapor | 010r |
| generalni-mistodrzitel | lieutenantz du roy | 009r |
| porucik | lieutenantz | 009r |
| sikovatel | sergens des bendes, sergent de bende | 011v |
| dvojzoldner | appoinctez (pozn. pro FR: appointé = voják s vyšším žoldem, ne Doppelsöldner ve zbroji) | 011v (+ 005r, 005v) |
| druzstvo | escadre, squadre | 012r, 012v |
| velitel-svetnice | chefz de chambre | 012r |
| obrneni (nové) | cs „obrnění“, tvary gens armez, picquiers armez; kategorie zbroj; pozn. pikenýři v půlzbroji, v obrazcích ◇ | 013r, 013v |

## Osoby a místa
Žádná jmenovaná osoba ani místo (obecně „le Roy“ = František I.; autorova nemoc / zranění na 008r a 010v).

## Obrázky
Žádné (013v má jen ozdobnou kartuši s textem; obrazec šneka je na 014r, tj. v dávce C).
