# Překlad – dávka B (012r – 022v)

Londoño, *Discurso sobre la forma de reduzir la disciplina militar* (Brusel 1589). 22 stran `chybi_preklad` →
`prelozeno`, `overeno_clovekem: false`. Pole `de` beze změn (přepis dávky B odpovídá skenu; namátkově ověřeno
na sken-0056 vpravo a sken-0057 vlevo – „ſel ẽ canõ“, „monition“, „desponen“, „curuena“).
`python -I nastroje/over_strany.py knihy/londono-1589 012r … 022v --prisne` → 22 stran, 0 chyb, 0 varování;
`python -I nastroje/over_glosar_odkazy.py knihy/londono-1589` → 0 nefunkčních odkazů (424 odkazů).

## Obsah stran
- **012r** – holé píky uprostřed šiku; třetina setniny arkebuzíři, dutý čtverec setniny (3 řady po 18, dva rukávy
  po 50 arkebuzírech, kteří se stahují pod píky); moriony; arkebuza (jedna ráže, koule ¾ unce, hlaveň 4½ píďe).
- **012v** – rovná pažba, úderový zámek (serpentina de golpe), délka a nošení mečů; tercia proti legiím, početní
  stav legie podle Vegetia.
- **013r – 014r** – výčet římských hodností a funkcí (Vegetius II, 7–8: tribun, ordinarii, aquiliferi … candidati,
  munifices, primipilus, hastati, principes, triarii, centenarii, decani, řemeslníci legie).
- **014r – 015r** – úpadek tercií proti legiím: menší stav, zánik tří plukovníků, oslabená pravomoc mistrů ležení
  a kapitánů, ztráta příplatků při postupu; příplatky na návrh kapitánů; neposlušnost z odejmuté pravomoci.
- **015r – 017r** – úředníci podřízení mistru ležení: nejvyšší šikovatelé (a jejich poručíci), generální bubeníci
  a trubač, barachelové (capitanes de campaña), auditoři, biřici, žalářníci, kati; tresty (oběšení, stětí, ne
  mrskání a strappado); součinnost generálů při nepřijímání odsouzených; vrchní furýři; lékaři a ranhojiči.
- **017v – 019r** – úředníky má jmenovat mistr ležení; tercio aspoň 3 000 mužů s řemeslníky; dutý šik tercia na
  rovině (10 řad, 47 × 53, místo pro 890), rukávy, 200 mušketýrů na vidlicích; 100 lehkých jezdců, 12 koní
  a 12 soumarů na 100 mužů; 8 žen na 100 vojáků; 30 pacholků na 300 (53 na setninu).
- **019r – 019v** – proč ne samí arkebuzíři: 1 600 pikenýrů / 1 400 arkebuzírů, příplatek 1 escudo + toston,
  arkebuzírské setniny a jejich kapitáni.
- **019v – 021v** – výcvik podle Římanů (Vegetius I): vojenský krok, běh, skok, plavání, zbroj těžkooděnců
  a lehkooděnců, cvičení u kůlu, střelba, vyskakování na koně, pochody se zátěží; snášení útrap (Alexandr
  v Babylóně, Hannibal v Capui, Řím ve 2. punské válce).
- **021v – 022v** – lov jako příprava k válce (Xenofón, Filón); výsady vojáků: osvobození od daní, právo nosit
  zbraně a oděv, castrense bona; soudní pravomoc mistrů ležení není vázána územím (příklady Cambrésis – Špýr,
  Valenza – místokrál sicilský).

## Terminologická rozhodnutí
- Podle kniha.yaml a Vegy: maestre de campo = mistr ležení, sargento mayor = nejvyšší šikovatel, esquadra =
  desátka, hilera = řada, manga = rukáv, bagaje = zavazadla / soumaři (012r, 017v zavazadla; 018r, 018v soumaři),
  ventaja = příplatek (bez `{}`), vando = vyhláška (bez `{}`), entretenimiento = zvláštní služné.
- **escudo** jako mince (019r, 019v) bez `{}`; `{escudos}` jen u římských štítů (020v).
- **serpentina** (012v) = kohout zámku arkebuzy – bez `{}`, protože heslo glosáře serpentina je dělo.
- **atambores generales** = generální bubeníci (`{Atambores}`), **furrieres mayores** = vrchní furýři (bez odkazu –
  tvar furrier glosář nezná), **capitanes de campaña / barracheles** = polní kapitáni / barachelové (bez odkazu),
  **alguaciles** = biřici, **auditores** = auditoři, **moços** = pacholci, **mosquete / moxquetero** = mušketa /
  mušketýr (bez odkazu), **horquilla** = vidlice, **morrion** = morion.
- Římské hodnosti (013r – 014r) v latinské podobě (Aquiliferi, Tesserarii, Optiones …), ne v hispanizovaných
  tvarech tisku; pramen (Vegetius) v poznámce.
- Capitanes ve smyslu římských vojevůdců (021v) = vojevůdci, bez odkazu.

## Sporná místa (ES – CS – důvod)
- **012r** „se recojen solas picas de las dichas quatro frentes“ – „stáhnou se pod píky všech čtyř čel“. Čtu
  „so las picas“ (staré *so* = pod); totéž 018r „se recogiessen solas picas de la frente, y con la del esquadron“ –
  druhá část eliptická, přeloženo „pod píky čela a [ostatní] pod [píky] šiku“.
- **012r** „no es necessario sel en canon“ – tisková chyba za „ser el cañon“; přeloženo podle smyslu (poznámka).
- **012r** výpočet dutého čtverce (3 řady po 18) – 180 pikenýrů, místo „cien soldados“ uprostřed je jen přibližné.
- **012v** „Las serpentinas de golpe … desponen menos al disparar“ – „úderové kohouty … při výstřelu méně
  strhávají [zbraň z cíle]“; „desponer“ nejisté (snad „desapuntar“).
- **013r** „Campigenos, o Antesignanos, los por cuya obra y virtud cresçian los generos de los exercitos“ –
  přeloženo doslova „rozmáhaly druhy vojsk“; Vegetius má „exercitii genus crescit in campis“ (výcvik). Poznámka.
- **013v** „Soqueros“ – „ševci“ (snad zoqueros); nejisté.
- **014r** „quando se enuian de vna compañia arriuan a alguna faction o presidio“ – čteno „de vna compañia arriba“
  = víc než jedna setnina; přeloženo tak.
- **016r** „y en fin que quien passa punto“ – „a konečně že kdo vyklouzne, má vyhráno“; rčení nejasné.
- **017r** „el capitulo que trata de los Reguladores“ – „kapitola, která jedná o regulátorech“; takový oddíl
  v rozpravě není (grep celého `de` knihy), poznámka.
- **017v / 018r** „47. picas en alto, y 53. en hondo“ – „47 pík na šířku a 53 do hloubky“ (výpočet 2 491 − 891 =
  1 600 sedí); „dos mangas de cada otros tantos“ – „dva rukávy, každý ze stejného počtu“: z 658 zbývajících
  arkebuzírů vychází 2 × 329, ne 2 × 371 – v poznámce.
- **018r** „debria serlo en la caualleria“ – „by [tercio] mělo být [úplné] i co do jízdy“ – eliptické.
- **019r** „considerando bien esto, y las necessidades que pueden occurrir“ – visící vazba, přeloženo „[to je třeba]
  dobře uvážit …“.
- **019v** „no solo se les debria permitir tomarlos, sino que los capitanes se los diessen“ – přeloženo doslova
  („nejen dovolit vzít, ale kapitáni by jim je měli dávat sami, až budou nastupovat na místa arkebuzírů
  s příplatkem“); možná v tisku chybí zápor („no solo no …“), smysl pak: nedovolit, leda při obsazení místa.
- **020v** „debaxo de las offensiuas se rreparauan los de mas Soldados“ – „pod jejich útočnými [zbraněmi] se
  kryli i ostatní“; snad má být „defensiuas“, ponecháno podle tisku.
- **020v** „los criados de Oerano“ – „čeledíny, v létě“ (Verano; Vegetius I, 10).
- **020v** „mangas de palo“ – „dřevěné kyje“ (Vegetiovy clavae ligneae); doslova „dřevěné rukávy / násady“.
- **021r** „los actos de herir, y preparar“ – „úkony útoku i obrany“ (preparar asi za reparar).
- **021v** Alexandr „cinquenta dias en Babilonia“ – Curtius Rufus má 34 dní (poznámka).
- **022v** „Sancho de Mardones“, „Virrey de Sicilia“ – osoby neověřeny; v poznámce opatrně (Ferrante Gonzaga
  jen jako možnost).
- Napojení: 012r začíná „které obránci obvykle shazují“ (011v – dávka A – končí „y otras cosas“, v překladu
  nejspíš „… a jiných věcí,“); 022v končí „Tak se má postupovat“ → 023r (dávka C, přeloženo) „vždy; neboť …“.
  Na konci 022v jsem kvůli tomu doplnil sloveso „postupovat“.

## Návrhy do glosáře (glosar/jazyky/es.yaml nebo knihy/londono-1589/glosar.yaml)
| id | cs | tvary (es) | kategorie | pozn |
|---|---|---|---|---|
| profous (doplnit tvary) | profous / barachel | barrachel, barracheles, capitan de campaña, capitanes de campaña | hodnosti | velitel polní policie tercia |
| generalni-bubenik | generální bubeník | atambor general, atambores generales | hodnosti | hlavní bubeník tercia u mistra ležení, učí ostatní signály |
| furyr (doplnit tvary) | furýr / vrchní furýr | furrier, furrieres, furrier mayor, furrieres mayores | hodnosti | vrchní furýr tercia zabírá okrsek pro prapory |
| auditor | auditor | auditor, auditores | hodnosti / právo | vojenský soudce, přísedící mistra ležení |
| musketa, musketyr | mušketa, mušketýr | mosquete, mosquetes, mosquetero, mosqueteros, moxqueteros | zbraně | mušketa s koulí 1½ unce, střílí se z vidlice |
| morion | morion | morrion, morriones | zbroj | otevřená přilba s okrajem a hřebenem |
| vidlice | vidlice | horquilla | zbraně | podpěra muškety |
| pazba | pažba | caxa, curuena | zbraně | dřevo arkebuzy |
| kohout | kohout (zámku) | serpentina de golpe | zbraně | heslo serpentina (dělo) by mělo mít `bez_odkazu` pro tento význam, nebo knižní výjimku |
| lehka-jizda (doplnit tvar) | lehký jezdec | cauallos legeros | jízda | tvar „legeros“ chybí |
| pribehlik / alguacil | biřic | alguacil, alguaciles | právo | |
| prapor (doplnit) | praporečník | alphereses, alpherezes | hodnosti | tvar s ph u Londoña častý (014r) |
| mistr-lezeni (doplnit) | mistr ležení | maestre del campo, maestre de campo general (= generální mistr ležení) | hodnosti | |
| sarvatka (doplnit) | šarvátka | escaramucha, escaramuchas | služba | 012v |
| tribun | tribun | tribuno, tribunos | římské | |

## Osoby a místa (rejstřík)
Vegetius (pramen 012v – 021v), Alexandr Veliký, Babylón, Hannibal, Herkulovy sloupy, Capua, druhá punská válka,
Xenofón (Kynégetikos), Filón Alexandrijský (O životě Mojžíšově), Mojžíš, císař Karel V., Luis Pérez de Vargas,
Sancho de Mardones, místokrál sicilský (nejmenován), Cambrésis, Špýr (Espira), Valenza na Pádu, Itálie, Španělsko.

## Mimo dávku
`over_glosar_odkazy` v průběhu práce hlásil nefunkční odkaz na **039r** (`{'a v tak velikém mlčení, že bys
řekl': None}` – zřejmě chybně uložený verš jako slovník); v závěrečném běhu už 0 nefunkčních, takže ho dávka
D zřejmě opravila. 011v (dávka A) zatím `chybi_preklad`.
