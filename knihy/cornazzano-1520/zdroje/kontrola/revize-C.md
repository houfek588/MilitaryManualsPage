# Revize dávky C – Cornazzano, De re militari (1520): strany 024r–035r

Korektura podle `ZADANI_REVIZE.md` a zprávy `preklad-C.md`. Všech 23 stran porovnáno s plným skenem (sken 51–73),
sporná místa ve výřezech. Všechny strany mají `stav: zkontrolovano`, `overeno_clovekem: false`.
`over_strany.py --prisne`: 0 chyb, 6 varování (vše „fe“ = fe', fece, ve skenu ověřeno: 029r, 030v, 032v, 034v).
Kontrola odkazů do glosáře omezená na strany dávky (`over_glosar_odkazy` – celou knihu teď neprojde kvůli rozbitým YAML
jiných dávek 107v, 116v, 119r, 163r, 163v): 76 odkazů, 0 nefunkčních. Rým tercín zkontrolován skriptem v celé dávce
(023v–035v): jediná odchylka je tisková („triste“ na 029r, viz níže).

## Přehled změn po stranách

| Strana | Přepis (`de`) | Překlad / poznámky |
|---|---|---|
| 024r | „segli è“ → „seglie“ (tisk) | plynulost (Caesar, Lucullus), drobné úpravy poznámky 5 |
| 024v | „specchio“ → „spechio“ (tisk) | {imperador} u prvního vojevůdce, „vrozená zvrácenost“ místo „nevlídnost“ (disgratia innata), Hannibal „proslul v zápase s Římany“ |
| 025r | **„non ci è cibo“ → „non ci cibo“** (tisk), „a te“ → „ate“ | „Nad ni [není] lahodnějšího pokrmu“ + nová pozn. 1 o vypadlém „è“; přečíslování poznámek; „připadla osudem“ (per sorte) |
| 025v | – | paměť „je ctí válečného muže“; „svatyně slušnosti a práva“ (delubro d'equità) |
| 026r | – | Kýros: „ve svém vojsku {campo}“ (ne ležení); verš „Col tuo à sonar…“ jako přímá řeč Filipova (tuo = tvůj), pozn. 6 upravena |
| 026v | – | nadpis „Kapitola osmá.“, pozn. „V obsahu (Tabula): …“; přepsána tercína „Per tanto à far un duce…“; „statný vzhled, [pleť] rezavě osmahlá“ |
| 027r | – | {Tirone} = nováček, zkrácena pozn. 4; drobná plynulost |
| 027v | – | **„tassa“ = příspěvek na vydržování koní** (nová pozn. 2, dříve „plat“); „pro něž vojáci často zbabělí“ (inuiliscano, dříve „zpohodlní“); „tak se má naložit s obžerstvím“; přečíslování |
| 028r | – | „chce, aby se bil“ (s'attacchi, dříve „aby se přidal“) |
| 028v | „ricchezze“ → „richezze“ 3× (tisk) | {hoste}, drobná plynulost |
| 029r | – | **„sold {soldo}“ → „žold {soldo}“**, pozn. 2 přepsána (hra slov zlatý dukát × soldo, rým žádá „tristo“); {squadra} |
| 029v | – | {imperatore}; plynulost (Scaeva, „muž novější doby“) |
| 030r | – | nadpis „Kapitola devátá.“, pozn. „V obsahu (Tabula)“ bez poznámky o iniciále; {squadre}; „přední důvod“ |
| 030v | „Parma ha, lun“ → „Parma ha lun“ (tisk bez čárky) | {soldo} u „žoldnéřské služby“; „rod perugijský“; „bez zbroje volaje… vedl deset tisíc“; odkaz `[[030r|…]]`; pozn. 7 zkrácena (rastrello je v glosáři) |
| 031r | „Braccio, sforza“ → „Braccio sforza“ (tisk) | „[taková země]“ v tercíně o jižních krajích |
| 031v | „saguaglia“ → „sagualia“, „scripti“ → „scrippti“ (tisk) | nová pozn. 1 (sagualia = s'agguaglia), přečíslování; Caesar „své vojsko doplňoval“ |
| 032r | – | „Degno & puzolente…“ → „ten je – jak si zaslouží – páchnoucí a mrzkou stokou“, pozn. 5 upravena |
| 032v | – | Amasis „přemohl protiváhu [svého původu]“; Agathoklés „poučili z toho, co mají před očima“; „při zapisování válečníků“ (caualier, ne jezdců – jde o odvod vojáků); lucerna |
| 033r | – | {cerne} = odvedenci (pozn. o cerne vypuštěna – je v glosáři), {sacramento}; „byli nakoupeni otroci“ (comparati, dříve „vykoupeni“); přečíslování |
| 033v | – | nadpis „Kapitola desátá.“, pozn. „V obsahu (Tabula)“ s odkazem na 034r; **„in sbarra & in camino“ = „na kolbišti {sbarra} i na tažení“** (dříve „u závor i na pochodu“); odkaz na 025v |
| 034r | – | nová pozn. 1 k opásání mečem, přečíslování; drobná plynulost |
| 034v | „come el fu“ → „comel fu“ (tisk) | **Caesar u Farsálu „nemilosrdný jen do chvíle, než spatřil vítězství“** (tanto … quanto, dříve „tak nemilosrdný; jakmile však“); {hoste}; „Naproti tomu“ |
| 035r | – | {fatto darme}; „vyšel ven [z ležení]“; „v takovém žalu“; odkaz na 035v |

Párování (tercína = blok, osamocené verše kapitol na 026v, 030r, 033v v bloku s poslední tercínou) odpovídá tisku,
nic se nepřeskupovalo. Hranice 023v/024r a 035r/035v: celé tercíny na obou stranách, věta pokračuje (024r a 035v
začínají pokračováním souvětí, bez `pokracovani`, jak v ostatních zkontrolovaných stranách).

## Rozhodnutá sporná místa ze zprávy překladatele
1. **025r „non ci cibo“** – v `de` vráceno podle tisku, v `cs` „[není]“ v hranatých závorkách a poznámka.
2. **029r „sold“** → žold (glosář `zold`), poznámka vysvětluje dvojí význam soldo (žold / drobná mince).
3. **Squadra** (029r, 030r) – nyní s odkazem {squadra}/{squadre} na heslo oddíl.
4. **026r „Col tuo à sonar…“** – „tuo“ chápu jako přímou řeč Filipa k Alexandrovi (sken „tuo“ potvrzen).
5. **032r „Degno & puzolente“** – „jak si zaslouží“, s poznámkou.
6. **034v „tanto empio … quanto“** – opraven smysl (krutý jen do vítězství).
7. **027v „tassa“** – kondotiérský příspěvek na koně, ne obecný plat.
8. Ostatní čtení ze zprávy překladatele (prcceptor, co iragi, inostri doro, diligiante, destrutto, ordido, Corvin
   Posthumio, monte dhemo, Thessaglia, „bi bronzo“, „d militia“) ponechána podle tisku s poznámkami – ve skenu
   ověřeno.

## Dál sporná místa (k rozhodnutí člověkem)
- **024v „spechio ai buon exempi“** – tisk čte zřetelně „ai“, přepsáno „di“ (nejspíš poškozené d; „ai buon exempi“
  dává horší smysl). Navrhuji ponechat „di“, popř. přepsat „ai“ a doplnit poznámku.
- **024v „preceptor“** – tisk „prcceptor“ (poškozené e), ponecháno „preceptor“ bez poznámky.
- **025r „Sol di te in questa eta le man mi lauo“** – rčení „lavarsi le mani“ nejasné; CS doslova „myji ruce“
  s poznámkou (varianty „jen u tebe nemám co vytýkat“).
- **024r „Lintelligentia, el mio mortal consiglio“** a „Vn chel foco raccende, non ha paglia“ – ponecháno s poznámkami.
- **026v „Tydeo, el primo Aiace“** – srovnávací čtení (menší než Aiás) ponecháno; alternativa v poznámce.
- **028r „Pur che probato sia, uol che satacchi“** – přeloženo „chce, aby se bil“; možné i „aby se [k vojsku]
  přidal“ (s'attacchi = přimkne se).
- **028v „Se pur di pompe un campo andar destrutto“** – „destrutto“ nejasné (instrutto?), ponecháno s poznámkou.
- **033v „in sbarra“** – zvoleno kolbiště podle knižního glosáře; u kondotiérů může jít i o boj u závory (bariéry)
  ležení či města.
- **034r pozn. 1** (opásání mečem jako uvedení do velení) – nová poznámka, ověřit proti knize II (obřad volby
  vojevůdce).
- Apostrofy tisku („sel'mar“, „Ch'a se“, „d'accorti“, „m'aita“) překladatelé soustavně vynechávají; ponecháno
  jednotně bez apostrofů. Pokud se mají zachovávat, týká se to celé knihy.

## Návrhy do glosáře
- `buben` – doplnit tvar `tambur` (026v; odkaz teď funguje jen díky normalizaci koncovek).
- `vojevudce` – doplnit tvar `imperator` (025r, 026v „Imperator mesce“ – zatím bez odkazu).
- `odvod` – doplnit tvary `lectione`, `electione` (031r „far le lectione“, 027r „electione del tempo“).
- `zold` – zvážit tvar `tassa` jako samostatné heslo: `tassa` | příspěvek (na koně) | tassa, tasse | žold |
  „Tassa – v kondotiérských vojscích 15. stol. příspěvek na vydržování koní (píce), vyplácený vedle žoldu.“
- `rytir` – tvar `cauagliero` (027v) i `caualier` (027r, 032v) vede na „rytíř“, v těchto místech však jde o jezdce /
  válečníka; odkaz proto nedáván. Zvážit u Cornazzana heslo `jezdec` (caualier, cauagliero) s poznámkou.
- `pedant` (nepovinné) – učitel dětí (034v „pedante“), není vojenský termín, jen do poznámek.

## Osoby a místa (doplněk k preklad-C.md)
Beze změn proti seznamu v `preklad-C.md`; nově v poznámkách jen kontext k Amasidovi, Agathoklovi a obřadu opásání mečem.
