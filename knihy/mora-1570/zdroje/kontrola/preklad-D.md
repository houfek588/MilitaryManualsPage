# Mora 1570 – překlad, dávka D (strany 036–055)

Všech 20 stran má `stav: prelozeno`. Italský text je přepsán podle snímků (všechny tři pruhy každé strany přečteny) a potom strojově porovnán
s OCR; zbylé rozdíly jsou chyby OCR. `over_strany.py --prisne`: 0 chyb, 0 varování.

## Obsah
- **036–038 (I/VII, dokončení):** koho panovník má jmenovat velitelem jízdy; zásluhy proti bohatství; vlastnosti a povinnosti plukovníka jízdy.
- **038–040 (I/VIII):** kapitán jízdy, jeho poručík, praporečník, trubač, furýr, správce soupisky a ošetřovatel koní; výzbroj; výcvik; průzkum a doprovod.
- **041–046 (II/I):** začátek druhé knihy. Vznik měst, útoku a obrany; generální kapitán dělostřelectva, jeho znalosti, inventář a lidé.
- **046–050 (II/II):** generální poručík místo generálního kapitána pěchoty; moc slova, kázeň, heslo a rozkazy.
- **050–052 (II/III):** mistr ležení: ležení, zásobování, zavazadla, pořádek a hygiena.
- **053–055 (II/IV):** nejvyšší šikovatel: terén, pikenýři proti jízdě, slunce a vítr, řazení a počítání.

## Výslovně prověřené body
### Výzbroj jízdy (037–039)
Text **nerozlišuje druhy jízdy** (těžcí / lehcí jezdci). Strana 037 mluví jen obecně o „zbraních dobře vycvičeného šlechtice“. Strana 039 uvádí jednu zbroj a dvě sestavy zbraní:
- zbroj: *armatura da resta* (s hákem na kopí), *celata*, *bracciali*, *spallacci*, *manopole*;
- sestava 1: estok u boku, palcát a arkebuza u sedlové rozsochy, kopí;
- sestava 2: meč u boku, estok a palcát u rozsochy, na druhé straně krátká arkebuza s kolečkovým zámkem (jiní místo ní dlouhý nůž podobný šavli).

### Děla, koule, poměry (043–044)
Druhy děl ani váhy koulí v číslech tu **nejsou**. Jediný číselný údaj: do hliněného náspu pronikne olověná koule o třetinu (*un terzo piu*) hlouběji než železná; do kamenné zdi naopak lépe železná.
Dále jen „tolik prachu, že by stačil na tři výstřely“. *Mortari per far poluere* (045) jsou stoupy na prach, ne děla.

### Dělba pravomocí
- **Generální guvernér** velí vojsku; heslo a rozkazy vycházejí od něj.
- **Generální kapitán dělostřelectva** má sám rozhodovat o postavení a nabíjení děl; společná porada guvernéra, mistra ležení a dalších je podle Mory jen nouze při jeho neschopnosti (043).
- **Generální poručík** zastupuje guvernéra a zároveň vede pěchotu; místo generálního kapitána pěchoty a jeho poručíka Mora ruší (046). Bez vůle guvernéra si nebere žádnou pravomoc (050).
- **Plukovníci** (jízdní i pěší shodně) cvičí své muže a hlídají skutečné počty (037, 048, 050).
- **Mistr ležení** (do 50 let): ležení, zásobování, stráže, zavazadla, krytí děl, souzení odsouzených (051–052).
- **Nejvyšší šikovatel** (do 40 let): řadí vojsko k bitvě a nese za to odpovědnost, ostatní mu pomáhají (053–055).

### Opravy ze seznamu chyb (`obsah-3`)
| Strana | V textu | Oprava | Zpracování |
|---|---|---|---|
| 046 | come e'sauissimo (seznam cituje „come è“) | come sauissimo | poznámka 2 |
| 047 | pericoloso | pericolo | poznámka 1 |
| 049 | degl'i Imperij | de gl'Imperii | poznámka 1 |
| 051 | ferfermamente | fermamente | poznámka 1 |
| 051 | uengono | uengano | poznámka 2 |

Pole `de` drží tisk, překlad se řídí opravou.

## Další chyby tisku
- 036 „sbarre scaramuccie“ – chybí čárka (poznámka).
- 041 a 044 „in atto“ místo *inatto* (poznámky).
- 041 „Libro secondo,“ – nadpis končí čárkou a věta pokračuje shrnutím; v `de` ponechána čárka podle tisku, zadání uvádí tečku. Stejně (s čárkou) je přepsán nadpis první knihy na 001.
- 045 „hauerà mostrato“ (jednotné číslo k „quelli“), 054 „attribuita“; smysl je jasný, bez poznámky.

## Sporná místa
1. **036 „ne battaglia grande“** → „velká bitva“, ne „šik“. Stojí vedle slavnosti a hry, proto odchylka od pravidla knihy; bez `{}`.
2. **037 „facciano passatori“** → „nestavěli nastrčené vojáky“. Výklad opřen o 048 („con rubare le paghe al Principe“).
3. **037 „per la mercatura, che molti di questi nobili usano di fare con le loro pomposissime spese“** → „kupčení … okázalými výdaji“. Věta je stručná; míní se patrně kupování hodností.
4. **040 „pagato à proportione per caualliere ogni mese“** → „poměrně podle počtu jezdců“; lze i „úměrně jako jezdec“ (poznámka).
5. **040 „seruire nel passar con fretta gli esserciti per ponti“** → jezdci slouží místo mostů; lze číst i „při přechodu po mostech“ (první výklad podporuje věta o vojákovi v týle).
6. **042 „i cui membri … in mala parte usati“** → části opevnění, ne děla.
7. **043 „trinciera“** – hliněný násep, proto „v náspu“ (poznámka).
8. **050 „lo muterà per due uolte“** → zájmeno vztaženo k heslu a rozkazům; hranice stran 049/050 je mluvnicky nejasná (poznámka).
9. **054 „ingannato da qualche suo nemico“** → protivník, nebo osobní nepřítel ve vlastním vojsku (poznámka).
10. **055 „dare l'ordinanza alle battaglie“** → „uspořádání“, ne pochodový šik; bez `{}`.
11. **caualliere / cauallieri**: kde jde o hodnost a čest, „rytíř“; kde o příslušníka jízdní kompanie, „jezdec“ (037–040, 050). `{Cauallieri}` jen na 036. Na 042 jsou *cauallieri* kavalíry (opevnění), bez `{}`.
12. **banda** (jízdy) → „houf“, aby se nepletlo s oddílem pochodového šiku (*tronco*).
13. **Generale**: 046 (příběh) a 049 „dal suo Generale“ → „velitel“; na 049 jde o guvernéra, ne o generálního kapitána.

## Nejistá fakta (úsudek, neověřeno v pramenech)
- 046: příběh o generálovi ztotožněn „snad“ s Tullem Hostiliem (Livius I, 27).
- 047: císař a žena = Hadrian (Cassius Dio LXIX, 6); příběh se vypráví i o jiných.
- 041: Platón, *Ústava* II, 369b–c, „patrně volně podle“.
- „Mudrc“ na 044 a 047 neurčen, bez poznámky.

## Návrhy do glosáře
Doplnit tvary ke stávajícím heslům:
| Heslo | Tvary |
|---|---|
| guvernér | general Gouernatore, Gouernatore generale, Gouernator generale, Gouernator |
| furýr | foriere |
| bašta | Beluardi |
| plochá bašta | piatte forme |
| koš (gabion) | gabbioni |
| ohnivý hrnec | pignatte |

Nová hesla:
| id | cs | it | kategorie | pozn |
|---|---|---|---|---|
| nastrceny-vojak | nastrčený voják | passatori | zold | Muž postavený do řady jen při přehlídce, aby kapitán bral žold za chybějící. |
| vzpoura | vzpoura | abbottinamento, abbottinamenti, abottinamenti | sluzba | Vzbouření vojáků, často pro žold nebo zásobování. |
| platner | platnéř | armaruolo | sluzba | Řemeslník opravující zbroj, má být v každé jízdní kompanii. |
| podkovar | podkovář | mariscalco | sluzba | Kove koně a léčí je. |
| ustupova-hradba | ústupová hradba | ritirata, ritirate | opevneni | Vnitřní hradba za ohroženým úsekem. |
| shromazdiste | shromaždiště | piazza d'arme | sluzba | Prostranství v ležení, kde se oddíl řadí při poplachu. |
| naboj | náboj | carica, cargatura | delostrelectvo | Dávka prachu odměřená podle váhy koule. |
| bariera | bariéra (turnajová) | sbarre | sluzba | Plot oddělující bojovníky při pěším souboji. |
| poctar | počtář | abachista | sluzba | Znalec praktického počítání. |

## Rejstřík
Osoby: Platón, Caesar, Pompeius (041). Místa: Thesálie (036), Farsálos (041).
