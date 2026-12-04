# Revize – dávka U (254 v – 267 r, sken 507–532)

Stav: 26 stran `zkontrolovano`, `overeno_clovekem: false`. `over_strany.py … --prisne`: 0 chyb, 0 varování.
`over_glosar_odkazy.py`: 0 nefunkčních odkazů. Přepis `de` jsem porovnal slovo po slovu s OCR e-rara. Všechny
rozdíly jsou opravy OCR (malfaicteur, sort, sergent maieur, tildy, ß → ss, slitá a dělená slova, záhlaví). Ve
skenu jsem ověřil sporná čtení: „XXX personnes / XXX iuges“ (257 r, OCR „XX“), „respandre“ (258 r, OCR „respondre“),
„nul autrele: procez“ (257 v), „les autres executions“ a „ces sentences“ (259 v), „leur capitaine“ a „cõgnoist“
(260 r), „bië bõs moyës“ a „cricroyent“ (261 r), „homes“ a „crimè“ (264 v), „a fin q̃ la me-|moire“ (266 v).
Ve všech případech je přepis správný, takže jsem text `de` neměnil. Návaznost 254 r → 254 v („lieutenans, |
enseignes“) a 267 r → 267 v („ne cela aussi qu'il | auoit esté requis“) sedí. Členění odpovídá tisku: každá strana
je jeden pokračující odstavec, 263 r má nadpis kap. IV a nový odstavec s iniciálou „IE“. Mezi 254 v a 255 r
(„Le collonnel sera assiz …“) ve skenu není odsazení, proto zůstává `pokracovani: true`.

## Změny podle stran
| strana | změny |
|---|---|
| 254 v | doplněno „kaprálové {caporals}“, protože glosář už má caporal → kaprál; „bude se toto shromáždění konat“ místo rozkazovacího „konej se“; „složena společná přísaha“; poznámka 1 zkrácena |
| 255 r | beze změny (jen stav) |
| 255 v | doplněno „kaprálové {caporals}“ |
| 256 r – 257 v | 257 r doplněno „kaprálové {caporals}“, jinak beze změn (jen stav) |
| 258 r | beze změny (jen stav) |
| 258 v | „a deux iours de la“ → „o dva dny později“ (původně jen „o dva dny“) |
| 259 r, 259 v | beze změny (jen stav) |
| 260 r | doplněno „královského místodržitele {lieutenant du Roy}“ (stejně jako 090 r, 187 v) a „pod generálním místodržitelem {lieutenant general}“ (ZADANI_REVIZE); obě poznámky zpřesněny (rota o 100 kopích byla největší, ne obvyklá) |
| 260 v | beze změny (jen stav) |
| 261 r | **věcná oprava:** „& authorité de parler aux principaulx“ → „mají větší vážnost, aby promlouvali k předním mužům“ (dříve „víc možnosti mluvit“); doplněno „kaprály {caporals}“ |
| 261 v, 262 r | beze změny (jen stav) |
| 262 v | „laisser au preuosts la congnoissance de toutes les causes, & qu'ils ayent aussi a congnoistre sur tous les soldars“ → „ponechat profousům rozhodování ve všech věcech i soudní moc nad všemi vojáky“ (odstraněna nesouvislá vazba „a aby soudili“) |
| 263 r | nadpis kap. IV: „generální místodržitel {lieutenant general}“; „stačilo by, aby se to stalo co nejdříve to půjde“ (odstraněno zdvojení „co nejdříve, jakmile to bude možné“) |
| 263 v | „usoyent de rebellion contre leurs chefs, ou si elles se mutinoyent“ → „postavily se na odpor svým velitelům, vzbouřily se“ (dříve dvakrát „vzbouřily / dopustily se vzpoury“) |
| 264 r – 264 v | beze změny (jen stav) |
| 265 r | „& aussi tost sans dire a dieu qu'autrement“ → „a odcházejí bez rozloučení stejně snadno jako s ním“ (dříve nesrozumitelné „a to klidně bez rozloučení stejně jako jinak“); poznámka 1 zkrácena |
| 265 v | „empallé“ → „naražen na kůl“ (dříve nedokonavé „narážen“) |
| 266 r – 267 r | beze změny (jen stav). Poznámky (Brusati, Livius, Valerius Maximus, Historia Augusta) odpovídají |

## Rozhodnutá sporná místa ze zprávy překladatele (preklad-U.md)
1. **257 r – 30 soudců místo 36:** tisk má jednoznačně „XXX“ (ověřeno ve skenu; OCR čte „XX“). Ponecháno podle
   tisku s poznámkou, se kterou souhlasím.
2. **256 v – počet mosazných kuliček:** ponecháno doslova s poznámkou, protože jde o nepřesnost autora, ne o chybu tisku.
3. **260 r „lors qui n'est question …“:** překlad podle smyslu ponechán, poznámka zpřesněna.
4. **265 r „aussi tost … qu'autrement“:** přeformulováno (viz tabulka). Výklad je „stejně snadno bez rozloučení
   jako s rozloučením“.
5. **265 v „mailloté“:** ponecháno „ubit palicí“ s poznámkou.
6. **caporal:** glosář má nyní caporal → kaprál, proto jsem při prvním výskytu na stránce doplnil `{caporals}`
   (254 v, 255 v, 257 r, 261 r). Odkazy fungují.
7. **sergent maieur:** v dávce všude „nejvyšší šikovatel {sergent maieur}“ podle ZADANI_REVIZE. Strana 039 v je mimo dávku.
8. **Úpravy tiskových chyb v `de`:** „nul autrele: procez“ → „nul autre: le procez“ (257 v, s poznámkou),
   „cricroyent“ → „crieroyent“ (261 r) a „crimè“ → „crime“ (264 v) ponechány bez poznámky. U posledních dvou jde
   o poškozenou nebo chybně akcentovanou literu, nikoli o jiné slovo.

## Dál sporná místa (k rozhodnutí člověkem)
- **263 v „cassees tout a plat, de toutes leurs ordonnances“** – přeloženo „naprosto rozpuštěny se všemi svými
  řády“. Možný je i výklad „vyškrtnuty ze všech svých řad / stavů“ (ordonnances = zařazení v ordonanci). Nechávám
  na rozhodnutí.
- **265 v „mailloté“** – výklad „ubit palicí“ (od maillet) není doložen. Jiná možnost je „zavinut (do pytle) a utopen“
  (mailloter = zavinout).
- **266 r „Galeas Bruzat“** – v `cs` je „Galeazzo Bruzat“, tedy hybridní podoba (italské křestní jméno, příjmení
  podle tisku). Zvážit, zda nepsat „Galeas Bruzat“ podle tisku. Historicky jde o Tebalda Brusatiho, což uvádí poznámka.

## Návrhy do glosáře
| id | cs | francouzské tvary | kategorie | pozn |
|---|---|---|---|---|
| hodnostari | hodnostáři | membres | hodnost | podle ZADANI_REVIZE bez `{}`; heslo jen pro případ, že by se mělo odkazovat |
| pisar | písař | greffier, greffier du preuost | správa | profousův soudní písař, vede spis a zapisuje vylosované soudce |
| hnat-skrze-piky | hnaní skrze píky | passer par les picques | právo | poprava průchodem uličkou pikenýrů (lancknechtské „právo dlouhých píků“); poznámka je na 259 r |
| lieutenant-du-roy | (generální místodržitel) | lieutenant du Roy | hodnost | tvar už je u hesla generální místodržitel. V kontextu 260 r se překládá „královský místodržitel“, glosářové heslo by mohlo uvést obě české podoby |

## Osoby a místa pro rejstřík
Viz preklad-U.md (beze změn): Mettius Fufetius, Tullus Hostilius, Veientové, Fidenáti, Jindřich VII., Brescia,
Tebaldo Brusati, Q. Fabius Maximus, Hannibal, Scipio Africanus, Aemilius Paullus, Perseus, Scipio Aemilianus,
Avidius Cassius, T. Manlius Torquatus.
