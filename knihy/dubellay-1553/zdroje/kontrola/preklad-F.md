# Du Bellay 1553 – překlad dávky F (060v–072r)

24 stran (sken 128–151), všechny `stav: prelozeno`, `overeno_clovekem: false`.
`over_strany.py … --prisne`: 0 chyb, 0 varování. Přepis ze všech stran byl porovnán se skenem.

## Přehled
Všechny strany patří do kniha I, kap. VIII („Comment c'est qu'il fauldroit adiouter certain nombre de gendarmerie
auec chacune legion“, začíná na 59 v). Kapitola IX začíná až na 72 v (mimo dávku).

- **60 v – 64 v**: návrh postupu mladých šlechticů od 17 let: 2–3 roky jízdní arkebuzír → stradiot → lehký jezdec
  → 3–4 roky kyrysník. Výtky k úpadku šlechtické hotovosti (arrière-ban), protože se šlechta schovává do ordonančních
  rot. Dvakrát do roka přehlídky hotovosti, zabavení léna při nedostavení. Královské hřebčíny u prelátů, zákaz
  chovat mezky a hakené bez válečného koně, plemena koní pro jednotlivé druhy jízdy. Úřady „krátkého roucha“ jen pro ty,
  kdo prošli všemi čtyřmi stupni.
- **64 v – 67 r**: složení legionářské jízdní roty: hejtman, poručík, praporečník, korouhevník, kvartýrmistr,
  2 furýři, trubači, dekurioni (velitel na 9 mužů), 2 banderálové/vůdci; celkem 309 mužů. Výzbroj kyrysníka, lehkého
  jezdce, stradiota (zagaja) a jízdního arkebuzíra. Služné 3/4/5/7 écu měsíčně.
- **67 r – 70 r**: výtky k posádkám (garnisons) jako výpalnému, Ludvík XI. jako vzor. Výcvik pěšky ve zbroji, na
  dřevěném koni, přebrodění řek, kyrysníkům zakázat šarvátky (výrok barona de Gramont). Úkoly a výcvik jednotlivých druhů
  jízdy, pochodový pořádek roty na přehlídku.
- **70 v – 72 r**: ubikace jízdy v ležení: nadpis plánu (úroveň 3) na 70 v, **obrazec – plán ležení** o 660 krocích na
  71 r (`obrazky/obrazec-149.jpg`, výřez 1060 × 1125 px, zkontrolován). 71 v začíná nový odstavec (odsazení), kde
  je výklad rozměrů jízdní ubikace (240 kroků, ulice 40, čtvrti 100 × 100, díly 16 + mezery 5 kroků). Všechny součty sedí,
  ověřeno v poznámkách.

## Čtení ověřená ve skenu (oprava OCR)
- 60 v `ordonnance`, `ueulent`, `sagement`, `homes d'armes` (OCR „home“). 63 r `inconuenient`, `s'oze`.
- 64 v/65 r slovo `pas-|sons` rozdělené přes stranu: celé „passons“ je na 65 r (64 v končí „Or“). Stejně `aus-|si` (65 r/65 v)
  a `pour-|royent` (66 v/67 r).
- 66 r `a ueue couppee` (OCR „couppe“), `auantbras`. 66 v `manches` (OCR „maîches“), `a larcon` (tisk bez apostrofu, ponecháno).
- 67 r `bailler` (zvláštní ligatura „bæiller“). 69 r `courses` (OCR „causes“). 70 r `bagage` (OCR „bage“).
- 71 v `XL pas` (OCR „XI“), `distants`. 68 v `I'enten aussi` (OCR „Tentẽ“).
- Ponecháno podle tisku: `maindres` (61 r, = moindres), `les cent homes` s malým „les“ po tečce (65 r), `toutes & quantes fois auec qu'ils` (63 r).

## Sporná místa
- **Členění odstavců**: tisk v kap. VIII téměř neodsazuje, celé strany jsou jeden odstavec (`pokracovani: true`).
  Na 64 r („Pour retourner donc…“) a 68 v („I'enten aussi…“) by mohl začínat nový odstavec, ale odsazení není vidět, proto je
  text spojen. Jediný jistě odsazený začátek je na 71 v („Le quartier cy dessus…“).
- 64 r „pour **alleguer** ceulx qui trouueront ce terme trop long“ – čtu jako alléger: „abych vyšel vstříc těm…“ (poznámka).
- 65 v „gossets & **grands pieces**“ – „podpažnice a velké zesilovací pláty“; grand'pièce (grandguard) je jen pravděpodobný výklad.
- 66 r „salade … **a ueue couppee**“ – „šalíř s prořízlým průhledem“; přesný tvar nejistý.
- 68 r „armez en saincts Georges, & fournis d'escus comme chiens de pulces“ – „ozbrojeni jako svatí Jiříové a écu měli jako pes
  blech“; slovní hříčka escus = štíty i mince (poznámka).
- 69 r baron de Gramont, „lequel mourut au uoyage de Naples“ – identita a výprava (1494/95, nebo 1528) nejisté.
- 72 r „Le guidon … l'enseigne“ tu označují osoby (korouhevník, praporečník); `{enseigne}` u „praporečník“ odkáže na heslo
  „prapor“ – případně v glosáři doplnit poznámku, že enseigne a guidon znamenají i nositele.
- 71 r nápis plánu „Tranchees larges de lx. pas, Pour asseoir les guets…“ – doslovně „příkopy široké 60 kroků“. Patrně jde o volný
  pás uvnitř opevnění, výklad je v popisu.

## Návrhy do glosáře (glosar/jazyky/fr.yaml + zaklad.yaml)
| id | cs | francouzské tvary | kategorie | pozn |
|---|---|---|---|---|
| stradiot | stradiot | estradiot, estradiots | jednotky | Lehký jezdec albánsko-řeckého původu (it. stradiotto), s lehkým kopím (zagajou), mečem a palcátem; průzkum a šarvátky. |
| ordonancni-rota | ordonanční rota | ordonnance, ordonnances, compagnie d'ordonnance | jednotky | Stálé placené roty těžké jízdy zřízené Karlem VII. 1445. |
| slechticka-hotovost | šlechtická hotovost | riereban, arriere ban, ban et arriere ban | jednotky | Povolání lenní šlechty do zbraně (arrière-ban). |
| prehlidka | přehlídka | monstre, montre, monstres generales | zold | Přehlídka a kontrola mužstva, koní a zbroje spojená s výplatou žoldu. |
| dekurion | dekurion | decurion, decursion | velitele | Velitel dekurie (10 jezdců) u Římanů; u autora desátník jízdy. |
| dekurie | dekurie | decurie | jednotky | Desetičlenný oddíl jízdy. |
| banderal | banderál | banderal | velitele | Autorův název velitele 50 stradiotů nebo 50 jízdních arkebuzírů (= conducteur); it. banderale = praporečník. |
| vudce | vůdce (doplnit tvar) | conducteur | velitele | Viz banderál. |
| korouhev | korouhev | guidon, guydon | jednotky | Menší rozeklaná korouhev lehké jízdy. |
| korouhevnik | korouhevník | porte guidon, porte guydon | velitele | Nositel korouhve (guidon) v ordonanční rotě. |
| prapornik (doplnit) | praporečník | porteur d'enseigne | velitele | Doplnit tvar. |
| kvartyrmistr (doplnit) | kvartýrmistr | mareschal des logis | velitele | Doplnit francouzský tvar. |
| furyr (doplnit) | furýr | fourrier | velitele | Doplnit francouzský tvar. |
| tren (doplnit) | trén | bagage | jednotky | Doplnit francouzský tvar. |
| lehke-kopi | lehké kopí (zagaja) | lance gaye | zbrane | Kopí okované na obou koncích, 10–12 stop. |
| estok | estok | estoc | zbrane | Bodný meč na probíjení zbroje, vožený u sedla. |
| palcat | palcát | masse | zbrane | |
| kabaset | kabaset | cabasset | zbrane | Lehká otevřená přilba bez hledí. |
| lehky-kyrys | lehký kyrys | hallecret | zbrane | Lehká plátová zbroj trupu se šosy. |
| nakrcnik | nákrčník | gorgerin, haulcecoul | zbrane | |
| bardy | koňská zbroj | barde, bardez | zbrane | |
| posadka | posádka (ubytování) | garnison | lezeni | U ordonanční jízdy přidělené ubytování na účet obyvatel. |
| ubikace | ubikace | quartier | lezeni | Část ležení přidělená útvaru. |
| predjezdec | předjezdec | auantcoureur | jednotky | |
| zbroj-dily | železné boty, holenice, stehenice, šosy, podbradník, plátové rukavice, předloketnice, podpažnice, náramenní kryty | soullerets, grefues, cuyssots, tassettes, bauieres, gantelets, auantbras, gossets, espaulettes | zbrane | Části plátové zbroje (65 v, 66 r). |
| salir | šalíř (přilba) | salade | zbrane | Glosář má salade → přilba; zvážit heslo šalíř. |
| zold-sluzne | služné | gaiges | zold | Odlišit od žoldu (soulde) – plat. |

Užité překlady bez hesla: gendarmerie = kyrysnický sbor / kyrysníci, escoutes = naslouchací hlídky, coruees = pomocné služby,
escu = écu (mince), courtault = kurtál, hacquenee = hakené.

## Osoby a místa pro rejstřík
- Ludvík XI., francouzský král (68 r).
- Baron de Gramont (69 r).
- Neapol / Neapolsko – „voyage de Naples“ (69 r).
- Itálie, Italové (65 r – banderal), Španělsko (koně, 63 v), Turecko, Valašsko, Polsko, Chorvatsko (plemena koní, 63 v), Berberie (barbes).
- Francie (passim).
