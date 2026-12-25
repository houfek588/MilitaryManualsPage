# Zadání revize – Michel d'Amboise, L'art & Guidon de la guerre (Paříž 1552)

Strany jsou přeložené (`stav: prelozeno`). Úkol: nezávislá odborná korektura dávky – přepis `de` proti skenu, věrnost a čeština `cs`, terminologie, poznámky.
Platí `ZADANI_AGENTUM.md` (přepis, struktura, terminologie). Nejdřív přečti i `kniha.yaml`, zprávy `zdroje/kontrola/preklad-*.md` svých stran (tabulka dole) a přehled glosáře
`python -I -X utf8 nastroje/glosar_io.py knihy/amboise-1552`. Zpráva je tvrzení překladatele, ne ověřený výsledek.
Snímky: `<SCR>/s/<id>.jpg` celá strana, pruhy `<SCR>/p/<id>_1.jpg`, `_2.jpg`; OCR `<SCR>/o/<id>.txt`; latinské předlohy `<SCR>/lat/` (`<SCR>` je v zadání dávky). Nic nestahuj.

## Sjednocení napříč knihou (závazné)
- **siege** = obléhání (činnost, `{siege}` vede na toto heslo); „obležení“ jen tam, kde jde o stav obležených nebo o lidi (*les assiegez* = obležení).
- **bataille** = bitva, s `{bataille}` jen ve významu voj; **ordonnance** ve významu řád, šik bez `{}`, `{ordonnances}` jen o stálých rotách. **conducteur** = vůdce bez `{}`.
- **Capitaine** = hejtman; o antických velitelích vojevůdce. *empereur* u Říma a Kartága = vojevůdce (*imperator*), ne císař ani „imperátor“. *chef* = velitel. *Lieutenant general / du Roy* = místodržitel.
- **gendarmerie, gens d'armes** = kyrysníci, jako druh vojska i „těžká jízda“; *gens de cheual* = jízda (jednotlivě jezdci), *gens de pied* = pěchota, pěší.
- **espie** = zvěd; *explorateur* = vyzvědač (bez `{}`). **embusche** = záloha (lidé), léčka (nástraha). **assault** = útok. *triariens* = triárové, 7. pád triáry.
- **mise à mort: *aura la teste trenchee / coupee*** = „ať je mu sťata hlava“, nikoli „useknuta“; *pendu* = oběšen, *la hard* = oprátka.
- **merueilleusement** střídej podle smyslu: nesmírně, velmi, neobyčejně, podivuhodně; „náramně“ nejvýš jednou na straně. Zdvojené synonymum smí zůstat dvojicí.
- *science militaire, art de la guerre* = válečné umění; *l'art, l'exercice des armes* = řemeslo zbraní; *finablement* = nakonec; *fortune* = Štěstěna (jednající), štěstí (stav).
- **Osoby a místa:** Hannibal, Kartágo, Kartáginci, kartáginský; Scipio (2. pád Scipiona), Sertorius, Pompeius, Marius, Skanderbeg, Guillaume Du Bellay, pán z Langey; Apollónův chrám; Cařihrad; Hispánie (antika) × Španělé (16. stol.).
- Nadpisy podle tabulky v `ZADANI_AGENTUM.md`; `{…}` v nadpisu jen, když tentýž termín není v textu téže strany. Poznámky o tisku jednotně: „Tisk má *X*, patrně místo *Y* (česky).“
- Glosář byl doplněn o návrhy ze zpráv; `{…}` smíš doplnit u prvního výskytu na straně, je-li tvar v `de`. Čísla Frontinových příkladů jsou ověřena proti číslovanému vydání (LacusCurtius); neměň je bez důvodu.

## Na co se zaměřit
1. **`de` × sken řádek po řádku.** Pravopis (u/v, i/y, z/s, &, přízvuky, zdvojené souhlásky), rozepsané zkratky, vypadlá krátká slova, každé číslo a jméno, nadpis, první a poslední řádek. Hledej systematicky záměnu ſ/f, která dává existující slovo (*feroit × seroit, font × sont, foy × soy*) a c/e, u/n.
   **Chyby tisku zůstávají v `de` tak, jak jsou vytištěny**; opravuje se jen poškozené nebo posunuté písmo a mezery.
2. **`cs` × `de` větu po větě:** zápor a jeho rozsah, podmět (*il, ilz, iceulx, leurs, son* – hejtman, jeho lidé, nebo nepřátelé?), příčina × účel × podmínka (*pource que, affin que, pourtant que*), co patří k čemu v souvětí; nic nesmí vypadnout ani přibýt. Falešní přátelé v `ZADANI_AGENTUM.md`.
   Pak čeština: žádné galicismy, řetězy vedlejších vět ani kancelářské obraty. Neopravuj podle vkusu to, co je správně.
3. **Čti jako první čtenář:** nejdřív přečti `cs` dávky v kuse a zapiš si, co nedává smysl nebo si odporuje; teprve pak srovnávej. Hladká věta není důkaz, že je správně.
4. **Poznámky:** co stojí jen na obecné znalosti a není jisté, označ „patrně“ nebo škrtni; předlohu ověř v `<SCR>/lat/`. Zkrať dlouhé výklady, nevysvětluj, co už říká glosář, a neopakuj poznámku ze sousední strany (stačí odkaz `[[id|list …]]`). Místo, které je odhad, poznámku mít má.
5. **Návaznosti:** věta přes hranici stran musí jít v češtině přečíst plynule, i přes hranici dávky (sousední stranu jen čti; chybu na ní zapiš do zprávy).

## Zvlášť prověř (otázky z překladu, bez návrhu odpovědi)
| Strana | Otázka |
|---|---|
| titul, ctenari-1, -2, -5 | *bastillons*; čí jsou *desquelz* a *Esquelz*; zásada o budoucích případech; kdo jsou *anciens*, vztah *leur experience* |
| 001v, 002r, 006v, 007v | podmět v první větě 001v; co smí jen vítěz; *noz gentilz*; které námahy jsou „nesnesitelné“ |
| 009r, 010v | *ses espies*; *la force de ses ennemys sera grande*; přísloví |
| 011r, 011v, 012v | čí útok a kdo utekl; *le reste de ses bandes*; o které události s *Esclauons* jde |
| 013r, 014r, 017r, 018v | *vendu son amy*; koho lze *tuer comme bestes*; zápor u *aduerty*; *seront aduerties*, *séeller* |
| 020r–020v, 022v | koho zákon trestá a jak mu vojáci unikají; *des manifestes* |
| 025v, 030v, 031r, 033r | *iumens*; *lassez par gens fraiz*; *par leger droict*; *en faisant la cause* |
| 034r–034v, 035r–035v | kdo žádá a kdo povoluje příměří; kde má křičet přestrojený voják; porušené vazby |
| 039v, 041v–042r, 043v, 044r | vazba o Sertoriovi; *dissimuler*, *couurir*; kdo je pod koňmi; komu platí *admonnesteras*; *pape* |
| 045v, 046r | *garder la leur*; která obtíž je menší |
| 046v, 047v, 049v, 052v, 053v | kdo radil komu; kdo stál proti komu; *d'y faire moleste*; *chose nuyst*; *Ceste maniere de faire* |
| 054v, 055r | den druhý u Tamerlána (doslovný smysl a poznámka); *en vn autre liure* |
| 057r, 058r, 060r–060v | *presumer*, *te louer plus que nulz autres*; *le corriger*; *confusion*; kdo komu střílel dopisy |
| 062r, 063r, 064v | *la fortune fault*; *moins doutable*; co hejtman stvrzuje přísahou |
| 066r, 067v, 068v | dvojí zápor *que ce pendant n'y eust danger que*; *n'ayt*; *icelle ruyner* |
| 069r–069v, 070r | *Meronides* a smysl výroku; kdo přechází kde a kdy; *pour estre tel* |
| 073r, 073v, 074v | *leur taire*; zda Capua padla útokem; čím a odkud obránci střílejí |
| 075r–076r | uspořádání valů, věží, jam a kůlů; koho dát pobít; prapory |
| 076v, 077v, 078r | *garder perilz*; kdo pozná předem výsledek; k čemu patří příklad Karla VIII. |
| 079v, 080r, 080v | bod a sek, komu platí výjimka; záplavy; kdo ustupuje, kdo se „hanebně obrátí“ |
| 081r, 083v, 084r | Benátčané „jediní“; *vilainement*; *en la qualité*; čí koně |
| 085v, 086r | *conseilz*; co mají být rudé a proč |
| 087r–092r | trest a pachatel v každém ustanovení × Digesta 49.16 (`<SCR>/lat/dig4916.txt`); co říká d'Amboise a co předloha; zda poznámka netvrdí víc, než víme |
| 092v, 093r, 094v, 095r–095v | *que venir a l'impression*; čím je *ce faire*; setník; *bandes ieunes*; na kterých místech oděvu mají být znamení |
| 097r, 097v, 099r | *glasti contusi*; lučištníci × palné zbraně; *troncq* |
| 100v, 104v, 105r–105v | *moulles d'arbres* a postup stavby; komu *leur donnera grand signe*; *au plus loing de sa pensée* |
| 106r, 106v–107r | *compenser*; výkupné; postup losování |
| 108r–108v, 109r | postup lsti na moři; *ton egal*; *s'en leur remonstrant* |
| 110r–110v, 111r, 111v | co si mají odložit; *deffence & garde*; stavba desetiverší, kdo doprovází koho; tiráž |

## Postup a výstup
- Edituj jen své strany, glosář a `kniha.yaml` jen čti. Po každé straně ulož `stav: zkontrolovano`; `overeno_clovekem` zůstává `false`. Necommituj, další agenty nespouštěj, příkazy nenechávej viset na pozadí.
- Nakonec `python -I -X utf8 nastroje/over_strany.py knihy/amboise-1552 <id …> --prisne` (0 chyb) a `python -I -X utf8 nastroje/over_glosar_odkazy.py knihy/amboise-1552` (na svých stranách 0 nefunkčních odkazů).
- Zpráva `zdroje/kontrola/revize-<dávka>.md`: počty oprav podle druhu, důležité opravy (před → po, důvod), **sporná místa k rozhodnutí člověkem** (strana, FR + CS + důvod), nejistá čtení, tiskové chyby, neověřená fakta, nejednotnosti přes hranici dávky, návrhy hesel.

| Dávka | Strany | Zprávy překladu |
|---|---|---|
| V1 | titul, ctenari-1–5, 001r–008v | A |
| V2 | 009r–021v | A, B |
| V3 | 022r–034v | B, C |
| V4 | 035r–047v | C, D, E |
| V5 | 048r–060v | E, F |
| V6 | 061r–072v | F, G |
| V7 | 073r–083v | G, H |
| V8 | 084r–096r | H, I |
| V9 | 096v, 098r–105v, 107r–111v | J |
| V10 | 097r, 097v, 106r, 106v | X |

# Druhé kolo revize (celá kniha)

Všechny strany už jednou revizí prošly (`stav: zkontrolovano`, dávky V1–V10). Druhé kolo dělá jiný agent s jinými hranicemi dávek. Platí všechno výše; navíc:

- **Čti jako první čtenář.** Nejdřív přečti jen `cs` celé dávky v kuse a zapiš si, co nedává smysl, zní jako doslovný převod nebo si odporuje s jinou stranou.
  Teprve potom porovnej `cs` × `de` větu po větě. První kolo našlo nejvíc chyb v rozsahu a významu záporu, v tom, kdo co dělá a čeho se týká zájmeno, v účelu × důsledku × příčině a ve vypadlých krátkých slovech.
- **`de` × sken:** první kolo četlo řádek po řádku a chyb v přepisu téměř nenašlo. Teď ověř na skenu každé číslo, jméno, nadpis, první a poslední řádek strany a každé místo, kde ti francouzština nebo překlad nesedí;
  k tomu nejméně dvě strany dávky přečti celé namátkou. Najdeš-li na nich chybu, přečti celou dávku. Chyby tisku zůstávají.
- **Sporná místa** svých stran v `SPORNA_MISTA.md` posuď znovu a nezávisle. Umíš-li je rozhodnout z textu nebo z jiného místa knihy, rozhodni a zdůvodni to ve zprávě; jinak je nech. Závazná sjednocení výše neměň, námitku napiš do zprávy.
- **Poznámky:** zkontroluj, že po opravách prvního kola odpovídají textu a netvrdí víc, než víme. Odkazy s čísly kapitol (Livius, Curtius, Plútarchos, Sallustius, Caesar, Plautus, Publilius Syrus) byly ověřeny v pramenech, neměň je.
- **Doplněná sjednocení:** *chasteaulx* = hrady; *l'office d'vn capitaine* = povinnost; je-li v poznámce zjevná tisková chyba (*vendu* místo *vengé*, *vilainement* místo *vaillamment*), překlad se řídí smyslem a poznámka uvede znění tisku.
- **Neměň, co je správně.** Každá změna musí mít důvod (chyba významu, čeština, termín, nejednotnost). Vkusové úpravy sem nepatří.
- `stav` už je `zkontrolovano`, postup z něj nepoznáš: do zprávy veď od začátku řádek `Hotovo: <id …>` a doplňuj ho po každé straně.
- Zpráva `zdroje/kontrola/revize2-<dávka>.md`: Hotovo; počty oprav podle druhu; věcné opravy (strana, před → po, důvod); rozhodnutá a zbylá sporná místa; nejednotnosti přesahující dávku. Opravy čistě stylistické jen počtem.

| Dávka | Strany |
|---|---|
| P1 | titul, ctenari-1–5, 001r–011v |
| P2 | 012r–025v |
| P3 | 026r–039v |
| P4 | 040r–053v |
| P5 | 054r–067v |
| P6 | 068r–081v |
| P7 | 082r–095v |
| P8 | 096r, 096v, 098r–105v, 107r–111v (až po V9) |
