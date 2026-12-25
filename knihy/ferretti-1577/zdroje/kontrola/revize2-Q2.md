# Druhé kolo revize, dávka Q2 – rejstřík, strany 7–17

Hotovo: rejstrik-7 rejstrik-8 rejstrik-9 rejstrik-10 rejstrik-11 rejstrik-12 rejstrik-13 rejstrik-14 rejstrik-15 rejstrik-16 rejstrik-17

**Jak kontrolováno.** Přečten celý dnešní český text knihy (s. 1–126, obě věnování, oba listy čtenářům) a každé heslo dávky porovnáno s odkazovanou stranou; italský text otevřen jen u hesel, kde znění nebo cíl nesedí.
Všech 11 stran přečteno na skenu (půlstrany); počet položek 29, 32, 30, 33, 31, 30, 26, 29, 27, 33, 27 a shoda čísel, „alla medema“ a tvarů v `{…}` mezi `de` a `cs` ověřeny i strojově.
`over_strany.py --prisne`: 11 stran, 0 chyb, 0 varování; `over_glosar_odkazy.py`: 0 nefunkčních odkazů.

## Počty oprav
| Druh | Počet |
|---|---|
| `de` podle tisku | 1 (14) |
| Cíl odkazu | 4 (7, 12, 16, 17) |
| Srozumitelnost a čeština hesel | 14 (7 dvakrát, 8, 9 čtyřikrát, 11, 12, 13, 15, 16 dvakrát, 17) |
| Poznámky nové / přepsané | 2 (10, 12) / 3 (7, 16, 17) |

Žádná oprava textu z dávek P1–P8 nevyžadovala změnu hesla.

## Věcné opravy
| Strana | Před → po | Důvod |
|---|---|---|
| 7 | *Laquale non si deue da lui desiderare* (70): odkaz 070 → 123; „Nemá po ní toužit“ → „[Po bitvě] nemá toužit“ | s. 123 *dal prudente Capitano non deue bramarsi la Giornata*; s. 70 jen velí bitvě se vyhnout |
| 12 | *Pratticando virtuosamente con suoi maggiori sempre acquista* 61: odkaz 061 → 016, nová poznámka | s. 16 *pratticando l'huomo virtuosamente, con maggiori di lui, può guadagnar sempre*, téměř doslova; s. 61 radí jen všímat si počínání výše postavených |
| 16 | *Facilita per lo piu ogni gran difficoltà* 11: odkaz 011 → 066 | s. 66 *il piu delle volte facilita ogni gran difficoltà*; s. 11 mluví o pořádku na strážnici |
| 17 | *Prender lingua che vuol inferir* 74: odkaz 074 → 067 | heslo se ptá na význam a ten je vyložen jen na s. 67 |
| 14 `de` | auuertito → aunertito (*Deue nel negotiar le paci*) | tisková chyba, ověřeno výřezem proti *auuertito* o tři hesla výš |
| 10 | *Essercito Christiano sostiene la Giustitia* 115: nová poznámka | s. 115 to říká o zbraních, křesťanské vojsko jmenuje jen rejstřík |
| 13 | „ctít úřad, který má, a ne potřebovat být ctěn pro úřad“ → „dělat čest svému úřadu, a ne potřebovat, aby byl sám ctěn pro úřad“ | nesrozumitelné |
| 16 | „Zlatý most“ → „Zlatý most [pro ustupujícího nepřítele]“ | z hesla nebylo jasné, o co jde |
| 17 | „největší obtíž“ → „největší obtíž [zbrojného povolání]“ | totéž |

Ostatní zásahy doplňují v `[…]` podmět tam, kde je heslové slovo příliš daleko (7 generální kapitán, 9 Cosimo a vojenské umění, 11 štěstí, 12 člověk, 16 pochodový šik), nebo srovnávají větu (9, 15).

## Hesla o Cosimu Medicejském (rejstrik-8, 9)
- Cosima jmenují jen první věnování (venovani-1, venovani-3) a tato hesla; v listu čtenářům ani jinde v textu není. Hledáno strojově v celém `de` (*Cosmo, Cosimo, mirar, specchio, sudditi*).
- Výroky o poznávání lidí podle vzhledu, o zrcadle rozvážnosti a o péči o poddané v knize nejsou vůbec. Jediné *specchio* je na s. 23 a týká se kapitána.
- Odkaz na ctenari-4 ponechán: tak zní tisk a strana aspoň jmenuje „Nejjasnějšího velkovévodu“ a jeho rytíře. Poznámky to říkají a vedou na věnování. Nově je Cosimo jmenován u každého ze tří pokračujících hesel, dřív jen u prvního.
- Že hesla zbyla ze staršího znění, zůstává úsudek („patrně“).

## Odhadnuté cíle odkazů ze SPORNA_MISTA.md
- **rejstrik-8** *Commissioni tacitamente ordinate* (38): číslo 38 je na skenu jisté. Slovo *tacitamente* u rozkazů mají jen s. 88 a 121 (s. 51 tak nazývá poplach). 38 → 88 je tedy nejpravděpodobnější, ale s. 88 radí opak; zůstává „patrně“ s poznámkou.
- Ostatní (rejstrik-3, 5, 21) patří dávce Q1.

## Zbylá sporná místa
| Strana | IT | CS | Důvod |
|---|---|---|---|
| 8 | Commissioni tacitamente ordinate … 38.121 | Rozkazy potichu vydané → s. 88, 121 | viz výše |
| 8 | Comparatione assai acconcia, nella prima Lettera | Velmi případné přirovnání → ctenari-4 | rejstřík neříká které; poznámka má „patrně“ |
| 9 | Difficoltà dell'arme taciute 72 | Obtíže, o nichž [autor] pomlčel → s. 72 | s. 72 má *si tacciono* o důvodech, s. 113 *difficoltà … si tralasciaranno*; číslo tisku ponecháno, s. 113 je v poznámce |
| 10 | Il suo suggetto è de' piu honorati 112 | Jeho předmět patří k nejčestnějším | *suggetto* může být i člověk, který povolání koná |
| 13 | Natura de gli huomini maligni, e seueri 36 | Povaha lidí zlých a přísných | s. 36 má jen *huomini di mala natura*; „přísní“ tam nejsou. Bez poznámky |
| 13 | Deuono fedelmente riferire al Capitano 34.72 | Mají věrně podávat hlášení veliteli | s. 34 je o plukovníkovi, s. 72 o hlášení nic nemá (poznámka) |
| 15 | Monitione di poluere … bene, e mal conditionata 37 | [prach] v dobrém a ve špatném stavu | konec hesla je připojen nesouvisle (poznámka) |
| 15 | Nimicitie, e lor danni, e costume 21 | Nepřátelství, škody z něho a jeho způsob | *costume* se v textu nemá o co opřít |
| 17 | Pouertà noiosa nella buona fortuna 108 | Chudoba obtížná v dobrém údělu | patrně chyba za *bassa* (poznámka) |

## Pro vedení knihy
- `SPORNA_MISTA.md`: hesla o Cosimovi a *Commissioni* mohou zůstat, jak jsou. K počtu hesel s jiným číslem strany přibyla čtyři (7, 12, 16, 17).
- Chybu v textu knihy (s. 1–126) jsem při čtení nenašel; čtení nebylo srovnáním s italštinou. Návrhy do glosáře: žádné.
