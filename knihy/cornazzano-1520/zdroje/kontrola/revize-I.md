# Cornazzano 1520 – revize dávky I: 093r–103v (sken 186–207, kniha V, kap. 1 konec – kap. 4)

Všech 22 stran zkontrolováno proti skenu IA (bub_gb_4ZoqHCi4uhkC), `stav: zkontrolovano`, `overeno_clovekem: false`.
`over_strany.py --prisne`: 0 chyb, 6 varování „fe“ (094v b1, 095r b2/b10, 095v b8, 097r b3, 101v b5) – ve skenu
ověřeno, jde o *fe* = fece, ponecháno. Vlastní kontrola odkazů `{…}` na stranách 093r–103v: 0 nefunkčních.
Celoknižní `over_glosar_odkazy.py` teď padá na chybě YAML v cizích stranách (116v, 119r, 122r, 125r, 163r, 163v,
166v, 167v – neuvozená dvojtečka v poznámce), ne v této dávce.

## Změny po stranách
| strana | přepis (`de`) | překlad / poznámky |
|---|---|---|
| 093r | – | b1 „lancia corre“ = vyrazit s kopím (ne „kopí neběží“); b3, b4, b7 (dva protivníky, nepřítel {hoste}), b8 přeformulováno |
| 093v | – | b2 (hora za zády), b5, b8 *gli altri argini* = ostatní hráze (ne „vysoké“), b10; pozn. 1 doplněna o Liviovo „jediný slon“ |
| 094r | – | b1, b6 (*se non sai aposta* = neznáš-li místo najisto), b8, b10 slovosled |
| 094v | – | b2 *coprillo* = zatopil rovinu; b5, b6; b9 *Nol straccurar* = nepodceňuj ho (nepřítele), ne „to“; nadpis „Kapitola druhá.“ + pozn. „V obsahu (Tabula)“ |
| 095r | – | b6 *re de capitani* = král velitelů {capitani}; b7 „dvě … ležení“ – shoda přívlastku; b9 |
| 095v | – | b5, b6, b7, b8, b9 plynulost |
| 096r | – | b1 doplněno {fatto darme}, {squadre}; b4 *fanti* = pacholci (nová pozn. 2); {lelmo}, {hosti}, {steccato}, {padiglioni}; přečíslování pozn. |
| 096v | b10 **mettean → metteano** (sken) | b1 *palescherme* = ohrada; b6 *rendono schioppo* = udělají ránu; b7 *se son preste* vztaženo k lidem; b8 |
| 097r | – | b2, b4, b5 {duce}, {steccati}; b10 *Fin chel ual gli togliea lhostil possanza* = dokud ho val nechránil; pozn. 5 |
| 097v | – | b6, b7 (tísní), b8, b10 *bastie* = pevnůstky (glosář), ne „dřevěné věže“ |
| 098r | – | b1, b3 {spie}, b6, b7, b8 pevnůstka; b10 *caualiero* = [starověký] válečník (nová pozn. 3: Římané nosili kůly) |
| 098v | – | nadpis „Kapitola třetí.“ + pozn. Tabula; pozn. 1 zpřesněna; b4, b5 (*non tela uendo* = nic ti nenamlouvám) |
| 099r | – | b2 *laer spiritale*, b6, b8, b9; z pozn. 1 vypuštěna zmínka o chybném záhlaví QVARTO |
| 099v | – | b2, b4 {duce}, b9 |
| 100r | b2 **Doue lindítio → Douè linditio** (sken: Douè, bez akcentu na í) | b1, b10 {assedio}; z pozn. 2 vypuštěno záhlaví QVARTO |
| 100v | – | b4, b5, b6 {castelli}, pevnůstky {bastie}; b7 {balestre} (kuše – nyní funkční) |
| 101r | – | b1 sjednoceno s pozn. 1; b2 + pozn. 2 (alternativní čtení *fen del corpo torre*); b3, b4, b7 {castel}, b8 |
| 101v | – | b1, b3, b6 (*fu uolta* = přišla chvíle), b8 *gente tedescha* = německý lid |
| 102r | b1 **Specchia → Spechia**; b3 **auiso → aduiso** (sken) | b1; nadpis „Kapitola čtvrtá.“ + pozn. Tabula („za každého počasí“, sjednoceno s Tabulou 003v); {insidie}, {spie}; b6, b7 |
| 102v | – | b5 *leuo il campo* = zvedl ležení; b7 *non conuien che regni* = nelze obstát; b8 |
| 103r | – | b1, b8, b10 {duce} |
| 103v | – | b1, b2 (*Non hauer del Neron* = neměj nic z Nerona), b4, b10 (návaznost na 104r) |

Opakované `{campo}` na téže straně (096v, 097r, 098r, 098v, 102v, 103r) ponecháno jen u prvního výskytu.
Párování tercín (1 tercína = 1 blok, osamocené verše 094v, 098v, 102r) sedí se skenem; rým tercín zkontrolován
(nepřesný rým *longitudine/rude/chiude* 097r a *tedescha/pecca* 101v je v tisku).

## Hranice dávek
- **092v/093r:** 092v končí čárkou („…zvláště pro jezdce,“), 093r začíná „neboť kdo zaujal…“ – v pořádku.
- **097v/098r, 098r/098v:** 098r končí čárkou, 098v začíná osamoceným veršem kap. 2 s `pokracovani: true` a malým
  písmenem – v pořádku.
- **103v/104r:** 104r (už zkontrolovaná) začíná samostatnou větou „Spatřil jednoho…“; 103v b10 proto uzavřena větou.
  Syntakticky tercína 103v pokračuje na 104r (*donde / tremebunde / londe*), ale věty jsou srozumitelné i takto.

## Sporná místa (k rozhodnutí)
- **093r b10** „Talhor la eletion non uale e more“ – „volba nic nezmůže a [vojsko] hyne“; podmět k *more* chybí.
- **093v b1** „à pena si uedea le piante“ – stromy (ponecháno) × chodidla slona; „Che solo con un occhio rimaso era“
  Cornazzano zřejmě přenesl Liviovo *elephanto qui unus superfuerat* na oko.
- **094v b8** „à chi da me si sgionge“ – „pro toho, kdo se ode mne odchýlí“; lze i „kdo ke mně přistoupí“ (*giungersi*).
- **094v b10** „se sei pellegrino“ – „jsi-li zdatný“ (pozn. uvádí i „na cizí půdě“).
- **096r b4** „Fanti e donne seruian“ – přeloženo „pacholci a ženy“ (ne pěšáci), s poznámkou; ověřit.
- **096r b7** „si straccaro“ – *straccare* = unavit se; poznámka navrhuje *staccaro*, překlad „odtrhla se“ ponechán.
- **098v b1** „far falcetta“ – idiom nejasný.
- **099r b9** „Ferrara … uolta ha lorza“ – „změnila kurz“; konkrétní narážka (mor ve Ferraře?) neověřena.
- **101r b1** „Di piu obstinatione molin non corre“ a **b2** „fen del corpo torre“ – obě místa s poznámkou, výklad nejistý.
- **101v b9** „patuso“ a letopočet 1137 (správně 1147) – poznámka ponechána.
- **103r b5** „Lantico Re“ – nejasné.
- **095r/095v** Leone Sforza u Bevagny – událost neověřena.

## Návrhy do glosáře (`knihy/cornazzano-1520/glosar.yaml`)
| id | změna | tvary | pozn |
|---|---|---|---|
| strettnuti (bitva) | přidat tvar | battagla, battagle | tisk píše i *battagla* (094v, 102v); odkaz nyní nefunkční, proto vynechán |
| prilba | přidat tvar | lelmetto | 096r „quei da lelmetto“ |
| posadka | přidat tvar | presidij | 100v „di presidij“ (tisk píše -ij) |
| vojsko | přidat tvar | glihosti, glialtri hosti? | 096v, 101r *glihosti* (spojené se členem) – nebo normalizovat členy v build |
| stan | přidat tvar | tende | 098r *letende*, 102r *tende* – zatím bez odkazu |
| vojsko | pozn. | – | zvážit u *campo* zmínku „levare il campo = zrušit obléhání, odtáhnout“ (102v) |

Bez odkazu ponecháno (homonyma): *ual* = údolí (093v), *chiaue* = klíč (101r), *schioppo* = rána (096v),
*argini* = říční hráze (093v).

## Osoby a místa (rejstřík)
Beze změny proti zprávě `preklad-I.md`; navíc Gaius Oppius (pozn. 103v), Odo z Deuil, Vilém z Tyru (pozn. 101v).
