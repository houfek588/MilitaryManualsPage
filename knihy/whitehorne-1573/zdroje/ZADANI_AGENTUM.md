# Společné zadání pro agenty – Peter Whitehorne, Certaine wayes for the ordering of Souldiours in battelray (Londýn 1573)

Kniha `knihy/whitehorne-1573`. Nejdřív přečti `PRAVIDLA_PREKLADU.md`, `PROFIL_OBORU.md` § 2, `kniha.yaml` (`poznamky_k_prekladu`), přehled glosáře
`python -I -X utf8 nastroje/glosar_io.py knihy/whitehorne-1573` a vzorové strany `strany/005r.yaml` (této knihy) a `knihy/cataneo-1574/strany/022v.yaml` (obrazce).
Originál je ANGLICKY; pole `de` = anglický text (historický název pole), `{Termín}` v `cs` = anglický tvar z `de` téže strany.

## Předloha
- **Závazný je sken.** Snímky jsou připravené ve dvou verzích, nic nestahuj: z PDF `<SCR>/s/<id>.jpg` (celá strana) a `<SCR>/p/<id>_1.jpg`, `_2`, `_3` (tři překrývající se pruhy pro čtení),
  tytéž snímky z prohlížeče archivu `<SCR>/iiif/s/`, `<SCR>/iiif/p/`. `<SCR>` je v zadání dávky. Verze z PDF je kontrastní, ale komprese v ní občas poruší písmeno (e/c, u/n, r/t); verze `iiif` je věrnější, ale výjimečně rozmazaná.
  **Čti jednu a každé nejisté slovo a číslo ověř v druhé.** (Bez nich: `curl -sL -o x.jpg "https://iiif.archive.org/iiif/certainevvayesfo00whit%24<sken>/full/1400,/0/default.jpg"`, `<sken>` bez nul, nebo `raw/certainevvayesfo00whit.pdf`.)
- `zdroje/ocr_ia/NNNN.txt` (NNNN = `sken`) je u švabachu nepoužitelné, pomůže nanejvýš u čísel a u antikvy. Přepisuj ze skenu.
- Převod: list N r = sken 2N + 3 (do 17 v), od listu 18 sken 2N + 5. Pole `id`, `list`, `strana`, `sken` neměň. Exemplář je úplný.

## Přepis `de`
- Pravopis i interpunkce tisku: u/v, i/j, koncové -e, *menne, fowresquare, battell, rancke*. `ſ` → s, `VV/vv` → W/w. Švabachové *þ/ẏ* s nadepsaným písmenem rozepiš: `ẏ` + e → the, + t → that. Vlnovku rozepiš: mē → men,
  rācke → rancke, cōmon → common. Ligaturu **ꝏ** (vypadá jako „œ“) přepisuj **oo**: roote, two → twoo, foote; ligaturu **ee** (vypadá jako „æ“) přepisuj **ee**: bee, three, seene. `&` ponech.
- Ozdobnou iniciálu spoj se slovem („FOr“ → „For“). Čísla přepiš přesně, tečku kolem nich nech, jak je („.63.“, „.21. menne“); mezeru mezi slitými slovy doplň.
- V švabachu se pletou f/ſ, c/e, n/u, r/ꝛ, k/b, v/b, y/p, d/o: přečti každé číslo a každé neobvyklé slovo na skenu ještě jednou. Pozor hlavně na záměnu, která dává existující slovo (*first/fist, sort/fort, same/fame*).
- Vynech živé záhlaví (*The ordering of Souldiours / in battelray*, *Plattes / of fortification*, *of Saltpeter*, *of fireworkes* …), číslo listu, signaturu a kustodu. Slovo rozdělené přes hranici stran
  patří celé na stranu, **kde končí**. Pokračující odstavec má `pokracovani: true`. Zužující se závěr kapitoly je týž odstavec.
- **Odstavce podle tisku** (odsazení). Uvnitř dlouhých odstavců vlastní dělení nedělej. Tiskové chyby nech v `de`; poznámkou vysvětli jen to, co mate.

## Struktura
- **Úroveň 1:** titul; začátky oddílů, které tisk odlišuje jen záhlavím, mají nadpis v hranatých závorkách před prvním nadpisem kapitoly:
  002r `[The ordering of Souldiours in battelray]` = „[Šikování vojáků]“, 016r `[Plattes of fortification]` = „[Nákresy pevností]“, 023v `[Of Saltpeter and Gunpouder]` = „[Ledek a střelný prach]“,
  033r `[A discourse of Artillerie]` = „[Rozprava o dělostřelectvu]“, 038v `[Of Muynes, of fireworkes, Of sending aduise]` = „[Miny, ohňová díla a podávání zpráv]“; dále „To the Reader“ (049v), obsah (050v), tiráž (052r).
- **Úroveň 2:** kapitoly; `cs` začíná číslem podle tisku: „Kapitola 3. Jak sestavit …“ (arabsky). U kapitol bez čísla číslo nedoplňuj. Chybné číslo nech a vysvětli poznámkou. **Úroveň 3:** jen nadpisy druhů prachu (031r–032v).
- **Obrazce šiků** z koleček a písmen: blok `obrazek` přesně tam, kde stojí v tisku, `soubor: obrazec-<id>.jpg` (další na téže straně `-b`, `-c` před příponou). `popis` česky, 2–5 vět: co ukazuje, kde je čelo, **spočítané** řady
  a muži (porovnej s textem), význam písmen a překlad nápisů (*Head* / *Front* = čelo, *Flancke* = bok, *Tayle*, *Backe* = týl). Nesedí-li obrazec s textem, řekni to v poznámce.
- **Nákresy pevností** (017v, 018r, 020r, 020v, 021r, 021v, 023r) a **vyobrazení** (min, ohňových děl, pásu): stejně; `popis` vysvětlí i písmena podle textu na sousedních listech.
- **Receptury prachu** (031r–032v) jsou číselné tabulky: autor projektu je chce jako obrázky, ne přepsané. Na každé straně nadpisy druhů prachu, které ji uvozují, zahrň do obrázku a jejich překlad do `popis`; podrobně zadání dávky G2.
- **Výřez vytvoř sám**: `python -I <SCR>/vyrez.py <id> x0 y0 x1 y1 knihy/whitehorne-1573/obrazky/<soubor>.jpg [otočení]` (souřadnice v pixelech `s/<id>.jpg`; místo `<id>` lze dát `iiif/<id>`, pak v pixelech `iiif/s/<id>.jpg`): celý obrazec i s nápisy, bez okolního textu, pod 500 kB.
  Výsledek otevři a zkontroluj, že nic není uříznuté. Iniciály a ozdobné vlysy nevyřezávej.
- **Marginálie** (029v): `[^n]` v `cs` a poznámka `Marginálie: *<anglicky>* – <česky>`.

## Předlohy, které edice už má (čti jako oporu, neopisuj z nich)
Kapitoly o šicích jsou převod Tartagliova dialogu do souvislého výkladu (`knihy/tartaglia-1554/strany/`). Kde je Whitehornova věta nejasná nebo číslo nesedí, podívej se tam; překládej ale **Whitehorna**.
Najdeš-li věcný rozdíl, který čtenáře mate, uveď ho v poznámce textem („Tartaglia 1554, list 48 v“). Odkaz do jiné knihy nejde zapsat jako `[[…]]`.

| Whitehorne | Tartaglia 1554 |
|---|---|
| kap. 1 (002r–003r) | IV, 1. dotaz, 043r–043v |
| kap. 2 (003r–006v) | IV, 2. dotaz, 043v–046r |
| kap. 3 klín (006v–007v) | IV, 5. dotaz, 046v–047v |
| kap. 4 nůžky, kap. 5 klín proti čtverci (007v–009r) | IV, 6.–7. dotaz, 047v–048v |
| kap. 6 pila (009r–010r) | IV, 8. dotaz, 048v–049v |
| kap. 7 dva trojúhelníky (010r–011r) | IV, 9. dotaz, 049r–050r |
| kap. 8 střelba do šiku (011v–013r) | IV, 11. dotaz, 051r–051v |
| kap. „xix“ změna čtverce v klín (013r–015v) | IV, 12. dotaz, 052r–053r |
| ledek, prach, 23 receptur (023v–032v) | III. kniha, 037r–042v; receptury 039r–040r |

Kapitola xxvii o dělostřelectvu (034v–038r) převádí Machiavelliho *Discorsi* II, 17 (v edici není). U pevností srovnej pojmosloví s `knihy/cataneo-1571` jen volně, předloha není ověřená.

## Terminologie této knihy
- *battell, battaile, battayle* = **šik**; *battelray, aray* = bitevní šik / šik; *fowresquare battell* = čtvercový šik; *quadrante number* = čtvercové číslo; *roote, fowresquare roote, quadrante roote* = (druhá) odmocnina; *ouerplus* = přebytek, zbytek.
- *rancke* = **řada** (muži vedle sebe); *raye* v kap. 8 jsou také řady; *Head, Front* = čelo, *tayle* = týl, *flancke* = bok; *forewarde* = čelo / předek šiku, *rerewarde* = týl / zadek šiku (kde nejde o samostatný voj).
- *wedge* = **klín**, *Triangle, three square* = **trojúhelník**; *Sheeres* = **nůžky**; *Sawe* = **pila** (*teethe* = zuby); dva spojené trojúhelníky = kosočtverec jen v poznámce nebo popisu.
- *Harkabutter* = arkebuzír, *Harkabus* = arkebuza, *handgun* = ručnice, *bowemen* = lučištníci, *ordinance* = děla, dělostřelectvo, *peece* = dělo (kus); *Sergeant* = šikovatel; *Captaine* = velitel (obecně), kapitán (hodnost);
  *Ansigne* = prapor; *men, menne* = muži; *souldiour* = voják; *Capitaine* u antiky = vojevůdce.
- *courtin* = kurtina, *bulwarke* = bašta, *platforme* = plošina, *cauallier* = kavalír, *flancker* = bok bašty / postranní střílna podle smyslu, *plat* = půdorys, nákres; *ditch* = příkop, *trench* = zákop, *rampire* = val, *breach* = průlom.
- *Saltpeter* = ledek, *Brimstone* = síra, *coles* = dřevěné uhlí, *serpentine pouder* = serpentinový (moučkový) prach, *corne pouder* = zrněný prach, *cauldron* = kotel, *wilde fire* = divoký oheň, *fireworke* = ohňové dílo, *trombes, trunkes* = ohnivé trouby,
  *match* = doutnak, *Tow* = koudel, *lutum sapientiae* = nech latinsky (lepenka na utěsnění nádob, vysvětli jednou poznámkou). Názvy látek, které neurčíš jistě, přelož a sporné ztotožnění přiznej v poznámce.
- *Cap.* = Kap.; *foote* = stopa, *pace* = krok, *fingers* = prsty, *ell* = loket, *spanne* = píď. Míry nepřepočítávej.
- `{Termín}` jen u hesel glosáře, tvar přesně podle `de`, při prvním výskytu na straně. Vlastní jména do `{}` nedávej. Chybějící tvar nebo heslo navrhni ve zprávě; glosář needituj.

## Překlad
- Věrný a přirozený, plynulost „středně“. Whitehorne píše dlouhá souvětí s volně navěšenými vztažnými větami: rozděl je, logiku zachovej. Nic nevypouštěj ani nedomýšlej.
- Oslovení čtenáře (*you, thou*) = **tykání**; v oslovení čtenáře (049v) vykání množné.
- *let* = překážka, *without* = vně / bez, *presently, incontinent* = ihned, *policie* = lest, *to occupie* = používat, *indifferent* = střední, *want* = chybět, *orderly* = v pořádku, *conuenient* = vhodný.
- **Výpočty znovu spočítej.** Chybu tisku nech v `de` i `cs` a krátce vysvětli.
- Poznámky stručné a jen kde pomohou. Fakt si nevymýšlej; nejisté označ „snad“ / „patrně“ a uveď ve zprávě. Poznámky a popisy s „: “ piš jako blok `|-`. Odkaz uvnitř knihy `[[017v|list 17 v]]`.

## Ledek, prach, miny a ohňová díla (023v–032v, 038v–047v)
Je to překlad historického textu pro badatele: překládej, co v tisku stojí, a nic nepřidávej – žádné moderní názvy směsí, dávky, bezpečné či účinnější postupy, přepočty měr. Pokud tě práce na některé straně zastaví nebo ji nechceš udělat,
nech stranu `chybi_original`, napiš to do zprávy a pokračuj další stranou nebo skonči. Neobcházej to.

## Výstup
- Překladatel nastaví `stav: prelozeno`, revizor `zkontrolovano`; `overeno_clovekem` zůstává `false`. Ukládej stranu po straně, cizí strany jen čti, necommituj, další agenty nespouštěj. Pomocné soubory jen ve vlastní podsložce `<SCR>`.
- Na konci `python -I -X utf8 nastroje/over_strany.py knihy/whitehorne-1573 <id …> --prisne` (0 chyb) a `python -I -X utf8 nastroje/over_glosar_odkazy.py knihy/whitehorne-1573` (ve tvé dávce jen tvary, které navrhuješ doplnit).
- Zpráva `zdroje/kontrola/<preklad|revize>-<dávka>.md`: nejistá čtení, sporná místa (EN + CS + důvod), chyby tisku a výpočtů, nejistá fakta, návrhy hesel a tvarů (id, cs, tvary).

| Dávka | Strany | Obsah |
|---|---|---|
| A | titul, 002r–007v (005r hotová) | čtvercový šik, klín, začátek nůžek |
| B | 008r–015v | nůžky, klín, pila, dva trojúhelníky, střelba do šiku, změna šiku |
| C | 016r–023r | pevnosti a sedm nákresů |
| D | 033r–038r | nabíjení děl, zatlučený zápal, rozprava o dělostřelectvu |
| E | 048r–052r | plovací pás, podávání zpráv, čtenáři, obsah, tiráž |
| S1 | 023v–025v | ledek |
| S2 | 026r–027v | ledek, začátek prachu |
| G1 | 028r–030v | výroba prachu |
| G2 | 031r–032v | 23 receptur (obrázky) |
| M | 038v–039v | miny, ohnivé trouby |
| F1 | 040r–042v | ohnivé hrnce a koule |
| F2 | 043r–045r | štíty, ohňové kameny, lutum sapientiae |
| F3 | 045v–047v | ohňová díla na píkách, směsi |
