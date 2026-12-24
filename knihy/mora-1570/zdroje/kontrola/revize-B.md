# Revize, dávka B – strany 001–016

Všech 16 stran je `zkontrolovano`. `de` jsem přečetl celé na pruzích skenu a potom strojově porovnal s OCR (zbylé rozdíly jsou chyby OCR). `cs` je porovnané větu po větě.
`over_strany.py --prisne`: 0 chyb, 0 varování. `over_glosar_odkazy.py`: 0 nefunkčních odkazů.

## Počty oprav
| Druh | Počet |
|---|---|
| přepis `de` | 2 (002: 2× *può* → *puo*, v tisku bez přízvuku) |
| význam a terminologie `cs` | 7 |
| čeština | 4 |
| poznámky | 1 nová (008), 3 upravené (007, 008, 014) |
| značky `{…}` | 9 doplněných (*dottori*, *dottore*, *giudice*, *campo*), 1 zrušená (015 *Vinegia*, vlastní jméno) |

## Důležité opravy
| Str. | Originál | Před → po | Důvod |
|---|---|---|---|
| 002 | *senza fede di Prencipi, & priuilegi di particolari* | bez potvrzení panovníků a zvláštních výsad → bez osvědčení panovníků a bez výsad od soukromých osob | *di particolari* = od jednotlivců, ne „zvláštní“ |
| 006 | *in ordine poi, & in arnese assai male* | a pak přijdou notně zchátralí a s bídnou výstrojí → a nadto velmi špatně vypraveni a vystrojeni | věta popisuje, jak do války táhnou; návrat zchátralých v ní není |
| 008 | *dal campo* | z tábora → z ležení | sjednocení podle zadání revize |
| 008 | *guardandosi di far ciò mentre che … si senta adirato* | Ať se toho také vystříhá → Ať o tom také nerozhoduje | „toho“ odkazovalo na bezpráví, jde o souzení v hněvu |
| 009 | *lette & insegnate … & percio dichiarate da loro tanto meriteuoli* | oni se kvůli nim prohlašují za tak zasloužilé → oni je proto prohlašují za tak záslužné | *dichiarate* se vztahuje k zákonům |
| 010 | *le Republiche, & città loro* | obcí a měst → států a měst | shodně se s. 5 |
| 010 | *deono essere anteposti* | musí i oni → musí i vojáci | podmět byl nejasný (císař × vojáci) |

Čeština: 002 (oskeruše), 010 („přemoudří“ znělo ironicky), 012 („unavení a znavení“), 015 („přestateční“).

## Zvlášť prověřeno
- **008, výčet:** 31 skutkových podstat v `de` i v `cs`, ve stejném pořadí, a k tomu podmíněný dodatek o braní Božího jména. Nic nechybí.
- **007, 010–015, argumentace:** mluvčí, zápory i střídání *eglino / i soldati* a *quelli / questi* na 012 souhlasí. Námitky odpůrců (010 přednost jen pro kapitána, 014 a 015 vojáci jako zloději a vrazi) jsou v překladu odlišené od Morových odpovědí.
- **013, verše:** souhlasí s `knihy/cornazzano-1520/strany/005r.yaml`. **014, latina:** přepis i překlad souhlasí, tisk má *linguæ*.
- **016/017:** 016 končí „à persona,“, závorka i celé slovo *percioche* patří na 017. V `de` i `cs` je to správně.

## Sporná místa k rozhodnutí člověkem
| Str. | Originál | Překlad | Proč |
|---|---|---|---|
| 006 | *fare, che l'acciaio corra nel manico, mirando il puntale* | nechávat ocel klouzat v jílci, prohlížet si přitom kování na konci pochvy | rčení nedoloženo; poznámka to přiznává |
| 008 | *chi romperà pace* | kdo poruší mír | smír mezi vojáky, nebo mír s protivníkem; „uzavřený“ jsem škrtl a přidal poznámku |
| 008 | *chi abbottinerà* | kdo se vzbouří | možné je i „brát kořist“; poznámka |
| 008 | *chi porrà taglia à padroni ne gli alloggiamenti de gli amici* | kdo bude v ubikacích na přátelském území vymáhat peníze od hospodářů | výklad podle souvislosti, bez poznámky |
| 009 | *dichiarate … meriteuoli, & degni* | prohlašují [zákony] za tak záslužné a hodné | *degni* je mužský rod, může přeskakovat k doktorům; původní překlad vztahoval celé místo k nim |
| 010 | *Capitano d'essercito è fautore delle leggi* | ochráncem zákonů | možná chyba tisku za *facitore* („tvůrce“, tak o několik řádků výš) |
| 012 | *con le leggi fatte ne gli studi loro* | ve svých pracovnách | *studi* může být i „na svých univerzitách“ (tak 009, 011) |
| 016 | *per le scritture noue & antiche* | Nová i stará písma | Nový a Starý zákon, nebo novější a starší spisy |

## Chyby tisku
Ponechány bez poznámky, nematou: 003 *guere*, *fanciulleza*; 005 *l'occasione, che … si appresenteranno*; 007 *pin*; 009 *Preucipi*, *conseuratione*; 010 *acqnisto*, *gonernarono*, zdvojený apostrof v *dell''Imperatore* (v `de` jeden); 014 *iu*, *fanuo*.

## Fakta v poznámkách
- **Ověřeno v anglickém překladu Diogena Laertia (Wikisource):** 006, VI, 47 (ovce se zlatým rounem) a VI, 87 (Kratés a peníze v moři).
- **Neověřeno v prameni, jen obecná znalost:** 004 (Politika VIII, Terentius), 007 (Appiános, označeno „patrně“; text se mi nepodařilo otevřít), 010 (Bartolus, Baldus), 011 (Pavia, Atella, Bicocca, Malta, Siena, Pisa), 014 (Cicero a varianta *laudi*). Chybu jsem v nich nenašel.
- **010, „mio Dialogo“:** zůstává „snad“. Pamatuji si, že plný titul *Tre quesiti in dialogo* obsahuje i spor o přednost zbraní a věd, což by ztotožnění potvrdilo; v katalogu jsem to ověřit nedokázal. Stačí dohledat titulní list; týká se i s. 251.
- 014: škrtnuto tvrzení, že Brescia zásobovala zbraněmi celou Itálii.

## Návrhy do glosáře
Žádná nová hesla. S. 020 má ještě `{Vinegia}` u vlastního jména (cizí dávka, neměnil jsem).
