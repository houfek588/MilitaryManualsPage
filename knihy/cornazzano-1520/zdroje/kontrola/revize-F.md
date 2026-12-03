# Dávka F – korektura stran 058v–069v (Cornazzano, De re militari, Florencie 1520)

Zkontrolovány 23 strany (058v–069v, kniha třetí, konec kap. II – kap. V). Každá strana porovnána se skenem
(066v s druhým exemplářem bub_gb_4pKseZU5cbMC, sken 132), všechny `stav: zkontrolovano`, `overeno_clovekem: false`.
`over_strany.py --prisne`: 0 chyb, 16 varování (všechna jen *fe* = fece/fede a *fu* – ověřeno ve skenu, správně).
Odkazy `{…}` na mých stranách: 0 nefunkčních (kontrolováno stejnou logikou jako `over_glosar_odkazy.py`; ten celoknižně
momentálně padá na rozbitém YAML cizí strany **116v**, řádek 86 – patří jiné dávce).

## Přehled změn

| Strana | Přepis (`de`) | Překlad, termíny, poznámky |
|---|---|---|
| 058v | „A laltre tutte hor“ bez čárky (podle tisku) | spingarda → **špingarda** (glosář); {squadre} a {campo} doplněny; nadpis „Kapitola třetí.“ + pozn. „V obsahu (Tabula)“; výklad „sei cinque e quatro“ sladěn s 058r (ledek, síra, uhlí; přiřazení čísel autor neuvádí); vypuštěny pozn. o špingardě a kopí (kryje glosář) |
| 059r | – | stendardo → **korouhev** (2×); {squadre}; „věšťbou“ → věštbou; plynulost (b. 4–5); pozn. 2 zkrácena |
| 059v | „Cose dafar“ (spojeno v tisku) | korouhev; tarconi = „velké štíty“, pozn. o tarconi vypuštěna (glosář), {scudi} zdvojený odkaz odstraněn; {duci}, {tyroni}, {tromba}, {campo}, {terre}; „když se ubytuje“ → „v ležení“ |
| 060r | – | „Bubínek“ → buben {tamburino}; caualieri = **jezdci** (ne rytíři); „senza alcun mezo“ = bezprostředně (ne „bez míry“); {tromba}, {battaglie}; pozn. o Alyattovi zkrácena |
| 060v | – | Démosthenés zajat „i s loďstvem {armata}“ (glosář armata = loďstvo); oprava gramatiky („A bojuje“ → „A bojoval“), „nerozložil ležení {campo}“; „víceméně, jak to opěvuji“ |
| 061r | – | {corsier} kůň; caualier (Vegetius o vojácích) → „válečníky“, „ze sešikovaného šiku“; roh „buvolí, zdobený stříbrem“; {battaglia}, {trombe} |
| 061v | **„Triamo“ → „Tiriamo“** (tisk) | standarty moderní → korouhve; „kréťanského“ → krétského; {campo}, {fatto darme}, {tyrone}; pozn. 1 (classicum přičten bukině) |
| 062r | – | „Kapitola čtvrtá.“ + pozn. „V obsahu (Tabula)“; „Ne la prima … punica guerra“ = **v** první punské válce (ne „po“), chronologie v pozn.; plynulost b. 10 |
| 062v | – | {battaglia}; shoda „železo i kroužková zbroj … milosrdné“ |
| 063r | – | plynulost (Pyrrhos, Regulus) |
| 063v | – | {padiglione}; pozn. o počtu zajatců (Livius 1, Cornazzano 4) |
| 064r | – | věta o dětském věku („v dobytých městech šetří každý“) opravena; {hoste}; interpunkce oslovení |
| 064v | **„auiso“ → „aduiso“** (tisk) | „otrávit jedem“ → otrávit; Fabricius „varoval Pyrrha“; plynulost |
| 065r | – | „la pugna piglia“ = vyzve k boji; „ohavné věrnosti“ → „ohavný věrolomník“; {sacramento}; b. 9 („si v tom počínali jako darebáci“) |
| 065v | **„sarmo“ → „sarmò“** (akcent v tisku) | „způsobil zmatek“ → „porušil řád“; korouhev; Vezosis; {battaglia}; nová pozn. (Augustus, Suetonius 25 – „festina lente“) |
| 066r | – | „Kapitola pátá.“; pozn. k Tabule přepsána ve tvaru „V obsahu (Tabula) odpovídá kapitole sedmé …“, sladěna s 070r (5 kapitol knihy III, kap. V a VI Tabuly chybějí); „ani nulu“ → „ani to nejmenší“; {battaglia} |
| 066v | **„le mure“ → „le nure“** (tisková chyba v druhém exempláři, ověřeno výřezem; nová pozn.) | {Campo}; „i s kůží“ → „živého a celého“; poznámky přečíslovány |
| 067r | – | {campo}; věta o Statoriovi (podezření jiného muže); „už“ → „kdysi“ |
| 067v | – | {campo}, špehové → zvědové {spie} |
| 068r | – | ueletta = **hláska** (glosář); {spia}, {campo}; Julius [Caesar] |
| 068v | – | {spie}, {Exercito}; „tvářit se slepě“ → „dělat, že špatně vidíš“; „rokuj“ |
| 069r | – | „Sollicitando alla battaglia i suoi“ – podmět Caesar („když své muže pobízel k bitvě“), alternativa v pozn.; {Campo}, {battaglia}; „squadrer“ v pozn. jako squadriere |
| 069v | – | {Lhoste}, {fatto darme}, {dardo} |

Zdvojené odkazy na totéž heslo na jedné straně (campo / hoste / exercito → vojsko; battaglia / fatto darme → bitva) jsem
ponechal jen u prvního výskytu. Členění na tercíny všude sedí se skenem; rýmy navazují i přes hranice stran.
Hranice 058r/058v (nová tercína *atro – quatro*), 061v/062r (osamocený verš kap. III na 062r, `pokracovani: true`)
a 069v/070r (070r už zkontrolován dávkou G, navazuje) v pořádku.

## Sporná místa (k rozhodnutí)
1. **058v** „Fu prima inuention sei cinque e quatro“ – CS „První vynález byl [v poměru] šest, pět a čtyři“. Přiřazení
   čísel ke složkám nelze z textu určit; 6 : 5 : 4 neodpovídá žádné známé dobové receptuře. Ponecháno doslovně s poznámkou.
2. **060r** „Che senno e furia da, nel suo sonare“ – CS „dává mu místo rozumu zuřivost“; doslovně „rozum i zuřivost dává“.
3. **060r** „excita fromba … el passo in piomba“ – obrazné, výklad v pozn. nejistý.
4. **063r** „Confesso chal signore el caualiero … El mezo gli conuien desto mestiero“ – přeloženo „pán i rytíř …
   potřebují prostředky tohoto řemesla“; možné i „pán, který chce klid, potřebuje rytíře jako prostředek“.
5. **064v** „Philippo lo piatoso re di franchi“ (Champagne × Navarra, výprava za moře) – nejpravděpodobněji Filip VI.;
   ponecháno v pozn. jako nejisté.
6. **065r** „Philippo in questo, e Cesar del ribaldo / Hebber …“ a „El figliol si commise à la fortuna“ – syntax i osoba
   „syna“ nejasné; výklad v pozn. 2–3.
7. **065v** „Col bel campo Roman peggio che fesso“ – CS „pokořil ho hůř než hlupáka“; *fesso* = rozštípnutý i hlupák.
8. **066v** „Ad exempio“ – tisk „A dexempio“ (iniciála + zbytek); ponecháno „Ad exempio“. Návrh: buď sjednotit podle
   pravidla o iniciálách na „Adexempio“, nebo ponechat.
9. **067v** „Essifido“ přepsáno „E si fido“; legenda o Barbarossovi, „zarda di cima“, „el baptesmo dela testa“ – výklad nejistý.
10. **068r** „cho scritto“ – v tisku mezera „ch o“, apostrof není vidět; ponecháno „cho“.
11. **069r** „Sollicitando alla battaglia i suoi“ – zvolen podmět Caesar; alternativa „když jeho vojáci naléhali“ v pozn.;
    pramen Caesarovy lsti („Hoggi un squadrer … e diman duoi“) nedohledán.
12. **069v** „E che loccasion“ – v tisku „E`“ (= è); ponecháno „E“ jako jinde v knize (srov. 175v).

## Návrhy do glosáře (`knihy/cornazzano-1520/glosar.yaml`)
- `trubac`: tvar *trombetta* znamená u Cornazzana většinou **nástroj** (trubku), ne trubače (060r, 061v, 066v) – zvážit
  přesun *trombetta* do `trubka`, nebo nechat bez odkazu (tak jsem postupoval).
- `sik` ← *squadrone*: na 066v jde o vyslaný oddíl (Frontinus 1, 2, 5) – ponecháno bez odkazu; zvážit pozn. u hesla.
- `velitel-oddilu`: doplnit tvar *squadrer* (069r).
- `vojsko`: doplnit tvary *exercito, Exercito* do knižní výjimky není třeba (jsou v it.yaml), ale *Campo* s velkým C
  funguje – OK.
- nové: `prebehlik` – přeběhlík ← *fuggitiui, fuggitiuo* (069v; Vegetius 3, 26), kategorie vojenské právo / válečné lsti.
- nové: `kithara` / hudební nástroje nejsou vojenské – nenavrhuji.
- `stit`: tvar *tarconi* je v sloučeném glosáři – OK; pozn. „targone, tarcone = velký štít“ kryje 059v.

## Osoby a místa pro rejstřík (doplňky k preklad-F.md)
Statorius (setník, 067r v pozn.), Hasdrubal Sličný (062r), Vezosis (065v), Suetonius (065v, 066r v pozn.).
Ostatní viz zprávu `preklad-F.md`.
