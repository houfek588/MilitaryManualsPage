# Zadání revize – Francesco Ferretti, Della osservanza militare (Benátky 1577)

Strany jsou přeložené (`stav: prelozeno`). Úkol: nezávislá odborná korektura dávky – přepis `de` proti skenu, věrnost a čeština `cs`, terminologie, výpočty, vyobrazení, poznámky.
Pravidla přepisu, struktury a terminologie jsou v `ZADANI_AGENTUM.md` a platí dál. Nejdřív přečti i `kniha.yaml`, zprávy `zdroje/kontrola/preklad-*.md` svých stran (tabulka dole) a přehled glosáře
`python -I -X utf8 nastroje/glosar_io.py knihy/ferretti-1577`. Zpráva je tvrzení překladatele, ne ověřený výsledek.
Snímky: `<SCR>/s/<id>.jpg`, pruhy `<SCR>/p/<id>_1..3.jpg`, koncept OCR `<SCR>/o/<id>.txt` (`<SCR>` je v zadání dávky; bez nich `sken.url_obrazek` v `kniha.yaml` a `zdroje/ocr_bsb/NNNN.txt`).

## Sjednocení napříč knihou (závazné)
- **Tituly:** *Serenissimo* = Nejjasnější, *Illustrissimo* = nejosvícenější (u města „přeslavné“), *Eccellentissimo* = nejznamenitější, *Reuerendissimo* = nejdůstojnější, *Inuittissimo* = nepřemožitelný. Velké N jen v oslovení a titulu velkovévody a ve věnováních.
- **fattione** = akce, střetnutí, úkol, služba podle smyslu; v první úvaze (s. 59–60) a v obsahu **strana** ve válce.
- **Banca** = výplatní stůl; *Capisoldi* = přídavky k žoldu; *paghe morte* = mrtvé platy; *corda cotta, miccio* = doutnák; *incamisiata* = kamisáda; *Banda* na oděvu = polní znamení; *quadriglie* = tlupy; *Agozino* = biřic; *Preuosto* = profous; *Arcaldo* = alcalde.
- **Colonello** = plukovník, kde znamená útvar, „pluk“. *Condottiere, Conduttiere* = velitel, u italských válečníků kondotiér. *Terra Franca* = svobodné město.
- **Alloggiamento** = ležení vojska; u kompanie nebo jednotlivce ubytování, tehdy bez `{…}`. *Tamburo* jako osoba = bubeník bez `{…}`. *Caualliere* na s. 81 = kavalír bez `{…}`. *Militia* = vojenství; „vojsko“ bez `{…}`. *assalto di scala* = zteč po žebřících.
- **batteria** = ostřelování, místo jí proražené = průlom. *scarpa* = svah zdi, *guancia* = líc bašty (jinak než u Mory), *spalti* = glacis, *orecchioni* = ucha.
- **lance spezzate** se neskloňuje ani v 7. pádu („s vojáky lance spezzate“, „se svými lance spezzate“), jednotlivec „lance spezzate“ v mužském rodě.
- **Sargente Maggiore** = nejvyšší šikovatel, *Sargente (Maggior) Generale* = generální šikovatel – vždy podle toho, co stojí v `de`.
- *professione dell'arme* = povolání (řemeslo) zbraní, *essercitio* = cvičení, zaměstnání nebo služba podle smyslu, *disciplina militare* = vojenská kázeň nebo vojenské umění, *osseruanza* = zachovávání, zásada; dílo = *Vojenské zásady*.
- **Osoby a místa:** Giuseppe Francesco Landriano della Rovere × Antonio Landriano della Rovere (nezaměňovat), Giulio da Thiene, Chiappino Vitelli, Alessandro Vitelli, hrabě z Burenu, lantkrabě hesenský, Villanova Mondovì (2. pád Villanovy Mondovì), Ceresole, Kotor.
- Glosář byl doplněn o návrhy ze zpráv; `{…}` smíš doplnit u prvního výskytu na straně, má-li být a tvar je v `de`.

## Na co se zaměřit
1. **`de` × sken řádek po řádku.** Drobný pravopis (u/v, h, &, přízvuky, zdvojené souhlásky, velká písmena), rozepsané vlnovky, vypadlá krátká slova, **každé číslo a jméno**. Hledej systematicky záměnu ſ/f, která dává existující slovo (*sino × fino, sua × fua, sia × fia*).
   **Chyby tisku zůstávají v `de` tak, jak jsou vytištěny**, i převrácená a prohozená písmena uvnitř slova (na s. 23, 25, 26, 28, 29, 60 a 63 je překladatelé opravili: vrať tisk a tam, kde to mate, vysvětli poznámkou). Čárku nebo mezeru na špatném místě smíš srovnat.
2. **`cs` × `de` větu po větě:** zápor, podmět („deue“ – který úředník?), čísla, kdo co velí a staví kam, čelo × týl × bok, příčina × následek v dlouhých souvětích; nic nesmí vypadnout ani přibýt. Falešní přátelé: *però* proto, *pure* přece, *anchora* i / také, *tuttauia* stále / přece,
   *auanzare* zbýt i předčít, *ragione* důvod / právo / rozum, *effetto* účinek / skutek, *carica* úřad / nápor, *disegno* záměr / kresba, *virtù* zdatnost / ctnost, *discretione* rozvaha, *rispetto* ohled. Pak čeština: žádné italismy, žádné řetězy vedlejších vět, žádné kancelářské opisy. Neopravuj podle vkusu to, co je správně.
3. **Čti jako první čtenář:** nejdřív přečti `cs` dávky v kuse a zapiš si, co nedává smysl; teprve pak srovnávej. Hladká věta není důkaz, že je správně.
4. **Výpočty a manévry** projdi znovu a nezávisle a porovnej s vyobrazením. Chybu předlohy ponech a vysvětli; nesmí ji vytvořit překlad.
5. **Poznámky:** co stojí jen na obecné znalosti a není jisté, označ „patrně“ nebo škrtni; konkrétní odkazy na antické spisy a místa nech jen tam, kde si jsi jistý. Dlouhé výklady zkrať. Místo, které je odhad, má mít poznámku.
6. **Návaznosti:** věta přes hranici stran musí jít v češtině přečíst plynule, i přes hranici dávky (sousední stranu jen čti; chybu na ní zapiš do zprávy).

**Pomocné texty** v jiných knihách edice (anglické výpůjčky z Ferrettiho; pomáhají u nejasných vět, ale také se mýlí). Styward 1581: s. 19–28, 113–115. Garrard 1591: voják, desátník a šikovatel – hledej podle obsahu od s. 14; praporečník s. 62–67, poručík 68–72,
kapitán 140–149, stavitelství 283–291, generální kapitán 337–347. Výpočty: Tartaglia 1554, 046r–046v.

## Zvlášť prověř (otázky z překladu, bez návrhu odpovědi)
| Strana | Otázka |
|---|---|
| ctenari-2, ctenari2-2, ctenari2-3 | *vnico bisogno di lei*; *per le tante graui cagioni*; stavba předposlední věty |
| 002, 003 | *calza* píky; která strana šiku zůstává odkrytá; *solo colui* |
| 009, 013, 014 | podmět u *delquale*; *facendo girare in ordinanza*; o kom je věta o vlídnosti (*questo tale*) |
| 018 | *alla fiata*, *tragiuersatamente*, *apostatamente* |
| 023, 027, 029 | *riscuotere le prestanze*; věta o boji; *crediti*, *da non capirle* |
| 033–034 | výčet úkonů bubeníků, počty jízdních arkebuzírů, kdo byl čím poručíkem |
| 041–043 | postup stavění mostu a jeho uvolnění; názvy částí kol a kování |
| 046, 048, 050 | *Pagatori Colatterali*; *col braccio dell'autorità*; podmět u *Campeggiaua* |
| 062, 063, 066, 067 | *chi seruire*; čí rozkaz a mínění; *prendere la carica*; *elettione* |
| 069 × 018, 043–044 | která pěchota byla u Villanovy odražena a kdy |
| 070, 071 | zápor po *negare*; *manco esser difficile* |
| 079–082 | ostré a zaoblené úhly; *scannare*; *di pietra purgata*; *introdunandosi*; *frugo* |
| 087, 088, 098 | pravidla a výpočty šiků; poměr oddílů kříže k pravidlu ze s. 87 |
| 089, 090, 102, 103 | pořadí zbraní od středu, kdo stojí kde, obrácení vchodu; *Regulo in giro* |
| 091–093, 095 | *armati delle Picche secche*, *leuar diffese*, zdvojení a boční připojení manipulů; *incanetare* |
| 104 | *mai accortamente* |
| 110, 115–117, 119–122 | čtení *teniamo*; kdo má přednost ve větách o zbraních a učenosti; antické příklady |

## Postup a výstup
- Edituj jen své strany, glosář jen čti. Po každé straně ulož `stav: zkontrolovano`; `overeno_clovekem` zůstává `false`. Necommituj, další agenty nespouštěj.
- Nakonec `python -I -X utf8 nastroje/over_strany.py knihy/ferretti-1577 <id …> --prisne` (0 chyb) a `python -I -X utf8 nastroje/over_glosar_odkazy.py knihy/ferretti-1577` (na svých stranách 0 nefunkčních odkazů).
- Zpráva `zdroje/kontrola/revize-<dávka>.md`: počty oprav podle druhu, důležité opravy (před → po, důvod), **sporná místa k rozhodnutí člověkem** (strana, IT + CS + důvod), nejistá čtení, tiskové a početní chyby, neověřená fakta, návrhy hesel.

| Dávka | Strany | Zprávy překladu |
|---|---|---|
| V1 | titul, verse, venovani-1–4, ctenari-1–4, obsah-1–2, ctenari2-1–3, venovani2-1–3 | A |
| V2 | 001–019 | B, C |
| V3 | 020–039 | C, D |
| V4 | 045–057 | F |
| V5 | 040–044, 078–084 | E, I, J |
| V6 | 059–077 | G |
| V7 | 085–105 | J |
| V8 | 106–126 | L |
| W1 | rejstrik-1–12 | R1, R2 |
| W2 | rejstrik-13–23 | R2, R3 |

U rejstříku (W1, W2): pořadí a počet položek `de` × `cs` × sken, přiřazení čísel ke správným položkám, cíl každého odkazu, shoda znění s textem odkazované strany (po revizi), srozumitelnost hesla samého o sobě.
