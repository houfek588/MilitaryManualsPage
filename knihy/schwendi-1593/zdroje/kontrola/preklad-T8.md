# Překlad – dávka T8 (str. 134–153, skeny 144–163)

Všechny strany 134–153 jsou přepsány z OCR BSB, které jsem opravil podle skenu (každou stranu jsem porovnal se skenem v šířce 1200 px, str. 150 navíc výřezem). Mají `stav: prelozeno` a `overeno_clovekem: false`.
`over_strany.py --prisne`: 20 stran, 0 chyb, 0 varování. `over_glosar_odkazy.py`: v dávce není žádný nefunkční odkaz.

## Obsah
- **134–143 (čl. 65–111): Říšský služební list pro jízdu, závěr.** Kázeň v ležení a na stráži: zákaz rvaček, souboje, násilí na civilistech, kněžích a dětech, ničení mlýnů a pluhů, národnostních srocení, střelby a opilosti na stráži. Dále poslušnost v bitvě a zákaz plenění před vítězstvím, kořist a zajatci (velitelé nepřítele připadají císaři za odměnu), markytáni a předkupnictví, ochranné listy (salva guardia), placení hospodským a chudým lidem, dobytá města. Spory mezi národy, trest podle jezdeckého soudu, profousové i bez polního maršálka, příjezdné a zběhnutí, spory Němců ve službách cizích panovníků. Následuje měsíční přehlídka a žold, čtení a odhlasování služebního listu v kruhu, nábor bez pochybných osob a obecná doložka čl. 111.
- **143–146 (čl. 1–11): Von bestellung des Feldes vnd des Reutterrechten.** Slavnostní shromáždění jezdců v kruhu: herold nese meč, polní hejtman promluví, nechá přečíst artikuly a jezdci zdviženou rukou hlasují. Potom předá meč polnímu maršálkovi, představí vysoké úřady, zatroubí se a vyjede se z kruhu.
- **146: Wie das Reutterrecht zu bestellen vnd zu besetzen.** Maršálkův poručík a písař jezdeckého soudu.
- **146–149 (čl. 1–18): Wie das Reutterrecht gehalten werden soll.** Obsazení soudu (3 rytmistři, 3 poručíci, 3 praporečníci, 3 rotmistři a 1 plukovník jízdy, ve velkých věcech 24 osob). Popsán je průvod s mečem a troubou, postavení mečů (hrot nahoru nebo dolů, na rameni nebo u boku), přísaha přísedících, zahájení soudu (verbannen), řečníci a rádci, tajnost hlasování, zpráva polnímu hejtmanovi před vyhlášením rozsudku, zlomení hole a soudní kniha s opisy do císařské a mohučské kanceláře.
- **150–153 (čl. 1–18): Articul auff die Teutschen Knecht, začátek.** Přísaha a poslušnost, bohoslužba, výzbroj (boční zbraně, obouruční meče, rapíry, hákovnice, prach a olovo, plášť) a vysílání po praporcích a rotách. Ochrana žen, duchovních, kostelů a škol. Žold 4 zlaté po 15 bacenech (60 kr.) za 30 dní, zběhové, kázeň na pochodu, obrana posádek (bez zvláštního žoldu), místa vzdaná na smlouvu a salva guardia.

## Struktura a rozhodnutí
- **Úrovně nadpisů:** „Von bestellung des Feldes vnd des Reutterrechten.“ (str. 143) je **úroveň 1**. Kniha.yaml totiž mezi nadpisy úrovně 1 výslovně uvádí „Reutterrecht“ a živé záhlaví se tu mění na „Reutterrecht.“. Podnadpisy „Wie das Reutterrecht zu bestellen …“ a „Wie das Reutterrecht gehalten werden soll.“ (str. 146) jsou **úroveň 2**. „Articul auff die Teutschen Knecht.“ (str. 150) je úroveň 1. ZADANI uvádí v seznamu úrovně 1 jen „Reutter bestallung, Articul, Verzeichnus“; pokud má být Reutterrecht na úrovni 2, stačí změnit jeden blok na str. 143.
- **Čísla článků** jsem převzal z okraje. Každý oddíl čísluje znovu od 1 (Reutterrecht 1–11 a 1–18, Knechtartikel 1–…). Odstavec „Demnach sollen jhnen die Articul der Bestallung vorgelesen werden.“ (str. 144) nemá na okraji číslo, a proto je bez čísla.
- **Slova rozdělená přes hranici stran** jsem přesunul na stranu, kde končí: loß|schiessen (134/135), ver|mög (138/139), Geschü|tze (139/140), ha|ben (140/141), Reutter|rechten (142/143), Danck|sagung (145/146), Ober|sten (150/151).
- **Iniciály:** ERstlich (143, 146), WAnn (146), ANfänglich (150).
- Tituly „Jeho Veličenstvo“ se v dávce nevyskytují. Císař mluví v 1. osobě („Wir / Vns“) a překládám to jako „My / nám“.

## Sporná místa
1. **Str. 147, čl. 4:** „wo es Peinlich Gericht ist / auch mit jhren Schwertern auff den Achseln … Wo es aber Malefitzisch ist / sollen sie die Schwerdter an der Seyten behalten.“ Oba výrazy znamenají hrdelní věc. Čl. 17 (str. 149) říká „da sie aber vber kein Malefitzsachen gericht haben / an der Seiten behalten“, takže jde nejspíš o tiskovou chybu za „nicht Malefitzisch“. Překlad se drží tisku: „Je-li však věc hrdelní, mají si meče ponechat u boku.“ Rozpor vysvětluje poznámka 1.
2. **Str. 149, čl. 15:** „welcher dann nach Gelegenheit der Person … die Straff zu mindern / oder zu miltern.“ Věta nemá přísudek. Doplnil jsem ho do hranatých závorek: „ten pak [má moc] … trest zmenšit nebo zmírnit“ a přidal poznámku.
3. **Str. 138, čl. 89:** „vnser Feldtoberster Leutenant“ překládám jako „náš nejvyšší polní poručík“, s poznámkou, že jde o císařova místodržitele a vrchního velitele (= „obersten Leutenant“, Schwendiho „General Leutenant“). Jinde (str. 145, 150) stojí „obersten Leutenant“ → „nejvyšší poručík“, jak to podle glosáře používá i sousední dávka (str. 154).
4. **Str. 137, čl. 88:** OCR „vernemine“ jsem podle skenu přepsal jako „vernemme“ (konjunktiv). Ve skenu je možná nadtržení.
5. **Tiskové chyby jsou ponechány** (PRAVIDLA § 2): „soll merden“ (str. 147, čl. 4), „Feldtmarschlck“ (str. 147, čl. 5), „fünemmen“ za „fürnemmen“ (str. 153, čl. 17), „vnserm Vorfahren“ (str. 144, čl. 3), „wehrenten“ (str. 142, čl. 108). Pokud je má editor raději opravit, jsou to jen jednotlivá slova.
6. **Str. 150, čl. 2:** „von oben heraber“ – tisk má zřetelně „heraber“, což je dialektní tvar slova „herab“. Ponechal jsem ho.
7. **Str. 134, čl. 66:** „in deß Feldtmarschalcks Handt verstrickt“ – OCR čte „Hande“, sken spíš „Handt“.
8. **Str. 135, čl. 74:** „Fried nemmen“ překládám jako „vzít mír“ a vysvětluji v poznámce, že každý přítomný může mezi rvoucími se vyhlásit mír. Odkaz `{Frieden}` vede na heslo mír.
9. **Str. 151, čl. 3:** „beyden Händen“ překládám jako „obouručními meči“ s poznámkou o Bidenhänder. „kurtze Wehren“ jsou krátké žerďové zbraně, tj. halapartny (výklad je v poznámce).
10. **Str. 141, čl. 101:** „ehe das Feldt Regiment bestellt“ = dříve, než je polní zřízení ustanoveno. Poznámka odkazuje na obřad „bestellung des Feldes“ (str. 143).

## Terminologická rozhodnutí
- **Reutterrecht** = jezdecký soud (podle kniha.yaml). **Bestallung** = služební list. **Articul** = artikuly. Glosář zakazuje „artikulový list“ a předepisuje „artikulní list“, ve vlastním textu dávky se ale „Articulsbrieff“ nevyskytuje. Upozorňuji, že ZADANI („Articulsbrieff = artikulový list“) je tu v rozporu se závazným glosářem.
- Fendrich (u jízdy) = praporečník (glosář; výchozí pravidla by u jízdy daly „korouhevník“). Fahne = korouhev. Fendlin = praporec.
- Hacken = hákovnice (podle glosáře). Kraut vnd Loht = prach a olovo.
- Richter = přísedící (glosář). Vorsprecher = řečník. Vmbfrag = hlasování (str. 149). Na str. 148, čl. 9 jde o formální otázku předsedajícího, proto tam je bez odkazu a s poznámkou.
- Mehr / mehren = hlasování / odhlasovat (zdvižením ruky).
- Zug / Züge = tažení, v souvislosti „auff Zügen vnd Wachten“ = „na pochodech a strážích“ (bez `{}`).
- Hauffen = vojsko / houf podle smyslu (bez `{}`, glosář má jen „šik“).

## Návrhy do glosáře (nefunkční tvary, které jsem z `{}` odstranil)
| tvar z tisku | navržené heslo | pozn. |
|---|---|---|
| Reutterrecht, Reutterrechten, Reutterrechtens, Reutter Rechtens | **jezdecký soud** (nové heslo, nebo tvary k „soud“) | glosář zná jen „Reutter Recht“ (pod heslem soud). V knize jde o vlastní instituci jízdy, proto doporučuji samostatné heslo „jezdecký soud“. |
| Feldtoberster, Feldtobersten, Feldtoberst | polní hejtman | v knize je to nejčastější tvar, glosář má jen Feldoberster/Feldobersten/Veldtoberster |
| Mercatanter | markytán | glosář zná Mercatanten |
| Anrittgelt | příjezdné | glosář zná Anritgelt / anrit gelt |
| Bestallungsbrieff | služební list | |
| Eydespflicht | přísaha | |
| Lohsung | heslo | glosář zná Losung (stejný problém je i na str. 096) |
| Feldthauptleut, Feldthauptleuten | polní hejtman | str. 139 |
| Wartgelt | čekací plat | v dávce se nevyskytuje, ale kniha.yaml ho uvádí a v glosáři chybí |

Návrhy nových hesel:
- `fried-nemmen` – cs „vzít (vyhlásit) mír“ – de „Fried nemmen, Frieden nemmen“ – kategorie právo/kázeň – pozn. „Kdo byl přítomen rvačce, mohl vyhlásit mír; jeho porušení se trestalo jako zločin.“ (Glosář má pod heslem „mír“ tvar „frid nemen“, takže stačí doplnit tvary.)
- `salva-guardia` – tvar „salua guardia“ doplnit k heslu **ochranný list** (glosář má Salvaguardia / Saluaguarden). V textu je uveden v závorce bez `{}`.
- `ehehafft` – cs „zákonná překážka“ – de „Ehehafft, ehehaffte Vrsachen“ – právo – pozn. „uznatelný důvod, který omlouvá nesplnění povinnosti (nemoc, služba)“.
- `vorkauff` – cs „předkupnictví“ – de „Vorkauff“ – trh/proviant.
- `abreittung` – cs „vyúčtování“ – de „Abreittung“ – žold/finance.
- `stab-brechen` – cs „zlomit hůl“ – de „Stab brechen“ – právo (tvar doplnit k heslu soudní hůl).

## Osoby a místa pro rejstřík
- Kurfiřt mohučský („vnsers lieben Neuen vnnd Churfürsten zu Meyntz Cantzley“, str. 149), arcikancléř Říše. V roce 1570 to byl Daniel Brendel z Homburku; jméno v tisku není, je jen v poznámce.
- Římský císař (Maxmilián II., mluví v 1. osobě; jméno v dávce chybí).
- Mohuč (kancelář), Svatá říše římská.

## Vady skenu
Žádné. Text navazuje, kustody i signatury (S, S ij, S iij, T, T ij, T iij, V) odpovídají a v dávce nechybí žádný list.
