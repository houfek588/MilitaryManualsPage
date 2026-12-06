# Revize – dávka A (titul, u001r–u009r; sken 0, 2–18)

Všech 18 stran porovnáno se skenem IIIF (1600 px, sporná místa výřezem), `cs` s `de` větu po větě.
Všechny strany `stav: zkontrolovano`, `overeno_clovekem: false`. `over_strany.py … --prisne`: 18 stran, 0 chyb, 0 varování.

## Přehled oprav
| strana | změna |
|---|---|
| titul | pozn. 4: Tamerlána vydal Jones **téhož roku 1590**, ne „později“; popis znaku doplněn o svinuté svitky v rozích rámu (výřez `znak-0.jpg` je úplný a ostrý, popis sedí) |
| u001r | podmět vsuvky „not onlie acknowledging themselues“ = muži (ne „moudrost a pokora“); drobná stylistika |
| u001v | vazba „zanedbávat ani pohrdat moudrostí“ → „zanedbávat ani zlehčovat moudrost“ |
| u002r | „pro prostý lid hašteřivých žen“ → „pro hašteřivé ženy z prostého lidu“; „Ano, mnoho“ → „Ale ano, mnoho“ (odpověď na zápornou otázku) |
| u002v | pozn. 3: přísloví Smythe „uplatňuje ironicky“ (ne „obrací“) |
| u003r | pozn. errat zpřesněna citací „Fol. 3. pag. 1. lin. 35.“ (viz níže – poznámka na u003r je SPRÁVNĚ) |
| u003v | `de`: „a fewe yeares“ → **„a few yeares“** podle skenu (výřez); pozn. 4: „spojené Saguntum“ |
| u004r | beze změn |
| u004v | „sedm nebo osm a dvacet let“ → „dvacet sedm nebo dvacet osm let“; „který je má“ → „který to má“ |
| u005r | „důvodů, jež předstírali“ → „jichž se dovolávali“ (pretended = uváděli, ne předstírali) |
| u005v | „pící a toulání“ → „shánění píce a toulání“ |
| u006r | anakolut „how farre of further, then is it euident“ přeložen srozumitelněji („oč vzdálenější … byly pak zjevně …“), pozn. 2 upravena |
| u006v | beze změn (errata ř. 3, 14, 16 ověřena počítáním řádků – sedí) |
| u007r | beze změn |
| u007v | doplněn odkaz `{bodies of watches}`; odstraněn chybný odkaz `{piques}` u zbraně (heslo vede na pikenýra); „ohnivými zbraněmi“ → „palnými“ |
| u008r | Chieftaines „náčelníci“ → „velitelé“ (sjednocení); „své průvodce“ → „svou družinu“ (followers) |
| u008v | „setniny {bands} a roty“ → „setniny {bands and companies}“ (tvar glosáře, shodně s u009v), zrušena pozn. 1, přečíslování; „v každé akci proti nepříteli“ → „v každém střetnutí s nepřítelem“; věta o nemoci/ranách uhlazena |
| u009r | pozn. 2 k zakrytému slovu „dint“ zpřesněna |

Typy: věcné/významové opravy 5, oprava přepisu `de` 1, terminologie 4, stylistika 9, poznámky 6. Párování odstavců a hranice stran (be-|houe, orde-|red, dissenti-|ons, kustody) odpovídají tisku; návaznost u009r → u009v v pořádku.

## Errata „retained, for attained“ – poznámka patří na u003r, ne na u004v
Zadání žádalo ověřit, zda poznámka nepatří na u004v („Fol. 4 pag. 2 lin. 33“). Na skenu errat (sken 35, výřez) stojí
jednoznačně **„Fol 3. pag. 1. lin. 35. retained, for, attained.“** Slovo „retained“ je na skenu 6 (= u003r, list [3] r)
přesně na **35. řádku** a čtenář ho tam inkoustem opravil na „at[tained]“. Na u004v nic takového není. Údaj „Fol. 4,
str. 2, ř. 33“ pochází jen z ilustračního příkladu v `ZADANI_AGENTUM.md` (oddíl Bloky), nikoli z tisku. Poznámka proto
zůstává na u003r; doporučuji příklad v ZADANI_AGENTUM opravit, aby nemátl.

## Sporná místa k rozhodnutí
1. **u009r „dint of sword“** – tištěné slovo zakryto inkoustovou skvrnou, nad ním čtenářovo „dent“. Pod skvrnou je
   vidět „d“ + 3–4 písmena (snad „dint“, možná tisková chyba typu „dunt“). Ponecháno „dint“ s poznámkou; smysl (úder
   meče) je stejný.
2. **„Lieutenants generalls“** (u006v, u008v) = generálporučíci podle zadání; smysl je ale „vrchní velitelé v zastoupení
   panovníka“ (vysvětleno poznámkou na u006v). Zvážit pro celou knihu.
3. **„great Captaines“** = vojevůdci bez `{}` (u001r, u003v, u006r, u006v, u008r, u008v, u009r) – v souladu se
   zadáním; poznámka 4 na u001r to ještě vysvětluje (lze zkrátit/zrušit, pokud to stačí v glosáři).
4. **Tiskař (titul)**: iniciály „T O“ ve znaku → Thomas Orwin (tiskl pro Richarda Johnese) – ponecháno
   „pravděpodobně“; ověřit v ESTC (STC 22883).
5. **u001v „or themselues worthie“** – čtenář opravil na „and“; errata to neuvádějí, ponecháno podle tisku s poznámkou.

## Návrhy do glosáře (glosar/jazyky/en.yaml)
| id | cs | tvary | kategorie | pozn |
|---|---|---|---|---|
| kalivr (existuje) | kalivr | + *Caliuer, Caliuers* | zbraně | Smythův pravopis s jedním *l* (titul) |
| pikenyr / pika | píka | *pique, piques, pike* (zbraň) | zbraně | nyní vedou všechny tvary na „pikenýr“; pro zbraň chybí heslo |
| hlidka (existuje) | hlídka | + *centinels, centinells* | stráže | ověřit napojení plurálu s malým písmenem |
| obchuzka / protiobchuzka | obchůzka / protiobchůzka | + *rounds, counterrounds* | stráže | plurál |
| zold (existuje) | žold | + *paies* | žold | Smythův plurál |
| vojenske-zrizeni (nové) | vojenské zřízení | *Milicia, Milicias* | obecné | podle zadání bez `{}`; jen pro rejstřík/poznámku |

## Osoby a místa (beze změny proti zprávě překladatele)
Ludvík XI., François de La Noue, Luis de Requesens, don Juan Rakouský, Robert Dudley hrabě z Leicesteru, Alexandr
Veliký, Hannibal, Mohamed, Alžběta I.; Richard Jones, Thomas Orwin (?); Egypt, Makedonie, Řecko, Kartágo, Španělsko,
Francie, Alpy, Itálie, Nizozemí, Londýn – Holborn Bridge.

## Obrázky
- `knihy/smythe-1590/obrazky/znak-0.jpg` – zkontrolován: úplný výřez tiskařského znaku (1100 px), popis odpovídá
  (Merkurova hůl, rohy hojnosti, stisk rukou z oblaků, „T O“, heslo BY WISDOME PEACE. BY PEACE PLENTY.).
