# Revize – dávka C1: Machiavelli 1521, 045v – 053r (skeny 98–113)

Stav: všech 16 stran zrevidováno podle skenu (pruhy ×3) a Wikisource, `stav: zkontrolovano`, `overeno_clovekem: false`.
`over_strany.py … --prisne` → 16 stran, 0 chyb, 0 varování. Odkazy `{…}` ze všech 16 stran vedou na hesla glosáře
(kontrola stejnou mapou jako `over_glosar_odkazy.py`; ten sám teď padá na YAML chybě v cizí straně – mimo dávku).

## Hranice
- **045r → 045v**: 045r končí koncem knihy II, 045v začíná nadpisem knihy III. Návaznost je v pořádku.
- Uvnitř dávky ověřena rozdělená slova: 048v „batta-|glia“ → celé na 049r, 049v „batta-|glione“ → 050r,
  050r „nel-|le“ → 050v, 050v „so-|lamente“ → 051r, 052v „di-|fenda“ → 053r, 053r „po-|tergli“ → 053v. Všude je to správně.

## Co bylo opraveno (souhrnně)
| strana | změny |
|---|---|
| 045v | nadpis CS podle jednotného vzoru (bez „od“); 2× ligatura „Et“ místo „&“; poznámka 1: zrušena zmínka o iniciále (podle ZADANI_REVIZE je jen na 023r), ponechána chyba „Filipppo“ |
| 046r | 2× „Et“; „odkazují je na jediný nápor a jedinou šťastnou náhodu“ → „vydávají je jedinému náporu a jedinému vrtkavému štěstí“; zpřesněna poznámka o anachronismu „balestrieri“ |
| 046v | 7× „Et“; „mnoho oddílů“ → „mnoho řad“ (di molti ordini); poznámka: „nell'uogo“ potvrzeno ze skenu, k tomu Errata (46 v, ř. 17 „Phalange“ → „Falangi“) |
| 047r | 3× „Et“; „legie cvičili“ → „uspořádali“ (instruirono); „v hustých a celistvých šicích“ → „do mohutných a celistvých těles“; zrušen nefunkční odkaz {manipuli}; nová poznámka: Errata ř. 11 „Falangi“; přečíslování poznámek |
| 047v | 5× „Et“; „na dostřel ručnice“ → „ve vzdálenosti dostřelu ručnice“; „ty byly od nich vždycky stráveny“ → „zničeny“; opraven smysl konjunktivu „ne participino anchora gli ordini“ („aby z obou měly podíl i řády“); poznámka: „Ɛt perche“ = ligatura Et + nadbytečné t, Errata ř. 55 opravují na „Et perche“ |
| 048r | 1× „Et“; {corno destro} → {corno}; štítonoši bez odkazu {scudi} (vedl na heslo „štít“); poznámka: Errata ř. 16 „diuenterebbono“ |
| 048v | 2× „Et“; {fanti ausiliarij} → {fanti}; „při táboření“ → „v ležení“ (alloggiare); poznámka: Errata ř. 31 a 44 „ausiliari“, rozdělené „batta-|glia“, kustoda |
| 049r | 3× „Et“; poznámka: Errata ř. 22 „et distanti“, ř. 30 „ch'elle fasciassono“ (tisk „facessono“) – překlad se řídí opravou |
| 049v | 1× „Et“; „kryli“ → „obepínali“ (fasciassono); „Velitele celého bataillonu {capo generale di tutto il battaglione}“ → „Hlavního velitele {capo generale} celého bataillonu“; „uprostřed mezi hudbou a praporem“ → „uprostřed hudby a praporu“; nová poznámka: Errata ř. 48 („148“) „pongo tra l'una“ (tisk „intra“); v poznámce o hudbě opraveno písmeno praporu „z“ a doplněna značka Φ |
| 050r | `de`: „huomini“ → „huomoni“ (podle skenu); „generální kapitán“ → „vrchní vojevůdce {Capitano generale}“; „hlavní prapor {bandiera Capitana}“ → „vojevůdcův prapor {bandiera}“; zrušeny nefunkční odkazy {carretta di artiglieria}, {libbre}; poznámky rozděleny a přečíslovány (carretta, huomoni + bandiera Capitana, ráže) |
| 050v | stylistická oprava věty „Nepřítel ho nemůže napadnout … aby ho nenašel sešikované“ |
| 051r | 4× „Et“; „kapitána“ → „vojevůdce“; „zdvojit sestavu“ → „zdvojit šiky“ |
| 051v | „s kyrysníky {genti d'arme}“ → „s těžkou jízdou {genti d'arme}“; 2× „kapitán“ → „vojevůdce“; štítonoši bez {scudi}; nová poznámka: Errata „egli hanno“ (ř. „lxvij“ = zřejmě xlvij → 51 v, ř. 17 „egl'hanno“) |
| 052r | 1× „Et“; zrušen nefunkční odkaz {picche ordinarie} a {scudi}; nová poznámka: Errata ř. 10 „ammazzano“ (tisk „ammazzono“) |
| 052v | 2× „Et“; „Kapitáni“ → „Vojevůdci {Capitani}“ |
| 053r | 1× „Et“; „dělostřelectvo hned předejít … v rozvolněném sledu“ → „hned zmocnit dřív, než znovu vystřelí … v rozvolněném pořádku“ („sled“ je vyhrazen liniím šiku); zpřesněna nejasná věta o první ráně a její poznámka; „obklopené“ → „obsazené“ (occupata); „k táboru“ → „k ležení“ v poznámce |

Celkem: 33× ozdobná ligatura „Et“ (tisk Ɛ) místo „&“ v `de`, 1 oprava čtení v `de` (huomoni), 9 nových nebo
doplněných poznámek k Errata, 10 terminologických sjednocení (vojevůdce, vrchní vojevůdce, hlavní velitel, ležení,
těžká jízda), 8 nefunkčních odkazů do glosáře odstraněno nebo upraveno, asi 12 věcných a stylistických oprav překladu.
Párování bloků se neměnilo (repliky už byly samostatné bloky, hranice stran sedí).

## Sporná místa k rozhodnutí
1. **050r** „.cc. huomoni al meno eletti“ – náhled ukazuje spíš „huomoni“ (stejná chyba sazby jako „huomoni d'arme“
   jinde v knize). Přepsáno „huomoni“, s poznámkou. Kdyby se ve větším rozlišení ukázalo „huomini“, poznámku 3 zkraťte.
2. **051v / Errata 124 r** „Car. li. uer. lxvij. egli hanno“ – řádek 67 neexistuje. Navrhuji výklad xlvij = 51 v, ř. 17
   „egl'hanno sostenuto“ (jinde na straně je jen „ch'egli hanno“, ř. 36, které opravu nepotřebuje). Poznámka to uvádí
   jako pravděpodobné.
3. **047v** „Ɛt perche“ (ř. 25) – Errata (list 47, ř. 55) opravují na „Et perche“. Vykládám to jako ligaturu Ɛ (= Et)
   s nadbytečným „t“. V `de` je proto „Et perche“.
4. **053r** „Et per quella cagione che io non la feci trarre la seconda uolta, fu per non le lasciare trarre la prima …“ –
   logicky nejasné (v líčení nepřítel jednou vystřelil). CS: „A své jsem nedal vystřelit podruhé proto, abych
   nepřátelskému nedal vystřelit ani poprvé – aby totiž nepřátelské dělostřelectvo nemohlo vystřelit ani tou první ranou.“
   Výklad je v poznámce.
5. **052r** „che io ne resto tutto admirato“ – v náhledu to vypadá skoro jako „netto“. Ponecháno „tutto“ (Wikisource,
   smysl) a v textu to není vyznačeno.
6. **„scudi“ = štítonoši** (047v, 048r, 051v, 052r): glosář vede „scudi“ na heslo „štít“, a proto jsem tam, kde jde o
   muže, odkaz zrušil. Viz návrh níže.
7. **„genti d'arme“** (049v bez odkazu „kyrysníkům“, 051v „těžkou jízdou {genti d'arme}“): odkaz vede na heslo
   „jízda“. V 049v jde o tytéž jednotky jako „huomini d'arme“, proto „kyrysníkům“ bez odkazu.
8. **Iniciála 045v**: poznámka o prázdném poli s návodnou literou je vypuštěna, protože ZADANI_REVIZE ji chce jen na
   první straně (023r). Pokud „první strana knihy“ znamená každou z knih I–VII, je třeba ji vrátit („V exempláři chybí
   iniciála; písmeno doplněno podle návodné litery.“).

## Stáhnout ve větším rozlišení
- **050r (sken 107)**, ř. 9: „huomoni“ / „huomini“ (viz sporné místo 1).
- Akcenty u budoucích časů a -tà (lasciero, addurro, mostrero, pigliero, sicurta, felicita) a některé apostrofy
  („dellarmi“, „larmi“, „Laltro“) nejsou v náhledu vidět. Jsou přepsány bez nich, jak je náhled ukazuje. Pro
  samotné čtení slov náhled stačí, výjimkou je jen bod výše.

## Návrhy do glosáře (knižní vrstva)
| id | cs | italské tvary | kategorie | pozn |
|---|---|---|---|---|
| stitonos (doplnit tvary) | štítonoš | + scudi (ve smyslu mužů), fanti con lo scudo | hodnosti | dnes „scudi“ vede jen na „štít“; homonymum podle smyslu |
| radni-pikenyri | řádní pikenýři | picche ordinarie | jednotky | protějšek hesla mimořádní pikenýři (ZADANI_REVIZE) |
| manipul | manipul | manipuli, manipulo | jednotky | dílčí jednotka legie o dvou centuriích (047r) |
| libra (doplnit tvary) | libra | + libbre, libbre di portata | miry | ráže děla podle váhy koule (050r) |
| kridlo (doplnit tvary) | křídlo | + alie, corno destro, corno sinistro | sik | 046v, 048r |
| pomocni-pesaci | pomocní pěšáci | fanti ausiliarij, fanti ausiliari | jednotky | spojenecká pěchota konzulského vojska (048v) |
| hlavni-velitel (doplnit tvary) | hlavní velitel | + capo generale di tutto il battaglione | velitele | 049v |
| prapor-vojevudce | vojevůdcův (hlavní) prapor | bandiera Capitana | velitele / prapory | 050r |
| carretta-dela | lehké dělo na vozíku | carretta di artiglieria, carrette | delostrelectvo | homonymum k carretta = lafeta (050r) |

## Osoby a místa (beze změny proti preklad-C1.md)
Cosimo Rucellai, Zanobi Buondelmonti, Luigi Alamanni, Fabrizio Colonna, Lorenzo di Filippo Strozzi; Quintus Fabius
Maximus Cunctator (051r); Publius Ventidius Bassus (053r); Benátky, Řekové, Makedonci, Římané, Švýcaři, Parthové.
