# Revize – dávka A (titul, 002r–011v)

21 stran, všechny `stav: zkontrolovano`, `overeno_clovekem: false`. `over_strany.py --prisne`: 0 chyb, 0 varování;
`over_glosar_odkazy.py`: 0 nefunkčních odkazů. Přepis `de` porovnán s OCR e-rara (rozdíly odpovídají opravám
překladatele, výběrově ověřeno ve skenu – sken 21: „menasse“, „a un, a Christ“ bez akcentu, „en hors nous“).
Přepis `de` beze změn.

## Změny po stranách
| strana | změny |
|---|---|
| titul | „U Studny“ → „pod znamením Studny“; letopočet „(1553)“ → „[1553]“ (doplněk překladatele); poznámky zkráceny. |
| 002r–003v | **Obsah sjednocen s nadpisy kapitol v textu** (012r … 280v): každá položka končí „Kapitola N.“ (dříve „Kap.“), znění převzato z nadpisu v textu, odchylky francouzského znění Table přeloženy (II/2 „general“ místo „lieutenant“, I/2 „uoisins“ místo „ennemis“, I/8 „incorporer“, III/4 „& en estre bien obey“ aj.). *general / chef general* → „nejvyšší hejtman“ (místo „vojevůdce“, „vrchní vojevůdce“). „Proč je nutné“ → „Jak je nezbytné“ (I/9, jako v textu). Doplněny `{batailles}`, `{guets}`, `{chef general}`, `{general}`; poznámka o „voj“ zrušena (pokrývá glosář), nová krátká poznámka k *chef general* (002v). |
| 004r | *Lieutenant du Roy* → „královský místodržitel {Lieutenant du Roy}“; opravena poznámka: Joachim du Bellay nebyl synovec, ale vzdálenější příbuzný (bratranec v druhém kolene); guvernér Turína 1537, místodržitel v Piemontu 1539. |
| 004v | **Věcná oprava**: „než z nějaké pochybnosti, že by kniha nevzešla z ruky…“ (dvojí zápor = opačný smysl; *ne* po *doubte* je expletivní) → „než proto, že by bylo třeba pochybovat, zda kniha vzešla z ruky onoho dobrého rytíře“; „autant que“ → „tak dobře jako“. |
| 005r | „zůstává odložena“ → „visí ve vzduchu“ (české úsloví odpovídá *pendre au clou*); „nic neznamená“ → „nemá žádnou váhu“. |
| 005v | odstraněno opakování „moc … moc“ (*authorité* → „pravomoc“, *faire ualoir* → „dodali platnosti“); „trvalejší platnost“ → „delší trvání“. |
| 006r–006v | *Rierebans* → „šlechtická hotovost {Rierebans}“ (glosář; dřív „lenní hotovost“), poznámka zrušena (pokrývá glosář); „nesmí se zdráhat“ → „nemůže odmítnout“ (*qui puisse refuser*); *obeir selon Dieu* („poslouchat podle Božího [řádu]“) → „povinni | podle Boží vůle poslušností“ (navázání přes hranici strany zachováno); „hledat dobrodružství“ → „chodí za válečným štěstím“. |
| 007r | *mutinement / mutineries / sedition* → „vnitřní rozbroj / rozbroje“ (místo „vzpoura“ – jde o spory mezi křesťanskými knížaty); nová poznámka k nejasnému „d'une sedition en hors nous“; poznámky přečíslovány. |
| 008r–008v | „vládci a pány“ → „jedinými vládci a pány“ (*monarche*); gramatická oprava poznámky o devširme. |
| 009r–010r | „A proto“ → „A pro tuto věc“ (*pour cecy*); „tuhou a horkou válku“ → „tvrdou a prudkou“; „Na obhajobu poddaných“ → „O poddaných“ (*pour les subiects*); „jak by se mohlo zdát“ → „jak by se dalo říci“ (*que lon pourroit bien dire*). |
| 011r | *Capitaine general* → „nejvyšší hejtman {Capitaine general}“; *defendre une place* → „obrana pevnosti“; drobné stylistické úpravy; poznámka zpřesněna. |
| 011v | „ať je v dobrou chvíli přijat“ → „ať je tedy klidně přijat“ (*en la bonne heure*); poznámka zkrácena. |
| 007v, 010v | jen kontrola, beze změn textu. |

Návaznost: 011v → 012r („… kdo by tomu byli | mohli zabránit …“) v pořádku; všechny `pokracovani` navazují.

## Rozhodnutá sporná místa ze zprávy preklad-A
- 3 (čísla kapitol) – v obsahu všude „Kapitola IV.“ (římsky v moderním zápisu, ne „Kap.“), jako v textu; hotovo.
- 4 (*general*) – podle ZADANI_REVIZE „nejvyšší hejtman“; hotovo.
- 5 (*batailles*) – „voje {batailles}“.
- 6 (*Lieutenant du Roy*) – „královský místodržitel {Lieutenant du Roy}“, odkaz na heslo „generální místodržitel“ (tvar je v glosáři).
- 8 (*Rierebans*) – „šlechtická hotovost“ podle glosáře.
- 11 (*en hors nous*) – přeloženo smyslem, poznámka.

## Dál sporná místa (k rozhodnutí člověkem)
1. **Předmluva vydavatele (004r) nemá v tisku nadpis.** Zadání ji počítá mezi nadpisy úrovně 1; vymyšlený blok
   `nadpis` bez originálu nelze založit. Návrh: řešit kotvu v buildu, nebo redakční nadpis s `de: '[Préface]'`
   rozhodnutím správce.
2. **„refusoit la lisse“ (010r)** – ponecháno „odmítla takové kolbiště“ + poznámka. Alternativa: *lisse* = lat. *lis*
   (spor, rozepře) → „odmítla takové řízení“. Výklad nejistý.
3. **Nadpisy kapitol v textu** (jiné dávky) – Table je s nimi teď v souladu, ale s předpokladem, že revize
   ostatních dávek sjednotí velitele: 113r „vrchní velitel“ a 138r „vojevůdce“ (*Chef general*) → „nejvyšší hejtman“;
   131r „místodržitel“ (*lieutenant*) – zvážit „generální místodržitel“. Pokud se nadpisy v textu ještě změní
   (stylisticky), je třeba je přenést i do obsahu 002r–003v. Stylistické návrhy pro nadpisy v textu:
   138r „co nejdéle odkládat, aby se dal do boje“ → „co nejdéle odkládat svedení boje“; 076v „jak ji je třeba
   cvičit“ → „jak je třeba ji cvičit“; 047r „seřadit … k bitvě“ → „sešikovat … k bitvě“ (jako X, XI).
4. **kniha.yaml → poznamky_k_prekladu** dosud uvádí „caporal = desátník“ a nezná „nejvyšší hejtman“ pro *general*;
   ZADANI_REVIZE má přednost (kaprál, nejvyšší hejtman) – navrhuji kniha.yaml sjednotit.

## Tiskové chyby (ponechány v `de`)
- 007r „d'une sedition en hors nous“ (snad „entre nous“); 010r „se sera son faix“ (= ce sera); 003v „Chapitre. I.“ (tečka navíc).

## Návrhy do glosáře
| id | cs | tvary FR | kategorie | pozn |
|---|---|---|---|---|
| nejvyssi-hejtman (doplnit pozn pro fr) | nejvyšší hejtman | general, chef general, capitaine general | velitele | U Du Bellaye velitel celého královského vojska (Machiavelliho „capitano generale“); v nadpisech kapitol místy „lieutenant general“. Dnešní pozn mluví jen o Ottovi. |
| odvod | odvod | leuee | sprava | Odvod mužů z rozkazu knížete (proti dobrovolnému najímání); hojné v knize I. |
| vojak | voják | soldat, soldart, soldars | jednotky | obecně (pěší) voják – jen pokud se má odkazovat. |

## Osoby a místa pro rejstřík
Guillaume du Bellay, pán z Langey; Jean du Bellay (kardinál); Joachim du Bellay; Martin du Bellay; Raymond de
Beccarie de Pavie, pán z Fourquevaux; František I.; Michel de Vascosan; Polybios; Frontinus; Vegetius; Antonio
Cornazzano; Niccolò Machiavelli; Platón; Ludvík Jagellonský; Chajruddín Barbarossa; Mohamed; „A. D. R.“.
Místa: Paříž (rue Saint-Jacques), Turín, Piemont, Saint-Symphorien-de-Lay, Francie, Itálie, Španělsko, Uhry,
Řecko, Asie, Moháč, Budín, Gallipoli, Bělehrad, Rhodos, Castelnuovo, Alžír.
