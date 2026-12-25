# Společné zadání pro agenty – Michel d'Amboise, L'art & Guidon de la guerre (Paříž 1552)

Kniha `knihy/amboise-1552`. Nejdřív přečti `PRAVIDLA_PREKLADU.md`, `PROFIL_OBORU.md` § 2 (francouzština), `kniha.yaml`, přehled glosáře
`python -I -X utf8 nastroje/glosar_io.py knihy/amboise-1552` a vzorovou stranu `strany/001r.yaml`.
Originál je FRANCOUZSKY; pole `de` = francouzský text (historický název pole), `{termín}` v `cs` = francouzský tvar opsaný z `de` téže strany.

## Předloha
- **Závazný je sken** (čistá antikva). Snímky jsou připravené, nic nestahuj: `<SCR>/s/<id>.jpg` celá strana (dobře čitelná najednou),
  `<SCR>/p/<id>_1.jpg` a `_2.jpg` zvětšená horní a dolní polovina s překryvem. `<SCR>` je v zadání dávky.
  (Bez nich: `curl -s -o x.jpg "https://api.digitale-sammlungen.de/iiif/image/v2/bsb10208620_NNNNN/full/full/0/default.jpg"`, NNNNN = pole `sken` strany na pět číslic.)
- `<SCR>/o/<id>.txt` je OCR knihovny s ſ → s (surové `zdroje/ocr_bsb/NNNN.txt`, NNNN = `sken`). Dobrý koncept, ale chybuje: ſ/f (*feroit* = seroit, *fon* = son), ztracené vlnovky
  (*cōe, tēps, q̄*), c/e, u/n, slitá slova, iniciály chybí, nadpisy bývají přesunuté. Přečti proti skenu každé slovo.
- List N r = sken 2N + 11, N v = 2N + 12. Pole `id`, `list`, `strana`, `sken` neměň. Exemplář je úplný; listy 36 a 83 mají v tisku chybná čísla (nepoznamenávej).

## Přepis `de`
- Pravopis tisku: u/v a i/y podle tisku (*vng, vne, souuent, auoir, luy, iamais, deuant, ayt*), *z* na konci (*ilz, faictz, gentilz*), & i Et, přízvuky a apostrofy podle tisku (*grand', l'art, a* bez přízvuku). ſ → s, ligatury rozepiš.
- **Zkratky rozepiš:** ā ē ī ō ū → an/am, en/em, in, on/om, un (*tēps* → temps, *cōme, cōe* → comme, *hōme* → homme, *biē* → bien, *besoīg* → besoing); q̄, q̃ → que, *q̄l, qlqs* → quel, quelques; *q̄* někdy qui (podle smyslu);
  ꝑ → par / per, p̄ → pre, ꝓ → pro; **⁹ → us / ous** (*vo⁹* → vous, *no⁹* → nous, *pl⁹* → plus, *Torquat⁹* → Torquatus).
- Slova na konci řádku se v tisku často dělí **bez rozdělovníku** („vaillan | ce“, „con | seil“): spoj je. Chybějící mezery doplň, mezeru před čárkou a tečkou vynech.
- Iniciála kapitoly + druhé písmeno velké jako v tisku (*LE roy, IL fault, QVand*). Znak ¶ před nadpisem vynech, tečku na konci francouzského nadpisu nech, v českém nadpisu nebude.
- **Tiskové chyby nech** (*qui'l*, *Licaoniens*, *Sartorius*) a vysvětli poznámkou, jen když matou. Neopravuj mlčky.
- Vynech živé záhlaví (*Le Guidon* | *des gens de guerre. Fueil.*), signaturu (*A iij*), průsvit a rukopisné přípisky. Kustody tisk nemá.
- Slovo dělené přes hranici stran patří celé na stranu, **kde končí**. Pokračující odstavec má `pokracovani: true`.
- Kapitola = zpravidla jeden odstavec přes jednu až tři strany; vlastní dělení nedělej. Stojí-li nadpis na konci strany a text začíná až na další, nadpis zůstane tam, kde je v tisku.

## Struktura
- **Úroveň 1:** titul; „L'autheur aux Lecteurs“ (`ctenari-1`) = „Autor čtenářům“; „Le Guidon des gens de guerre“ (001r, hotovo); „Le second livre…“ (086v) = „Kniha druhá, v níž se mluví o zákonech a ustanoveních, která se mají ve válce držet a zachovávat“;
  „A Iehanne de Longueual…“ (111r); tiráž (111v). „Fin du premier Livre.“ (086r) je samostatný odstavec; „L'autheur.“ na 086v nadpis úrovně 2.
- **Úroveň 2:** nadpis každé kapitoly. Česky krátce a jednotně:

| Francouzsky | Česky |
|---|---|
| Qu'il fault … | Že je třeba … / Že se má … |
| Qu'il ne fault … | Že se nemá … |
| Qu'il fault faire quand / pour / en … (= ce qu'il fault faire) | Co dělat, když … / aby … / v … |
| Qu'il est bon de faire quand … | Co je dobré udělat, když … |
| Pour … (inf.), Comment …, La maniere de … | Jak … |
| De …, Des … | O … |
| De ceulx qui …, De celluy qui … | O těch, kdo …, O tom, kdo … |
| Vng conseil pour … | Rada, jak … |
| Quel … | Jaký … |

- Verše na 111r blok `verse`, řádek po řádku. Vyobrazení kniha nemá, iniciály nevyřezávej.

## Terminologie této knihy
- **Coronal** = nejvyšší hejtman (vrchní velitel vojska), **Capitaine** = hejtman; o antických velitelích vojsk (Hannibal, Scipio, Sertorius, Fabius, Pompeius…) a o velitelích starověku obecně **vojevůdce** (bez `{}`), *chef* = velitel, *conducteur* = vůdce.
  *lieutenant (general)* = poručík, u vojska královský místodržitel (*lieutenans generaulx* = generální místodržitelé); *corporal* = kaprál; *sergens de bande* = šikovatelé rot. *capitaine* nikdy „kapitán“.
- *souldard, soldard* = voják; *gens de guerre* = vojáci, válečníci (titul knihy: Průvodce pro válečníky); *gentilz compaignons* = stateční muži, dobří vojáci; *gensdarmes, gendarmerie* = kyrysníci, těžká jízda, ale kde zjevně znamená ozbrojený lid vůbec, „vojáci, vojsko“ bez `{}`;
  *archier* = lučištník, *arbalestrier* = kušiník, *(har)quebousier, hacquebutier* = arkebuzír, *haquebute* = arkebuza, *hacquebute a croq* = hákovnice, *rondelier* = štítonoš, *aduenturier* = aventuriér, *varletz* = pacholci.
- *exercite, armée, ost* = vojsko; *bande, compaignie* = rota (kde jde o neurčitý hlouf, „oddíl“); *trouppe* = oddíl, zástup; *bataille* = bitva, též voj nebo šik; *bataillon* = šik; *en bataille* = v šiku; *ordre, ordonnance* = řád, šik; *ordonnances* (roty) = ordonance; *arrieregarde* = zadní voj;
  *embusche* = léčka, záloha; *escarmouche* = šarvátka; *course* = nájezd; *assault* = útok (nikdy „šturm“); *saillie* = výpad; *siege, obsidion* = obležení; *expugner* = dobýt; *bresche* = průlom; *tranchée* = zákop, *rampart* = val; *fort* = opevněné místo, u ležení opevnění; *guet* = stráž, *centinelle* = hlídka, *ronde* = obchůzka;
  *espie* = zvěd; *trahistre* = zrádce; *trefues* = příměří; *ostage* = rukojmí; *rançon* = výkupné; *taille* = sek (× *estoc* = bod), jinde daň nebo vzrůst; *machines belliques* = válečné stroje, tj. děla.
- *rondelle* = kulatý štít, *pauois* = pavéza, *corselet* = půlzbroj, *hallecret* = halekret, *animes* = animy (pancíř z příčných pruhů), *cabasset, morrion, armet* podle glosáře, *harnois* = zbroj, *iaueline* = oštěp, *pertusane* = partyzána.
- *cautelle, astuce, tromperie, finesse* = lest, úskok, šalba, chytrost; *noise, dissention* = svár, rozbroj; *vertu* = udatnost nebo ctnost podle smyslu; *gentil homme* = šlechtic; *Fortune* = Štěstěna, štěstí; *le Souldan, Mahumetistes, Turcqs* dobově (sultán, mohamedáni, Turci).
- Osoby v české zavedené podobě (Hannibal, Scipio, Sertorius, Alexandr Veliký, Skanderbeg, Karel VIII., Guillaume Du Bellay, pán z Langey, Anne de Montmorency). Zkomolené jméno v `de` nech, v `cs` správná podoba, krátká poznámka.

## Prameny
- D'Amboise převádí hlavně **Frontinova Stratagemata**, **Vegetia** a della Vallovo **Vallo**; druhá kniha (listy 87–92) vychází z římského vojenského práva (**Digesta 49.16** a příbuzné „zákony Ruffovy“).
  Latina je v `<SCR>/lat/` (`strat1–4.txt`, `veg1–4.txt`, `dig4916.txt`; veřejně thelatinlibrary.com), v edici německý Vegetius `knihy/vegetius-1529/strany` a italské Vallo `knihy/della-valle-1528/strany`.
  U příkladu nebo pravidla s vlastními jmény či nejasnou vazbou místo vyhledej (grep jména): předloha rozhodne podmět, jméno i smysl. `cs` ale překládá d'Amboise, ne předlohu; věcný rozdíl uveď poznámkou.
- Najdeš-li předlohu, stačí krátká poznámka „Srov. Frontinus, Stratagemata II 5, 41.“ (číslo opiš z textu, nikdy z paměti; nenajdeš-li, nepiš nic). Nejvýš jedna taková na kapitolu.

## Překlad
- Věrný a přirozený, plynulost „středně“. Autor tyká hejtmanovi, kterému radí („tu doibs“ = máš); jeho *nous* a *ie* zachovej. Dlouhá souvětí s *lequel, desquelz, affin que, pource que, car* rozděl do českých vět, ale drž, co je příčina, účel, podmínka a protiklad. Dvojice synonym (*vaincuz & surmontez*) nech dvojicí, jen když to česky nezní směšně.
- **Falešní přátelé:** *pourtant, pource* = proto, *pourtant que, pource que* = protože; *combien que, encores que, iaçoit que* = ačkoli; *du tout* = úplně; *aucun* = některý, jen se záporem žádný; *aucunesfois* = někdy; *mesmement* = zejména; *incontinent* = ihned; *deuant que* = dřív než; *ains* = nýbrž; *fors* = kromě; *rien* bez záporu = něco;
  *petit, bien petit* = málo; *ou* = nebo i kde; *affaire* = potřeba, nesnáz i střetnutí; *besongne* = věc, podnik; *defaillir* = chybět, selhat; *entendre* = rozumět, slyšet, dbát; *si* = jestliže i přece; *simuler / dissimuler* = předstírat / skrývat; *a peine* = stěží; *cuyder* = domnívat se; *moleste* = obtíž.
- `{termín}` jen u hesel glosáře, při prvním výskytu na straně, tvar přesně podle `de`. Vlastní jména do `{}` nedávej. Chybějící tvar nebo heslo navrhni ve zprávě; glosář needituj.
- Poznámky stručné a jen kde pomohou; co jen odhaduješ, označ „patrně“ a uveď ve zprávě. Poznámky s „: “ piš jako blok `|-`. Odkaz uvnitř knihy: `[[053r|list 53 r]]`.

## Výstup
- Překladatel nastaví `stav: prelozeno`, revizor `zkontrolovano`; `overeno_clovekem` zůstává `false`. Ukládej stranu po straně, cizí strany jen čti, necommituj, další agenty nespouštěj. Příkazy nenechávej viset na pozadí.
- Na konci `python -I -X utf8 nastroje/over_strany.py knihy/amboise-1552 <id …> --prisne` (0 chyb) a `python -I -X utf8 nastroje/over_glosar_odkazy.py knihy/amboise-1552` (ve tvé dávce jen tvary, které navrhuješ doplnit).
- Zpráva `zdroje/kontrola/<preklad|revize>-<dávka>.md`: nejistá čtení, sporná místa (FR + CS + důvod), chyby tisku, nejistá fakta, nalezené předlohy (strana – místo), návrhy hesel a tvarů.

| Dávka | Strany | Obsah |
|---|---|---|
| A | titul, ctenari-1–5, 001v–010v (001r hotová) | předmluva, příčiny války, volba velitele |
| B | 011r–024v | příchod k boji, cvičení, obležení, mír, zákon pro uprchlé |
| C | 025r–036v | milost, přechod řek, útěk, vítězství, zajatci, slovo a příměří |
| D | 037r–046r | zima, čas a místo bitvy, příklady, oslabení jízdy a pěších, cvičení |
| E | 046v–056v | podezření ze zrady, cizinci, mládí ve zbrani, krutost, čistota |
| F | 057r–065v | péče o vojáky, přízeň lidu, dopisy, chrámy, zrada |
| G | 066r–076r | pleniny, lenost, řeky, mrtví, rukojmí, pád města |
| H | 076v–086r | odvaha, umění války, noví vojáci, tábor, zvědové, zajatci |
| I | 086v–096r | druhá kniha: zákony a tresty, zda smí křesťan válčit |
| J | 096v, 098r–105v, 107r–111v | oděv, šikování, mosty, obrana měst, moře, útok, závěr |
| X | 097r, 097v, 106r, 106v | voda, lučištníci, zdraví vojska, boj na moři |
