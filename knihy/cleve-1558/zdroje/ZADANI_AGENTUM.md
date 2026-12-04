# Společné zadání pro agenty – Filip Klevský, Instruction de toutes manieres de guerroyer (Paříž 1558)

Projekt: `C:\Projects\RT\MilitaryManuals` (Windows; Python spouštěj `python -I`, v Pythonu nastav
`sys.stdout.reconfigure(encoding='utf-8')`; soubory zapisuj v UTF-8). Kniha: `knihy/cleve-1558`.
Nejdřív přečti: `PRAVIDLA_PREKLADU.md`, `knihy/cleve-1558/kniha.yaml` (hlavně `poznamky_k_prekladu` – zdroj,
struktura, terminologie) a přehled glosáře `python -I nastroje/glosar_io.py knihy/cleve-1558`.

## ORIGINÁL JE FRANCOUZSKY
Pole **`de` obsahuje francouzský text** (název pole je historický, znamená „originál“), `{Termín}` v `cs` je
francouzský tvar z tisku. Německá pravidla OCR (§ 2) a německá výchozí terminologie (§ 3) neplatí – platí
terminologie z `kniha.yaml`. Vzorem francouzské knihy je `knihy/dubellay-1553` (smíš se podívat, jak tam vypadají
strany a jak se překládají hodnosti).

**Paralelní německý text:** Solms (`knihy/solms-1559`, Devátá kniha „Burgundský válečný řád“, strany
`9-002r` až `9-030v`) je německý překlad TÉŽE knihy (od oslovení „Nejmilostivější pane, já, Filip, vévoda klévský …“).
Použij ho k porozumění nejasným místům a k terminologii (hodnosti, úřady), ale překládej z francouzštiny – německá
verze místy krátí a mění. Rozdíly, které stojí za zmínku, dej stručně do poznámky („Německý překlad u Solmse
9-005r má …“) – prostým textem, odkazy `[[…]]` fungují jen v rámci jedné knihy.

## Strany a sken
- Strany jsou kostry (`stav: chybi_original`, `bloky: []`). Pole `id`, `list`, `strana`, `sken` neměň.
  Úvod: `titul` (sken 0), `privilegium` (1), `obsah-1` … `obsah-6` (2–7); text: id = strana tisku `001` … `151`
  (strana N = sken N + 7). Tisk chybně čísluje strany 148 a 149 jako 147 a 148 – id jdou správně po sobě.
- **Sken je hlavní zdroj.** Nejjednodušší: PDF `raw/bub_gb_qjs8AAAAcAAJ.pdf` nástrojem Read s `pages` = sken + 1
  (strana tisku N = PDF strana N + 8). Na detail (drobná kurziva, akcenty, zkratky) stáhni výřez z IIIF:
  `curl -sL -o <tvoje-podsložka-scratchpadu>/sNNN.jpg "https://iiif.archive.org/iiif/bub_gb_qjs8AAAAcAAJ%24<sken>/full/1200,/0/default.jpg"`
  (výřez: `…%24<sken>/<x>,<y>,<w>,<h>/<šířka>,/0/default.jpg`) a otevři ho Readem.
- OCR `knihy/cleve-1558/zdroje/ocr_ia/NNNN.txt` (NNNN = sken na 4 číslice) je špatné (kurziva: ſ → f, ß, u/n,
  &/0-, slitá slova) – jen k orientaci, **text přepisuj ze skenu**.
- Přepis: pravopis tisku (u/v, i/j podle tisku: ueult, iusques, aduertir; faict, ledict, &), apostrofy a akcenty
  podle tisku (é, à, ès), zkratky rozepiš (q̃ → que, cõ → con, ẽ → en, õ → on, ã → an; „gẽts“ → gents), ſ → s,
  ß → ss. Vynech živé záhlaví (TRAICTÉ / DE LA GVERRE), číslo strany, signatury (A ij, K iij) a kustody.
  Slovo rozdělené přes hranici stran patří celé na stranu, kde končí. Iniciálu doplň do slova
  („M“ + „ON tresredoubté“ → „MON tresredoubté“, v `de` normálním písmem „Mon tresredoubté Seigneur“).

## Bloky
- Odstavce 1 : 1 podle tisku (`odstavec`; nový odstavec v tisku = předsazený první řádek a mezera), odstavec přes
  hranici stran: na další straně `pokracovani: true`.
- Nadpisy (tisk jich má málo – nevymýšlej další): úroveň 1 = titulní list, privilegium (pokud nemá nadpis, první
  blok `nadpis` „[Privilége]“ / „[Privilegium]“ v hranatých závorkách), „La table des matieres principales …“
  (obsah-1), „Ce qui est traicté en la seconde partie …“ (obsah-6), „Le traicté du mestier de la guerre …“ (str. 1),
  „La seconde partie du traicté …“ (str. 125); úroveň 3 = jen skutečné drobné nadpisy v tisku, pokud nějaké jsou.
- Obsah (sken 2–7): položky jako `seznam` (de a cs stejný počet položek; čísla stran ponech v textu položky, jak
  jsou v tisku, např. „… pag. 12“ → „… [[012|str. 12]]“ – odkaz na stranu edice `[[id|text]]`, id na 3 číslice).
- Titulní list: řádky titulu sluč do nadpisu (úroveň 1) a odstavců (autor, místo, tiskař, privilegium); tiskařský
  znak / ozdobu popiš v poznámce, obrázky se nevyřezávají.
- Errata na str. 151 jako `seznam` (cs přeložit), tiráž jako `odstavec`.

## Překlad
- Věrný, čtivý (plynulost „středně“ – rozděl přetížená souvětí). Oslovení: „Mon tresredoubté Seigneur“ =
  „**můj nejmilostivější pane**“, „Monseigneur“ = „**můj pane**“. Zachovej autorovu 1. osobu („i'ay veu“ = viděl
  jsem) a vykání adresátovi („vous debuez“ = máte, musíte). Vynechaný podmět nebo nutné doplnění do [hranatých závorek].
- Terminologie podle `kniha.yaml` a glosáře; `{Termín z tisku}` **jen u termínů glosáře** (hodnosti, úřady,
  útvary, zbraně, zbroj, opevnění, ležení, lodě), při prvním výskytu na stránce, tvar přesně podle `de` – NE
  u obecných slov. Kde glosář chybí, zvol překlad, drž ho v celé dávce a navrhni heslo do zprávy (glosář
  needituj).
- **Závazné sjednocení:**
  - Connestable = konetábl `{Connestable}`; Mareschal de l'host = maršál vojska; Mareschal des logis = maršál
    ubytování; Preuost des mareschaulx = profous maršálů (samotné preuost = profous); Maistre de l'artillerie =
    zbrojmistr; Lieutenant / Lieutenant general (zástupce panovníka) = místodržitel; capitaine = hejtman;
    gens d'armes / hommes d'armes / gendarmes = kyrysníci; archers = lučištníci; pietons / gens de pied = pěší
    (pěšáci); l'host = vojsko; camp = ležení; logis = ubytování (kvartýr podle smyslu); guet = stráž;
    escoutes / acouttes = naslouchací hlídky; bataille = hlavní voj (část vojska) / bitva (střetnutí) podle smyslu;
    assault = útok (šturm jen u útoku na hradby, sjednoceně „útok“); bresche = průlom; boulleuert = bašta.
  - Moře: Amiral = admirál, Vis-Amiral = viceadmirál, nef / nauire = loď, gallée = galéra, hune = koš,
    mast = stěžeň, chasteau deuant / derriere = přední / zadní kastel, maistre de nauire = lodní mistr.
  - Panovníci: l'Empereur vostre grand pere = „císař, váš děd“ (Maxmilián I.); Philippe le Bon = Filip Dobrý;
    adresát je Karel Habsburský (budoucí Karel V.) – v poznámce jen jednou na str. 1.
- Čísla: římské číslice tisku v `cs` arabsky; míry: pas = krok, pied = stopa, toise = sáh, lieue = míle.
- **Poznámky**: osoby (Filip Klevský, Maxmilián I., Filip Dobrý, Isabela Portugalská …), místa, války (burgundské
  války, italské války, nizozemské povstání 1488–1492, Janov, Mytiléna 1501), dobové reálie (ordonanční roty,
  „l'Arbre des batailles“ Honoré Boveta), nejasná místa; tiskové chyby v `de` ponech a vysvětli. Stručně,
  neopakuj glosář.
- Poznámky obsahující „: “ piš v YAML v uvozovkách nebo jako blok `|-`.
- Překladatel nastaví `stav: prelozeno`, kontrolor `stav: zkontrolovano`; `overeno_clovekem` zůstává `false`.

## Výstup
- Edituj jen strany své dávky; stranu před a za dávkou jen čti (návaznost odstavců – sousední dávka může být ještě
  nehotová, pak rozhodni podle skenu).
- Pomocné soubory a skeny jen ve **vlastní podsložce scratchpadu**. Ukládej stranu po straně (při přerušení
  limitem se pokračuje od první strany, která ještě nemá stav `prelozeno`).
- Po dokončení: `python -I nastroje/over_strany.py knihy/cleve-1558 <id …> --prisne` – 0 chyb.
- Zprávu ulož do `knihy/cleve-1558/zdroje/kontrola/<preklad|revize>-<dávka>.md`: přehled stran, nejistá čtení,
  sporná místa (FR + CS + důvod), návrhy hesel (id, cs, francouzské tvary, kategorie, pozn), osoby a místa,
  rozdíly proti Solmsovi. Do odpovědi vrať shrnutí do 10 řádků.
