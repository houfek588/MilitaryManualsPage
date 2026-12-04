# Revize – dávka G (str. 113–132, sken 120–139)

Robert Barret, *The Theorike and Practike of Moderne Warres* (1598). Revidovaných 20 stran má `stav: zkontrolovano`
a `overeno_clovekem: false`. Výsledek `over_strany.py … --prisne`: 0 chyb, 0 varování. Žádný `{Termín}` nevede na
neznámé heslo a žádný se na stránce neopakuje.

**Sken:** všechny strany jsem porovnal se snímky `archive.org/download/<id>/page/n<sken>_w1600.jpg`, a to celé
odstavce, marginálie, čísla i nadpisy. Přepis `de` odpovídá tisku a nenašel jsem v něm žádné chyby. Hranice stran
a pokračování odstavců (113 „instant“, 117 „high Generals“, 121 „Lege Manilia“, 123 „defend“, 125 „skilfull“,
127 „Platformes“, 129 „is,“, 131 „helpe“, 132 „cially“) sedí s kustodami. Dávka neobsahuje obrazce ani tabulky.

## Přehled oprav podle druhu
| druh | počet | kde |
|---|---|---|
| Campe-maister / Maister of the Campe / Maestre de Campo → plukovník (dosud „polní maršálek“ nebo „maestre de campo“) | 11 | 116 (podtitul, nadpis, text, pozn. 3 přepsána podle zadání), 117 (4× v textu, 2 poznámky), 118, 119 |
| Camp-maister Generall → polní maršálek (dosud „generální polní maršálek“) | 4 | 118 (3× v textu, marginálie) |
| Captaine Generall of the Artillery → generál dělostřelectva; Maister of the Ordinance → mistr dělostřelectva (dosud „generální kapitán dělostřelectva“ / „zbrojmistr“) | 14 | 121, 122, 131, 132 (text, nadpisy, marginálie, poznámky) |
| counter Round → protiobchůzka (dosud „kontraobchůzka“) | 9 | 114, 115 |
| squadra → družstvo (dosud „skvadra“) | 4 | 117 |
| názvy děl podle glosáře: kulverina, poloviční kulverina, kanon, sakr, falkon (dosud kolubrina, kartouna, sokol, falkona) | 9 | 124 (text a pozn. 12–13), 131 |
| myne / countermine → mina / protimina (dosud podkop / protipodkop) | 4 | 128, 131 |
| Pay-maister → plátce žoldu (glosář) | 1 | 113 |
| Drumme Maior → hlavní bubeník (glosář) | 1 | 115 |
| Arrayes → pochodový šik (glosář) | 1 | 113 |
| Odstraněné `{…}`, které vedly na věcně nesprávné heslo (Trauesse → traverza, front → čelo šiku, sallies ve smyslu výpadní branky → výpad) nebo se opakovaly | 11 | 125, 126, 129, 130, 132 |
| Věcné opravy překladu (posun smyslu) | 6 | 113 („žádat počet“ od důstojníků), 116 („incursions“ = nájezdy, ne výpady), 122 („entred by a nauie“ = proniknout, ne zdolat; „creeke“ = zátočina, ne úžlabina), 123 (doplněno [bránit] u kurtin), 129 („may annoy the enemy“ přeloženo doslova, viz níže), 132 (členění „True; but …“) |
| Stylistika a gramatika | 12 | 115 („přirozený dar“), 118 (péče o žold), 119, 121 („v poli i doma“), 123 („součástmi“), 124/128 („součásti“ místo „údy“), 125 („předpolí“), 127, 128, 130 (shoda rodu „macecha … z ní“), 131 |
| Poznámky zpřesněné nebo zkrácené | 9 | 113 (pozn. 2, 4, 9), 114 (odkaz [[046]]), 116 (pozn. 3, 10 – Janovské nařízení 1536), 118, 119 (odkazy [[116]]), 121 (pozn. 2), 124 |

Párování bloků, nadpisy ani rozsah originálu se neměnily, protože byly v pořádku. Mezititulky v kurzívě (*Bulwarkes.*,
*The Cauallero …*, *The gates …*, *Annotations …*, *The Officers which …*) mají podle ZADANI_REVIZE úroveň 3,
rozhovory a jejich podtituly a nadpisy oddílů o úřadu úroveň 2.

## Sporná místa k rozhodnutí člověkem
1. **„companie or bande“** (str. 117): *The Colonels companie or bande, doth preceede …* – CS: „Plukovníkova setnina
   {companie} čili rota {bande} má přednost …“. Podle zadání je band = setnina. Přeložit dvojici dvakrát jako
   „setnina“ ale nejde, proto jsem tu ponechal synonymum „rota“ (kniha.yaml uvádí „setnina (rota)“). Druhá
   možnost: „Plukovníkova setnina {companie}“ a „or bande“ vypustit.
2. **„quarter“ jako časový úsek** (str. 114): *vntill they haue furnished their quarter, the which they ought to bestow
   and spend in giuing turnes about the wals* – CS: „dokud neodslouží svou čtvrť noci“, stejně tak „ordenary quarters“
   = „řádné čtvrti noci“. ZADANI_REVIZE pro hradby předepisuje „úsek“, jenže „bestow and spend“ ukazuje na čas
   (šp. *cuarto* = strážní směna). Výklad jsem ponechal, vysvětluje ho poznámka 7.
3. **„the place“** (str. 113–114): *when the Ensignes … shall enter for guard … into the place* – CS: „na náměstí“
   (šp. *plaza*, prostranství s hlavní stráží). Možný je i překlad „do pevnosti“.
4. **„supra Roundes“** (str. 115) – CS: „nadobchůzky“, s poznámkou, že jde o protiobchůzky (šp. *sobrerrondas*).
   Šlo by také psát rovnou „protiobchůzky“.
5. **Trauesse** (str. 125–126, 129): Barret sám vykládá *Trauessa* jako „a flanker of a wall“, tedy **bok bašty**.
   Glosář (en) však tvar *Trauesse* přiřazuje heslu **traverza** (příčný val), a odkaz by tak byl věcně chybný.
   V textu proto stojí „bok/boky“ bez `{}`. Viz návrh do glosáře.
6. **„front or Curtaine“ / „Curtines of the Bulwarke“** (str. 125): Barret říká *curtaine* i čelu bašty. CS: „čelo
   čili kurtina {Curtaine}“, dále „čela bašty“ (poznámka 7 to vysvětluje).
7. **„may annoy the enemy“** (str. 129): *considering whether they be such as may annoy the enemy, or render him any
   commoditie* – překladatel změnil smysl na „mohly by posloužit nepříteli [proti nám]“. Vrátil jsem doslovný a
   smysluplný výklad: „zda by mohly škodit nepříteli, nebo mu naopak poskytnout výhodu“. Poznámka 2 je přepsaná.
8. **„stepdame“** (str. 130–131) – doslovně „macecha“ v uvozovkách, s poznámkou (šp./it. *padrastro*). Zvážit, zda
   v textu nepsat raději „převyšující výšina (macecha)“.
9. **Tiskové mezery** (str. 125 „The Tronera or ⎵“, str. 126 „The Tenazas, or ⎵“) – na skenu jsem ověřil, že jde
   o prázdné místo v sazbě. V CS stojí „[ … ]“ s poznámkou.
10. **Nadpis „THE FIRST DIALOGVE.“ uvnitř knihy IV** (str. 116) a mluvčí *Gentlemen* místo *Captaine*: tiskové
    chyby, ponechány a vysvětleny poznámkou (ověřeno na skenu).
11. **Caesar de Napolie u Turína** (str. 113): poznámku o datu jsem zmírnil („Turín v letech 1536–1562 držený
    Francouzi“), protože rok pokusu se mi nepodařilo spolehlivě ověřit.

## Nejistá čtení
- Str. 129: tmavou skvrnu na mikrofilmu („th[en] must“, „of w[hat] depth“) jsem na skenu ověřil. Doplnění podle OCR
  a smyslu je přesvědčivé, poznámka 3 zůstává.

## Návrhy do glosáře (glosář jsem needitoval)
| id | cs | tvary (en) | kategorie | pozn |
|---|---|---|---|---|
| bok (existuje, zaklad) | bok (bašty) | **přidat** Trauesse, Trauesses, trauesses, flanker, flankers | opevneni | Barret: „Trauessa … is a flanker of a wall“. Současně **odebrat** Trauesse z hesla traverza (en.yaml), kde vede na „příčný val“. |
| vypadni-branka (nové) | výpadní branka | sallies (ve smyslu průchodu), issues, sallie-port | opevneni | Barret: sallie = výpad i „a secret issue for the souldiers to passe out of a wall, bulwarke, or fort“. Nebo doplnit pozn. hesla výpad. |
| celo-basty (existuje, zaklad) | čelo bašty | (en tvar zatím ne – *front* koliduje s čelem šiku) | opevneni | jen pro informaci |
| mistr-delostrelectva / zbrojmistr | mistr dělostřelectva | Maister of the Ordinance, Maister of the Ordenance | hodnosti | podle ZADANI_REVIZE vede na heslo zbrojmistr; doplnit tvar *Ordenance* |
| general-delostrelectva | generál dělostřelectva | Captaine Generall of the Artillery, Captaine generall of the Artillerie, Generall of the Artillerie | hodnosti | dtto |
| pisar-delostrelectva | písař dělostřelectva | Clarke of the Artillerie, Clarke of the Ordinance | urady | str. 132 |
| platforma (nové) | plošina | Platforme, Platformes | opevneni | plochá bašta uprostřed dlouhé kurtiny (it. *piattaforma*), str. 126 |
| klešte (nové) | kleště | Tenaza, Tenazas | opevneni | Barret: „a little hold or Keepe made of one Curtine or Bulwarke“ |
| delova-strilna (nové) | dělová střílna | Cannonera, Cannoneras, Cannoneries, Tronera | opevneni | Barret: „the place or roome where the Cannon is placed in a bulwarke“ |
| orilon (nové) | orilon | Orecchion | opevneni | „pome, guard or shoulder“ |
| kasemata (existuje) | kasemata | doplnit Casamats, Casamatta | opevneni | |
| kavalir (existuje) | kavalír | doplnit Caualleres, Cauallers, Caualleros, Cauallere | opevneni | |
| nasep (existuje) | násep | doplnit Terraplenes | opevneni | |
| mina / protimina (existuje) | mina, protimina | doplnit countermines | opevneni | |
| sponton (nové, nebo jen poznámka) | sponton | Spontone | zbrane | u Barreta železný bodec k probodávání vozů se senem |
| pedrera (nové) | pedrera | Pedrera | delostrelectvo | kamenometné dělo |
| ctvrtkanon / pulkanon / dvojity-kanon (nové) | čtvrtkanon, půlkanon, dvojitý kanon | quarter Cannon, demy Cannon, double Cannon | delostrelectvo | str. 124 |
| minion, rabinet (nové) | minion, rabinet | Minion, Rabinet | delostrelectvo | |
| hakovnice (nové) | hákovnice | Hargubuze a Croek | zbrane | |

**Osoby a místa** zůstávají podle zprávy preklad-G.md (Cesare Maggi da Napoli, L. Marcius Septimus, Scipionové,
Hasdrubal, Karel V., František I., Jindřich VIII., Alessandro Farnese, Kolumbus, Filip II. a Anna Rakouská,
Cicero, F. Drake; Turín, Laugharne, Badajoz, Cascais, São Julião, Plymouth, Peñón de Vélez, Cartagena,
San Sebastián, Denia, Antverpy, Milán, Mety, Gent, Oudenaarde, Sluis, Maastricht).

## Obrázky
V dávce nejsou žádné.
