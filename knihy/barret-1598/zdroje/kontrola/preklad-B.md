# Překlad – dávka B (str. 013–032, sken 20–39)

Všech 20 stran: přepis ze skenu (OCR jen ke kontrole), překlad, `stav: prelozeno`, `overeno_clovekem: false`.
`python -I nastroje/over_strany.py knihy/barret-1598 013 … 032 --prisne` → 0 chyb, 0 varování.

Skeny: IIIF (`iiif.archive.org`) při práci vracel HTTP 503, proto jsem použil
`https://archive.org/download/<id>/page/n<sken>_w1600.jpg` (≈ 2040 × 3200 px) a výřezy okrajů jsem dělal lokálně (PIL).

## Přehled stran
- **013–014** (konec 1. knihy): závěr výkladu o vlastnostech vojáka – jídlo a spánek, válečná cvičení ve volném čase,
  čtení dějin, sledování řádu vyšších důstojníků, válečné povolání jako základ šlechtictví; šlechtic namítá, že tolik
  vlastností se v jednom člověku nenajde; kapitán hájí vzdělaného vojáka (Themistoklés, Alkibiadés, Alexandr, Caesar,
  Scipio). Na str. 14 „The end of the first Booke.“ a viněta (blok `obrazek`, `vineta-21.jpg`).
- **015**: **začátek 2. knihy** („THE SECOND BOOKE …“, úr. 1), **The first Dialogue** (úr. 2) s podtitulem
  „Wherein is declared … from the Caporall to the Captaine of Infanterie“ (úr. 2). Organizace královského vojska
  (generál, generální polní maršálek, generální kapitáni jízdy a dělostřelectva, tercia/pluky, setniny, nejvyšší
  šikovatelé), velikost setniny, důstojníci setniny, dělení na squadry.
- **016–018**: „The Caporall his election and office“ – kaprál, hlídky, heslo, ztracené hlídky, kontraobchůzka,
  camarada a cabo de camara; **018** „The Sergeant of a Band, his election and office“ – šikovatel, soupis zbraní,
  řazení setniny, bubnové signály.
- **019–022**: šikovatel (dokončení), výzbroj (milánská půlzbroj, burgoneta, halapartna/partyzána); **019** „The
  Ensigne-bearer or Alferes …“ – praporečník, předání praporu, původ slov ensigne/vandera/colours, příklad z dobytí
  Mahdíe 1550 (bratři Moreruelové), chování praporu na pochodu a v šiku, abanderado, prapor jako azyl (Brescia);
  **022** „The Lieutenant his office and duty“.
- **023–030**: **023** „The Captaine of Infanterie, his election and office“ – jmenování kapitánů, kritika volby
  oblíbenců, postup hodnostmi; odbočka o Anglii (veteráni z Nizozemí a Francie, přehlídkoví komisaři hrabství,
  výměna luků a sudlic za píky a muškety, náklady 30–40 šilinků, dávky farností, obecná zásoba); **026–030** vlastnosti
  a povinnosti kapitána, složení setniny (na 100 mužů 40 pikenýrů, 10 halapartníků, 25 mušket, 25 kalivrů), důstojníci
  setniny o 300 mužích, kapitánovo družstvo, výcvik (pochodové obrazce S, D, G), kázeň na pochodu, výzbroj kapitána,
  řečnictví, žold. Na str. 30 „The end of the second Booke.“
- **031**: **začátek 3. knihy** („THE THIRD BOOKE …“, úr. 1), **The first Dialogue** (úr. 2) s podtitulem o římské
  legii, řecké falanze a výcviku (úr. 2); úvodní repliky.
- **032**: římské vojsko – velité a těžkooděnci, jejich zbroj, legie, kohorty, centurie, manipuly, hastáti, principové,
  triariové.

## Odchylky od zadání / k rozhodnutí koordinátora
1. **Nadpisy úřadů** („The Caporall his election and office.“, „The Sergeant of a Band …“, „The Ensigne-bearer or
   Alferes …“, „The Lieutenant his office and duty.“, „The Captaine of Infanterie …“) – tisk je má jako samostatné
   kurzívní nadpisy uprostřed sazby. Zadání tvrdí „Jiné nadpisy tisk nemá“, ale tyto skutečně existují; dal jsem je
   jako `nadpis` **úrovně 3** (pod rozhovorem). Prosím sjednotit ve všech dávkách (úroveň 3 je jinak vyhrazena obrazcům).
2. **Samostatný řádek „Gentleman.“** nad první replikou rozhovoru (str. 15, 31) – sloučen do repliky
   (`de`: „Gentleman. CVrteous Captaine …“, `cs`: „Šlechtic: …“), vysvětleno poznámkou. Iniciála doplněna podle § 2
   („CVrteous“, „FRiendly“).
3. **„The end of the … Booke.“** jako `odstavec` (ne nadpis). Viněta na str. 14 jako `obrazek` `vineta-21.jpg`
   (výřez z lokálního snímku šířky 2051 px, proto jen ≈ 810 px široký; po obnovení IIIF lze nahradit kvalitnějším).
   Ozdobné lišty nad nadpisy knih (str. 15, 31) a iniciály jsem jako obrázky nezakládal, jen zmínil v poznámce.
4. **company / band = setnina** (závazné podle zadání), ale glosář `en.yaml` má `kompanie: [Companie, Companye,
   company]` – odkaz `{company}` tak na webu vede na heslo „kompanie“. Navrhuji pro Barreta výjimku v knižním glosáři
   (company/band → setnina).
5. **Campe** – zadání: Campe = ležení. U Barreta (podle špan. *campo*) často znamená **celé vojsko** („all Campes are
   framed of Men…“, „A Royall campe“, „the Campe is deuided into … Regiments“). Tam jsem přeložil „vojsko {Campe}“
   a vysvětlil v pozn. (str. 15, 16, 23); kde jde o tábor, „ležení“.
6. **Campe-maister = polní maršálek** (závazné) – u Barreta je to ale velitel jednoho tercia/pluku (= Colonell, viz jeho
   slovníček). V textu „polní maršálek {Campe-maister} neboli plukovník {Colonell}“ zní česky zvláštně; ponechal jsem
   závazný termín + vysvětlující poznámku (str. 15). „Campe-master generall“ = „generální polní maršálek“.
   Ke zvážení: pro Barreta „Campe-maister“ = „mistr pole“ / „plukovník (maestre de campo)“.
7. **Squadra / Squadron**: Barret užívá „Squadron“ i pro kaprálovo družstvo (25 mužů). Kde jde o squadru, překládám
   „družstvo“ ({Squadras}, {Squadron}), kde o šik, „šik“. Vysvětleno na str. 15, 16, 18.

## Nejistá čtení a vady skenu
- **Str. 25 (sken 32)**: vnitřní okraj je na mikrofilmu vybledlý; začátky prvních 7 řádků („world)“, „same“,
  „nish“, „able“, „dis-|proued“, „fa-|uouring“, „for“) čteny ze slabých stop a ze souvislosti (pozn. 1 na str.).
- **Str. 17**: „Coutraround“ – tisková chyba za „Contraround“; ponecháno v `de`, vysvětleno.
- **Str. 19**: „Rāpier“ (tilda) rozepsáno „Rampier“.
- **Str. 29**: „good: which“ – interpunkce za „good“ rozmazaná (dvojtečka/středník); „Compañie“ s kaňkou čteno „Companie“.
- **Str. 23**: „Sergeant to be Ensigne-bearers“ (jedn. č. v tisku) ponecháno.
- **Str. 26**: marginálie „Similis similem sibi querit“ (tak v tisku, za *quaerit*).
- Slova přes hranici stran: „em-|battelling“ (17/18) → celé na str. 18; „Mo-|derne“ (31/32) → celé na str. 32;
  kustody („wauering“, „with“, „passing“, „filch“, „world)“, „Capt.“, „either“, „our“, „THE“) vynechány.

## Sporná místa
- Str. 13: „yet let him procure to preuent time herein“ → „ať se však v tom snaží čas předběhnout [a najíst se,
  dokud může]“ – doplněk je výklad.
- Str. 14: „which you seemed to dislike in our booke Captaine at the first“ → „zprvu na našem knižním kapitánovi“ –
  narážka na „reading Captaines“ z 1. knihy (str. 5); možné i „v naší knize, kapitáne“ (oslovení), ale chybí čárka.
- Str. 18: „a Call, a Troupe, a March …“ – „Troupe“ přeloženo „shromáždění k pochodu“ (víření k seřazení oddílu).
- Str. 20: „or if to run in array“ → „nebo když se má v šiku vyrazit do útoku“ – nejasné.
- Str. 20: „Vanderas, from the Almaine word Vanderen“ – Barretova etymologie; ponecháno.
- Str. 21: „not to campear it, or pitch it on the ground“ → „ne jej opírat nebo zarážet do země“.
- Str. 22: „Lord Lewes Tearts“ (Brescia) – identifikace nejistá, navrhuji Luis Icart (Ycart), velitel císařské
  posádky v Brescii 1516.
- Str. 23: „the rising of the Vlishingers“ – vyloženo jako povstání Vlissingenu (duben 1572).
- Str. 24: „As good neuer a whit, as neuer the better“ – přísloví, přeloženo volně.
- Str. 25: „Lieutenants of euery shire“ = lordi místodržitelé hrabství (ne poručíci) – bez `{}`, aby se neodkazovalo
  na „poručík“.
- Str. 32: Barretovo dělení centurie na 4–5 „manipulů“ neodpovídá antickým pramenům – ponecháno, vysvětleno.

## Návrhy do glosáře (`knihy/barret-1598/glosar.yaml` nebo `glosar/jazyky/en.yaml`)
| id | cs | anglické tvary | kategorie | pozn |
|---|---|---|---|---|
| setnina (výjimka) | setnina | company, companie, band, bande, foot-band | útvar | u Barreta místo „kompanie“ |
| kapral | kaprál | Caporall, Caporal, Corporall, Cabo de squadra, Cabo de esquadra | hodnost | velitel squadry (20–25 mužů) |
| cabo-de-camara | cabo de camara | Cabo de Camara, Capo de Camara | hodnost | zástupce kaprála, velitel camarady (10–12 mužů) |
| camarada | camarada | Camarada | útvar | polovina squadry, společné ubytování |
| squadra | družstvo | Squadra, Squadras, esquadra | útvar | odlišit od squadron = šik |
| alferes | alféres / praporečník | Alferes, Alferez, Alterez, Ensigne-bearer | hodnost | |
| abanderado | abanderado | Abanderado, Abanderados | hodnost | nosič praporu místo praporečníka |
| corps-de-guard | hlavní stráž | Corps de guard, Corps de gard, Corps de garde | stráž | |
| hlidka | hlídka | Sentinell, Sentinels | stráž | |
| ztracena-hlidka | ztracená hlídka | forlorne Sentinell | stráž | bez hesla, nejblíže k nepříteli |
| kontraobchuzka | kontraobchůzka | Contraround, Contra Round, Coutraround | stráž | kontrola stráží i obchůzek |
| heslo | heslo | Word, watch Word | stráž | |
| bisognio | nováček | Bisognio, Bisognios | voják | |
| kalivr | kalivr | Calliuer, Calliuers, Caliuer | zbraň | lehčí arkebuza jednotného kalibru |
| musketa | mušketa / mušketýr | Musket, Muskets | zbraň | |
| vidlice | vidlice (muškety) | rest | zbraň | |
| burgoneta | burgoneta | Burgonet | zbroj | |
| salir | šalíř | Cellat, sallet | zbroj | |
| partyzana | partyzána | Partizan, partizans | zbraň | |
| stit | štít | Target, targets of proof | zbroj | of proof = neprůstřelný |
| generalni-kapitan | generální kapitán | Captaine generall | hodnost | i „… of the Cauallerie / Artillerie“ |
| generalni-polni-marsalek | generální polní maršálek | Campe-master generall | hodnost | špan. maestre de campo general |
| generalni-nejvyssi-sikovatel | generální nejvyšší šikovatel | Sergeant Maior Generall | hodnost | |
| tercio | tercio | Tertio, Tertios | útvar | španělský pluk |
| kvartyrmistr | kvartýrmistr / furýr | Harbenger, harbinger, Furrier | úřad | |
| prehlidkovy-komisar | přehlídkový komisař | Muster-master, Muster-maister | úřad | v hrabstvích instruktor domobrany |
| ranhojic | ranhojič | Chyrurgian | úřad | |
| velitel-zvedu | velitel zvědů | Scout-maister | úřad | |
| velitelska-hul | velitelská hůl | leading-staffe | zbraň/odznak | |
| polovicni-pika | poloviční píka | halfe-pike | zbraň | |
| sance | šance | skance | opevnění | |
| zaloha | záloha (léčka) | Ambuscado | taktika | doplnit k „léčka“ |

## Osoby a místa (rejstřík)
Pyrrhos (str. 13); Themistoklés, Alkibiadés, Alexandr Veliký, Caesar, Scipio (14, 30); Karel V., Juan de Vega
(místokrál sicilský), García de Toledo, kapitán Moreruela (20); Lewes Tearts (Luis Icart?) (22); Cato Uticensis,
Jiří Kastriota Skanderbeg, Hannibal (30); Polybios (pozn. 32).
Místa: Milán (19), Mahdía / „Aphrica in Barbarie“ (20), Brescia (22), Vlissingen / Flushing (23), Nizozemí, Francie,
Anglie (24, 25, 28), Sicílie (20), Španělsko (23).

## Obrázky
- `knihy/barret-1598/obrazky/vineta-21.jpg` – viněta na konci 1. knihy (str. 14).
