# Dávka E – Vegetius 1529, sken 101–134 (051r–067v)

Přepis podle OCR BSB, každá textová strana porovnaná se skenem (výřezy sloupců 1100 px); dřevořezy popsány podle skenu
(otočené listy prohlédnuty v otočení IIIF). Všech 34 stran má `stav: prelozeno`, `overeno_clovekem: false`.
`over_strany.py`: 0 chyb, 26 varování „drevorez-… zatím neexistuje“ (výřezy dodá koordinátor);
`over_glosar_odkazy.py`: na stranách dávky 0 nefunkčních odkazů (3 zbývající jsou na 005v, 006r, 007v – jiné dávky).

## Přehled stran

| Strana | Sken | Obsah |
|---|---|---|
| 051r | 101 | konec kap. III/15 (výpočet šíře a délky šiků, pokračování z 050v – „fůß-“ / „knecht“ patří celé sem), **kap. XVI** (rozestavení jízdy, drungi, expediti velites), **kap. XVII** (zálohy za šikem; cuneus, forfex, serra, globus) |
| 051v | 102 | konec XVII, **kap. XVIII** (místa tří velitelů, barritus), začátek **kap. XIX** (jak čelit síle a lsti nepřítele) |
| 052r | 103 | konec XIX (výklad cuneus / caput porcinum, forfex ve tvaru V, serra, globus), **kap. XX** (sedm způsobů bitvy: 1.–3.) |
| 052v | 104 | konec XX (4.–7. způsob, závěrečné pravidlo), **kap. XXI** (nechat nepříteli cestu k útěku; Scipio) |
| 053r | 105 | konec XXI, **kap. XXII** (ústup od nepřítele, léčky, lesy, brody) |
| 053v | 106 | **kap. XXIII** (velbloudi, katafrakti), **kap. XXIV** (kosovozy, tribuli, sloni, clibanarii, velites, carroballistae) |
| 054r | 107 | konec XXIV, **kap. XXV** (když část vojska uprchne), **kap. XXVI** (obecná pravidla boje – začátek) |
| 054v | 108 | konec XXVI a **konec třetí knihy** (pravá dolní polovina sloupce prázdná) |
| 055r–067v | 109–134 | 26 celostránkových dřevořezů (každá strana jeden blok `obrazek`, soubor `drevorez-<sken>.jpg`) |

Dřevořezy: 109 potápěč; 110 koryto s háky (napříč stranou); 111 *tolleno* (zvedací vahadlo, IV/21); 112 trámy beranů
a vrtáků (IV/14); 113 pojízdný útočný most / rampa (napříč stranou); 114 útočné žebříky, hák, vidlice; 115 jehlanový
kozlík s bednou na rameni; 116 ježatý vůz s bodci; 117 podkovář, podkova s ozuby; 118 prkna s dlaby, dělený kotouč,
nádoba; 119 lana s háky u špalku; 120 kmeny s bodci na kozách; 121 řemeny, trojlístky, koule (snad plovací pás);
122 rám s vidlemi; 123 bojový vůz s děly (?) a kopími; 124 jehlanová pevnůstka s děly; 125 pojízdné štítové stěny se
střelci; 126 dělo na lůžku a svislý moždíř; 127 otočné osmihlavňové dělo; 128 zvedací kozlík nad dělem; 129 ježatá
zápalná koule, hlaveň, zápalné hrnce; 130 dělo ve srubu se zvedací stěnou; 131 puškaři u děla, moždíř na věžovém voze;
132 kosovůz shora (k III/24 „als du in den figuren sehen wirst“); 133 osmiboké těleso s bodci na kolech; 134 mřížové
mnohohlavňové dělo. **Žádný z dřevořezů nemá nápis**; pod rámy jsou jen signatury archů (K, K ij, K iij, L, L ij, L iij)
– v popisu zmíněny v závorce. Přiřazení ke kapitolám je u většiny nejisté a v popisech tak označeno.

## Vady tisku a skenu
- Sken bez vad: všechny listy přítomny, text 054v → 055r končí knihou III, dřevořezy nenavazují na text.
- 053r končí bez tečky („… die noch nit hinüber haben mügen komen“), ale věta odpovídá konci lat. III/22; 053v začíná
  nadpisem kap. XXIII – nejde o chybějící list.
- Listy 055v (sken 110) a 057r (sken 113) mají dřevořez otočený o 90° (napříč stranou).

## Tiskové chyby (v `de` ponechány, vysvětleny v poznámkách)
- 051r „hieß sey“ (za „hiessen“); „explicitos velites“ (lat. expeditos velites).
- 051v „gezenget reuter“ (asi „gezeüget“), „Forficem … ein ster genant“ (snad „scher“).
- 052r „vierschützigen hör“ (lat. quadro exercitu); „das der spitz … widerumb gemacht“ (chybí sloveso).
- 052v „weinung Scipionis“ (= meinung).
- 053v „waffeu“ (= waffen); iniciála „FReywagen“ (zkomolené, snad Streitwagen).
- 054r „sterit“ (= streit).
- 054v „mit gefürten spitzen“ (= gefierten, lat. quadrato exercitu).

## Odchylky od latiny (poznámky na stranách)
- 051r: 9 096 místo lat. 9 996 pěšáků (němčina vynechává „neunhundert“); nejasné „merlich“ (lat. tripliciter).
- 051r: „in den fordersten ort“ – lat. in cornibus (na křídla).
- 051r: vicarii/comites/tribuni vacantes → „grafen / fürwesern / fürmündern ledig vnd müssig“.
- 051v: **lat. imperitorum („nezkušených“) čteno jako imperatorum** – němčina tvrdí, že „velitelům náleží křičet
  zdálky“, latina naopak, že křičet zdálky je věc nezkušených a zbabělých.
- 052r: druhý způsob bitvy „schlecht“ (prostý) za lat. obliqua (šikmý); „eins schmids bůchlin“ = lat. libella fabrilis
  (tesařská libela čtená jako „knížka“).
- 052v: „der reitterey vnwissen“ = lat. rei militaris ignari (reitterey zde = vojenství).
- 054r: výčet „in armůt / vberfal oder erschreckung“ je přídavek k lat. cuius experimentum ante non ceperis.

## Sporná místa
1. 051r „wiltu aber merlich xx vnd einen fůß in die breyt zelen“ – přeloženo „Napočítáš-li však *merlich* dvacet
   jedna stop …“, slovo ponecháno v kurzívě s poznámkou. Možné čtení „nemlich“ (totiž) nebo zkomolení lat. tripliciter.
2. 051r „so schöne starcke rewttere komen“ – „schöne“ chápu jako „schon“ (i kdyby, lat. quamvis), přeloženo
   „i kdyby přišli silní jezdci“.
3. 051r „Aber das die schützen vnd die mitt pantzer vnd harnisch verwaret seind weit vnnder schweyffende“ – přeloženo
   podle němčiny „Střelci však a ti, kdo jsou chráněni pancířem a zbrojí, ať se pohybují dále v poli“; latina má
   qui loricas non habent (kdo pancíř nemají) – tisk zápor vynechává, uvedeno v poznámce 3.
4. 052r „Das ander bestreitten ist schlecht“ – přeloženo doslova „prostý“ s poznámkou (lat. obliqua).
5. 053r souvětí o pronásledování („das er den feind so er in seim zug betrogen wendet / vnd den feind vnder augen
   vnnd zůrucke wann sie schlaffen / vnd also beschliesse“) je syntakticky zmatené; přeloženo volněji podle smyslu.
6. 053v „mit kirissen“ přeloženo „obrnění jezdci“ (lat. catafracti); „die velites … am leibe trostlich“ jako „tělem čilí“
   (lat. corpore alacri).
7. Popisy dřevořezů 110, 115, 118, 119, 120, 122, 123, 133: účel strojů z obrazu jednoznačně neplyne, v popisu
   uvedeno „snad / určení je nejisté“.

## Terminologie (použito v dávce)
- spitz (acies) = šik (bez `{}` – glosář má „Spitzen, spitz“ jen pro *špice šiku*); ordnung = šik / útvar `{ordnung}`.
- hör = vojsko `{hör}`; zeug = vojsko (bez `{}` – glosářový „Zeug“ znamená výzbroj/dělostřelectvo); reisiger zeug = jízda.
- hauptman (dux) = velitel (bez `{}`, glosář vede hejtman); hauptleutte = velitelé; hörfürer = vojevůdce.
- Ritter/ritter = voják, ritterschafft = vojenství, wagenburg = ležení, rewter/reüter = jezdci, fůßknecht = pěšák/pěchota.
- krieger = bojovník (důsledně), streiter = bojovník.
- latinské termíny v kurzívě: cuneus, forfex, serra, globus, drungus, barritus, levis armatura, ferentarii, velites,
  tribulus, clibanarii, carroballista, fustibalus, funditores.

## Návrhy do glosáře (knižní vrstva vegetius-1529)
| id | cs | de (tvary) | kategorie | pozn |
|---|---|---|---|---|
| sik-acies | šik | spitz, spitze, spitzen, spytz | taktika | lat. acies; v této knize NE „špice šiku“ – vyžaduje přemapování tvarů ze `spice-siku` |
| klin | klín (cuneus) | Cuneus, Cuneum, cuneo, cuneos, Cunei | taktika | útvar zužující se dopředu; vojáci mu říkali caput porcinum (prasečí hlava) |
| nuzky | nůžky (forfex) | Forficem, forfex | taktika | šik ve tvaru V, zachycuje nepřátelský klín |
| pila | pila (serra) | Serra | taktika | útvar nejzdatnějších před čelem šiku |
| koule-globus | houf (globus) | Globus, globos, drumos | taktika | oddělený houf útočící z boku; *drungus* |
| roh-cornu | roh, křídlo (cornu) | cornu, Cornua, horn, hörner | taktika | lat. cornu – křídlo šiku |
| zaloha-hindhut | záloha | hindhůt, hinderhůt | taktika | `hinderhůt` je v glosáři (záloha) – doplnit tvar `hindhůt` |
| lehkoodenci | lehkooděnci | leuem armaturam, leuis armatura, leui armature, leuis armaturen | vojsko | lat. levis armatura |
| ferentarii | ferentariové | ferrentarios, ferrentarij | vojsko | lehcí vrhači, zahajující boj |
| velites | velites | velites | vojsko | lehcí mladí pěšáci |
| kyrysnik | kyrysník, obrněný jezdec | kürysser, kirissen | vojsko | lat. catafracti / clibanarii |
| stit (tvar) | štít | schilttenn, schiltte | výzbroj | doplnit tvary k heslu `stit` |
| vojak (tvar) | voják | Riter, riter, Ritten | vojsko | doplnit tvary k `vojak` (Ritten = tisková chyba) |
| jizda (tvar) | jízda / jezdci | reyter, reüttere | vojsko | doplnit k `jizda` |
| tribulus | ježatka (tribulus) | Tribulus, Tribulos | výzbroj | čtyřhrotá železná ježatka |
| kosovuz | kosovůz | Falcatos, falcatos, Freywagen | výzbroj | lat. quadrigae falcatae |

## Osoby a místa pro rejstřík
Osoby: Scipio (Africanus) – 052v; Antiochos (III.) – 053v; Mithridatés (VI.) – 053v; Pyrrhos – 053v; Hannibal – 053v;
Jugurtha – 053v. Národy: Lakedaimoňané (Lacones) – 051r; Kartáginci (Carthaginenses) – 051r; Římané – 051r, 053v;
Urciliani (Vrciliani) – 053v; Mazikové (Mahetes) – 053v. Místa: Afrika (Aphrica), Lukánie (Lucania), Numidie,
Orient – 053v.
