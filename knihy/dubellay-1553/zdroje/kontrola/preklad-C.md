# Překlad – dávka C (024r–035v), Du Bellay, Instructions sur le faict de la guerre

Strany: 024r–035v (24 stran, skeny 55–78), všechny `stav: prelozeno`, `overeno_clovekem: false`.
Kontrola: `over_strany.py … --prisne` – 24 stran, 0 chyb, 0 varování.
Originál: OCR e-rara (`zdroje/ocr_erara/0055–0078.txt`, text bez zalomení řádků) – každá strana přepsána a opravena
podle skenu (e-rara, šířka 1000 px). Strany 023v a 036r jen přečteny (sken 54 a 79) kvůli hranicím.

## Přehled stran a kapitol
- **024r–028r (kniha I, kap. II – pokračování)**, „Du nombre de gens qui pourroit estre leué en France …“ (nadpis kapitoly je
  na 023v, mimo dávku). Autor navrhuje držet místo velkého, špatně placeného vojska asi 25 000 pěších s přiměřeným žoldem,
  odvádět je postupně v pohraničních provinciích (Champagne, Burgundsko, Dauphiné proti Němcům; Languedoc, Guyenne
  proti Španělům), střídat odvody po 1–3 letech a odpočívající nechat cvičit doma; rozebírá kázeň (soudy plukovníků v poli,
  řádné soudy doma, příklad německých žoldnéřů pod profousem), nebezpečí lidových hotovostí (Tours, ordonance 1523),
  odpovědnost hejtmanů a obavu z moci plukovníků.
- **028r–031v, kap. III** „Comment c'est qu'il fauldroit leuer les gens, & les enroller, & des qualitez communement requises en
  un nouueau soldard“: hejtmani s pověřením a královským úředníkem odvádějí po biskupstvích / senešalstvích podle ohnišť
  (jako kdysi francs archers), výjimky (duchovní, šlechta, úředníci, šedesátníci), přednost majetným, věk 17–35 (Gracchus,
  Tacitus), užitečná řemesla, tělesná znamení (Vegetius), mravy, zaměstnání v míru, dostatek času na odvod.
- **031v–035v, kap. IIII** „Comment c'est qu'il fauldroit armer & embastonner les soldars selon la facon des anciens, &
  des modernes“: výzbroj římských velitů a těžkooděnců (Polybios), píka a štít, makedonská sarisa, dnešní zbroj (halecret,
  kroužková košile, kabaset), arkebuza a její zneužívání, halapartna, partyzána, luk a kuše (příklady z Turína a
  od Bicoccy), švýcarská píka a její napodobení (Novara, Marignano), autorův návrh zbroje a zbraní (pokračuje na 036r).

Celé strany jsou v tisku souvislý text bez odsazení odstavců; nové odstavce jsou jen za nadpisy kapitol (iniciály
POVR na 028r, APres na 031v). Všechny první bloky stran mají `pokracovani: true`.

## Hranice stran a kustody
- 023v → 024r: „… ne pourroit iamais suffire pour | tenir …“ (024r začíná „tenir“; cs „udržel …“ navazuje na „nestačil by …, aby“).
- 024v → 025r: rozdělené „addres-|seroit“ přesunuto celé na 025r.
- 025v → 026r: „ai-|grement“ celé na 026r. 027v → 028r: „osast“ na 028r. 030v → 031r: „expedient“ na 031r.
- 031v → 032r: „d'exami-|ner“ – celé „d'examiner“ přesunuto na 032r (031v končí „il sera bon“).
- 033r → 033v: „capitai-|nes“ celé na 033v. 033v: „& l'ar-“ pod textem je kustoda, 034r začíná „& l'arbalestre“.
- 035v → 036r: kustoda „& parmy“; 035v končí „La picque, la hallebarde,“.

## Nejistá čtení / ověřeno ve skenu
- 026v: první řádek „Touchant les faultes …“ není odsazen, proto `pokracovani: true` (předchozí strana končí celou větou).
  Pokud by správce chtěl nový odstavec, stačí smazat `pokracovani`.
- 027r „sans le sceu de leurs chef“ – tisk má jednotné číslo (tisková chyba), ponecháno.
- 027r „uingttrois“ (1523) – tisk slitě, ponecháno.
- 029r / 029v „n'aist esté“ – tisk tak (= n'ait), ponecháno.
- 031r „a leur affaires“, 033v „leur harquebuzes“, 034r „leurs coup“, „si cela ce faict“ – tiskové tvary ponechány.
- 032v / 033r / 035v „lancoyent“, „commencoyent“, „s'efforcoyent“, „facon“, „Francoise“ – tisk bez cedilly, ponecháno.
- Zkratky rozepsány: cõtents, despẽdroit, prẽdre, hõnestemẽt, deuãt, tãt, cõme, Bourgõgne, conditiõez → conditionez,
  instrumẽs, scãdales, pesãmẽt, portõs, lõgue, cõplet, bõ, mãches; ß → ss (aßez, paßé).
- Iniciály: 028r „POVR“, 031v „APres“ (OCR je vynechalo nebo zkomolilo).

## Sporná místa
1. **030r „Roturiers“** v soupisu řemesel („Charpentiers, Roturiers, gens accoustumez aux Mines“). Roturier = neurozený,
   ne řemeslo; přeloženo „kolaři“ (předpoklad tiskové chyby za rouyers / royers) s poznámkou. Alternativa: „prostí lidé“.
2. **024v „en diuers lieux distans gueres l'un de l'autre“** – bez záporu „gueres“ = „mnoho“; přeloženo „na rozličných
   místech daleko od sebe“ (smysl celé pasáže to potvrzuje).
3. **029r „sans lesquels & n'en ayant point de nostre costé“** – gramaticky by „lesquels“ mohlo odkazovat na „estrangers“,
   smyslem však na „armes propres“; přeloženo „bez vlastních zbraní, kdybychom je na své straně neměli“.
4. **034r „Au fort le remede seroit, que ceulx cy tirassent le plus pres …“** – „ceulx cy“ vztaženo na lučištníky a kušiníky
   (následuje „plus de gens … occis par le traict, que par le double de harquebuziers“).
5. **026r „qu'ils sont“** na konci věty vztaženo na Němce („než jsou oni“).
6. **028v „& que lon les enrollast au liure du Roy“** – věta je v tisku nesouvisle vsunuta; přeloženo „A [aby] se zapisovali
   do králových knih“.
7. **Štíty**: glosář dává „štít ← rondelle, pauois“; text však rozlišuje rondelle (malý kulatý štít), escu (římské scutum)
   a pauois (pavéza). Použito „kulatý štít {rondelle}“, „pavézový štít {pauois}“, escu = „štít“ – terminologicky v souladu
   s glosářem, ale zachovává rozdíl. Viz návrh níže.
8. **„soldars“** překládáno „vojáci“ (glosář heslo nemá); **„Capitaine“** = hejtman i u španělského hejtmana (034v).
9. **„bandes“** u římských legií (029v) přeloženo „oddíly“ bez závorky, u francouzských „roty {bandes}“.

## Návrhy do glosáře (glosar/jazyky/fr.yaml nebo knižní glosář)
| id | cs | francouzské tvary | kategorie | pozn |
|---|---|---|---|---|
| arkebuza (doplnit tvary) | arkebuza | harquebuze, harquebuzes | zbrane | tisk 1553 píše se z |
| arkebuzir (doplnit tvary) | arkebuzír | harquebuzier, harquebuziers | velitele/mužstvo | tvar se z |
| velite | velité | Velites, velite | anticke | lehká pěchota římské legie (Polybios VI) |
| pilum | pilum | Pilum | anticke | vrhací oštěp legionáře |
| sarisa | sarisa | Sarisses | anticke | píka makedonské falangy |
| kabaset | kabaset | cabasset, cabassets | zbroj | lehká otevřená přilba 16. stol.; buď vlastní heslo, nebo doplnit tvar k „přilba“ |
| halekret | halekret | hallecret | zbroj | lehká plátová zbroj pěšáka; případně tvar k „půlzbroj“ |
| partyzana | partyzána | pertuzane, pertuzanes | zbrane | bodná tyčová zbraň |
| kuse | kuše | arbalestre | zbrane | |
| kusinik | kušiník | arbalestrier | mužstvo | |
| lucistnik | lučištník | archer | mužstvo | francs archers = svobodní lučištníci (pozn.) |
| prehlidka | přehlídka | monstre, monstres | sprava | shromáždění s prohlídkou a výplatou žoldu |
| konetabl | konetábl | Connestable | velitele | nejvyšší vojenský hodnostář Francie |
| pavéza | pavéza (pavézový štít) | pauois | zbroj | vyčlenit z hesla „štít“ (velký obdélný štít) |
| plukovnik (tvar) | plukovník | Collonnel, Collonnels | velitele | tisk zdvojuje l a n |

## Osoby a místa (rejstřík)
- Osoby: Karel VIII.; Gaius Sempronius Gracchus; Cornelius Tacitus; Polybios; Claude d'Annebault (maršál, guvernér Turína);
  Odet de Foix, pán de Lautrec; Juan de Cardona („Iehan de Cardonne“, španělský hejtman u Bicoccy); konetábl (Anne de
  Montmorency – jen v poznámce).
- Místa a bitvy: Champagne, Burgundsko, Dauphiné, Languedoc, Guyenne; Tours; Turín (obléhání 1536); Bicocca (1522);
  Novara (1513); Marignano (1515); Uhry (= Panonie u Tacita); Řím; Makedonie.
- Národy: Němci (Allemans), Španělé, Švýcaři, Italové, Řekové, Římané.
