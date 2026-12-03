# Revize – dávka E (047r–058r, 23 stran)

Všech 23 stran jsem porovnal se skeny 97–117 (IIIF `full/max`, sporná místa ve výřezech). Strany 051v a 054v jsem porovnal s přetiskem 1536 (sken 118 a 124). Všechny strany mají `stav: zkontrolovano` a `overeno_clovekem: false`.

- `over_strany.py --prisne`: 0 chyb, 4 varování „ſ/f“ (048v/8, 052v/10, 054v/2, 058r/9). Všechna jsou falešná: ve skenu je skutečně *fe* (= fece).
- Odkazy `{…}`: 112, všechny funkční. Ověřil jsem je funkcemi `over_glosar_odkazy.py` omezenými na strany dávky. Celoknižní běh padá na chybě YAML v cizích stranách 163r, 163v, 166v, 167v a 170r.
- Hranice dávky 046v/047r a 058r/058v jsou v pořádku: tercíny jsou celé, `pokracovani` není potřeba. Výklad složení prachu na 058r (pozn. 3) jsem sladil s poznámkou na 058v (ledek, uhlí, síra; poměr „sei cinque e quatro“ s odkazem na 58 v).

## Změny podle stran
| Strana | Přepis (`de`) | Překlad, poznámky, odkazy |
|---|---|---|
| 047r | – | Stylistika: „vydrhnut“, „chuť k žrádlu“, „místo s hnojem přikrytým slámou“ místo „místo pokryté hnojem se slámou“. |
| 047v | – | Achillovi koně: doplněk „[zrození] proměnou“ je v hranatých závorkách, „táhli … do boje“ místo „vezli do pole“. Opraven doslovný překlad *altri solfo fanno, oue è bon uino*: dříve „tam, kde je dobré víno“, nyní „jiní připravují síru [rozmíchanou] v dobrém víně“. |
| 048r | – | **Věcná oprava:** *Le man … con lungne preme* = „rukama a nehty mu přejížděj proti srsti“, ne „ruce mu tiskni“. *piglia con dito* čtu jako *condito*, tedy „olej smíchaný s miříkem“; pozn. 1 je přepsána. „Nadmíru tlustý“ místo zdvojeného „příliš tlustý nad míru“. |
| 048v | – | Nadpis „Kapitola šestá.“, poznámka „V obsahu (Tabula): …“. Opravena první tercína: natřením se zpevní kopyto i šlachy. Pozn. 1 o osamoceném verši je zpřesněna. |
| 049r | – | Stylistika (lék „ať se léčí uměním, nebo zaříkáváním“). |
| 049v | – | „Vivola“ místo tvaru tisku „Viuola“ v `cs`. *Tal clyster e potion* = „příslušný klystýr a nápoj“. |
| 050r | – | Beze změny. |
| 050v | – | „Vivola“ místo „otok příušních žláz“ (výraz je vysvětlen na 049r). Tercína o udidle je přeložena srozumitelněji, „ukuj“ místo „ukovej“. |
| 051r | **razza → raza, corazza → coraza, mazza → maza** | Sken má jednoduché *z* (rým *raza – coraza – maza*; stejně *aueza – alteza – allegreza* na 057r). Nadpisy „Kniha třetí.“ a „Kapitola první.“, „V obsahu (Tabula)“. Doplněn odkaz {scudo}. „S nekrytou tváří“ a „lehce [vyzbrojení]“. Vojsko se „utáboří“, ne „ubytuje“. Odkaz {maza} jsem odstranil, protože tvar není v glosáři (viz návrhy). |
| 051v | – | *parte sua del uallo* = „svůj díl kůlů na val {uallo}“ (dříve „palisády“, která v glosáři patří k *steccato*). *Concio quel campo* = „naložil s tím vojskem“. Pozn. 1 (cauaglieri) je zpřesněna. |
| 052r | **fattezze → fatteze** | Jednoduché *z* podle skenu. Doplněn odkaz {scudo}, „dnes nejasné“. |
| 052v | – | Tercína s hodnostmi zní „jako vyšší [hodnost] velitel jízdy“. Doplněn odkaz {imperatore}. Nováček „se v poli stavěl do bitvy“: dříve chybně „vojsko se řadilo“. |
| 053r | – | *fanti* = pěchota / pěšáci (dříve „pěší“). Doplněn odkaz {sagittari}. |
| 053v | – | Termíny podle glosáře: principes {Principi}, hastáti {hastati}, triáriové {triarij}. Doplněn odkaz {scudi}, podmět „[Triáriové]“. |
| 054r | – | „Aby se umění dobře porozumělo“. Lehká zbroj „pod ochranou těchto [těžkooděnců]“. *Galuppi* = čeledíni {Galuppi}, podle glosáře. *tribuli* = nášlapní ježci, podle glosáře. Opraveny vozy se srpy: dříve „koně [poháněni] železem a ohněm“, nyní „ozbrojené vozy se železem a ohněm táhli rychlí koně“. |
| 054v | – | Nadpis „Kapitola druhá.“, „V obsahu (Tabula)“. *Larte del soldo* = „žoldnéřské řemeslo {soldo}“. Z pozn. 5 jsem vypustil výklad, který obsahuje glosář. V pozn. 6 je „Velká kompanie“. |
| 055r | – | „Kompanie svatého Jiří“ podle glosáře (kompanie), „ze svých družin“. Doplněn odkaz *mistier del soldo* = „žoldnéřské řemeslo {soldo}“. *accampar* = „táhli s ležením před města“. |
| 055v | **Gli parran → Cli parran** | Tisková chyba (C za G) ponechána, vysvětluje ji nová pozn. 5. *maglie* = kroužková zbroj, podle glosáře. „Žádné pilum“. |
| 056r | **lerario → l'erario** | Apostrof je v tisku. Stylistika: „pětadvaceti zlatými“, „všechny rozdělené“. |
| 056v | – | „K druhé části [otázky] říkám“, „přicházejí od stád dobytka“. |
| 057r | **altezza → alteza, dallegrezza → dallegreza** | Jednoduché *z* podle skenu. Odstraněn odkaz {saccomanno}: *a saccomanno* je tu „za lupem“, kdežto heslo znamená čeledína. |
| 057v | – | *Antiocho imperatore* = vojevůdce {imperatore} (dříve „císař“). *Tribuli* = nášlapní ježci. **Věcná oprava:** *Vince, ariete, falci, e torre errante* je výčet obléhacích strojů podle Vegetia IV, 14–17 (vinee/kočky, beranidlo, zdové srpy, pojízdná věž), ne „přemáhá beranidlo…“. Přidána pozn. 3 s alternativním čtením. Interpunkce první tercíny. |
| 058r | – | Slovosled tercíny o talíři, sjednocený čas v tercíně o výbuchu („vymrští … prorazí“). Pozn. 3 je sladěna s 058v. |

## Rozhodnutá sporná místa ze zprávy překladatele
- **048r „piglia con dito“** – čtu jako *condito*, tedy „olej ochucený, smíchaný [s miříkem]“. Vyhovuje to syntaxi (*De olio onzi tre, con un po dapio pisto*).
- **057v „Vince“** – výčet strojů (viz výše). Vegetius uvádí přesně vineae, aries, falx a turris ambulatoria.
- **Jednoduché z** – tisk sází *z* jedním znakem s dolní kličkou i tam, kde dnešní italština píše *zz* (*pezo, raza, coraza, maza, alteza*). Rýmy to potvrzují. V dávce jsem přepis sjednotil podle tisku. V jiných dávkách zůstávají tvary *corazza, mazza, razza* (4–6 výskytů), proto doporučuji celoknižní kontrolu.
- **055v „Cli parran“** – ve výřezu je jasně C, jde o tiskovou chybu.

## Dál sporná místa (k rozhodnutí člověkem)
- **047r** „di cossa inhesta“ – „se ztuhlými kyčlemi“, výklad nejistý (pozn. 2).
- **047v** „Carbon, el fabro, el turcho, e calcaspugna, / El balzan da la testa in la frontiera“ – jména koní; *calcaspugna* je neurčené, *frontiera* = lysina, nebo „v přední řadě“.
- **048v** „che se curo languente / Quando el fe in hemo baccho alquanto allegro“ (Cheirón) – narážka nejasná, alternativy jsou v pozn. 3.
- **051v** „Eccetto ne i bagordi e ne i cotorni“ a „abardassati“ – výklad v poznámkách je ponechán.
- **052v** „Decio“ – snad decurio nebo decanus.
- **053r** „i fanti à scotti“ – „na porážku“, nejisté.
- **054r** „gli barri di questa eta“ – „šibalové“, nejisté.
- **055r** „Fe col germano Alberigo ualente“ – *fe* = fu?, nebo fece [kompanii]?; „e libertade. / Gittar“ – „vybojovali svobodu“ je přeloženo podle smyslu; „El Mantuan“ je neurčený.
- **055v** „A pena homini tre di Cathenaccio“ – nejasné.
- **056r** „Che non parue à tor lor senza bilancia“ – nejisté. Kdo „à sacco gli assigno“: senát Caesarovi, nebo Caesar vojsku?
- **057r** „El conte Ioani uenne el Perusino“ – jedna, nebo dvě osoby? Neurčeni jsou také Balestraccio, „quel de Acello“ a Mostarda.
- **058r** „artimonie“ – „důmyslná zařízení“, nejisté.

## Návrhy do glosáře
| id | cs | it tvary | kategorie | pozn |
|---|---|---|---|---|
| palcat (doplnit tvary) | palcát | **maza, maze** | zbraně | jednoduché *z* podle tisku (051r a další) |
| kyrys (ověřit) | kyrys | coraza ✓, corazza ✓ | – | oba tvary jsou v glosáři |
| doprovod (doplnit tvar) | doprovod | **ascorta** (a scorta) | – | 057r „se si ua ascorta“ |
| kocka (doplnit tvary) | kočka | **vinea, vinee, vince?** | obléhání | 057v; *vince* jen při přijetí výkladu |
| zdovy-srp (nové) | zdový srp | falce, falci | obléhání | lat. falx muralis, hák k strhávání cimbuří (Vegetius IV, 14); 057v |
| zbroj-tezka (zvážit) | těžká / lehká zbroj (těžkooděnci / lehkooděnci) | graue armadura, leggier arma | antika | 054r, Vegetiovo dělení pěchoty |
| velitel-jizdy (ověřit) | velitel jízdy | mastro de caualier ✓ | – | funguje |
- **kůň ← corsier**: v knize se překládá jako „oř“ (047v, 049r, 051r). Zvážit, zda do hesla nepřidat cs variantu „oř“, nebo překlad sjednotit na „kůň“.
- **saccomanno**: v obratu *a saccomanno* znamená „na lup“, nikoli čeledína. Odkaz u tohoto obratu nedávat.

## Osoby a místa pro rejstřík (doplněk ke zprávě preklad-E)
Beze změn proti `preklad-E.md`. Navíc: Vegetius jako pramen výčtu obléhacích strojů (057v). „Kompanie svatého Jiří“ je zapsána jako kompanie, podle glosáře.
