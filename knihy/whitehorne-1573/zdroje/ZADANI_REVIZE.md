# Zadání revize – Peter Whitehorne, Certaine wayes for the ordering of Souldiours in battelray (Londýn 1573)

Úkol: nezávislá odborná korektura dávky – přepis `de` (anglicky) proti skenu, věrnost a čeština `cs`, terminologie, výpočty, obrazce, poznámky.
Pravidla přepisu, obrazců a terminologie jsou v `ZADANI_AGENTUM.md` a platí dál. Nejdřív přečti i `PRAVIDLA_PREKLADU.md`, `kniha.yaml`, zprávu `zdroje/kontrola/preklad-<dávka>.md`
svých stran a přehled glosáře `python -I -X utf8 nastroje/glosar_io.py knihy/whitehorne-1573`. Zpráva je tvrzení překladatele, ne ověřený výsledek.

Snímky: `<SCR>/s/<id>.jpg`, pruhy `<SCR>/p/<id>_1..3.jpg` (z PDF) a druhá verze `<SCR>/iiif/s`, `<SCR>/iiif/p` (rozmazané 007v, 018v, 040v, 050r, 052r). Výřez:
`python -I <SCR>/vyrez.py <id|iiif/id> x0 y0 x1 y1 výstup [otočení]`. Pomocné soubory jen do `<SCR>/tmp/<dávka>/`.

**Rozsah.** Všech 102 stran knihy (včetně všech 34 doplněných stran `023v–030v` a `038v–047v`) je přepsáno, přeloženo a zrevidováno (`stav: zkontrolovano`).
Strany `031r–032v` mají recepturní tabulku jen jako obrázek; tak to zůstane, čísla z ní do popisu ani do poznámek nepřepisuj.

## Sjednocení napříč knihou (závazné)
- *battell, battaile, battayle* = **šik**; *battelray, battell raie* = bitevní šik; *rancke* = **řada**, „rancke in length“ = zástup; *head, fronte* = čelo (hlava jen tam, kde tisk klade obě slova vedle sebe); *taile, backe, rerewarde* = týl; *flancke* = bok (šiku).
- *(fowre)square roote, quadrante roote* = druhá odmocnina, *roote* samo = odmocnina, *quadrante number* = čtvercové číslo. *wedge* = klín, *Triangle, three square* = trojúhelník, *Sheeres* = nůžky, *Sawe* = pila.
- *Harkabutter* = arkebuzír, *Bowemen, Archers* = lučištníci, *Ansigne* = prapor, *Sergeant* = šikovatel, *Capitaine* = velitel (bez `{}`), *Souldiour* = voják, *footemen* = pěchota.
- *ordinaunce* = děla, *artillerie* = dělostřelectvo (v kap. 27 podle české vazby i „děla“), *peece* = dělo, *boollet* = koule, *shot* = střela; *pouder* = prach.
- *curtin* = kurtina, *bulwarke* = bašta, *platforme* = plošina, *cauallier* = kavalír, *flanker* = bok, *trenche* = zákop, *ditche* = příkop, *rampier* = val, *bancke* = násep, *breache* = průlom (na 033v závěr děla), *campe* = ležení, *fortresse* = pevnost.
- *platte* = nákres (plochý = půdorys, vyvýšený = pohled shora), *figure* = obrazec. Autor čtenáři tyká; v oslovení „Čtenáři“ (049v) mluví ke čtenářům v množném čísle.
- Nadpis kapitoly: „Kapitola N. Název“; číslo podle tisku, odchylku vysvětluje poznámka. Názvy v obsahu (050v–051v) = názvy v textu, kde je anglické znění stejné.
- Hranaté nadpisy úrovně 1 jsou doplněk edice: 002r, 016r, 023v, 033r, 038v, 052r. Neměň je.
- Terminologie pro oddíly o ledku, prachu a ohňových dílech: *Saltpeter/Saltepeter* = ledek, *Brimstone* = síra, *coles/coole/Coales* = dřevěné uhlí, *serpentine pouder* = serpentinový prach (nebo serpentinový [moučkový] při prvním výskytu, jednotně v dávce), *corne pouder* = zrněný prach, *wilde fire* = divoký oheň, *fireworke* = ohňové dílo, *trombes/trunkes* = ohnivé trouby, *match/matche* = doutnák, *Tow/Toe* = koudel, *aqua vitæ* = pálenka, *baye salt* = mořská sůl, *oyle of stones* = kamenný olej, *lutum sapientiae* = latinsky.
- Glosář byl doplněn o návrhy ze zpráv. `{…}` smíš doplnit u prvního výskytu termínu na straně, je-li tvar v `de`.

## Na co se zaměřit
1. **`de` × sken řádek po řádku.** Drobný pravopis (u/v, i/y, zdvojené hlásky, koncové e), rozepsané vlnovky, vypadlá krátká slova, **každé číslo**. Hledej cíleně záměnu dlouhého s a f, která dává existující slovo (*sire/fire, suche/fuche, soote/foote*).
   Pravopis ani chyby tisku se neopravují. Slovo rozdělené přes hranici stran patří na stranu, kde končí.
2. **`cs` × `de` větu po větě:** zápor, podmět, čísla, kdo stojí vpředu a vzadu, vpravo × vlevo, příčina × následek; nic nesmí vypadnout ani přibýt. Falešní přátelé a dobové významy: *let* = bránit i nechat, *presently* = ihned, *prevent* = předejít, *without* = vně i bez, *but* = jen, *still* = stále,
   *for that* = protože, *whereas* = kde / kdežto, *sundry* = rozličný, *policie* = lest / řízení, *advise* = zpráva, *conveniently* = náležitě. Pak čeština: žádné anglicismy ani řetězy vedlejších vět. Neopravuj podle vkusu to, co je správně.
3. **Výpočty a obrazce šiků** projdi znovu a nezávisle: kroužky a písmena spočítej ze snímku, porovnej s textem, s `popis` a s Tartagliou (`knihy/tartaglia-1554/strany/043r`–`053r`, jen čtení). Chybu předlohy ponech a vysvětli.
4. **Obrázky:** `popis` souhlasí s obrázkem, výřez je úplný a čitelný, pod 500 kB.
5. **Poznámky:** co stojí jen na obecné znalosti a není jisté, označ „patrně“ nebo škrtni; konkrétní odkaz na knihu a kapitolu cizího díla nech jen tam, kde si jsi jistý, a ve zprávě uveď, že je z obecné znalosti. Cizojazyčné citace z paměti nahraď českým opisem smyslu. Dlouhé výklady zkrať.

## Postup a výstup
- Edituj jen své strany a jejich obrázky, glosář a ostatní jen čti. Po každé straně ulož `stav: zkontrolovano`; `overeno_clovekem` zůstává `false`. Necommituj, další agenty nespouštěj.
- Nakonec `python -I -X utf8 nastroje/over_strany.py knihy/whitehorne-1573 <id …> --prisne` (0 chyb) a `python -I -X utf8 nastroje/over_glosar_odkazy.py knihy/whitehorne-1573` (0 nefunkčních).
- Zpráva `zdroje/kontrola/revize-<dávka>.md`: počty oprav podle druhu, důležité opravy (před → po, důvod), **sporná místa k rozhodnutí člověkem** (strana, EN + CS + důvod), nejistá čtení, tiskové a početní chyby, neověřená fakta, návrhy hesel.

| Dávka | Strany | Zpráva překladatele |
|---|---|---|
| A | titul, 002r–007v | preklad-A |
| B | 008r–015v | preklad-B |
| C | 016r–023r | preklad-C |
| D | 033r–038r | preklad-D |
| E | 031r–032v (jen nadpisy a popisy obrázků), 048r–052r | preklad-G2, preklad-E |
| S | 023v–027v | preklad-S1, preklad-S2 |
| G1 | 028r–030v | preklad-G1 |
| M | 038v–039v | preklad-M |
| F1 | 040r–042v | preklad-F1 |
| F23 | 043r–044r, 045r–047v; 044v zvlášť (`revize-044v.md`) | preklad-F2, preklad-F3 |

# Druhé kolo revize (dávky A–D)

Strany dávek A–D už jednou revizí prošly (`stav: zkontrolovano`). Strany 031r–032v a 048r–052r sem nepatří, neotvírej je. Druhé kolo dělá jiný agent s jinými hranicemi dávek. Platí všechno výše; navíc:

- **Čti jako první čtenář.** Nejdřív přečti jen `cs` celé dávky v kuse a zapiš si, co nedává smysl, zní jako doslovný převod nebo si odporuje s jinou stranou. Teprve potom porovnej `cs` × `de` větu po větě.
  Hladká věta není důkaz, že je správně: u příčiny, podmínky, záporu a podmětu se vždy vrať k angličtině.
- **`de` × sken:** první kolo četlo řádek po řádku. Teď ověř na skenu každé číslo, nadpis, první a poslední řádek strany a každé místo, kde ti angličtina nebo překlad nesedí; k tomu nejméně tři strany dávky přečti celé namátkou. Najdeš-li na nich chybu, přečti celou dávku.
- **Návaznosti:** věta přes hranici stran musí jít v češtině přečíst plynule, i přes hranici dávky (sousední stranu jen čti).
- **Sporná místa** ze zpráv `revize-*.md` u svých stran posuď znovu a nezávisle. Umíš-li je rozhodnout z textu, obrazce nebo jiného místa knihy, rozhodni a zdůvodni to ve zprávě; jinak je nech.
- **Neměň, co je správně.** Každá změna musí mít důvod (chyba významu, čeština, termín, nejednotnost). Vkusové úpravy sem nepatří.
- `stav` už je `zkontrolovano`, postup z něj tedy nepoznáš: do zprávy veď od začátku řádek `Hotovo: <id …>` a doplňuj ho po každé straně.
- Zpráva `zdroje/kontrola/revize2-<dávka>.md`: Hotovo; počty oprav podle druhu; věcné opravy (strana, před → po, důvod); rozhodnutá a zbylá sporná místa; nejednotné termíny, které přesahují dávku. Opravy čistě stylistické jen počtem.

| Dávka | Strany |
|---|---|
| P1 | titul, 002r–010v |
| P2 | 011r–018v |
| P3 | 019r–023r, 033r–038r |

# Třetí kolo – celková revize (dávky R1–R4)

Vyžádal ji autor projektu, když byla kniha celá přepsaná. Strany už prošly dvěma koly; hranice dávek jsou schválně jiné než dřív. Platí všechno výše, hlavně pokyny druhého kola („Čti jako první čtenář“, „Neměň, co je správně“, řádek `Hotovo:`); navíc:

- **`de` × sken celé strany, slovo po slově.** Druhé kolo četlo celé jen vybrané strany. Nejspolehlivější je stranu ze skenu nezávisle přepsat a potom porovnat s `de` programem; každý rozdíl rozhodni v obou verzích snímku.
- **Staré zprávy (`revize-*`, `revize2-*`) otevři až po vlastním čtení.** Rozhodnuté místo změň jen s novým důkazem ze skenu, textu nebo obrazce a důvod napiš.
- **Poznámky a popisy** čti stejně přísně jako překlad: sedí s textem strany, s obrazcem a se sousedními stranami? Je poznámka potřebná? Údaj bez opory označ „patrně“ nebo škrtni.
- *nomber of men or an armie* = „počet mužů **nebo** vojsko“ (sjednoceno v 006v, 009r, 010r, 050v). Nadpisy kapitol se shodují s obsahem na 050v–051v; navrhuješ-li změnu nadpisu, nech ho a napiš to do zprávy.
- Dávky se týkají stran titul–023r a 033r–038r. Strany 023v–032v a 038v–052r neotvírej kvůli opravám; jejich obsah do tohoto kola nepatří.
- Zpráva `zdroje/kontrola/revize3-<dávka>.md`, stejná osnova jako u druhého kola.

| Dávka | Strany |
|---|---|
| R1 | titul, 002r–005v |
| R2 | 006r–012v |
| R3 | 013r–019v |
| R4 | 020r–023r, 033r–038r |
