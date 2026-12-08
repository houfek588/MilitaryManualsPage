# Revize – dávka R8 (str. 134–153, skeny 144–163)

Všech 20 stran jsem porovnal se skenem (šířka 1200 px, sporná místa výřezem), opravil a nastavil jim `stav: zkontrolovano`. Pole `overeno_clovekem` zůstává `false`.
`over_strany.py … --prisne`: 20 stran, 0 chyb, 0 varování. `over_glosar_odkazy.py`: v dávce není žádný nefunkční odkaz. Čtyři nefunkční odkazy jsou mimo dávku: str. 164, 165 a rejstrik-2.

## Co bylo opraveno

| str. | přepis (de) | překlad / terminologie / poznámky |
|---|---|---|
| 134 | – | čl. 65: plynulejší navázání na str. 133 („propuštěn přes stráž ven z ležení ani do něj; naopak kdo se o takových dozví…“). Čl. 67 „vberzücken“ původně „tasit ručnici“, nyní „ohrožovat ručnicí ani vražednou zbraní“. Zkrácena pozn. o pluhu. |
| 135 | – | stylistika: čl. 72 „křičet, zpívat či jinak dělat nepokoj“, čl. 74 „rozkmotřili … pustili se do sebe činem“ → „znesvářili … pustili se do sebe“, čl. 75 „bez hnutí setrvat“, čl. 76 „nastupovat na stráž“ |
| 136 | nottürfftiglich (tisk má -tt-) | doplněny odkazy {Lohsung} = heslo a {Feldtobersten}. Čl. 82 „Grundfeste aller guten Regiment“ je správa/řád, proto odstraněn odkaz {Regiment} (podle ZADANI_REVIZE). Čl. 80 „v tichém tajemství … vzdát velký dík“ → „v tichosti a tajně … dostat velkého díku“ |
| 137 | – | doplněny glosářové termíny: {Mercatanter} = markytáni, {Prouiantplatz} = proviantní tržiště, {Vorkauff} = předkup (pozn. zkrácena). Čl. 83 „celý houf“ → „celé vojsko“, čl. 87 „přiměřený peníz“ → „přiměřená cena“ |
| 138 | – | „jakmile se to vyzví“ → „zjistí“, doplněno {Feldtobersten}, zkrácena pozn. k salva guardia |
| 139 | – | doplněny {Feldtobersten} a {Feldthauptleut}. Čl. 95 „zdanit výkupným“ → „uložit výkupné“, „srazí a získá“ → „srazí a zajme“. Zpřesněna pozn. 2 (nepřátelská země ležící v Říši). |
| 140 | – | čl. 97 „Kriegsrechten“ = válečný soud (dříve „válečným právem“), čl. 98 doplněn odkaz {Reutter Rechtens}, čl. 99 „jezdeckého práva“ → „jezdeckého soudu“ a pevnější syntax. Pozn. „stumpffieren“ zkrácena. |
| 141 | – | doplněno {Anrittgelt} (glosář tvar zná). Čl. 103 „frommen“ = „řádné“ (dříve „zbožné“), „na věrnou víru“ → „na věrnost a víru“. „zlo se má trestat“ → „provinění se mají trestat“. |
| 142 | – | navázání čl. 104 („jak to všechno … jistě dovede…“), čl. 109 „pověstí zlořečená“ → „zlopověstná“, doplněno {Fahnen} |
| 143 | – | odkaz {Bestallung} přesunut z čl. 110 (tam jde o „službu“) do čl. 111, doplněny {Reutterrechten} a {Feldtoberster}. „nepoctivě zavraždil“ → „zákeřně zavraždil“, pozn. Mitreutter zkrácena. |
| 144 | – | čl. 3 odstraněn odkaz {Regiment} (jde o řád/správu), doplněny {Feldtoberst} a {Reutterrechtens}. „místo nás a Říše“ → „naším a říšským jménem“, „upřímná knížata“ → „počestná“ |
| 145 | – | čl. 6 „nasazovali a drželi tělo…“ → „stáli a nasazovali tělo…“, „odvolala hořká smrt“ → „oddělila“. Odkaz {Feldtoberst} je při prvním výskytu na stránce, z čl. 9 odstraněn duplicitní {Feldoberste}. |
| 146 | Nottürfftiger (tisk) | doplněny {Feldtobersten} a {Reutterrecht}, „jezdecký houf“ → „jízda“ |
| 147 | – | bez věcných změn (viz sporné místo 1) |
| 148 | – | doplněno {Feldtobersten}, „svou potřebu“ → „svou věc“ |
| 149 | gevrtheilt (tisk, dříve geurtheilt) | doplněno {Feldtobersten}. „přidělení přísedící“ → „přidělené osoby“ (die Zugeordneten), aby odkaz {Richter} stál u prvního výskytu. Pozn. o zlomení hole bez spekulace o „propadlém životě“. |
| 150 | – | čl. 1: přesunuto „wider vnd gegen den Feinden gehorsamb“ („proti nepřátelům poslušni“), dříve stálo nesmyslně za výčtem úřadů. Opravena shoda „ten nebo ti mají být potrestáni“. |
| 151 | nottürfftiglich (tisk) | Seitenwehren = postranní zbraně {Seitenwehren} (glosář, dříve „boční“), Oberwehr = {Oberwehr} hlavní zbraň (glosářové heslo, proto vypuštěna dřívější pozn. 4 a poznámky přečíslovány), doplněny {Mercatanter} a {Kriegsleut} |
| 152 | Bevrlaubung (tisk) | čl. 11 opravena shoda čísla („kdyby jeden nebo více … utekli … odešli“), čl. 12 „na tom se nikdo neprovinil“ → „nikdo se tím nemá ničeho dopustit“ (shodně se str. 133) |
| 153 | – | čl. 17 „zajištění“ → „záruka bezpečí“, drobná stylistika |

Hranice dávky jsou v pořádku. Na přechodu 133 → 134 věta čl. 65 plynule navazuje (134 má `pokracovani: true`). Str. 153 končí celým čl. 18 a str. 154 začíná novým čl. 19. Slova rozdělená přes hranici stran jsou celá na straně, kde končí.

## Sporná místa (k rozhodnutí)
1. **Str. 147, čl. 4:** „wo es Peinlich Gericht ist / … Schwertern auff den Achseln … Wo es aber Malefitzisch ist / sollen sie die Schwerdter an der Seyten behalten.“ Oba výrazy znamenají hrdelní věc. Čl. 17 (str. 149) dává meč „an der Seiten“ tehdy, když „vber kein Malefitzsachen“, takže jde nejspíš o tiskovou chybu za „nicht Malefitzisch“. Překlad zachovává tisk a rozpor vysvětluje poznámka. Pokud má překlad sledovat smysl, navrhuji CS: „Není-li však věc hrdelní, mají si meče ponechat u boku.“ a poznámku přepsat.
2. **Str. 138, čl. 89:** „vnser Feldtoberster Leutenant“ = „náš nejvyšší polní poručík“ (s poznámkou). Možné je i čtení „Feldtoberster [als unser] Leutenant“, tj. „náš polní hejtman a místodržitel“. Ponechal jsem verzi překladatele, protože odpovídá „obersten Leutenant“ na str. 145, 150 a 154.
3. **Str. 139, čl. 94:** „zu Vns / oder vnserm Obersten“ je přeloženo jako „našemu plukovníkovi“. Může jít i o vrchního velitele (polního hejtmana). Rozhodnout jednotně s ostatními dávkami.
4. **Str. 140, čl. 96:** „aber alle andere Haab / so nach Kriegs Brauch preiß ist / soll jnen bleiben“. Překladatel doplnil „[jezdcům]“, tj. ostatní kořist zůstává jezdcům. Gramaticky by „jnen“ mohlo znamenat i dobyté obyvatele, ale „preiß“ (kořist) podporuje výklad, že jde o jezdce. Ponecháno.
5. **Str. 149, čl. 15:** věta bez přísudku („welcher dann … die Straff zu mindern / oder zu miltern“). V překladu je doplněk „[má moc]“ a poznámka. Ponecháno.
6. **Str. 137, čl. 88:** „vernemme“. Ve výřezu skenu je nejasné, zda „vernemme“, nebo „vernemine“ (OCR). Ponecháno „vernemme“.
7. **Tiskové chyby ponechané v `de`:** „soll merden“ (147), „Feldtmarschlck“ (147), „fünemmen“ (153), „vnserm Vorfahren“ (144), „wehrenten“ (142), „von seinem Herrn“ (tisk má „semem“, 143; v de je normalizováno na „seinem“).
8. **Úroveň nadpisu str. 143** „Von bestellung des Feldes vnd des Reutterrechten.“ = úroveň 1. Odpovídá kniha.yaml („Reutterrecht“ mezi nadpisy úrovně 1); ponechal jsem rozhodnutí překladatele.

## Návrhy do glosáře
- `Feldtschlacht` → polní bitva (str. 136; dnes bez odkazu).
- `Bestallungsbrieff` → služební list (str. 147), `Eydespflicht` → přísaha (str. 146).
- `salua guardia` → přidat jako tvar k heslu **ochranný list** (str. 138, 153; nyní bez `{}`).
- `Fried nemmen` → přidat tvar k heslu **mír** (str. 135; odkaz nyní vede přes {Frieden}).
- `Ehehafft`, `ehehaffte Vrsachen` → „zákonná (pádná) překážka“, kategorie právo (str. 135, 145, 150).
- `Abreittung` → vyúčtování (str. 139).
- `Stab brechen` → tvar k heslu soudní hůl (str. 149).
- `Feldtoberster Leutenant` → po rozhodnutí sporného místa 2 tvar k heslu „nejvyšší poručík“ / generálporučík.
- Rejstřík: kurfiřt mohučský (str. 149; jménem neuveden, v pozn. Daniel Brendel z Homburku), Mohuč.
