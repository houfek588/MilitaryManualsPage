# Lochner 1557 – revize textových stran (titul, 002r–006r, 011v, 012r, 031r, 031v)

Zrevidováno 14 stran, všechny jsem porovnal se skenem BSB (skeny 5, 7–15, 26, 27, 65, 66), sporná místa jsem si zvětšil.
Všechny mají `stav: zkontrolovano` (`overeno_clovekem: false`).
`over_strany.py … --prisne`: 14 stran, 0 chyb, 0 varování. `over_glosar_odkazy.py`: 63 odkazů, 0 nefunkčních.

## Změny po stranách
| Strana | Změna |
|---|---|
| titul | „správným odmocňováním čtverců[^1]“ → „pomocí správné druhé odmocniny {quadraten}“ (odkaz na heslo odmocnina; poznámku, která opakovala glosář, jsem zrušil a poznámky přečísloval). „ku prospěchu“ → „k užitku“. |
| 002r | Beze změny (přepis i titulatura souhlasí se skenem). |
| 002v | Stylistika: „aby bylo známo a věděno“ → „aby se vědělo a bylo známo“. |
| 003r | Beze změny. |
| 003v | „podle správného čtverce“ → „pomocí správné druhé odmocniny {Quadrat}“. Ve větě „wiewol nit ein yeglicher … kan“ jsem opravil vazbu („protože“ → „Ne každý ovšem umí …“). Poznámku 2 jsem zrušil, protože opakovala glosář a přidávala vlastní výklad. „wo man das veldt haben kan“ → „lze-li k tomu mít [vhodné] pole“. |
| 004r | Doplnil jsem {außzug des Quadraten}. „gering verstendigen“: „málo zkušeného“ → „nevelkého rozumu“ (oprava posunu významu). Rozhodnutí k „nachtrucken“ viz níže. |
| 004v | Beze změny. |
| 005r | de: „wollen in solch“ → „wollen jn solch“ (tisk má j, ověřeno výřezem). cs: „správným odmocňováním čtverců“ → „pomocí správné druhé odmocniny {Quadraten}“. |
| 005v | Poznámky: „eim“ není tisková chyba, ale běžné stažení „in einem“. „stect“ může být „steckt“ (je obsažen), proto cs „je“ místo „stojí“. Poznámky jsem rozdělil a přečísloval (1 anff, 2 stect/eim, 3 výpočet). |
| 006r | „der gestalt nach … wie“ – doplnil jsem nevyjádřený odstín: „jakým způsobem se mají … rozdělit“. |
| 011v / 012r | **Oprava hranice strany**: „feldt /“ dole na 011v (sken 26) je kustoda, protože 012r (sken 27) začíná „feldt / find man …“. Z `de` 011v jsem ji odstranil a vložil na začátek 012r. České dělení: 011v končí „A ve třetím“, 012r začíná „sloupci {feldt} se najde …“. 011v: „tolik co“ → „tolik jako“. |
| 012r | Sporné místo jsem rozhodl (viz níže), větu jsem převedl na neosobní a upravil poznámku 1. |
| 031r | de: „brechte?“ → „brecht?“ (podle zvětšeného výřezu není za t žádné e, jen frakturový otazník). cs: „podle svých možností“ → „podle okolností“ (seiner gelegenheit nach), „Ani tohle jsem nechtěl“. |
| 031v | „nechat nepřipomenuto“ → „ponechat bez zmínky“. |

Terminologii jsem zkontroloval na všech stranách: Buch = kniha, Büchlein = knížka, Feldherr = vojevůdce, Fendlein = praporec, Knecht = knecht,
Glied = řada, Flügel = křídlo, feldt = sloupec, Lini = řádek, Hackenschützen = střelci z hákovnic, E. F. G. = Vaše knížecí
Milost (V. k. M. jen v podpisu na 004v). Varianta „hákovníci“ se nikde nevyskytuje.

## Rozhodnutá sporná místa ze zprávy překladatele
1. **004r „des nachtrucken halben“** → „kvůli tisku navíc[^1]“. Čtu to jako „dotiskování, tisk navíc“: připojit žold by znamenalo další sloupec nebo strany a dražší tisk. Tomu odpovídá i hned následující nabídka dodat žold na přání. Méně pravděpodobný význam „Nachdruck“ = neoprávněný dotisk (patisk) zmiňuje poznámka. Člověk může zvážit, zda ho nedá do textu.
2. **012r „wie zuuor den feldhern / wenn man weis …“** → „a tak se hledá podle řádku jako předtím. Vojevůdcům se to ukáže
   správně, když se ví, kolik knechtů je po ruce, a jejich počet, pokud dosahuje [celých] stovek, se vyhledá.“ Spojení „den feldhern“ chápu jako dativ k „so wirdt es recht angezeigt“. Podmět „man“ je neosobní, ne „vojevůdci vědí“.
3. **004r „So kan nun“**: v tisku pokračuje bez odsazení a bez iniciály, takže zůstává pokračováním téhož odstavce (souhlasím s překladatelem).
4. **002v „geuierdte“, „breit“, 003r „besonder“**: čtení překladatele odpovídá skenu.

## Titulní list – „Feldtwebeln“
Na skenu 5 (5. řádek titulu) jsem ověřil, že tisk má **„Feldtwebeln“** (ne „Feldtweybeln“). V `kniha.yaml` → `podtitul` je
„Feldtweybeln“. Navrhuji ho opravit na „Feldtwebeln“ (kniha.yaml jsem neměnil). V podtitulu je také „durch rechte Quadraten“, ale tisk má
„durch rechtē quadraten“, tedy „rechten quadraten“ s malým q.

## Další sporná místa k rozhodnutí člověkem
- **006r „die fanen wol verwaret“** → „korouhve {fanen}“ podle obecného glosáře (Fanen = korouhev). U pěchoty jde o prapory praporců. Pokud má být „prapory“, je potřeba knižní výjimka v glosáři.
- **006r „Kriegsman“ / 031r „Kriegßman“** → „válečník“. Glosář vede tyto tvary pod heslem „válečný lid“, odkaz tedy funguje, jen se český tvar liší. Ponecháno.
- **004r „auff den gemeinen Man“** → „na prostého vojáka“ (bez {}, protože obecný glosář mapuje gemeiner Man na „obec“, což tu nesedí).
- **002r, pozn. 2**: rok, kdy Hohenzollernové vrátili Opolsko a Ratibořsko, je formulován opatrně („počátkem 50. let“). Lze doplnit přesné datum (výměna kolem 1551/1552).

## Návrhy do glosáře
- `odmocnina`: do `tvary` doplnit malá písmena „quadraten“, „außzug des quadraten“, pokud normalizace nerozlišuje velikost písmen (odkazy teď fungují).
- `korouhev` / knižní výjimka: `Fanen` u Lochnera → „prapor“? (viz výše, k rozhodnutí).
- `prosty-knecht` (prostý knecht ← Einfacher Knecht, Einfache Knecht) jako samostatné heslo místo tvaru u hesla knecht (návrh překladatele trvá).
- `vbertrettung / vbertretung` → „postup (přírůstek) v tabulce“, kategorie mereni. Zatím je vysvětleno poznámkou na 003r.

## Osoby a místa pro rejstřík
Beze změny oproti `preklad-text.md`: Zacharias Lochner; Jiří Fridrich Braniborsko-Ansbašský; Gabriel Hayn (Heyn);
Ingolstadt, Norimberk, Braniborsko, Štětín, Pomořansko, Kašuby, Vendové, Slezsko, Krnov, Opolí, Ratiboř, Rujána.
