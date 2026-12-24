# Společné zadání pro agenty – Domenico Mora, Il soldato (Benátky 1570)

Kniha `knihy/mora-1570`. Nejdřív přečti `PRAVIDLA_PREKLADU.md`, `PROFIL_OBORU.md` § 2, `kniha.yaml` (`poznamky_k_prekladu`),
přehled glosáře `python -I -X utf8 nastroje/glosar_io.py knihy/mora-1570` a vzorové strany `strany/002.yaml` (souvislý text),
`083.yaml` (obrazce z písmen) a `106.yaml` (výpočty, marginálie, nadpis kapitoly).
Originál je ITALSKY; pole `de` = italský text (historický název pole), `{termín}` v `cs` = italský tvar opsaný z `de`.

## Předloha
- **Závazný je sken** (čistá antikva; Porcacchiho věnování a nadpisy kurzívou). Snímky jsou připravené, nic nestahuj: `<SCR>/s/<id>.jpg` celá strana (šířka
  1800) a `<SCR>/p/<id>_1.jpg`, `_2`, `_3` tři překrývající se pruhy pro čtení. `<SCR>` je v zadání dávky. (Bez nich: `sken.url_obrazek` v `kniha.yaml`.)
- `zdroje/ocr_ia/NNNN.txt` (NNNN = `sken`) je předčištěný koncept: ſ je většinou převedené na s a dělená slova spojená, `¶` = snad začátek odstavce,
  `[[okraj: …]]` = text z okraje. Pořád chybuje: ſ/f, „Se“ nebo „de“ místo „&“, u/n, ii, „l'“ → P/T, slitá slova, přízvuky, číslice; někdy text přepsal na jiné
  existující slovo (soldato → faldato, stile → Etile). Oprav ho slovo po slovu podle skenu, **každé číslo přečti ze skenu**.
- Pole `id`, `list`, `strana`, `sken` neměň. Strana N = sken N + 20.

## Přepis `de`
- Pravopis tisku: u i na začátku slova (uero, uolte, uno; V jen ve verzálkách a u jmen: Vfficiali), h (huomo, hauere), „&“, à, ò, è podle tisku, benche, perche, percioche bez přízvuku.
  `ſ` → s, ligatury ſſ, ſs, sſ → ss (pasſi = passi). Vlnovky a zkratky rozepiš: tēpi → tempi, cō → con, ꝑ → per. Chybějící mezery po čárkách a mezi slitými slovy doplň, mezeru před čárkou a dvojtečkou vynech.
- Malé písmeno po tečce (*. percioche*) nech, jak je. Tiskové chyby nech a vysvětli poznámkou, jen když matou; opravy ze seznamu na `obsah-3` do textu nevnášej, u dotčených míst (s. 46, 47, 49, 51, 56, 104)
  stačí poznámka „Oprava v seznamu chyb: …“.
- Vynech živé záhlaví (LIBRO / SECONDO.), číslo strany, signaturu (A ij) a kustodu. Slovo dělené přes hranici stran patří celé na stranu, **kde končí**:
  s. 1 končí „honore non“ a s. 2 začíná „habbia cognitione“; s. 106 končí „il capitano“ a s. 107 začíná „soldati 225.“. Pokračující odstavec má `pokracovani: true`.
- **Odstavce podle tisku** (odsazení prvního řádku). Mora píše dlouhé odstavce, mnohdy je celá strana jeden; nedělej v nich vlastní dělení.

## Struktura
- **Úroveň 1:** titul, obě věnování, obsah (jen na `obsah-1`), dopis Fiubbimu a „Errori / Corretti“ na `obsah-3`, začátky knih (`de`: „IL SOLDATO DI M. DOMENICO MORA, BOLOGNESE. Libro secondo.“ → „Kniha druhá“);
  shrnutí pod titulem knihy je samostatný odstavec. **Úroveň 2:** kapitoly, `cs` = „Kapitola V. Jaký má být kapitán a jaký je jeho úřad“ (číslo římsky vpředu). **Úroveň 3:** nadpisy obrazců („Essempio …“ → „Příklad …“).
- **Obsah:** tabulka [název s číslem kapitoly, strana], v `cs` strana jako odkaz `[[053|53]]`. Tisk má v číslech stran chyby (25, 114, 139 …): číslo nech, odkaz veď na skutečnou stranu a připoj poznámku. České názvy = názvy kapitol v textu
  (znění obsahu se může lišit). Kapitoly začínají na stranách: I. kniha 1, 6, 16, 21, 28, 32, 35, 38; II. kniha 41, 46, 50, 53, 56, 61, 67, 72, 77, 81, 84, 87, 94, 99, 104, 106, 109, 112, 114, 119, 122, 124, 127, 129, 133, 136, 142, 147, 150, 152, 155, 157, 168;
  III. kniha 175, 179, 183, 187, 191, 207, 209; IV. kniha 219, 226, 236, 239, 247, 250.
- **Marginálie** (s. 104–119) nepiš do textu: `[^n]` na konci příslušné věty nebo prvního údaje a poznámka `Marginálie: *<italsky>* – <česky>` jako na s. 106.
- **Obrazce z písmen i dřevoryty:** nadpis (úroveň 3) + blok `obrazek` na místě, kde v tisku stojí: `soubor: obrazec-<id>.jpg` (další na téže straně `-b`, `-c`) a `popis`: co kresba ukazuje, kudy je čelo, počty řad a mužů v každém tělese,
  význam písmen a překlad všech nápisů. Popis musí odpovídat kresbě: spočítej, co jde spočítat, na zvětšení. Písmena: a arkebuzír, p pikenýr ve zbroji, s krátké zbraně, B prapor, T bubeník, C kapitán, L poručík, S šikovatel;
  c = jízda, f = prakovníci nebo lučištníci podle výkladu v textu (ověř).
- **Výřez** vytvoř `python -I <SCR>/vyrez.py <id> x0 y0 x1 y1 knihy/mora-1570/obrazky/obrazec-<id>.jpg` (souřadnice v pixelech snímku `s/<id>.jpg`): celý obrazec i s nápisy, bez nadpisu a okolního textu. Výsledek otevři
  a zkontroluj; nic nesmí být uříznuté, velikost pod 500 kB. Iniciály, vlysy a signet nevyřezávej.

## Terminologie této knihy
- **giornata, fatto d'arme = bitva**; **battaglia = šik**; **ordinanza = pochodový šik**. *porre in ordinanza* = postavit do pochodového šiku, *ridurre / porre in battaglia* = postavit do šiku.
- *troncare l'ordinanza à file 36* = **přetnout** pochodový šik po 36 řadách; *tronco* = **oddíl**, *figura* = **díl** („per tre figure“ = ze tří dílů); jen kde *figura* znamená kresbu, „obrazec“. *raccostare* = sesadit [vedle sebe]. *per ogni uerso* = na každou stranu.
  *36. uia 36.* = 36krát 36. *quadra di numero* = čtvercový co do mužstva, *quadra di terreno* = čtvercový co do plochy; *larga in fronte* = široký v čele.
- *testa, fronte* = čelo; *coda* = týl (u pochodového šiku konec); *fianco* = bok; *fila* = řada; *maniche* = rukávy, *ale* = křídla; *forbice* = nůžky; *insegna* = prapor (i oddíl pod praporem).
- *picche armate, huomini armati* = pikenýři / muži ve zbroji; *fanti* = pěšáci; *huomini d'arme* = těžcí jezdci (kyrysníci); *caualli leggieri* = lehcí jezdci; *fattione* = akce, střetnutí nebo služba podle souvislosti; *guardia* = stráž, *nome* = heslo.
- **Hodnosti:** *Gouernatore & Capitan generale d'essercito* = guvernér a generální kapitán vojska; *Capitan generale* (jízdy, dělostřelectva, pěchoty) = generální kapitán; *Luogotenente* = poručík, *Luogotenente generale* = generální poručík; *Colonnello* = plukovník;
  *Mastro di campo* = mistr ležení; *Sargente generale* = nejvyšší šikovatel, *Sargente* = šikovatel; *Alfiere* = praporečník; *Caporale* = desátník; *lanciespezzate* = lance spezzate; *compagnia* = kompanie.
- *Principe* = panovník; *Caualliere* (člověk) = **rytíř**, v pevnosti = **kavalír**; `{Caualliere}` v jednotném čísle připoj jen ke kavalíru. *honore* = čest, *legge d'honore* = zákon cti; *arme & lettere* = zbraně a vědy (učenost); *Dottori* = doktoři [práv]; *uirtù* = ctnost, zdatnost.
- **Pevnosti:** *belluardo* = bašta, *cortina* = kurtina, *scarpa* = svah zdi (skarpa), *controscarpa* = kontreskarpa, *contraforti* = opěrné pilíře, *cordone* = kordon, *parapetto* = předprseň, *cannoniera* = střílna, *merlone* = merlon, *casa matta* = kasemata,
  *gola* = hrdlo (střílny i bašty), *orecchio* = ucho bašty, *piazza da basso* = dolní plošina, *strada coperta* = krytá cesta, *forma piatta* = plochá bašta, *terrapieno* = zemní násep, *fascina* = fašina, *batteria* = ostřelování / baterie, *scortinare* = postřelovat podél kurtiny, *à caualliero* = z převýšení.
- **Dělostřelba a miny:** *punto in bianco* = přímý výstřel, *palla* = koule, *carica* = náboj, *gabbioni* = koše, *canna* (miny) = štola, *tromba* = zápalná roura.
- **Míry:** *braccio* = loket, *piede* = stopa, *oncia* = palec (1/12 lokte) nebo unce podle souvislosti, *pertica* = prut, *passo* = krok, *libra* = libra.
- Antika: Caesar, Pompeius, Lentulus, Domitius, Scipio, Farsálos, Dyrrhachium (*Durazzo*), Labienus v zavedené podobě; ostatní jména podle české tradice, původní podobu uveď v poznámce, jen když není zřejmá.

## Překlad
- Věrný a přirozený, plynulost „středně“. Morova souvětí jsou velmi dlouhá (gerundia, vsuvky, *dico, che*): rozděl je do českých vět, logiku (příčina, podmínka, protiklad) zachovej, *dico, che* často stačí vypustit nebo převést na „tedy“. Nic nevypouštěj z obsahu, nevysvětluj navíc v textu.
- Autor mluví o sobě v 1. osobě jednotného čísla (*dico*), místy v množném. Je sebevědomý, polemický, místy přímo urážlivý; tón zachovej. Věnování: zdvořilý, vzletný sloh, „Vaše Excelence“, „Vaše Milost“, vykání velké „Vy“.
- **Výpočty znovu spočítej.** Chybu tisku v `de` i `cs` nech a krátce vysvětli poznámkou; správný výpočet nekomentuj.
- Verše (s. 13) = blok `verse`, překlad prostý, bez nutného rýmu. Latina: v `cs` překlad, originál zůstává v `de`.
- `{termín}` jen u hesel glosáře, při prvním výskytu na straně, tvar přesně podle `de`. Vlastní jména do `{}` nedávej. Chybějící tvar nebo heslo navrhni ve zprávě; glosář needituj.
- Poznámky stručné a jen kde pomohou (osoby, bitvy, narážky, chyby tisku). Fakt si nevymýšlej; nejisté ztotožnění označ „snad“ nebo „patrně“ a uveď ve zprávě. Poznámky a popisy s „: “ piš jako blok `|-` nebo do uvozovek. Odkaz uvnitř knihy: `[[053|strana 53]]`.

## Výstup
- Překladatel nastaví `stav: prelozeno`, revizor `zkontrolovano`; `overeno_clovekem` zůstává `false` (pole do souboru doplň). Ukládej stranu po straně, cizí strany jen čti, necommituj, další agenty nespouštěj.
- Na konci `python -I -X utf8 nastroje/over_strany.py knihy/mora-1570 <id …> --prisne` (0 chyb) a `python -I -X utf8 nastroje/over_glosar_odkazy.py knihy/mora-1570` (ve tvé dávce jen tvary, které navrhuješ doplnit).
- Zpráva `zdroje/kontrola/<preklad|revize>-<dávka>.md`: nejistá čtení, sporná místa (IT + CS + důvod), chyby tisku a výpočtů, nejistá fakta, návrhy hesel a tvarů.

| Dávka | Strany | Obsah |
|---|---|---|
| A | titul, venovani-1–2, porcacchi-1–8, obsah-1–3, jezdec | věnování, obsah |
| B | 001, 003–016 | kdo je voják a rytíř, zákon vojska, zbraně × vědy |
| C | 017–035 | příprava války, velitelé vojska a jízdy |
| D | 036–055 | jízda, dělostřelectvo, pěchota, mistr ležení, šikovatel |
| E | 056–076 | kapitán, důstojníci, výběr a výzbroj vojáků |
| F | 077–099 (083 hotová) | kázeň, pochodový šik, stavba šiku, opravy |
| G | 100–121 (106 hotová) | tvary šiků a výpočty |
| H | 122–141 | zavazadla a děla v šiku, oválný šik, Farsálos |
| I | 142–156 | nůžkový šik, napodobení Pompeia |
| J | 157–174 | pochod, ležení, polní bitva |
| K | 175–192 | pevnosti: místo, půdorys, části |
| L | 193–206 | stavba pevnosti, obrazce |
| M | 207–225 | výzbroj a hlídání pevnosti, zaměřování plánu |
| N | 226–235, 240–246, 251–254 | obléhání, dělostřelba, správa dobytého města |
| O | 236–239, 247–250 | střelný prach, miny |
