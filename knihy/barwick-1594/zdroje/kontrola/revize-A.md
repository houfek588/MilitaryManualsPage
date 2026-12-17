# Revize – dávka A (Barwick 1594): titul, u002r–u007r, 001r–004v

Strany: titul u002r u002v u003r u003v u004r u004v u005r u005v u006r u006v u007r 001r 001v 002r 002v 003r 003v 004r 004v
(20 stran, všechny `stav: zkontrolovano`, `overeno_clovekem: false`). Všechny strany jsem porovnal se skenem (IIIF, šířka 1100):
začátky a konce stran, hranice odstavců, marginálie, jména a čísla. `over_strany.py --prisne`: 0 chyb, 0 varování;
`over_glosar_odkazy.py`: 0 nefunkčních odkazů (556). Obrázek `znak-0.jpg` (tiskařský znak) je v pořádku, popis jsem nechal beze změny.

## Přehled oprav
| typ | počet | kde |
|---|---|---|
| přepis `de` (velké U černého písma/kurzívy → V) | 2 | 001r „Uictualles“ → Victualles; 004r „Uarmendois“ → Varmendois (obojí s poznámkou) |
| errata – chybějící poznámka doplněna | 1 | 002r: „44.“ stojí na ř. 6 listu 2 r (ne na 1 v, kde je také chybně číslo „2“); nová pozn. 2 „Errata opravují na *40*“, překlad sleduje opravu (40), poznámky přečíslovány; 003r: pozn. 3 doplněna o obecnou opravu „lieftenants“ → *leutenants* |
| věcné opravy překladu (smysl, podmět, vazba) | 9 | u005r (věta „not altogither for want of experience …“ – nedostatek zkušenosti nebyl „příčinou“, ale vysvětlení, proč dosud nepsal); u004v („they were the best shotte“ = zbraně, ne lučištníci; „byly příčinou“; vazba „by reson that … the enemies did ioyne“); u006r („jen kabátce“ – přidané „jen“ odstraněno, „doporučující listy“ → potvrzující listy); u006v („jen vydělanou kůží“ – přidané „jen“ odstraněno); 002r („no such matter touching the said Archers“ = lučištníci s tím neměli nic společného; „being doon in H. 8. his daies“ není příčina); 002v (pasáž „name such as by wrong instructions …“ – jde o případy, ne o osoby, které se „zmýlily“); 003r („the Admirall did proue my opinion“ = potvrdil); 004v (časová a příčinná vazba „before tenne daies, by leauinge his trenche open“) |
| doplněné odkazy `{…}` na hesla glosáře | 19 | titul {Archery}; u002v {Archerye}; u003r {Harquebuzies}; u005r {halfe Hakes}; u006r {Sallet}; u004v {Battell Axes}; 001r {Cros-bowers}; 001v {vantcarreres}; 002r {Speares}; 002v {Musketter}, {Cannonere}, {miner}, {trench maister}, {footemen}, {horsemen}, {mace}; 004r {trench maister} |
| odstraněný nesprávný odkaz | 1 | u003r „nejhorší střelná zbraň {shot}“ – heslo střelec nesedí na význam, závorka zrušena (poznámka vysvětluje) |
| stylistika (plynulost, slovosled, kalky) | asi 25 | u002v, u003r/u003v (hranice věty „my trauell … most happilye harboured“), u004r, u004v, u005r, u005v, u006r, u006v („doufám, že se to časem může a bude lépe uvažovat“), 001v, 002r, 002v („bodák“ → bodné ratiště, „jak se v jejich druhu patří“), 003v, 004r, 004v („kulkou“ → kulí, „zčistajasna“ → bez rozmyslu) |
| poznámky zpřesněné / zkrácené | 9 | u004v (vypuštěno vysvětlení Battell Axes – je v glosáři); u005r (TCP „tht“ = chyba přepisu, ne tisku); u005v (Angličané v Nizozemí už od 70. let jako dobrovolníci); u006r (šalíř – zkráceno, heslo glosáře); u006v (lučiště → dřevo na luky); 001v (citace nedokončené vazby); 002v (punching staffe, trench maister vypuštěn – glosář); 003v (pád Guînes: kolem 20.–22. 1. 1558 místo nejistých přesných dat); 004r (trench maister vypuštěn – glosář) |

Párování bloků jsem ponechal – odpovídá tisku (ověřeno na skenech), hranice stran i slovo „nei-|ther“ (002r/002v) sedí.
Hranice dávky: 004v končí větou „… may be abused.“ a kustodou „The“; 005r začíná nadpisem „The second discourse.“ – návaznost v pořádku.

## Sporná místa k rozhodnutí člověkem
1. **u006v** – „to that end, our nation might once ioyne with them, for any harme that the arrowes could do, they would soon
   returne to gather grapes in Spaine.“ Podmět „they“ je nejasný: buď Španělé (utekli by domů sbírat hrozny), nebo
   Angličané (brzy by „sbírali hrozny“ ve Španělsku, tj. dobyli ho). CS ponechává nejednoznačnost: „při vší škodě, kterou
   by šípy mohly napáchat, by se brzy vrátili sbírat hrozny do Španělska.“ Návrh: ponechat, případně doplnit poznámku.
2. **001v** – „where encountering with the english light horsemen, the vantcarreres then did ouerthrowe them“ – doslova
   spíše „předjezdci [francouzští] je porazili“; CS sleduje Smytha (fol. 34 r), kde angličtí lehcí jezdci *byli* předjezdci:
   „střetli se s anglickými lehkými jezdci {light horsemen}, předjezdci {vantcarreres} [doprovodu], a porazili je“. Ponecháno.
3. **002r** – překlad sleduje errata („40 na jednoho“ místo tištěného „44.“). Pokud má překlad zůstat u tisku, změnit
   v `cs` 40 → 44 (poznámka 2 to vysvětluje v obou případech).
4. **002v** – „punching staffe“: přeloženo „bodné ratiště (*punching staffe*)“; přesný druh jezdecké zbraně nejistý
   (krátké bodné kopí?). Navrhuji ponechat bez hesla.
5. **u003r** – „in the behalfe of your Honors duetifull and obedient Souldiour“ přeloženo „vydat jménem povinného
   a poslušného vojáka Vaší Milosti“; možné i „ve prospěch“. Ponecháno.
6. **u005r pozn. 2** – sir Peter Mewtas „později guvernér Guernsey“ – údaj jsem neověřil; případně zkrátit na
   „dvořan Jindřicha VIII. a kapitán arkebuzírů ve 40. letech“.

## Nejistá čtení
Žádná nová. Ověřeno ve skenu: 002r „44.“ na ř. 6 (errata fol. 2), 003v „Guines“ v textu × „Guynes“ v marginálii, 004r
„Varmendois“ kurzívou, 001v číslo „2“ v záhlaví rubu listu 1. Rozdíly TCP × sken ze zprávy překladatele (u005r „that“,
„same“; u005v „my selfe“; 002v „fewe with all“) potvrzuji.

## Návrhy do glosáře (en)
| id | cs | tvary | kategorie | pozn |
|---|---|---|---|---|
| vojenska-kazen | vojenská kázeň | Marshall Discipline, Martiall Discipline | obecné | u002v, 003r; dobově „válečné umění, vojenský řád“ |
| olovena-palice | olověná palice | Leade malles | zbraně | u004v; kladivo s olověnou hlavou (lučištníci u Azincourtu) |
| velitelska-hul | velitelská hůl | leading staffe | zbraně | 002v; krátké kopí/partyzána důstojníka pěchoty |
| krouzkovy-klinek | kroužkový klínek | Gosset of Maile, gusset of maile | zbroj | 001v; u Smytha 034v |
| vystrazny-ohen | výstražný oheň | Beaken, beacon | obecné | 001v |
| stavitel-opevneni | stavitel opevnění | fortefier | osoby | 002v; alternativně přidat tvar k heslu inženýr |
| (doplnit tvar) šik / bitva | – | Battailes (u003r = bitvy) | – | jen upozornění: tvar „battaile“ v glosáři vede na šik, u Barwicka často = bitva; odkaz proto nedávat |

Osoby a místa pro rejstřík: beze změny proti zprávě překladatele (`preklad-A.md`).
