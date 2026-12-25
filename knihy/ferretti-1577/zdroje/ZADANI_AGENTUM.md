# Společné zadání pro agenty – Francesco Ferretti, Della osservanza militare (Benátky 1577)

Kniha `knihy/ferretti-1577`. Nejdřív přečti `PRAVIDLA_PREKLADU.md`, `PROFIL_OBORU.md` § 2, `kniha.yaml` (`poznamky_k_prekladu`),
přehled glosáře `python -I -X utf8 nastroje/glosar_io.py knihy/ferretti-1577` a vzorové strany `strany/001.yaml` (začátek knihy a rozpravy),
`087.yaml` (souvislý text, výpočet, poznámky) a `097.yaml` (vyobrazení).
Originál je ITALSKY; pole `de` = italský text (historický název pole), `{termín}` v `cs` = italský tvar opsaný z `de`.

## Předloha
- **Závazný je sken** (čistá antikva; oba listy čtenářům, rejstřík a nadpisy kurzívou). Snímky jsou připravené, nic nestahuj: `<SCR>/s/<id>.jpg` celá strana
  v plném rozlišení, `<SCR>/p/<id>_1.jpg`, `_2`, `_3` tři překrývající se pruhy pro čtení. `<SCR>` je v zadání dávky.
  (Bez nich: adresa `sken.url_obrazek` v `kniha.yaml`, číslo snímku je v poli `sken` strany; stahuj `curl -s -o`.)
- `<SCR>/o/<id>.txt` je OCR knihovny s převedeným ſ → s (surové je v `zdroje/ocr_bsb/NNNN.txt`, NNNN = `sken`). Text je použitelný jako koncept, ale chybuje: ſ/f (*fua* = sua, *effere* = essere,
  *fi* × *si*, *fino* × *sino*), u/n, c/e, slitá nebo rozdělená slova, ztracené vlnovky (*nō, cōe, quāto*), číslice. Přečti proti skenu každé slovo, **každé číslo ze skenu**.
- Pole `id`, `list`, `strana`, `sken` neměň. Strana N = sken N + 38 (1–57), N + 44 (59–126).

## Přepis `de`
- Pravopis tisku: u/v podle tisku (*vno, vede* i *uede, uolta; auuertenza*), h (*huomo, hauere*), „&“ i „Et“, přízvuky podle tisku (*à, ò, mà, fà, nè*), velká písmena podle tisku (*Soldato, Guerra, Vfficiali*).
  `ſ` → s, ligatury a dvojice ſſ, ſs, sſ → ss. Vlnovky a zkratky rozepiš: *nō* → non, *cōe* → come, *q̃lla* → quella, *ꝑ* → per, *S.* nech.
- Slova na konci řádku se v tisku často dělí **bez rozdělovníku** („quan | to“): spoj je. Chybějící mezery po čárkách a mezi slitými slovy doplň, mezeru před čárkou, středníkem a tečkou vynech.
- Tiskové chyby nech a vysvětli poznámkou, jen když matou. Malé písmeno po tečce nech.
- Vynech živé záhlaví (*Dell'osseruanza Militare / Libro Primo.*, na některých stranách druhé knihy chybně *Libro Primo*), číslo strany, signaturu (*A ij*) a kustodu, průsvit textu z druhé strany a rukopisné přípisky.
  Slovo dělené přes hranici stran patří celé na stranu, **kde končí**: s. 1 končí „è bene, che si“ a s. 2 začíná „risolua à far“; s. 87 končí „il numero de“ a s. 88 začíná „Soldati che entrano“.
  Pokračující odstavec má `pokracovani: true`.
- **Odstavce podle tisku** (odsazení prvního řádku, iniciála). Ferretti píše každou rozpravu jako jediný odstavec přes mnoho stran: strana má zpravidla jeden blok. Vlastní dělení nedělej.
  Zužující se konec kapitoly (sazba do klínu) je pořád týž odstavec.

## Struktura
- **Úroveň 1:** titul, obě věnování, oba listy čtenářům, obsah, rejstřík (jen na `rejstrik-1`), začátky obou knih, závěr (s. 106). Podtitul knihy je samostatný odstavec.
- **Úroveň 2:** „Ragionamento“ = **rozprava**, „Opinione“ = **úvaha**; `cs` s číslem vpředu:

| Strana | Český nadpis |
|---|---|
| 1 | Rozprava první. O mravech prostého vojáka |
| 9 | Rozprava druhá. O úřadu desátníka |
| 12 | Rozprava třetí. O úřadu šikovatele kompanie |
| 16 | Rozprava čtvrtá. O úřadu praporečníka |
| 20 | Rozprava pátá. O úřadu poručíka kompanie |
| 23 | Rozprava šestá. O úřadu kapitána kompanie |
| 30 | Rozprava sedmá. O úřadu plukovníka |
| 35 | Rozprava osmá. O úřadu generálního mistra ležení |
| 40 | Rozprava devátá. O úřadu generálního kapitána dělostřelectva |
| 45 | Rozprava desátá. O úřadu generálního kapitána |
| 59 | Úvaha první. Že voják cti je víc zavázán službě svému kapitánovi a straně, které se dřív zavázal, než jakémukoli vlastnímu zájmu nebo prospěchu |
| 61 | Úvaha druhá. Kolik a jaké obezřetnosti má mít vynikající voják, aby dobře prozkoumal průlom, povahu místa a řád a způsoby nepřátel |
| 65 | Úvaha třetí. Jak se má vést šarvátka a kdy se jí vyhnout |
| 70 | Úvaha čtvrtá. Jaká je po opatření peněz na válku největší obtíž, která v této převelmi důležité věci potkává generálního kapitána |
| 72 | Úvaha pátá. O mnoha věcech, které náležejí generálovu lance spezzate |
| 76 | Úvaha šestá. O mnoha ohledech, které má mít vynikající voják, aby mohl svému pánu podat úplnou zprávu o městech, místech a hradech na území celého státu |
| 78 | Úvaha sedmá. O obecných věcech vojenského stavitelství, které má znát vynikající voják |
| 84 | Úvaha osmá. O převelikých povinnostech, které náležejí generálnímu šikovateli |
| 96 | Úvaha devátá. O podobě čtyř šiků, které má válečný lid hlavně stavět |
| 104 | Úvaha desátá. Krátké pojednání o řádu jízdy |

  Nadpis přesně podle italského znění na straně zkontroluj; má-li tabulka chybu ve významu, oprav ho a napiš to do zprávy.
- **Úroveň 3:** nadpis obrazce na s. 57; písmena v rejstříku.
- **Obsah** (`obsah-1`, `obsah-2`): tabulka [název, strana], v `cs` strana jako odkaz `[[001|1]]`; české názvy = názvy z tabulky výše (bez čísla rozpravy, není-li v tisku).
- **Rejstřík** (`rejstrik-1…23`): každé písmeno nadpis úrovně 3 a blok `seznam`, jedna položka tisku = jedna položka seznamu, **pořadí tisku**; odsazený řádek patří k předchozí položce. `de`: „Alfiere dell'Insegna, & sue auuertenze. 16“,
  `cs`: „Praporečník {Alfiere} a jeho povinnosti, [[016|16]]“. „alla medema“ = „tamtéž“ s odkazem na touž stranu: `[[016|tamtéž]]`. Podmětem mnoha hesel je předchozí heslo („Deue…“ = praporečník má…): v češtině jasně, případně podmět v `[…]`.
  Číslo strany nech podle tisku, odkaz veď tam, kde věc opravdu stojí; liší-li se, připoj krátkou poznámku. Znění hesla překládej podle už přeloženého textu odkazované strany (stejné termíny).
  „nella prima lettera a Lettori“ = `[[ctenari-1|v prvním listu čtenářům]]` (první list = ctenari-1…4, druhý = ctenari2-1…3; odkaz na stranu, kde to je).
- **Vyobrazení** (57, 97, 99, 101, 103): blok `obrazek`, `soubor: obrazec-<id>.jpg`; výřezy už v `obrazky/` jsou. `popis`: co kresba ukazuje, kde je čelo, opis a překlad **všech** nápisů. Popis musí odpovídat kresbě, ne jen textu. Iniciály, vlysy a signet nevyřezávej.

## Terminologie této knihy
- **battaglia, squadrone = šik; giornata = bitva; ordinanza = pochodový šik** (kde *ordinanza* znamená jen „řád, sešikování“, přelož podle smyslu bez `{}`). *forma di battaglia* = tvar šiku. *mettere in battaglia* = postavit do šiku. *raddoppiare le file* = zdvojit řady.
  *fila* = řada; *testa, fronte* = čelo; *coda, schiene* = týl; *fianco* = bok; *manica* = rukáv, *ala* = křídlo, *corno* = křídlo; *archibugieri sbandati* = volní arkebuzíři; *vanguardia / retroguardia* = předvoj / zadní voj;
  *manipoli, tagliate* = manipuly, oddíly; *quadrata d'huomini / di terreno* = čtvercový co do mužstva / co do plochy; *in forma di Luna* = v podobě půlměsíce; *Croce soda* = plný kříž.
- **Hodnosti:** *Soldato priuato* = prostý voják; *Capo di Squadra, Caporale* = desátník; *squadra* = družstvo; *Sargente (della Compagnia)* = šikovatel; *Alfiere* = praporečník; *Luogotenente* = poručík; *Capitano* = kapitán; *Colonello* = plukovník;
  *Sargente Maggiore* (plukovníka) = **nejvyšší šikovatel**; *Sargente (Maggior) Generale* (celého vojska) = **generální šikovatel**; *Mastro di Campo (Generale)* = (generální) mistr ležení; *Capitan Generale* = generální kapitán; *Luogotenente Generale* = generální poručík;
  *Furiere* = furýr, *Cancelliere* = písař, *Tamburo generale* = generální bubeník (*tamburo* = bubeník bez `{}`, buben s ním); *Lanza spezzata / Lanze spezzate* = lance spezzate (nesklonné, mužský význam: „vojáci lance spezzate“); *Commissario* = komisař; *Vfficiale* = důstojník.
- *insegna* = prapor (i oddíl pod praporem); *bandiera* = prapor; *banda* = oddíl, ale na s. 6 polní znamení (šerpa); *compagnia* = kompanie; *corsaletto* = půlzbroj (i muž v ní); *picche armate / secche* = pikenýři ve zbroji / beze zbroje; *arme d'hasta* = dřevcové zbraně; *allabarda* = halapartna; *archibugio* = arkebuza; *morione* = morion.
- *fattione* = akce, střetnutí, služba nebo úkol podle souvislosti; *guardia, corpo di guardia* = stráž, strážnice; *sentinella* = hlídka; *ronda, sopraguardia* = obchůzka; *nome* = heslo; *alloggiamento, campo* = ležení (jednotlivce nebo kompanie: ubytování, bez `{}`); *imboscata* = léčka; *scaramuccia* = šarvátka; *batteria* = ostřelování, místo jí proražené = průlom.
- *Principe, Prencipe* = panovník (u osoby kníže); *Signore* = pán; *Cauallier(e)* = rytíř, *Religione di San Stefano* = řád svatého Štěpána, *Religione di Malta* = maltézský řád; *honore* = čest; *virtù, valore* = zdatnost, ctnost, statečnost podle smyslu; *disciplina militare* = vojenská kázeň (jako obor též „vojenské umění“); *osseruanza* = zachovávání, zásada; dílo samo = *Vojenské zásady*.
  *segnalato* = vynikající; *professione* = povolání; *auuertenza* = obezřetnost, upozornění, ohled, povinnost podle smyslu; *ragioneuolmente* = řádně, rozumně.
- **Pevnosti:** *belluardo, baluardo* = bašta, *cortina* = kurtina, *caualliere* = kavalír, *parapetto* = předprseň, *terrapieno* = zemní násep, *fosso* = příkop, *trincera* = zákop, *mina / contramina* = mina / protimina, *guastatori* = zákopníci.
- Osoby v zavedené podobě (Karel V., Papež Pavel III./IV.), Italové italsky (Ottavio Farnese, Chiappino Vitelli, Aurelio Fregoso). Poznámkou krátce ztotožni osobu nebo událost, jen když si jsi jistý; jinak „patrně“, nebo nic.

## Souvislosti s jinými knihami edice
- **Styward 1581** (`knihy/styward-1581`) Ferrettiho mnohde doslova překládá (nejvyšší šikovatel s. 19–28, zvlášť 24, šiky s. 113–115, `tab-03`, `tab-04`, `tab-08`), **Garrard 1591** (s. 194) to výslovně říká. Anglický text pomůže rozhodnout nejasné místo; odchylky (jiné počty mužů) uveď poznámkou.
  Odkaz do jiné knihy piš slovy: „Srov. Styward 1581, str. 113“ (`[[…]]` funguje jen uvnitř této knihy).
- Výpočty šiků na s. 87–88 bere Ferretti z Tartaglii (`knihy/tartaglia-1554/strany/046r–046v`).

## Překlad
- Věrný a přirozený, plynulost „středně“. Ferrettiho souvětí jsou velmi dlouhá, spojená středníky, vztažnými zájmeny (*laquale, liquali, ilche*) a gerundii: rozděl je do českých vět, logiku (příčina, podmínka, protiklad) zachovej. Podmět („deue…“) je většinou úředník, o němž rozprava je; u nejasného místa ho doplň do `[…]`.
- Autor mluví o sobě v množném čísle (*noi*), místy v jednotném; zachovej. Věnování zdvořile: „Vaše Výsost“, „Nejjasnější“.
- **Výpočty znovu spočítej.** Chybu tisku v `de` i `cs` nech a krátce vysvětli poznámkou; správný výpočet nekomentuj.
- Latina (`verse`, citáty): v `cs` překlad, originál v `de`.
- `{termín}` jen u hesel glosáře, při prvním výskytu na straně, tvar přesně podle `de`. Vlastní jména do `{}` nedávej. Chybějící tvar nebo heslo navrhni ve zprávě; glosář needituj.
- Poznámky stručné a jen kde pomohou. Fakt si nevymýšlej; nejisté označ „snad“ nebo „patrně“ a uveď ve zprávě. Poznámky a popisy s „: “ piš jako blok `|-`. Odkaz uvnitř knihy: `[[053|strana 53]]`.

## Výstup
- Překladatel nastaví `stav: prelozeno`, revizor `zkontrolovano`; `overeno_clovekem` zůstává `false`. Ukládej stranu po straně, cizí strany jen čti, necommituj, další agenty nespouštěj.
- Na konci `python -I -X utf8 nastroje/over_strany.py knihy/ferretti-1577 <id …> --prisne` (0 chyb) a `python -I -X utf8 nastroje/over_glosar_odkazy.py knihy/ferretti-1577` (ve tvé dávce jen tvary, které navrhuješ doplnit).
- Zpráva `zdroje/kontrola/<preklad|revize>-<dávka>.md`: nejistá čtení, sporná místa (IT + CS + důvod), chyby tisku a výpočtů, nejistá fakta, návrhy hesel a tvarů.

| Dávka | Strany | Obsah |
|---|---|---|
| A | titul, verse, venovani-1–4, ctenari-1–4, obsah-1–2, ctenari2-1–3, venovani2-1–3 | úvodní texty obou knih |
| B | 002–015 (001 hotová) | voják, desátník, šikovatel |
| C | 016–029 | praporečník, poručík, kapitán |
| D | 030–039 | plukovník, mistr ležení |
| E | 040–044 | dělostřelectvo |
| F | 045–057 | generální kapitán, most |
| G | 059–077 | úvahy I–VI |
| I | 078–083 | vojenské stavitelství |
| J | 084–086, 088–096, 098–105 (087, 097 hotové) | generální šikovatel, šiky, jízda |
| L | 106–126 | závěr: chvála vojenského povolání |
| R1, R2, R3 | rejstrik-1–8, 9–16, 17–23 | rejstřík (až po ostatních dávkách) |
