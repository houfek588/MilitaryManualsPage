# Překlad, dávka B – strany 001, 003–016

Všech 15 stran je `prelozeno`. Přepis je čtený z pruhů `p/<id>_1..3.jpg`, sporná písmena na zvětšení; potom strojově porovnaný s OCR
(zbylé rozdíly jsou chyby OCR). `over_strany.py --prisne`: 0 chyb, 0 varování.

## Obsah
- **I. kapitola (1–6):** voják a rytíř cti je ten, koho jím dělá ctnost a zkušenost, ne titul, původ nebo jmění; co má umět (dějiny, kosmografie, kreslení, opevnění, dělostřelba, stavba šiku) a jak má žít.
- **II. kapitola (6–16):** zákon vojska a výčet trestaných činů (8), pak spor o přednost zbraní a věd proti doktorům práv.
- **III. kapitola (od 16):** panovník se před válkou poradí se třemi duchovními a připravuje se tajně.

## Zvlášť prověřeno
- **008, výčet:** přečten slovo po slovu, v `de` je 31 skutkových podstat od „Chi farà tradimento“ po „chi scalerà muraglie, ò trincere“, a k tomu podmíněný dodatek o braní Božího jména. Všechny jsou v `cs` ve stejném pořadí.
- **013, verše:** úvodní tercína Antonia Cornazzana, *De re militari* I, 1. Doloženo v této edici: `knihy/cornazzano-1520/strany/005r.yaml` („FRA larte che si fan degne dhonore / A cui longegno human se industriato / Militia el frutto et la scientia il fiore“). Překlad je upraven do veršů, smysl souhlasí s překladem tamtéž.
- **014, latina:** Cicero, *De consulatu suo*; Mora má variantu *linguae* (vedle *laudi*).
- **Ironie:** 006 (náměstíčkoví „vojáci“, boháč jako beran), 008 (rouhači; „una religione“ = řehole), 009 (talár brání doktorům vidět cestu), 010 („co dokázali s moudrostí svých mudrců“), 014 („podobná bohatství“). V překladu zachována, bez vysvětlování.

## Chyby tisku (ponechány v `de`, bez poznámky, nematou)
Většinou obrácené n/u: 007 *pin* (piu); 009 *Preucipi*, *conseuratione* (conseruatione); 010 *acqnisto*, *gonernarono*; 014 *iu* (in), *fanuo* (fanno).
Dále 003 *guere* (guerre), *fanciulleza*; 005 *l'occasione, che … si appresenteranno* (neshoda čísla). 001 má za „Libro primo“ čárku.
010 *dell''Imperatore* má v tisku zdvojený apostrof, v `de` je jeden. Pokud kniha obrácená písmena opravuje, stačí změnit tato místa.

## Sporná místa
| Str. | Originál | Překlad | Proč |
|---|---|---|---|
| 001/002 | *non si può allontanare dal gentilhuomo … infino à tanto che egli di esso honore non habbia cognitione* | nemůže se od šlechtice vzdálit, … dokud on sám / nedojde jejího poznání | Smysl výroku je nejasný už v originále; konec 001 navazuje na hotovou 002. |
| 005 | *ordinare una battaglia per difesa di una batteria … & assaltarla* | místo prolomené ostřelováním | *batteria* tu znamená spíš průlom než baterii; poznámka. |
| 006 | *fare, che l'acciaio corra nel manico, mirando il puntale* | nechávat ocel klouzat v jílci, prohlížet si přitom kování na konci pochvy | Rčení jsem nikde nedoložil; poznámka to přiznává. |
| 008 | *chi abbottinerà* | kdo se vzbouří | Může být i „kdo bude kořistit“, plenění je ale uvedeno zvlášť; poznámka. |
| 008 | *chi romperà pace* | kdo poruší uzavřený mír | Může jít o smír mezi znesvářenými vojáky. Bez poznámky. |
| 008 | *chi porrà taglia à padroni ne gli alloggiamenti de gli amici* | kdo bude v ubikacích na přátelském území vymáhat peníze od hospodářů | *padroni* = hospodáři domů, kde vojsko leží; výklad podle souvislosti. |
| 008 | *raccordandogli, che non toleri mai* | aby [panovník] nikdy nestrpěl | Přechod z množného do jednotného čísla; podmět doplněn podle s. 7. |
| 009 | *dichiarate da loro tanto meriteuoli, & degni* | oni se kvůli nim prohlašují za tak zasloužilé | Neshoda rodu (zákony × doktoři). |
| 010 | *il Capitano d'essercito è fautore delle leggi* | ochráncem zákonů | Možná tisková chyba za *facitore* („tvůrce“, tak o kus výš). |
| 016 | *per le scritture noue & antiche* | nová i stará písma | Buď Nový a Starý zákon, nebo novější a starší spisy; překlad nechává obojí. |

## Nejistá fakta v poznámkách (z obecné znalosti, neověřeno v pramenech)
- 004: výrok připsaný Aristotelovi (Politika VIII) tam v této podobě podle mě není. „Filosof“ = Aristotelés je zvyklost, ne doklad.
- 006: „jeden filosof“ = patrně Diogenés ze Sinópy (Diogenés Laertios VI, 47); Kratés VI, 87.
- 007: zmatek kolem Coriolana, Graccha a Sully snad pochází z úvodu Appiánových Občanských válek.
- 010: „mio Dialogo“ = snad *Tre quesiti in dialogo* (1567); obsah spisu jsem neviděl.
- 011: Pavia 1525 a Chiavenna, Montpensier 1496, Lautrec a Bicocca 1522, Malta 1565, Siena 1555, obnova univerzity v Pise.

## Návrhy do glosáře (`knihy/mora-1570/glosar.yaml`)
- `lancknecht`: přidat tvary *Lanzichinecchi, lanzichinecchi* (011; zatím nefunkční odkaz, jediný v dávce).
- `generalni-kapitan`: přidat *Generali* (008, v textu zatím bez závorky).
- `opevneni`: *fortezza, fortezze* vedou na „opevnění“; u Mory je to „pevnost“ (005, 016). Zvážit vlastní heslo.
- `ucenost`: přidat *letterati*, případně zmínit protiklad *arme & lettere* (zbraně a vědy).

## Názvy kapitol (pro obsah, dávka A)
- I (1): Které muže lze nazývat vojáky a rytíři cti
- II (6): Jaký zákon přísluší dobře spořádanému vojsku a jakou důstojnost má jeho vykonavatel vůči vojákům
- III (16): Co má panovník uvážit, než začne válku, a co všechno válka vyžaduje

## Rejstřík
Osoby: Aristotelés, Kratés, (Diogenés), Coriolanus, Tiberius Gracchus, Sulla, Marcus Antonius, Lepidus, Octavianus Augustus, Caesar, Pompeius, Bartolus, Baldus, František I., markýz z Marignana, Montpensier, Lautrec, Cosimo I., (Cornazzano), (Cicero).
Místa: Kapitol, Benátky, Čechy, Skotsko, Polsko, Sedmihradsko, Pavia, Neapol, Milán, Malta, Siena, Pisa, Paříž, Brescia, Řím.
