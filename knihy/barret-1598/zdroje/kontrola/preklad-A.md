# Překlad – dávka A (titul, erb, věnování, vojakum, verse, str. 1–12)

Barret, *The Theorike and Practike of Moderne Warres* (Londýn 1598). Strany: titul, erb, venovani-1, venovani-2,
venovani-3, venovani-4, vojakum, verse, 001–012 (sken 0–19).
Stav: všech 19 stran s textem má `stav: prelozeno`. Strana venovani-4 (sken 5) je **prázdná**, ponechal jsem ji
nedotčenou (`chybi_original`, `bloky: []`). Viz níže. `over_strany.py … --prisne`: 20 stran, 0 chyb, 0 varování.

## Zdroj obrazu
IIIF archive.org vracel po celou dobu chybu 503. Text jsem proto přepsal z PDF v `raw/`, které jsem vykreslil přes
`pdftoppm` (PDF strana = sken + 1). Detaily (marginálie, sporná slova) jsem si zvětšil výřezy z vykreslení na šířku
3200 px. Obrázky `erb-1.jpg` a `znak-0.jpg` jsou proto výřezy z PDF, ne z IIIF. Zmenšil jsem je na šířku 1200 px
(znak 1020 px) a uložil v odstínech šedi. `erb-1.jpg` má 454 kB.
**Upozornění:** během práce se disk C: několikrát úplně zaplnil (0 B volných, nejspíš kvůli souběžným dávkám).
Všechny soubory jsem po zápisu ověřil `over_strany.py` a jsou celé.

## Titulní list (celý titul jedním řádkem)
THE THEORIKE AND PRACTIKE OF MODERNE WARRES, Discoursed in Dialogue wise. WHEREIN IS DECLARED THE NEGLECT OF Martiall discipline: the inconuenience thereof: the imperfections of manie training Captaines: a redresse by due regard had: the fittest weapons for our Moderne Warre: the vse of the same: the parts of a perfect souldier in generall and in particular: the Officers in degrees, with their seuerall duties: the imbattailing of men in formes now most in vse: with figures and Tables to the same: with sundrie other martiall points. Written by ROBERT BARRET. Comprehended in sixe Bookes. Ozar morir, da la vida. [tiskařský znak ANCHORA SPEI] LONDON, Printed for William Ponsonby. 1598.

Další údaje k `kniha.yaml`: na titulu je španělské heslo „Ozar morir, da la vida“ (odvážit se zemřít dává život).
Tiskařský znak ANCHORA SPEI patří Richardu Fieldovi, takže „[Richard Field]“ ve `vydani` sedí. Exemplář má
rukopisné přípisky: „416“ a „Johannes Busby miles / Cauendo tutus“. Na erbu je razítko British Museum.

## Přehled stran
- **titul** (sken 0): titul rozdělený na nadpis (úr. 1) a odstavce, heslo, znak `znak-0.jpg` a impresum.
- **erb** (sken 1): celostránkový erb Henryho Herberta, 2. hraběte z Pembroke (`erb-1.jpg`). Popis obsahuje podvazek
  HONI SOIT QVI MAL Y PENSE, wyvernu v klenotu, štítonoše (panter s plameny a ježatý tvor podobný dikobrazovi),
  heslo VNG IE SERVIRAY a čtyři odznaky v rozích.
- **venovani-1–2** (sken 2–3): věnování Henrymu, hraběti z Pembroke. Barret sloužil mezi cizími národy, píše pro
  nezkušené mladé šlechtice a knihu připisuje hraběcímu synovi.
- **venovani-3** (sken 4): celé druhé věnování Williamu Herbertovi, lordu Herbertovi z Cardiffu (vnuk 1. hraběte,
  synovec sira Philipa Sidneyho), sázené kurzívou.
- **venovani-4** (sken 5): **prázdná strana**, jen prosvítá text ze sken 4. Druhé věnování se celé vešlo na sken 4.
  Podle PRAVIDEL § 1 se prázdné strany nezakládají, proto **navrhuji smazat `strany/venovani-4.yaml` a odebrat ho
  z `predsadka` v kniha.yaml.** Ve stejném smyslu by se měly opravit `strany_poznamka` a `poznamky_k_prekladu`
  („venovani-3–4, sken 4–5“). Sám jsem tyto soubory neměnil.
- **vojakum** (sken 6): dvě oslovení. První je „TO ALL MEN OF WARRE IN GENERALL“, druhé „TO ALL GALLANT MINDED
  GENTLEMEN, and my good countriemen in generall“. Obě jsou nadpisy úrovně 1.
- **verse** (sken 7): báseň „William Sa. in praise of the Author and his worke“, tři šestiverší ve třech blocích
  `verse` a podpis.
- **001** (sken 8): **začátek knihy I**: nadpis úr. 1 „THE FIRST BOOKE OF WARRE DISCOVRSES AND MARTIAL DISCIPLINE.“
  Za ním **začíná první rozhovor**: nadpis úr. 2 „The first Dialogue:“. Kurzívní souhrn obsahu („Wherein is reasoned
  of …“) je samostatný odstavec, ne nadpis, aby obsah neměl dva nadpisy úrovně 2 za sebou. Rozhovor otevírá šlechtic
  zmínkou o hrozbě ze Španělska a z Irska a o příkazech k výcviku domobrany. Kapitán líčí španělskou hrozbu a
  připomíná Armadu z roku 1588.
- **002–004**: šlechtic se ptá, zda Španěl zaútočí znovu. Kapitán vykládá, že dlouhý mír plodí bezstarostnost.
  Následuje spor luk proti palným zbraním (dostřel 240 proti 400–480 yardům, salvy, jízda) a otázka černých sudlic a
  krátkých zbraní. Výsledek: síla šiku je pikenýr v půlzbroji. Na 100 mužů 25 mušket, 25 kalivrů, 40 pikenýrů,
  7–8 halapartníků a 2–3 štíty.
- **005–007**: nedostatky cvičících kapitánů domobrany a tři druhy spisovatelů o válce i čtoucích kapitánů. Příklady
  zpackaného výcviku (svinování do kruhu „ring“ a „counter-ring“). Přirozený sklon a zkušenost. Malá vážnost vojáků,
  špatné odvody smírčími soudci a výběr podle přízně. Války útočné a obranné.
- **008**: národy a podnebí (Vegetius), postava vojáka (Alexandr, Pyrrhos, Caesar). Na této straně **začíná druhý
  rozhovor**: nadpis úr. 2 „THE SECOND DIALOGVE;“ a odstavec „WHEREIN IS declared the generall parts, wished to be
  in a Souldier.“ Následují čtyři zásady vojáka.
- **009–012**: povinnosti vojáka: bázeň Boží, kamarádi, žádné hry, opilství ani smilstvo, příklady trestů
  (decimace, Aurelianus, Avidius Cassius, Pescennius Niger, Tamerlán; Řím 1527, Capua). Dále skromný oděv, poslušnost
  (Manlius Torquatus, Postumius), válka proti křesťanům, žold a vzpoury, kořist a milosrdenství při dobytí města,
  volba zbraně, buben, plavání, hlídky (Kapitol), věrnost a setrvání v setnině. Strana 012 končí v půli věty („he
  shall be esteemed a“) a 013 na ni správně navazuje.

## Nejistá čtení
- 010, marginálie „Yet places and times **vnmeete** to be respected.“ Ve skenu se čte „vnmeete“, smysl však žádá spíš
  „meete“. Přeložil jsem podle smyslu („je třeba brát ohled na místa a časy“).
- 010, marginálie „Aufidius.“ (OCR „Ansidius“): jen jméno na okraji, ponecháno.
- 005, marginálie „Trayning Captaines very skilfull, ought to prouide good officers.“: přeloženo volně podle textu.
- 003, marginálie „Bow men haue most vse in open field, and in set battels shot are vsed in all seruices.“: glosa
  je nejasná, výklad je v poznámce.
- Tiskové chyby jsou ponechány a vysvětleny: „Corslelts“ (004), „neuerthesse“ (007), „Officets“ (008),
  „souldior“ (012). Poškozené litery jsou čteny podle smyslu: „b:“ = be, „neithe“ (vojakum), „Put if“ = But if
  (011). Částečně zakryté „dedi[c]ate“ (venovani-1) je čteno jako „dedicate“.

## Sporná místa (EN – CS – důvod)
- „your archer shall hardly get one in fiue of a ready shot, nay happely scarce one“ (003) – „váš lukostřelec sotva
  získá oproti pohotovému střelci jednu ránu z pěti, ba snad ani jednu“. Formulace je eliptická. Výklad: lukostřelec
  nezíská na rychlosti ani jednu ránu navíc na pět výstřelů.
- „he that is curious in his gate and attire“ (010) – „kdo si zakládá na své chůzi a oblečení“. „Gate“ čtu jako
  gait (chůze, vystupování).
- „for not to be tatched a traytor“ (012) – „aby nebyl poskvrněn jménem zrádce“. „Tatched“ chápu jako fr. taché.
- „Pikes, halfe in front, halfe in traines“ (006) – „napůl do čela, napůl do týlu“. „Traine“ odpovídá Barretovu
  výkladu „from the front vnto the traine of the battell“.
- Mluvčí: v tisku stojí „Gentleman.“ nebo „Gent.“ a „Captaine.“, „Capt.“ či „Cap.“. V `de` je tvar podle tisku,
  v `cs` vždy „Šlechtic:“ / „Kapitán:“.

## Terminologie a návrhy do glosáře
**Rozpor:** glosář `en.yaml` vede heslo **kompanie ← Companie, company**, zadání (ZADANI_AGENTUM) však závazně určuje
band/company = **setnina**. Držel jsem se zadání (setnina {companie}/{Companies}). Doporučuji pro Barreta přidat
výjimku do knižního glosáře, jinak odkaz {company} povede na heslo „kompanie“.

Navržená hesla (knižní glosář `knihy/barret-1598/glosar.yaml` nebo `en.yaml`):
| id | cs | EN tvary | kategorie | pozn |
|---|---|---|---|---|
| kalivr | kalivr | Calliuer, Calliuers, Caliuer | zbraň | lehčí arkebuza jednotného kalibru, střílí se bez vidlice |
| musketa | mušketa | Musket, Muskets, musket | zbraň | těžká palná zbraň s vidlicí |
| musketyr | mušketýr | musketiers, Musketier | hodnost/zbraň | |
| arkebuza | arkebuza | hargubuze, Hargubuze, Harquebuze | zbraň | |
| arkebuzir | arkebuzír | hargubuziers, Hargubuzier | zbraň | glosář má jen tvary Harkabuzer… |
| sudlice | sudlice | Bill, Billes, Bills, blacke Billes, browne Billes | zbraň | černá/hnědá sudlice – natřené železo |
| prosivanice | prošívaný kabátec | Iacke, Iackes, Iacks | zbroj | prošívaný kabátec, někdy s plíšky |
| halapartna | halapartna | Halbard, Halbards | zbraň | |
| partyzana | partyzána | Partizan | zbraň | |
| stit | štít (rondel) | Target, Targets, target | zbroj | Target of proofe = odolný štít |
| odolny | odolný (zbroj) | of prooffe, of proofe, of Proof | zbroj | zbroj vyzkoušená zkušebním výstřelem |
| pikenyr-pulzbroj | pikenýr v půlzbroji | armed Pike, armed Pikes, armed Piks | hodnost | |
| strelci | střelci | shot | útvar | |
| luk / lucistnik | luk / lučištník | bowes, Bowes / bowmen, Archers | zbraň | |
| pistolnik | pistolník | Pistoletiers, Pistollier | jízda | |
| argoletyr | argoletýr | Hargulatiers, Harguluttier | jízda | |
| kopinik | kopiník | Lanciers, Launcier | jízda | |
| oddil | oddíl | troupe, troupes | útvar | |
| ctverec | čtverec (šik) | squares, squadrons | útvar | |
| prapor | prapor | Colours | korouhev | glosář má jen Ensigne |
| praporecnik | praporečník | Ensigne-bearer | hodnost | |
| hlidka | hlídka | Sentinell, Sentinels | stráž | |
| hlavni-straz | hlavní stráž | Corps de gard, Corps du guard | stráž | |
| kamizada | kamizáda | Camisada | taktika | noční přepad v košilích přes zbroj |
| kamarada | kamaráda | Camarada, Camaradas | útvar | skupina 11–12 vojáků se společným ubytováním |
| poplach | poplach | Alarme | stráž | |
| zakop | zákop | trench, trenches | opevnění | |
| buben | buben | Drum, Drumme | hudba | |
| konvoj | konvoj | Conuoyes | služba | |
| delostrelectvo | dělostřelectvo | Artillerie, artillerie | zbraň | |
| prulom | průlom | breach; batteries (= průlomy po dělostřelbě) | opevnění | |
| zold | žold | pay | správa | |
| lezeni | ležení | campe, Campe | ležení | Royall Campe = celé královské vojsko |
| general | generál | Generall | hodnost | už v glosáři |
| nejvyssi-kapitan | nejvyšší kapitán | Captaine generall | hodnost | |
| pluk | pluk | Regiment | útvar | |
| pelmel | pelmel | Pell-Mell | taktika | boj zblízka v tlačenici |

## Osoby a místa pro rejstřík
**Osoby:** Robert Barret; Henry Herbert, 2. hrabě z Pembroke; William Herbert (3. hrabě z Pembroke); William Herbert,
1. hrabě z Pembroke; sir Philip Sidney; Mary Sidney; William Ponsonby; Richard Field (tiskař, podle znaku);
„William Sa.“ (autor veršů, neidentifikován); Alžběta I.; Filip II. (Španěl); papež; Vegetius; Platón; Alexandr
Veliký; Pyrrhos; Julius Caesar; Gaius Marius; Valentinián I.; Maximinus Thrax; Niccolò Piccinino; Filippo Maria
Visconti; Tomyris; Kýros; Spargapisés; Aurelianus; Avidius Cassius; Pescennius Niger; Tamerlán (Timur); Karel
Bourbonský; Philibert z Chalon, princ oranžský; Odet de Foix, pán de Lautrec; Hannibal; Marcus Claudius Marcellus;
Titus Manlius Torquatus a jeho syn Titus Manlius; Geminus Maecius („Genutius Metius“); Postumius Tubertus
(„Tiburtus“) a Aulus Postumius; „Caius Sulpitius“; Marcus Manlius (Capitolinus); John Busby (vlastník exempláře).
**Místa a události:** Anglie, Wales a Marky, Cardiff, Wiltshire, Somerset, Ludlow (Rada pro Wales); Irsko
(devítiletá válka); Španělsko, Indie; Armada 1588; Řím (sacco di Roma 1527), Neapol, Capua, Placencie (Piacenza),
Lombardie, Milán, Arpinum, Cibalae („Sybaly in Hungaria“), Thrákie, Tusculum, Kapitol; Makedonci, Řekové, Římané,
Kartaginci, Skythové, Peršané, Galové, janičáři.

## Obrázky
- `knihy/barret-1598/obrazky/znak-0.jpg` – tiskařský znak ANCHORA SPEI z titulního listu (výřez z PDF).
- `knihy/barret-1598/obrazky/erb-1.jpg` – erb hraběte z Pembroke, celá rámovaná deska (výřez z PDF).
- Ozdobné lišty nad věnováními a nad začátkem knihy, koncovou vinětku (venovani-2) a zdobné iniciály jsem jako
  obrázky nevyřezal, jsou jen zmíněny v poznámkách. Pokud je chcete, navrhuji názvy `vineta-2.jpg`, `vineta-3.jpg`,
  `vineta-4.jpg` a `vineta-8.jpg`.

## Doplněk – str. 002 přeložena znovu
Str. 002 (sken 9) se omylem vyprázdnila a přeložil jsem ji znovu se stejným přepisem i překladem jako dříve.
Složené závorky jsem ponechal jen u tvarů, které rozšířený glosář zná: {Captaine}, {Calliuer}, {Musket}, {Corselet},
{Cannon}. Tvar „Cannon“ teď překládám podle glosáře jako „kanon“ (předtím „dělo“).
Glosář zatím nezná tvary Pyke, bowes, blacke Billes, Iackes, Caliuer, Pistoll, proto jsou bez závorek. Navrhuji
je doplnit: Pyke → píka (zbraň), bowes → luk, blacke Billes → sudlice, Iackes → prošívaný kabátec, Caliuer → kalivr,
Pistoll → pistole.
Na stranách 001–012 zůstaly závorky podle dřívějšího zadání (u všech termínů ze závazného seznamu), takže je kontrola
může zúžit podle nového glosáře.
