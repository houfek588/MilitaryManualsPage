# Přepis – dávka B (012r – 022v)

Londoño, *Discurso sobre la forma de reduzir la disciplina militar* (Brusel 1589). Režim: přepis ze skenu
(`obrazky/sken-0056.jpg` – `sken-0067.jpg`), OCR BNE jen pomocně (u této části je velmi slabé, dvoustrany slité).
Všech 22 stran: `stav: chybi_preklad`, `overeno_clovekem: false`, pole `cs` nevyplněno.
`python -I nastroje/over_strany.py knihy/londono-1589 012r … 022v --prisne` → 22 stran, 0 chyb, 0 varování.

Sazba v této části je **antikva** (ne kurzíva), bez iniciál, marginálií, vyobrazení a dřevořezů.

## Přehled stran

| Strana | Sken | Obsah | Hranice |
|---|---|---|---|
| 012r | 56 R | místo pikenýrů v šiku; třetina setniny arkebuzíři, šik s dutým středem; morriony; arkebuzy (kalibr, hlaveň 4½ píďe) | začíná `pokracovani` („que de ordinario arrojan…“ – 011v končí „y otras cosas“, kustoda „que“) |
| 012v | 57 L | pažba arkebuzy, serpentiny „de golpe“, meče; srovnání tercií s římskými legiemi (počty legie) | |
| 013r | 57 R | římské hodnosti a funkce (Tribuno, Augustales, Aquiliferos … Candidatos) | odstavec pokračuje; „senzilla“ přesunuto na 013v |
| 013v | 58 L | pokračování: Munifices, centurioni, Decanos, řemeslníci legie | „officio“ přesunuto na 014r |
| 014r | 58 R | konec výčtu; tercia proti legiím, úpadek pravomoci mistrů ležení, příplatky (ventajas) | |
| 014v | 59 L | příplatky přidělovat na návrh kapitánů; odebraná pravomoc nadřízených → neposlušnost | „precedente“ přesunuto na 015r |
| 015r | 59 R | mistři ležení a jejich podřízení; nejvyšší šikovatelé (sargentos mayores) | |
| 015v | 60 L | tresty šikovatelů; generální bubeníci (atambores generales), trubač | kustoda „de vn“ (ne součást textu) |
| 016r | 60 R | dovednosti bubeníků; barachelové (capitanes de campaña) | |
| 016v | 61 L | barachel; auditoři; alguaciles, žalářníci, kati; tresty | „soldado“ přesunuto na 017r |
| 017r | 61 R | nehodní trestanci; furýři (furrieres mayores); lékaři a ranhojiči | |
| 017v | 62 L | podřízenost úředníků mistru ležení; tercio aspoň 3000 mužů; čtverhranný šik v rovině | |
| 018r | 62 R | mušketýři na vidlici; jízda tercia, koně a soumaři | |
| 018v | 63 L | ženy v ležení (8 na 100 vojáků), pacholci (moços) | „occupar“ přesunuto na 019r |
| 019r | 63 R | 1600 pikenýrů / 1400 arkebuzírů; poměr arkebuzírů, escudo příplatku, toston | |
| 019v | 64 L | arkebuzírské setniny, jejich kapitáni; výcvik | |
| 020r | 64 R | římský výcvik: vojenský krok, běh, skok, plavání | |
| 020v | 65 L | plavání; římská výzbroj (grauis / leuis armatura); cvičné štíty | „tambien“ přesunuto na 021r |
| 021r | 65 R | cvičení u kůlů, střelci, jezdci; pochody se zátěží | |
| 021v | 66 L | snášení útrap (Alexandr, Hannibal v Capui, Řím); lov | „hombres“ přesunuto na 022r |
| 022r | 66 R | lov (Xenofón, Filón); výsady vojáků, osvobození od daní; zbraně a oděv | |
| 022v | 67 L | castrense bona; zatýkání a soudní pravomoc mistrů ležení (příklady Cambrésis, Speyer, Valenza) | končí „deuese hazer“ – „siempre“ (ſiẽ-\|pre) patří celé na **023r** |

Pro dávku C: **023r začíná slovem „siempre“** (rozdělené „ſiẽ-|pre“ přes hranici stran) a pokračuje odstavcem
z 022v (`pokracovani: true`).

## Zásady použité při přepisu
- Odstavec = odsazený začátek **nebo** nový řádek po krátkém (nedosázeném) řádku – tiskař místy neodsazuje
  (012r „Han de traer“, 013r „Formauan“, 016v „Para poder“, 019r „Los Capitanes generales“).
- Slova sázená dohromady rozdělena (de la, a los, a lo menos, a quienes, a requisition, si no, es forçado,
  echar mano, de a pie, de a cauallo); spojená přes konec řádku slova spojena (adoleçian, ochocientos).
- Tildy rozepsány (mãgas → mangas, qñ → quando, tiẽpo → tiempo, Podriãse → Podrianse); `Magd.` → Magestad
  (017r); **`maest.` → maestres** (017v „mandando a los maest. de cãpo“).
- Akcenty jen kde jsou v tisku (à, á: „de á 371.“ na 017v je zřetelně ostrý).
- Kustody a signatury vynechány. Signatura na fol. 19 r je chybně **„d 3“** (má být e 3; 15 r má také d 3) – tisková chyba, do textu nepatří.

## Opravy proti OCR (výběr)
OCR BNE je pro tyto strany téměř nepoužitelné (slité dvoustrany, „vallan dos magas“, „vn $a“, „e lirio“,
„Ellugar délos“ …). Celý text je přepsán ze skenu. Zásadní místa:
- 012r „vastan dos mangas de à cinquenta“ (OCR „vallan … magas“), „costados“ (OCR „collados“), „vna vnça“
  (OCR „vn $a“), „es vn estribo“ (OCR „e lirio“), „mas luengo“ (luẽgo, OCR „luego“).
- 013r „Tessararios“, „Metadores“, „adoleçian“ (rozděleno „ado|leçian“).
- 016v „para tener los emprison“ (OCR nečitelné).
- 018r „no se an de apartar“ (tisk „ſean“), čísla 58., 800., 8., 1400., 200.
- 017v čísla 3., 10., 4., 47., 53., 890., 371. ověřena zvětšením.

## Nejistá čtení a tiskové chyby (k poznámce překladatele)
- **014v** `[espacificar?]` – „Dexo de eſpacificar“: písmeno přepsané perem čtenáře, tisk nejspíš „espacificar“ (za especificar).
- **022v** `[desquadro?]` – „otro cabo desquadro en Valencia del po“: koncové písmeno přepsané čtenářem; smysl „desquadra“.
- **012r** „no es necessario **sel en canon**, mas luengo de quanto …“ – tisk „ſel ẽ canõ“, zjevná chyba za „ser el
  cañon“ (čtenář na okraji „ser e[l]“). Tilda rozepsána mechanicky; „canõ“ = canon (cañon) i výše „el canon 4. palmos“.
- **012r** „reforcado“ (bez cedilly v tisku), „crezcan“ (písmeno c/e nezřetelné).
- **012v** „por las que aquel tiempo se hallan“ – chybí „de“ (doplněno rukou čtenáře, nepřepsáno).
- **012v** „y secenta y sey cauallos“ – „sey“ tisková chyba za seys.
- **013r** „de tribuendo que jus“ (lat. *tribuendo jus*), „señalanes“, „Tessararios“, „dupplares“ podle tisku.
- **014r** „ya se dizen“, „ya en vnos“ – tisk „y a“ s mezerou, čteno jako *ya*.
- **014v** „se ha introducido in obedientia“ – tisk s mezerou (= inobedientia); „excusarseyan“ dohromady podle tisku.
- **015r** „Sargentos majores“ (tisk), dále „mayores“; „con sigo“ s mezerou podle tisku; „espadaz“ (tisk).
- **015v** „echar les vandos“ (podle tisku, za „echar los“?).
- **016r** „y reconoscer“ – tisk má poškozené „v“ místo „y“.
- **016v** „tener los emprison“ (= tenerlos en prision), „y a ninguno açotar“ (podle tisku).
- **017r** „yguarlarse“ (za ygualarse), „excusarse ya todo“, „como en doblado“ (čtenář opravuje na „poblado“);
  „exercito“ částečně zakryto inkoustovou skvrnou (čitelné ze smyslu).
- **018r** „qui si los mosquetes“, „meyores“ podle tisku.
- **019r** „guarnicion delos“ – tisk „delos“ (smysl *dellos*), ponecháno.
- **019v** „o las quales acuden“ (smysl *a las quales*), „sufridores“ (přepsáno perem čtenáře).
- **020r** „no poderse hazer se primero los soldados no deprendian“ – „se“ za *si* (čtenář na okraji „si“).
- **020v** „los criados de **Oerano**“ – tisková chyba za *Verano* (čtenář na okraji „Verano“); „Leuis armaturę“ s ę.
- **021v** „que hauiendo **do** desde las columnas de Hercules“ – v tisku přebytečné „do“ (dittografie, čtenář škrtl).
- **022r** „en tan peligros y trabajosa profession“ – podle tisku; čtenář doplnil „tan-tos“ a „tan“.
- **022v** první slovo strany „**in quitar**“ – na 022v vysázeno „inquitar“, kustoda na 022r však „niquitar“
  → smysl *ni quitar* („nemá se jim zakazovat ani brát“). Přepsáno podle stránky, k poznámce.
- **022v** „a quienes à sus ministros“ (tisk „aquien es à ſus“) – smysl *a quienes o a sus ministros*.

Místa označená `[nečitelné]`: žádná.

## Rukopisné přípisky exempláře BNE (nepřepsány)
Hojná podtržení a marginální hesla čtenáře (Arcabuzeros, Tribuno, Augustales, Muro, Caça, Armas, Vestidos …),
opravy v textu (ser el, Verano, si, de, tantos/tan, poblado) a svislé čáry na okraji. Text nezakrývají, kromě
přepsaných písmen v „espacificar“ (014v), „sufridores“ (019v), „desquadro“ (022v) a inkoustové skvrny na 017r.

## Vady skenu
Žádné: skeny 56–67 úplné, foliace 12–22 souvislá, kustody navazují.

## Dřevořezy a vyobrazení
Žádné.

## Osoby a místa (pro poznámky překladatele)
- Alexandr Veliký (Babylón), Hannibal (Herkulovy sloupy, Capua, druhá punská válka), Xenofón (*Kynegetikos* –
  „tratado de venatione“), Filón Alexandrijský (*Život Mojžíšův*), Mojžíš.
- Císař Karel V. (Speyer – „Espira“), Luis Pérez de Vargas, Sancho de Mardones, místokrál sicilský;
  Cambrésis („Cambresy“), Valenza v Lombardii („Valencia del po“).
- Římské reálie: tribun, centurio primipilus, hastatus, princeps, triarius, aquilifer, imaginifer, signifer,
  tesserarius, optio, campigenus / antesignanus, metator, librarius, tubicen, cornicen, bucinator, mensor,
  beneficiarius, armatura duplaris / simplaris, torquatus, candidatus, munifex, decanus, centenarius;
  gravis / levis armatura, passus militaris / plenus.

## Návrhy hesel glosáře (k posouzení)
- `serpentina` – kohout zámku arkebuzy (serpentina de golpe = sklopný / úderový kohout), kategorie zbraně.
- `caxa` / `curuena` – pažba arkebuzy, kategorie zbraně.
- `horquilla` – vidlice (podpěra muškety), kategorie zbraně.
- `manga` – křídlo / „rukáv“ střelců u šiku (dos mangas de arcabuzeros), kategorie šik.
- `atambor general` – generální bubeník; `capitan de campaña` = barrachel; `furrier mayor` – vrchní furýr;
  `alguacil` – biřic; `bienes castrenses` – vojenský (táborový) majetek.
