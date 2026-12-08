# Překlad – dávka T6 (str. 094–113, skeny 104–123)

Všech 20 stran má `stav: prelozeno`, `overeno_clovekem: false`. Originál je přepsán z OCR BSB a každá strana
je porovnaná se skenem. `over_strany.py --prisne` hlásí 0 chyb a 0 varování, `over_glosar_odkazy.py` 0 nefunkčních odkazů.

## Obsah
- **094** – konec kapitoly o proviantmistrovi (pytle s moukou pro knechty, bogač, podpopelné placky, vařené obilí). Kapitola
  *Capitan de Justicia oder Oberster Profos*: dohled mimo pravomoc plukovních profousů, zadržování, vracení loupeže.
- **095** – kapitán justice (příjem proviantu, polní a proviantní řád, čistota ležení, řezníci, trén na pochodu, vlastní
  korouhev, markytáni). Začíná kapitola *General Reuteroberst*.
- **096** – generální plukovník jízdy. *Der oberst Quartiermeister* (vyměřování ležení, kvartýry, vozová hradba). Začíná
  *Oberster Wachtmeister vber die Reuter*.
- **097** – nejvyšší vachmistr jízdy (stráže, směny, hlídky, žádný oheň). *Oberster vber etliche Fahnen Reuter*.
- **098** – konec plukovníka jízdy. *Rittmeister* (vedení korouhve, junkři a jezdecký soud, šik, srážka). Začíná *Reuter Fendrich*.
- **099** – korouhevník. *Reuter Wachtmeister* (střídání stráží 8–4–12–8). *Oberster Wachtmeister vber die Knecht*. Začíná
  *General Oberster vber die Fueßknecht*.
- **100** – nejvyšší plukovník nad pěchotou. *Landsknecht Oberster* (výběr hejtmanů a mužstva, pravomoci plukovníka, desátý
  peník z kořisti, průvodní listy).
- **101** – plukovník lancknechtů (ztracený houf, výcvik střelců a pikenýrů, přehlídky, zbraně, pláště, péče o nemocné).
- **102** – špitálmistr a špitální řád, srážka na špitál. *Reutter vnd Knecht Profoß* (ceny, míry a váhy, poplatky).
- **103** – konec profousa. *Hauptleut vber die Knecht* (běžné, zálohy pro rekruty, verbování, kázeň).
- **104** – *Landsknecht Fendrich*, *Wachtmeister*, *Quartiermeister*, začíná *Feldtwebel / Weblen*.
- **105** – šikovatelé a obecní šikovatelé (měsíční volba obcí), *Führer / Furierer*, *Von den Kriegsleuten in gemein*.
- **106** – mravy válečného lidu (šetrnost k nevinným, bohabojnost). Začíná *Von den Muster Commissarien vnd den Musterungen*.
- **107–110** – přehlídky: komisaři, instrukce, revers, zákaz půjčování lidí a koní, pláště, zemřelí knechti (Karel V. a
  Filip II.), tajné vyšetřování komisařů, zálohy při opožděném placení.
- **111** – kapitola *Von der Reuter Wartgelt*. Začíná *Von der Bezahlung des Kriegsvolcks vnd den Kriegszahlmeistern*.
- **112–113** – platebníci (žádná finta se směnou a mincí), zálohy, dodávky sukna a zboží, komis, zbraně ze zbrojnice,
  zálohy podle přítomných osob (zvyk Turků a Španělů), pevné částky pro velitele.

## Sporná čtení a rozhodnutí
- **094 a 093 (hranice stran)**: kustoda „Knech-|ten“. Celé slovo „Knechten“ jsem dal na stranu 094. **Strana 093
  (zatím `chybi_original`) proto musí končit „… den“, bez „Knech-“.**
- **094** „Brey / oder Bogatz bey den Türcken / Vngern / vnd Bulgarn genant / vnd äscher Kuchen“: přeloženo jako „kaši,
  neboli – jak tomu říkají Turci, Uhři a Bulhaři – bogač, a podpopelné placky“. Pogača je ve skutečnosti spíš placka než
  kaše, tisk ji ale gramaticky váže ke slovu „Brey“. Vysvětluje to poznámka.
- **094** „Da sein sondere vnd ordentliche Justicia nicht vorhanden“: „sein“ jsem chápal jako přivlastňovací zájmeno
  („jeho zvláštní a řádná justice“). Může jít i o sloveso (= sind).
- **099** „im Sommer von achten biß auff vier … biß auff zwelffen … von zwelffen biß auff acht“: v poznámce vykládám jako tři
  osmihodinové směny (označeno „patrně“).
- **104 a 105** „Feldtwebel / Weblen“: podle str. 105 („Der gemeine Mann endert vnd setzt die Webel Monatlich“) jde o dvě
  hodnosti. Feldwebel ustanovuje plukovník, Webel si volí obec. Nadpis proto zní „Šikovatelé {Feldtwebel}, obecní
  šikovatelé“ a na str. 105 je text „[obecní] šikovatele“ s poznámkou.
- **105** „Auff den Scharmützen“: tisk tak opravdu má (ne Scharmützeln), proto jsem tvar ponechal.
- **108** „Staatgelt“: přeloženo „štábní peníze“. Poznámka uvádí výklad „patrně peníze na stát velitele“.
  „Abzug“ = odchodné (podle glosáře).
- **108** „mehren vnd schweren“: přeloženo „odhlasovali a přísahali“ (mehren = hlasovat zdvižením rukou), s poznámkou.
- **109** „Haken / Büxen / vnd Fläschen“: OCR čte „Büren“. Výřez skenu ukazuje „Bůxen/Büxen“ (= Büchsen). V `de` je „Büxen“,
  v překladu „ručnice“.
- **110** „soll er dahin mit allem möglichem ernst vnnd fleiß handlen“: v tisku není jasné, k čemu se „dahin“ vztahuje.
  Přeložil jsem neurčitě: „má o to usilovat …“.
- **113**: první řádek „Doch muß man …“ začíná bez odsazení, takže jsem ho bral jako pokračování odstavce ze str. 112
  (`pokracovani: true`).
- **113** „auff ein genahmts für jhr Person vnd staht“: přeloženo „pevnou částku za jejich osobu a jejich stát“, s poznámkou.
- **„Feldtherr“**: obecný glosář ho vede pod heslem „válečný pán“. `kniha.yaml` ale určuje Feldherr = vojevůdce a
  v Schwendim je vojevůdce zřetelně odlišený od válečného pána („des Feldt oder Kriegsherrn“, str. 110). Překládám proto
  „vojevůdce“ bez `{}`, aby odkaz nevedl na „válečného pána“. Vysvětlující poznámka je na str. 094.
- **„General Oberster vber die Fußknecht“** (str. 099) překládám podle `kniha.yaml` jako „nejvyšší plukovník nad pěchotou“
  bez `{}`. Glosář tvar „General Oberster“ vede jako nejvyššího polního hejtmana. Poznámka je na str. 099.
- **„Hauff“ ve smyslu vojsko** (str. 095, 096, 099) překládám „vojsko“ bez `{}`, protože glosář má Hauff = šik.
- **„Knecht“ ve smyslu jízdní pacholek** (str. 098, 108, 109) překládám „pacholek“ bez `{}`.

## Místa ověřená ve skenu
Všechny strany jsem četl ze skenu (1200 px). Výřezem jsem ověřil „Büxen“ (sken 119). Opravy oproti OCR jsou mimo jiné:
„Bogatz“, „Feldtherrn“ (OCR Feldtherm/Feldtherz), „Paßporten“ (OCR Papporten), „zieglen“, „gereycht“, „durchbrechen“
(OCR durchbrochen), „Ordnung schwencken“ (OCR Ordmung), „Lohsung“, „Item“ (sken 123 „Jtē“), „vermitten“, „gestatten“,
„angeloben“. Iniciály jsou doplněné (SEin, ETwan, ER, WAnn, BEwirbt, DEr, JEdes, MAn, DA, DJe, SAgt, NImpt).
Vady skenu ani tisku v dávce nejsou, text na hranicích stran navazuje.

## Návrhy do glosáře (knihy/schwendi-1593/glosar.yaml nebo obecný)
| id | cs | de (tvary) | kategorie | pozn |
|---|---|---|---|---|
| vojevudce | vojevůdce | Feldtherr, Feldtherrn, Feldherr, Feldherrn | úřady | Výjimka pro Schwendiho: velitel polního vojska (generálporučík / polní hejtman), odlišný od Kriegsherr. V obecném glosáři je Feldherr = válečný pán. |
| kapitan-justice | kapitán justice | Capitan de Justicia, Capitan von der Justicia | úřady | Doplnit tvary k existujícímu heslu (zatím jen „Capitan der Justitien“). |
| justice | justice (spravedlnost) | Justicia | právo | Doplnit tvar. |
| polni-hejtman | polní hejtman | Feldtobersten, Feldtoberster | úřady | Doplnit tvary s „dt“ (str. 075 a 095 je mají, ale nejsou propojené). |
| markytan | markytán | Mercatanter, Mercatantern | trén | Doplnit tvar. |
| heslo | heslo | Lohsung | stráž | Doplnit tvar. |
| cekaci-plat | čekací plat | Wartgelt, Wartgeldt, wartgeldt, Warthzeit (čekací doba) | žold | Záloha jezdcům za pohotovost (kniha.yaml ji uvádí, glosář heslo nemá; rejstrik-1 má nefunkční odkaz {wartgeldt}). |
| bezne | běžné | Lauffgelt, Laufgeld | žold | Peníze nově naverbovaným na cestu na přehlídkové místo. |
| odchodne | odchodné | Abzug | žold | Tvar s velkým písmenem (existuje „abzug“, ověřit normalizaci). |
| prijezdne | příjezdné | Anrittgelt | žold | Doplnit tvar. |
| nejvyssi-plukovnik-pechoty | nejvyšší plukovník nad pěchotou | General Oberster vber die Fußknecht / Fueßknecht / das Fußvolck | úřady | Výjimka pro Schwendiho (ne nejvyšší polní hejtman). |
| generalni-plukovnik-jizdy | generální plukovník jízdy | General Reuteroberst, General Reutter Obersten, General Obersten vber die Reuter | úřady | |
| podvachmistr | podvachmistr | Vnterwachtmeister, Vnterwachtmeistern | stráž | Glosář má Vnder-Wachtmeister = podmajor, ale u Schwendiho jde o podřízené vachmistry. |
| obecni-sikovatel | obecní šikovatel | Webel, Weblen | úřady | Doplnit tvary (u Schwendiho jsou to volení šikovatelé). |
| artikulni-list | artikulní list | Articulbrieff, Articulbrieffs | právo | Doplnit tvar (tisk píše „Articul“). |
| prisaha | přísaha | Eydspflicht | právo | Doplnit tvar. |
| revers | revers / protirevers | Gegenreuerß | právo | |
| dvojzoldner | dvojžoldnéř | Doppelsoldner | pěchota | Funguje už teď, jen pro úplnost. |
| platebni-urad | platební úřad | Zahlampt | správa | |
| platebnik | platebník | Kriegszahlmeister, Kriegszahlmeistern | správa | Doplnit tvar. |
| prehlidkovy-komisar | přehlídkový komisař | Muster Commissarien, Muster Commissarius | správa | |
| sikovatel | šikovatel | Feldtwebel | úřady | Odkaz funguje, ale tvar v seznamu chybí. |
| kun | kůň | Wagenpferd, Reitpferd, Artillereypferd | | Doplnit tvary. |
| velitele | velitelé | Befelchsman | úřady | Doplnit tvar. |
| hakovnice | hákovnice | Haken | zbraně | Doplnit tvar (glosář má Hacken). |
| sarvatka | šarvátka | Scharmützen | boj | Tvar tisku. |
| spitalmistr | špitálmistr | Spittalmeister | zdravotnictví | Nové heslo. |

## Osoby a místa pro rejstřík
- Karel V. („Keyser Carln“, str. 109); Filip II. Španělský („König von Spanien“, str. 109).
- Turci, Uhři, Bulhaři (str. 094); Turci a Španělé (str. 113); „Teutsch ehr“ a lancknechti (str. 100).

## Nejisté poznámky
- 094 n. 1 (pogača), 099 n. 1 (výklad směn), 102 n. 2 („Gerechtigkeit“ jako Eisengeld), 108 n. 2 (Staatgelt) a
  113 n. 2 (staht) jsou výklady, ne doložená fakta.
