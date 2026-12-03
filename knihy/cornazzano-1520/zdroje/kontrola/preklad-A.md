# Překlad – dávka A (titul – 012r), Cornazzano, De re militari (Florencie 1520)

Strany: titul, 001v, 002r, 002v, 003r, 003v, 004r, 004v, 005r – 012r (23 stran), sken 5–27.
Originál přepsán ze skenu (IIIF, výřezy), OCR archivu jen k orientaci. `over_strany.py --prisne`: 0 chyb,
4 varování („fe/fer“ = fece/fecero – skutečná slova, ne chyba OCR).

## Přehled stran a struktura

| strana | sken | obsah |
|---|---|---|
| titul | 5 | titul „CORNAZANO DE RE MILITARI NVOVAMENTE CON SOMMA DILIGENTIA IMPRESSO.“ (nadpis 1) + dřevořezový rám `obrazky/drevorez-5.jpg` (vyříznut, zkontrolován) |
| 001v | 6 | předmluva Bernarda di Giunta „ad gli lettori“ (nadpis 2 + odstavec, končí uprostřed věty) |
| 002r | 7 | **konec předmluvy** (pokracovani) – „Vale.“; signatura a ij |
| 002v | 8 | TABVLA HVIVS OPERIS (nadpis 1), Libro primo (10 kap.), Libro secondo kap. 1–2 (2. položka přechází) |
| 003r | 9 | Libro II kap. 2 (konec) – 6; Libro terzo kap. 1–7; Libro quarto kap. 1 (přechází) |
| 003v | 10 | Libro IV kap. 1 (konec) – 6; Libro quinto kap. 1–6; Libro sexto kap. 1–2 |
| 004r | 11 | Libro VI kap. 3–6; Libro settimo kap. 1–8; Libro ottauo kap. 1 |
| 004v | 12 | Libro VIII kap. 2–6; Libro nono kap. 1–3; FINIS |
| 005r | 13 | „Capitolo primo del primo libro del arte militare de messer Antonio Cornazano“ (nadpis úrovně 1) – kap. I. 1 |
| 005v–007v | 14–18 | kap. I. 1 (pokračování) |
| 008r | 19 | konec kap. I. 1 (tercína + osamocený verš); **CAPITOLO. II.** |
| 008v–010v | 20–24 | kap. I. 2; konec kap. 2 na 010v (4 verše); **CAPITOLO. III.** na 010v |
| 011r–012r | 25–27 | kap. I. 3 (pokračuje na 012v; 012r končí celou tercínou, 012v začíná novou „Et hor da lato dextro…“) |

**Odchylka od zadání/kniha.yaml:** předmluva nezabírá jen [1] v, ale pokračuje na list 2 r (sken 7: „si utile opera … Vale.“,
signatura a ij). TABULA je tedy na 2 v – 4 v, ne 2 r – 4 v. Id stran ponechána; doporučuji opravit
`kniha.yaml → strany_poznamka` a `poznamky_k_prekladu` („předmluva [1] v – 2 r, obsah 2 v – 4 v“).

**Rozhodnutí o nadpisech:** TABVLA = úroveň 1, oddíly „LIBRO …“ v Tabule = úroveň 2, kapitoly jako `seznam`
(položka přecházející přes stranu je na další straně v seznamu s `pokracovani: true`). Na 005r není samostatný nadpis
„Libro primo“; formuli „Capitolo primo del primo libro …“ jsem dal jako jeden nadpis **úrovně 1** (otevírá knihu I),
další „CAPITOLO. II./III.“ úroveň 2 s poznámkou o obsahu podle Tabuly. Ostatní dávky by měly začátky knih
(„Capitolo primo del secondo libro …“) řešit stejně.

## Přesné názvy kapitol podle Tabuly (pro ostatní dávky)

**Libro I:** 1 laudi del arte Militare, primi inuentori, modi diuersi, la uirtu non il numero fa la uittoria; 2 per che
causa lexercito piccolo & experto e miglior del grande … quantita era lexercito di Roma; 3 el modo nel quale se
exercitauano li nuoui soldati di Roma; 4 utile al soldato larte del notare, come se scriueuano li soldati, & se li daua el
sacramento; 5 la fatica & stento fa il bon soldato; 6 natura, conditione, nutrimento, & exercitamento del soldato;
7 al bon capitanio & soldato si conuiene essere litterato & memorioso; 8 eta, segni, & costumi dun buon Milite; 9 le terre
che producono boni soldati, & le parte spectante al capitanio; 10 qual uirtu da honore … & qual uitio fa uergogna.
**Libro II (koně):** 1 laudi de caualli, kde se rodí; 2 segnali che deue hauere el buon cauallo; 3 buona razza, poledro;
4 ferrare & infrenare el poledro, mutare de denti; 5 conserua in sanita; 6 infirmita de caualli & remedij.
**Libro III:** 1 larme & armature antiqui; 2 armature de moderni, uirtu antiqui & moderni, inuentione de la bombarda;
3 nomi & ordini moderni in guerre, segni in battaglia; 4 guerra iusta, fede à gli inimici; 5 non offendere li templi ne …
santa chiesa; 6 ambasciatori; 7 celare el pensamento, spie, uantaggi con lhoste.
**Libro IV:** 1 respetti & modi … da condurre un exercito; 2 scolte spie guide, & insidie; 3 noticia del paese, correria,
uscire di mano del inimico; 4 modi di passare fiumi; 5 furare passi in terra è in acqua; 6 astutie in passare fiumi.
**Libro V:** 1 alloggiare à la campagna, conoscere la pioua; 2 condurre el campo in terra è in acqua; 3 buoni luochi ad
alloggiare, aere & acque; 4 caminare del campo; 5 intelligentia de zifre; 6 astuti modi de scriuere.
**Libro VI:** 1 aduertentia … se attacche à fatto darme; 2 modi … con li suoi soldati inante el fatto darme; 3 inanimare el
soldato; 4 mostrarse allegro, impauriti; 5 mala nuoua fitta o uera; 6 quelli che fuggono da un campo à laltro.
**Libro VII:** 1 modo del combattere del inimico; 2 modo de barbari; 3 lordine contra el nimico in battaglia; 4 quanta
gente ha laduersario; 5 capitanio à pericolo; 6 fortezza del capitanio; 7 hauere noto li suoi; 8 portarse ne la uittoria
& quando è rotto.
**Libro VIII:** 1 seguire la uittoria, defendere una terra assediata; 2 celerita in soccorrere, lochi forti, tradimenti;
3 tradimenti doppi, seditiosi; 4 pigliare una terra con ingegno; 5 inganni … da li obsessi; 6 guardare una terra obsessa,
ripari à le caue.
**Libro IX:** 1 lobsesso inante il suo excidio, inganni, intrare in una terra; 2 clementia à le citta prese, honore de le
donne, capitanio preso; 3 triomphare, premiare li boni soldati.

## Obsah přeložených stran
- **Předmluva (001v–002r):** Giunta chválí Cornazzanovu věcnou znalost, ale kárá jeho „lombardskou barbarštinu“; text
  proto jazykově upravil (srozumitelnější slova a obraty), přitom zachoval rým. Vydání 1520 je tedy toskanizovaná úprava.
- **Kap. I. 1 (005r–008r):** vojenství převyšuje vědy (Miltiadés/Themistoklés: Achilles či Homér); vynálezci zbraní
  (Chalybové, Kréta, kentauři, Ninos/Nimrod, babylónská věž); světové říše Asýrie – Médie – Persie – Makedonie – Řím;
  Amazonky a Skythové; doklady, že vítězí zdatnost, ne počet (Tigranés a Lucullus, Metaurus, Marius, Xerxés, Bituitus,
  Alexandr).
- **Kap. I. 2 (008r–010v):** velké nevycvičené vojsko je samo sobě břemenem (Xerxés a Démaratos); římské normy vojska
  (Vegetius II, 4); Makedonie a Řím; Liviova otázka Alexandr vs. Řím; srovnání národů (Vegetius I, 1).
- **Kap. I. 3 (010v–012r):** výcvik římských branců: otužování, Tibera, cvičení s kůlem, proutěný štít a kyj dvojí váhy
  (Vegetius I, 11), prak a střelba (Baleáry, Mago, David a Goliáš), dřevění koně (Vegetius I, 18).

## Nejistá čtení ze skenu (ověřeno výřezy)
- 001v „alla'lingua“ – apostrof v tisku ponechán; „disformerebbono“ (ne „dusf-“); „cosa rada“ (= rara).
- 002r „noticia“ (tisk), „mili-tare“ (druhá část řádku nezřetelná, čteno „tare“), „dar le“ (tisk odděleně).
- 003v „faccendo correria“ – tisk „facćendo“/„factendo“, čteno faccendo.
- 004r „inanimare“ – tisk „ianimare“ s nezřetelnou vlnovkou nad i (= ĩ), rozepsáno.
- 005r první slovo „FRA“ – iniciála F nevytištěna (místo prázdné, na okraji drobné „f“ pro iluminátora); „altero“ v tisku
  rozděleno na „alte“ + „(ro“ na konci dalšího řádku.
- 006v „aduezi“ (= auezzi) a „glihuomini“ podle tisku.
- 008r „si sinestra“ (dlouhé ſ bez příčky, ne „finestra“); „comio uho“.
- 009r „Caual duo milia“ – tisk „Cauai“ (poznámka).
- 011r „questa'l guisa“ – v přepisu „questa guisa“, přebytečné znaménko v poznámce.
- 012r „dc philistei“ (tisková chyba za „de“), „sialbo“ ponecháno.

## Sporná místa (IT – CS – důvod)
1. 005r „Tant'è piu di militia el principato / Quant'è di questi doi lhonor piu altero / O dun trombetta, o dun principe
   armato.“ – „Přednost vojenství je o tolik větší, o kolik je čest jednoho z těchto dvou vznešenější – trubače, nebo
   ozbrojeného knížete.“ – syntax nejasná; chápu jako srovnání literáta (hlasatel) a válečníka.
2. 007r „Gli elephanti sbarrate in mandre strinse / Vn Re di cento milia barbereschi / Con quatro rozze scorticate uinse.“ –
   „[Jiný] sehnal slony do ohrazených stád a se čtyřmi odřenými herkami porazil krále se sto tisíci Berbery.“ – podmět
   i narážka nejisté (Thapsus? Metellus u Panormu?).
3. 007v „Con tanta moltitudine d'Armeni“ – přeloženo „Arvernů“ (Bituitus byl král Arvernů); tisk „Armeni“ = Arméni.
4. 007v „Alexandro escie fuor con cinque miglia“ – „s pěti tisíci“; prameny udávají víc (poznámka).
5. 009v „Trouo da dieci tra putti e bagasse.“ – „nalezl … sotva deset [mužů] – samá pacholata a nevěstky“; lze číst
   i „asi deset [tisíc] chlapců a nevěstek“.
6. 010r „una meta / Hanno le stelle in noi se non in quanto / Far meglio e pegio la uirtu ciuieta.“ – „hvězdy nám vyměřují
   jeden a týž cíl, ledaže nám zdatnost zabrání jednat lépe či hůře“ – smysl nejistý.
7. 010r „Cessero à i Scipii à Flamini à Hierarchi“ – „hierarchům“; „Hierarchi“ nejasné (velitelé? zkomolené jméno?).
8. 010v „Che se da i corpi in armi hauer tal uanto / Si douea Roma, non potrai monstrare / In cielo alchun de suoi che fusse
   santo“ – doslovný překlad, smysl nejistý (poznámka).
9. 011v „Muge è di rabbia nuota ogni gran fosso“ – „přeplave“; možná tisková chyba za „uuota“ (vyprázdní).
10. 012r „per opra allegorica“ – „řečeno obrazně“.
11. 008v „Demarato Theban“ – Démaratos byl Sparťan (omyl autora, v poznámce).

## Návrhy do glosáře (knižní vrstva cornazzano-1520, příp. it.yaml)
| id | cs | italské tvary | kategorie | pozn |
|---|---|---|---|---|
| vojevudce | vojevůdce | duce, duca, duci, Duci | hodnost | velitel vojska obecně (antický dux, consul); odlišit od capitano = kapitán |
| trubac | trubač | trombetta, trombette | hodnost/služba | u Cornazzana i hlasatel; kniha.yaml už uvádí |
| kyrys | kyrys | corazza, corazze | zbroj | kniha.yaml už uvádí |
| prilba | přilba | elmo, elmi | zbroj | kniha.yaml už uvádí |
| kopi | kopí | hasta, haste, lancia, lance | zbraň | antická hasta i jezdecké kopí |
| stit | štít | scudo, scudi | zbroj | |
| kuse | kuše | balestra, balestre, balestriero (kušiník) | zbraň | **pozor:** it.yaml mapuje „balestra“ na „balista“; u Cornazzana je balestra ruční kuše/luk – navrhuji knižní výjimku. Na 005v jsem {balestre} proto nedal. |
| vojsko-campo | vojsko (tábor) | campo, campi, oste, hoste, lhoste | útvar | campo = vojsko v poli i ležení podle smyslu |
| oddil | oddíl | compagnia, compagnie | útvar | 008r „compagnia minuta“ |
| stan | stan | padiglione, padiglioni | ležení | |
| korouhev | korouhev | stendardo, stendardi | prapor | odlišit od bandiera = prapor |
| sik | šik | stiera (tvar k schiera) | útvar | doplnit tvar „stiera“ k heslu šik |

Použité `{…}` mimo glosář (k doplnění tvarů): trombetta, corazze, duci/Duci/duce, capitanio (tvar k „kapitán“ – už
v it.yaml), hoste, campo/campi, compagnia, squadre/squadron, stiera, hasta, elmo, scudi, padiglioni, stendardi, Milite,
mura, naue, ponti, libre, segno.

## Osoby a místa pro rejstřík
Osoby: Bernardo di Giunta, Filippo di Giunta, Antonio Cornazzano; Miltiadés, Achilles, Homér, Merkur, Mars, Chalybové
(Calybe), Ninos, Semiramis, Nimrod (Nembrot), Sardanapal, Arbaktos, Kýros, Kambýsés, Alexandr Veliký, Dareios III.,
Tigranés, Lucullus, Gaius Claudius Nero, Gaius Marius, Xerxés, Démaratos, Bituitus, Quintus Fabius Maximus, Furius
Camillus, Valerius Corvus (Corvinus), Manlius Torquatus, Papirius Cursor, Alexandr Épeirský, Aemilius Paullus, Perseus,
Filip V., Hannibal, Mago (bratr Hannibalův), Bakchus, Herkules, Epameinóndás, Xanthippos, Leónidás, Scipionové,
Flamininus, David, Goliáš (obr).
Národy a místa: Athény, Kréta, Thesálie, kentauři, Asýrie, Gangés, Ninive, Babylón, Indie, Médie, Persie, Makedonie,
Řím, Amazonky, Skythie, Arménie, Metaurus, Kimbrové, Germáni (Todeschi), Alpy, Rhôna, Řecko, Salamína, Galie, Olympie,
Samnité, Pelignové, Marsové, Épeiros, Théby, Sparta, Thrákie, Afrika, Egypt, Tibera, Mallorka (Baleáry), Tyrrhénské
moře, údolí Terebintu, Pelištejci.
