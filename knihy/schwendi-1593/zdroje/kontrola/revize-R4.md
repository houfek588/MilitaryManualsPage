# Revize R4 – str. 54–73 (skeny 64–83)

Stav: všech 20 stran `stav: zkontrolovano`, `overeno_clovekem: false`.
`over_strany.py 054 … 073 --prisne`: 0 chyb, 0 varování. `over_glosar_odkazy.py`: 0 nefunkčních odkazů.
Postup: každá strana porovnána s celým skenem (1100 px), sporná slova ve výřezech v plné šířce. Kromě toho
jsem strojově porovnal `de` s OCR BSB (znakový diff), abych našel vynechávky. Žádný odstavec ani řádek nechybí.

## Přepis (`de`)
| Str. | Oprava |
|---|---|
| 059 | *Stosset als dann eins mals vmb* → **Stossets** (sken i OCR „Stoſſets“). |
| 063 | *sondern der Feldtherr* → **sondem** podle tisku (výřez: zřetelně „ſondem“). Je to tisková chyba, proto je u ní poznámka. Stejně se v knize zachází s *bremmen* (53), *Satt* (64) a *Währen* (61). |

Párování odstavců, iniciály (*WAnn* 63, *DA* 64, 66, *MIt* 65), nadpisy (úroveň 2) a `pokracovani` (54, 56–64,
67–73) odpovídají tisku. Ověřil jsem slova přes hranici stran: *belä-|gern* (55/56), *zu ero-|bern* (58/59),
*Et-|wan* (61/62), *er be-|sorgen* (72/73) a *sonder-|lich* (73/74).

## Překlad – věcné a stylistické opravy (výběr)
- 054: *sprengen* = „odstřely“ (dřív „podkopy“). *da man sich schon sonst vom Feind nit besorget* = „i když se
  [obléhatelé] jinak nepřítele obávat nemusejí“ (dřív nejasné „když se jinak nepřítele už neobávají“).
  *in die Harr* = „nakonec“. *Verrähterey oder Parthey* = „tajně připravenou zradu nebo svou stranu“.
- 055: *wie er jhnen … möge abstricken* = „obleženým“ (dřív „mu“). *Feur in die … Munition stecken* = „zapálil …
  [zásoby] munice“. Vyzvání ke vzdání: odstraněno zdvojené „místo“. Rozdělení věty na hranici 55/56 je teď plynulé
  („a je proto nesnadné / je obléhat a obehnat šancemi“).
- 056: Odstraněna zdvojená slovesa („Na více místech se mají stavět šance a postavit děla“). *Entsatzung* ve
  smyslu zálohy šance = „zálohu“ (s poznámkou).
- 057: *niemands bloß geben dörffe* = „nikdo se neodváží ukázat“ (dřív „nesmí“). *macht man die meist Hoffnung
  vnd Rechnung an die Ort* = „nejvíce se spoléhá a počítá s místy“.
- 058: „To jim přichází zatěžka“, *versetzen* = „nastavovat“. *Schlögen* = „třaskavé nálože“ (nová pozn.).
- 059: *die man nicht nemmen kan* = „které nelze [takto] zdolat“ (dřív „odvodnit“, což je výklad).
- 060: *gar genommen* = „úplně vyřazeny“.
- 061: Doplněn podmět („[útočník] zaměří“) a předmět („[svou minu] zapálí“).
- 062: *das Geschütz stäht arbeiten* = „nechávají ustavičně střílet“.
- 064: *verglimpffen* = „omluvil“ (dřív „zmírnil“). *fürzukommen, damit sie nicht zerlauffen* = „postaral se,
  aby se snad nerozprchli“ (dřív s dvojím záporem).
- 069: „Dále [se určí lidé] …“, „zatlouct“. Na hranici 69/70 je věta teď gramaticky spojená („… postoupí blíže
  a chce se zmocnit …“).
- 070: *zu viel vberlegen* = „je nad ně příliš silný“ (dřív „nadřazen“). *Das wehret … so lang es mag* = „I to
  však vydrží jen do času“.
- 072: *Stürm verleurt* = „několik útoků prohraje“. *etwa* = „někdy“ (dřív „nezřídka“).
- 073: *auffs sterben … entschleust* = „odhodlala k smrti a k tomu nejkrajnějšímu“. *zu der Entsatzung nicht
  kommen kan* = „nemůže-li přitáhnout k vyproštění“.

## Terminologie a odkazy `{}` (podle ZADANI_REVIZE)
- **{Feldtherr}** jsem doplnil při prvním výskytu na stránkách 54, 55, 57, 58, 62, 63, 64, 65 a 66. Poznámku 054/3,
  která vysvětlovala *Feldtherr*, jsem zrušil, protože ji nahrazuje heslo glosáře.
- **{Feldtobersten}/{Feldtoberst}** = polní hejtman doplněn na str. 55, 65, 66 a 73.
- **{Entsatzung}/{Entsetzung}** = vyproštění na str. 54, 55, 66 a 73. Poznámka 054/1 zrušena.
- **{Katzen}** = kavalíry na str. 56, 57, 58, 62 a 71, na 71 navíc {Cauallieri}. Poznámka 056/2 zrušena.
- **{Maurbrecherin}** (57) a **{Beuttmeister}** (65): poznámky zrušeny, protože glosář už oba tvary zná.
- **{Casematten}** (71): poznámka zrušena.
- **{Prouiand}/{Prouiandmeister}** doplněny na str. 63, 65 a 67.
- *Regiment* (54, 64) = vláda / správa, ponecháno bez odkazu.

## Poznámky
- Poznámky jsem přečísloval podle pořadí v textu (058, 063).
- Upravené poznámky, aby nevydávaly odhad za jistotu:
  - 060/3 (*Sturmmäntel*): bez tvrzení o podkopávání.
  - 070/1: „patrně … obdoba pozdější kryté cesty“.
  - 070/2: zkráceno.
  - 071/2: způsoby zjišťování podkopů. U *mit Nadlen an Seiten vberspannen* je teď výslovně uvedeno, že
    význam není jasný.
  - 063/4: „potupná“ místo „nejpotupnější“.
- Nové poznámky: 058/2 *Schlögen*, 063/2 *sondem*.

## Sporná místa (k rozhodnutí)
1. **063 *sondem*** (sken „ſondem“). Teď je to přepsáno podle tisku a vysvětleno poznámkou. Pokud chcete takové
   drobné chyby sazby opravovat potichu, vraťte *sondern* a poznámku 063/2 smažte.
2. **066 *Etwaun lasset man*.** Na výřezu se nedá spolehlivě rozlišit *Etwaun* a *Etwann*. Ponechán přepis
   překladatele *Etwaun*. Návrh: ověřit v jiném exempláři.
3. **060 *grünen Wällen*** = „zelené otýpky“ (*Wellen*, fašiny). Možné je i „drny“. Ponecháno s poznámkou 060/1.
4. **059 *grosse Entschüttung vom Geschütz*** = „velká palebná podpora z děl“ (doslova „vyproštění“). Ponecháno
   s poznámkou.
5. **067 *Dann der Feind / da man ein zeitlang mit jhm zuthun / frißt es alles weg*** = „Neboť nepřítel, má-li
   s ním člověk co dělat delší dobu, všechno pozře.“ Přeloženo doslova. Smysl je spíš „válka s nepřítelem
   všechno spotřebuje“. Ponecháno.
6. **056 *Entsatzung*** ve smyslu zálohy šance je přeloženo „zálohu“ bez odkazu `{}`, jen s poznámkou. Glosář
   heslo zná jen ve smyslu „vyproštění“.
7. **057 *sondern Edelleuten*** = „zvláštními šlechtici“ (šlechtici přidělení k dělům). Glosář má heslo
   *Edelmann vom Geschütz* = šlechtic dělostřelectva. Tvar tisku se s heslem neshoduje, proto bez odkazu,
   jen s poznámkou.

## Hranice dávek
- **053 → 054:** 053 končí větou *… Belägerung begebe.*; 054 začíná *Dann da verzehrt …* bez odsazení,
  `pokracovani: true`. Česky navazuje plynule. Na str. 053 (cizí dávka) jsou jen odkazy *{Feldoberst}*.
  *Feldherr* je tam bez `{}`, což může doplnit revizor R3.
- **073 → 074:** *sonder-|lich* je správně celé na 074. Česká věta navazuje („… i proti velké přesile, / zvláště
  proti Turkovi, bude …“). Bez nesouladu.

## Návrhy do glosáře (glosář jsem needitoval)
| id | cs | de (tvary) | kategorie | pozn |
|---|---|---|---|---|
| ochranny-stit (nové) | ochranný štít | Schirmmäntel, Schirmmänteln | obléhání | pohyblivá stříška či štít z prken a proutí, krytý kůžemi (60, 72) |
| utocny-stit (nové) | útočný štít | Sturmmäntel, Sturmmäntelen | obléhání | rozložitelná prkenná stěna opřená vidlicemi o val (60) |
| obkladni-zed (nové) | obkladní zeď | Futtermaur | opevnění | 59 |
| obranna-valka (nové) | obranná válka | Defensiffkrieg | strategie | 73 – soustava pohraničních pevností |
| zatlouct (nové) | zatlouct (dělo) | vernaglen | dělostřelectvo | hřeb do zátravky (69) |
| sikovatel / slechtic-delostrelectva (tvar) | šlechtic dělostřelectva | Edelleut (u děl), sondern Edelleuten | úřad | 57, 68 |
| val (tvary) | val | Wahl, Wähl, Wählen, Wahll | opevnění | ověřit, zda je tolerance odkazů zachytí |
| proviant (tvar) | zásobování proviantem | Prouiantierung | zásobování | 73 |
| zakopnik / sancir (tvar) | šancíř | Schantzbauren, Schantzbaurn | | tvar s -au- chybí (57, 59) |

Osoby a místa pro rejstřík: žádné jmenované osoby. Věcně: Turci (54, 59, 63, 74), vlašští stavitelé pevností
(70).
