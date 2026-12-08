# Společné zadání pro agenty – Lazarus von Schwendi, Kriegs Discurs (Frankfurt 1593)

Projekt: `C:\Projects\RT\MilitaryManuals` (Windows; Python spouštěj `python -I`, v Pythonu nastav
`sys.stdout.reconfigure(encoding='utf-8')`; soubory zapisuj v UTF-8, YAML přes `nastroje/yaml_io.py`
`dump(obj, pathlib.Path(...))` – nikdy neotvírej soubor pro zápis předem). Kniha: `knihy/schwendi-1593`.
Nejdřív přečti: `PRAVIDLA_PREKLADU.md` a `knihy/schwendi-1593/kniha.yaml` (hlavně `poznamky_k_prekladu` –
struktura, závazná terminologie). Glosář: `python -I nastroje/glosar_io.py knihy/schwendi-1593` (závazný;
má přednost před kniha.yaml). Vzor hotové německé knihy se stránkami textu: `knihy/fronsberger-1564`
(např. `strany/010r.yaml`), rejstřík: `knihy/cleve-1558/strany/obsah-1.yaml`, obraz: `knihy/barret-1598/strany/erb.yaml`.

**Disk C: je skoro plný** – skeny stahuj jen do vlastní podsložky scratchpadu, v šířce nejvýš 1400 px nebo jako
výřezy, a po použití je hned maž.

## Kniha
Posmrtně vydaná rozprava císařského vojevůdce Lazara von Schwendi (1522–1583) o uspořádání válečnictví a o
válečných úřadech; vydal Hans Löwenklau (Johannes Leunclavius, 1541–1594) a věnoval Karlu staršímu ze Žerotína.
Tisk je **stránkován: strana N = sken N + 10**, id strany = trojmístné číslo (`001` = str. 1, sken 11; `165` =
sken 175). Úvod: `titul` (sken 3), `portret` (4, dřevořez), `verse` (5, latinská báseň), `venovani-1` … `-4`
(6–9). Konec: `rejstrik-1`, `rejstrik-2` (176–177), `signet` (178). Prázdné strany jsou vynechány.

Obsah (podle rejstříku, číslo = strana): Vom Krieg vnd Kriegsherrn 1 · Von bestellung der Empter vnd deß Kriegs
Regiments 19 · Deß Kriegsherrn General Leutenant oder Feldtoberster 24 · Vom Läger schlagen 30 · Vom Feldtzeichen
31 · Von der Wagenburg 31 · Von den Lägern 34 · Profiant Ordnung 35 · Von Zugordnung 37 · Troß Ordnung 39 · Von
bestellung der Wacht im Feldläger 40 · Lermen im Läger 42 · Von der Fütterung 43 · Von handlung mit dem Feind vnd
Scharmützeln vnd Schlachten 44 · Vom abziehen vorm Feind 47 · Vom Nacheilen 50 · Vom Türcken Krieg 50 · Was nach
erlangtem Sig zu thun 53 · Vom Brennfahnen 53 · Von den Belägerungen der Stätt vnd Vestungen 53 · Von ergebung der
Plätz 63 · Abziehen von einer Vestung 64 · Von den Beutten in Schlachten vnd Stürmen 64 · Von besatzung vnd
fürsehung eines Platzes gegen der belägerung 65 · Deß Feldtherrn Leutenant 75 · Von deß Feldtmarschalcks ampt 75 ·
Vom Vntermarschalck 82 · Rumormeister 83 · Oberster Zeugmeister 83 · Wagenburgmeister / Oberster Wagenmeister 88 ·
Der Oberst Profiantmeister 90 · Capitan de Iusticia oder Oberster Profoß 94 · General Reutter Oberst 95 · Der Oberst
Quartiermeister 96 · Oberster Wachtmeister vber die Reutter 96 · Oberster vber etliche Fahnen Reutter 97 ·
Rittmeister 98 · Reutter Fendrich 98 · Reutter Wachtmeister 99 · Oberster Wachtmeister vber die Knecht 99 · General
Oberster vber die Fußknecht 99 · Landsknecht Oberster 100 · Reutter vnd Knecht Profoß 102 · Hauptleut vber die
Knecht 103 · Landsknecht Fendrich 104 · Wachtmeister, Quartiermeister, Feldtwaybel / Waybeln 104 · Führer / Furier
105 · Von den Kriegsleutten in gemeyn 105 · Von den Muster Commissarien vnd den Musterungen 106 · Von der Reutter
wartgeldt 111 · Von der bezahlung deß Kriegsvolcks vnnd den Kriegs Zahlmeistern 111 · Von erhaltung deß Krancken
vnnd verwundten Kriegsvolcks im Feld, vnd anrichtung einer Spital ordnung 114 · str. 118 An den gutherzigen Leser
(Löwenklau: proč připojuje řády ze špýrského sněmu 1570) · Der Keyserlichen Maiest. vnd deß H. Reichs Reutter
bestallung 119 · Von bestellung deß Feldts vnnd deß Reutterrechten 143 · Wie das Reutterrecht zu bestellen vnd zu
besetzen 146 · Wie das Reutterrecht gehalten werde 150? · Articul auff die Teutschen Knecht 150 · Verzeichnus
etlicher sondern Puncten 162 (čísla ověř podle skenu).

Sken (BSB, nativní šířka ~1750 px):
`curl -s -A "Mozilla/5.0 (edition research)" -o <podsložka>/sNNN.jpg "https://api.digitale-sammlungen.de/iiif/image/v2/bsb10202390_00NNN/full/1200,/0/default.jpg"`
(id má 5 číslic: `bsb10202390_00011`). Výřez v nativních souřadnicích: `…/bsb10202390_00NNN/<x>,<y>,<w>,<h>/<šířka>,/0/default.jpg`.
OCR: `zdroje/ocr_bsb/0NNN.txt` (NNNN = sken; švabach, dobře použitelné, ale s typickými chybami: f/ſ/s, k/tz,
n/u, rn/m, ů/u, chybějící interpunkce „/“ a slova z okraje vmíchaná do řádku).

## Překlad (prekladatel) – stav `chybi_original` → `prelozeno`
- Originál přepiš z OCR **opraveného podle skenu** (každou stranu porovnej se skenem; čti sken, kde OCR
  nedává smysl). Dobový pravopis ponech (vnd/vnnd podle tisku, auff, Reutter, Befelch, Feldtmarschalck),
  „/“ (virgule) ponech jako v tisku, zkratky rozepiš (vñ → vnnd, ꝛc. → etc., dz → das, ē/ū → en/un), signatury,
  kustody, čísla stran a živé záhlaví vynech, iniciálu doplň do slova. Slovo rozdělené přes hranici stran patří
  celé na stranu, kde končí; věta pokračující na další stranu se nedoplňuje (odstavec končí tam, kde strana).
  Odstavce 1 : 1 podle tisku (nový odstavec = odsazení / nový řádek v tisku).
- Nadpisy: úroveň 1 = titul, adresa věnování, „Kriegs Discurs.“ (str. 1, nad ním „Herrn Lazarussen von Schwendi,
  Freyherrn zu hohen Landssperg etc.“ jako součást téhož nadpisu nebo odstavec), „An den gutherzigen Leser“,
  nadpisy řádů (Reutter bestallung …, Articul auff die Teutschen Knecht …, Verzeichnus …), „Register“; úroveň 2 =
  kapitoly rozpravy a oddíly řádů. Nevymýšlej nadpisy, které tisk nemá.
- Číslované články řádů: číslo z okraje na začátek odstavce v `de` i `cs` („46. Weiters ist …“ / „46. Dále …“).
- Překlad věrný, čtivý, dlouhá souvětí lze rozdělit; zachovej autorovu argumentaci. Terminologie podle glosáře a
  `kniha.yaml`; `{Termín z tisku}` jen u termínů, které glosář zná (ověř tvar výpisem glosáře), při prvním výskytu
  na stránce, tvar přesně podle `de`. Běžná slova do `{}` nedávej.
- Poznámky `[^n]` (jen v `cs`, text v `poznamky`): krátké a věcné – osoby (Karel V., Maxmilián II., Karel st. ze
  Žerotína 1564–1636, Leunclavius, antičtí autoři Aelianus, Polyainos, Frontinus, Vegetius, císař Lev VI. Moudrý a
  jeho Taktika v heidelberské Palatině), místa a události (Horní Uhry, turecké války, špýrský říšský sněm 1570),
  nejasné dobové pojmy, odchylky čtení. Ne výklady samozřejmostí.
- `titul`: nadpis (název) + odstavce (věnování čtenářům, impresum); tiskařský signet na titulu jen zmínit v poznámce.
- `portret`: jeden blok `obrazek` se souborem `portret-4.jpg` (už je v `obrazky/`) a českým `popis`em (Schwendi
  v polovičním obrnění s okružím, v pozadí jezdecká bitva / ležení; popiš, co je na obrázku vidět). Bez `de`/`cs`.
- `verse`: latinská báseň „In imaginem Baronis Suendii“ – v `de` latinsky (verše po řádcích v jednom odstavci,
  `|-` blok), v `cs` český prozaický nebo volně veršovaný překlad; poznámka k šifře I. L. A. A. (nejspíš Iohannes
  Leunclavius Amelburnus; ověř, nehádej jistě) a k řekám (Šelda, Máza, Mosela, Somme, Dunaj = Ister, Tisa = Tibiscus …).
- `rejstrik-1`, `rejstrik-2`: nadpis „Register vber diß Kriegsbuch.“ (jen na první) + blok `seznam`
  (de: položky v pořadí čtení – nejdřív levý sloupec, pak pravý; číslo strany ponech; cs: překlad s odkazem
  `[[NNN|str. N]]` na stranu; „ibid.“ = tamtéž → odkaz na stranu předchozí položky). Ověř čísla podle skenu.
- `signet`: blok `obrazek` se souborem `signet-178.jpg` a popisem (signet dědiců Andrease Wechela: Pegas nad
  Merkurovou holí s hady, rohy hojnosti, dvě podávající si ruce z oblaků, monogram AW) a konec rejstříku, pokud je na
  straně text (přepiš jako seznam/odstavec, „ENDE.“).
- Zpráva `zdroje/kontrola/preklad-<dávka>.md`: sporná čtení (DE + důvod), terminologická rozhodnutí, termíny,
  které glosář nezná (návrh hesla: tvar → český termín), nejisté poznámky.

## Výstup
- Edituj jen strany své dávky; po každé straně ulož. Pomocné soubory jen ve **vlastní podsložce scratchpadu**.
- Po dokončení: `python -I nastroje/over_strany.py knihy/schwendi-1593 <id …> --prisne` – 0 chyb, žádná
  „poznámka bez odkazu“; `python -I nastroje/over_glosar_odkazy.py knihy/schwendi-1593` – nefunkční odkazy ve své
  dávce oprav na známý tvar, nebo `{}` odstraň (glosář needituj).
- Do odpovědi shrnutí do 10 řádků.
