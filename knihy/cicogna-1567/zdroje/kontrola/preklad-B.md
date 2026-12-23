# Zpráva o překladu – dávka B (001r–010v)

Všech 20 stran má `stav: prelozeno`; `over_strany.py --prisne`: 0 chyb, 0 varování.

## Obsah
- **001r–002r Předmluva:** úpadek vojenského umění, pýcha a špatný žold; proč Cicogna píše; obsah tří plánovaných knih, z nichž vydává jen první.
- **002v–003r Pravidlo a výklad tabulek:** jak v tabulce najít počet řad, sčítání tabulek pro 13 000, 20 000 a 100 000 mužů, neúplné řady.
- **003v–010v Kapitoly 1–30:** tabulky pochodových šiků o 100–2000 (po stu) a 3000–12 000 mužích (po tisíci), po 3–12 v řadě.

## Jak se ověřovalo
- Text 001r–003r je porovnán se skenem 1567 ve výřezech po třetinách strany.
- Všech 30 tabulek jsem nejprve opsal ze zvětšených výřezů a opis teprve potom strojově porovnal s výpočtem. Kromě chyb níže se vše shoduje.
- Nadpisy a pořadí kapitol 1–30 souhlasí se skenem (kapitoly 1–6 slovem, od 7 číslicí).
- Vydání 1583 jsem ve skenu prohlédl jen u tabulek 200, 1200, 1400, 1500, 5000 a 8000, ostatní tabulky ne.

## Chyby tisku v tabulkách (`de` i `cs` podle tisku, vysvětleno poznámkou)
| Strana | Tabulka | V tisku | Správně | Vydání 1583 |
|---|---|---|---|---|
| 003v | 200 | a 0 | a 10 | opraveno |
| 006r | 1200 | a 0 | a 10 | opraveno |
| 006v | 1400 | a 0 | a 10 | opraveno |
| 007r | 1500, po 12 | 125, zbývá 4 | 125, zbývá 0 | stejná chyba |
| 009r | 5000, po 6 | 834, zbývá 2 | 833, zbývá 2 | stejná chyba |
| 009v | 8000 | a 0 | a 10 | opraveno |

- U tabulek 1500, 1600, 1700, 1800 (007r, 007v), 5000 a 6000 (009r) jsou místo „per fila, saranno file“ jen čárky. V `de` je „—“, v `cs` doplněk v hranatých závorkách a poznámka.
- 1700, po 11: poslední číslice čísla 154 je poškozená, ale čitelná jako 4 a výpočet souhlasí.
- Vydání 1583 přidává vlastní chyby, do poznámek nezařazené: tabulka 200 má v záhlaví 100; v tabulce 1200 chybí u jedenácti zbytek 1 a u dvanácti je navíc zbytek 8; v tabulkách 1500 a 5000 stojí místo „a 9“ „a 8“.

## Příklady výpočtů (002v–003r)
- 1500 po 11 = 136 řad, zbývají 4; 1500 po 10 = 150 řad: souhlasí s tabulkou na 007r.
- Sčítání tabulek (12 000 + 1000; 12 000 + 8000; 5 × 20 000) je správné pro řady. Autor nezmiňuje, že je nutné sečíst i zbytky, z nichž může vyjít další řada (20 000 po 7: 2856 řad a 8 mužů, tedy 2857 a 1). Je v poznámce na 003r.

## Sporná místa
1. **001r**, dva nadpisy úrovně 1 (název knihy a PROEMIO). Zadání uvádí jen proemium; chce-li se v obsahu jedna položka, změnit úroveň jednoho z nich.
2. **001r** „Mattheo Cigogna“: stejný tvar je i na titulním listu; `cs` má Cicogna, poznámka to vysvětluje.
3. **001v** „senza l'occasione, ò il fatto“ → „bez příležitosti nebo skutečného boje“. *Il fatto* může být i jen „praxe“.
4. **001v** „con la sua ragione & esperienza“ → „s náležitým zdůvodněním a na základě zkušenosti“. *Ragione* může znamenat i pravidlo či výpočet.
5. **001v** „per uno c'habbia carico; cosi di una compagnia sola, come anco d'un Sergente maggiore“ → „toho, kdo má nějaké velení, ať už jen nad jedinou kompanií, nebo úřad nejvyššího šikovatele“. Italská vazba je volná.
6. **002r** „d'ogni cosa che richiede d'ogni atto, di ogni accidente alla militare professione“: stavba věty je porušená, překlad je odhad smyslu (poznámka).
7. **002r** „monitioni“ → „střelivo a zásoby“; může jít o zásoby obecně.
8. **002v** „in ordinanza. Hanno“: znaménko je na skenu slabé, tečka nebo dvojtečka; dal jsem tečku podle velkého písmene a vydání 1583.
9. **002v/003r** „si comincia|no“: slovo je celé na 003r, české věty jsou rozděleny ve stejném místě.

## Návrhy do glosáře (šest odkazů zatím bez hesla)
| id | cs | tvary | kategorie | pozn |
|---|---|---|---|---|
| nejvyšší šikovatel (stávající id, je-li v základu) | nejvyšší šikovatel | Sergente maggiore, Sergenti maggiori | hodnosti | řadí pěchotu celého útvaru |
| guvernér (stávající heslo) | guvernér | Gouernatore, Gouernatori | hodnosti | doplnit italské tvary |
| neuplne-rady | neúplné řady | file rotte, fila rotta | jednotky | muži, kteří po rozdělení zbudou a nestačí na celou řadu |
| pocty | počty | abbaco | mereni | praktické počítání |
| sloupec-tabulky | sloupec (tabulky) | casella, caselle | mereni | políčko či sloupec počítací tabulky |
| strelivo-zasoby | střelivo a zásoby | monitioni, monitione | podle hesel téhož druhu | |

## Rejstřík
Osoby a místa: jen autor (001r, „Veronese“ – z Verony).
