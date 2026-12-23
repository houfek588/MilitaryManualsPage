# Revize – dávka A (titul, předmluva, ručnice)

Strany: `titul`, `predmluva-1`, `predmluva-2`, `vyklad-rucnice-1` až `-4`, `rucnice-01` až `rucnice-42` (49 stran). Stav `zkontrolovano`.
`over_strany.py --prisne`: 0 chyb, 1 varování (titul, blok 5: „1608“ proti „1608[^2]“, planý poplach). `over_glosar_odkazy.py`: 0 nefunkčních.

## Co je ověřené
- **Přepis:** všech 7 textových stran porovnáno se skenem slovo po slově v pásech; titul navíc ve zvětšeném výřezu. Chyba přepisu nenalezena, `de` je beze změny.
- **Rytiny:** všech 42 otevřeno v `obrazky/`; zvětšeně prohlédnuty 1, 2, 4, 8, 14, 17, 24, 27, 39. Se skenem haagského exempláře srovnány jen 1, 2, 25, 28, 33 a 34 (jiné skeny rytin ručnice připravené nebyly).
- Povely v seznamu, v nadpisech rytin a německé znění v popisech se shodují, čísla skenů a Rijksmusea sedí (skript).
- Datum privilegia 11. února 1610 (poznámka 2 titulu) ověřeno na skenu 194.

## Opravy (42 úprav a jedna nová poznámka, jedna zrušená)
| Strana | Před → po | Důvod |
|---|---|---|
| titul | „Text titulu je vlepen do rytého rámu“ → titul je celý rytý | na skenu nejsou okraje nálepky, jsou vidět rytcovy linky; doplněn bandalír |
| titul | „Jeho císařské Milosti“ → „Jeho císařského Veličenstva“; „vznešených“ → „urozených a mocných pánů“ | *Kay: Mayt:*, *Ed: M:*; PROFIL § 5, shodně s vyklad-pika-4 |
| titul | „ke službě všem“ → „k užitku všem“; řádek o prodeji „dorytý“ → „patrně dodatečně“ | čeština; dodatečnost je úsudek |
| titul, predmluva-1 | `{…}` u jmen Mořic a de Gheyn odstraněny | PRAVIDLA § 3 |
| predmluva-1 | „téměř upadlý“ → „velmi upadlý“ | *fast* = velmi |
| predmluva-1 | „vláda“ → „panství“; Vegetius „jedna z hlavních autorit“ | *Herrschafft*; přehnané tvrzení |
| predmluva-2 | „aby [byl ukázán] …“ → „aby bylo vidět nynější způsob a podobu zbroje, jakou dnes nosí …“; poznámka zrušena | věta není neúplná: u *anzuschawen* je jen vynecháno pomocné sloveso, což je dobově běžné |
| predmluva-2 | „obou druhů“ → „každého druhu“; přestavěno souvětí „Především bude třeba…“ | *einer jeglichen gattung*; srozumitelnost |
| výklad 2 | „chránit se toho“ → „vyvarovat se toho“; poznámka o velkém šroubu označena jako domněnka | čeština; funkce šroubu není z textu doložená |
| výklad 4, 5 | „lehkost a stálost“ → „snadnost a pevnost [držení]“; doplněno „tak i proto, aby“ | *Geringfertigkeit vnd Bestendigkeit*; neúplná vazba jak – tak |
| výklad 6 | nová poznámka 7 | viz sporná místa |
| výklad 7 | „šířku kohoutu“ → „rozevření kohoutu“ | jde o čelisti |
| výklad 9 | „Nemá se křivit“ → „tak, aby se nemusel křivit“ | *nicht dürffe* = nemusí (stejně jako v odst. 40) |
| výklad 9 | „s volnými pažemi“ → „s pažemi od těla“ | podle rytiny 9 |
| výklad 13 | „neškubat jím“ → „ne ho strhnout“ | *wegrucken*; shodně s mušketou 14 |
| výklad 10, 14, 25, 31, 39 | poznámky zpřesněny, úsudky označeny | – |
| vyklad-rucnice-3 | „jimiž mohou“ → „Jimi mohou“ | samostatný odstavec po nadpisu |
| rucnice-02 | levá noha vpředu → **pravá** | vnější lem kalhot a podvazek jsou na přední noze |
| rucnice-17 | vpředu levá, vzadu pravá → **naopak** | totéž |
| rucnice-01 | doplněna levá noha; prachovnička „vedle“, ne „pod“; „rytcova značka“ → značka autora předlohy | *in.* = invenit; v haagském exempláři je vyrytá, na amsterdamském působí jako psaná perem |
| rucnice-04, 10, 16, 21, 30, 33, 35, 42 | drobná zpřesnění polohy a oděvu | podle obrazu |

Prověřeno a ponecháno: výklad 15 (prachovnička), 24 a 27 (obrácená ruka; na rytinách palec dolů), popisy 15, 24, 25, 34.

## Sporná místa
| Místo | Originál | Překlad | Otázka |
|---|---|---|---|
| predmluva-1 | „so vor diesem fast verfallen gewest“ | „velmi upadlý“ | *fast* může být už i „téměř“; jistotu by dal nizozemský text 1607 |
| výklad 6 | „dieselbe nicht al zu sehr niederbeugen“ | „příliš ho neohýbat dolů“ | doslova doutnák; mušketa 7 má „sich darnach nicht sehr bucken“, patrně se nemá sklánět střelec |
| výklad 14 | „von dannen er sie auffrichten herauß genommen“ | „odkud ho [předtím] vyňal“ | *auffrichten* je nejasné, překlad podle mušketa 15 |
| výklad 10 | „so jederzeit in der eyl nit kan gefuttert werden“ | „opatřit ucpávkou“ | výklad slova *gefuttert* podle souvislosti |
| výklad 39 | „vnter die handt abblasen“ | „ofouknout ho pod ruku“ | rytina ukazuje dlaň dolů pod ústy, směr dechu z ní neplyne |
| titul, pozn. 3 | – | životní data R. de Baudous (asi 1575–1659) | odpovídají mé znalosti, v prameni neověřeno |

## Rozdíly proti dávce B (neopravováno)
- *empor halten* v povelech: ručnice „držte vzhůru“ (podle ZADANI_REVIZE), mušketa 4, 11, 32 „držte zdviženou“.
- *herfür bringt* v povelech: ručnice 30 „přineste před sebe“, mušketa 31 „přineste dopředu“.
- Mušketa 8 „šířku kohoutu“ → navrhuji „rozevření kohoutu“; úvod povelů muškety „jimiž mají“ → „Jimi mají“.

## Glosář
Nová hesla nenavrhuji. Tvary jmen u hesel `moric-oransky` a `jacob-de-gheyn` se z těchto stran už nepoužívají, rejstřík je najde přes `hledat`.
