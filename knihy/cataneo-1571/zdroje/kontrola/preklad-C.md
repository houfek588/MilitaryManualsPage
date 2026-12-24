# Překlad – dávka C (13 r – 21 v)

Strany 013r 013v 014r 014v 015r 015v 016r 017r 017v 018r 018v 019r 019v 020r 021r 021v, stav `prelozeno`. Text porovnán se skenem
při přepisu (jedno čtení, bez druhé kolace), každé číslo odečteno ze skenu. `over_strany.py --prisne`: 0 chyb, 0 varování.

## Obsah
- 13 r – 14 v: kontrola proporce 7 : 3, počtu mužů a rozměrů šiku čtvercového co do plochy; výpočet pro rychlé sestavení (52 řad po 95), obrazec 10.
- 15 r – 19 v: shrnutí a první způsob pochodu (pikenýři ve zbroji na čele a na konci), skládání šiku, obrazce 11–18.
- 19 v – 21 v: druhý způsob, pochod po kompaniích, obrazce 19–23.

## Přepočet
Vychází: 108 : 46 = 2, zbytek 16; 46 × 108 = 4968, + 32 = 5000; 3 × 108 = 324 stop = 64 kroků 4 stopy; 7 × 46 = 322 stop = 64 kroků 2 stopy;
108 − 13 = 95; 46 × 13 = 598 = 6 × 95 + 28; 46 + 6 = 52 řad; 52 × 95 + 28 = 4968.

| Krok | Text a obrazec | Kontrola |
|---|---|---|
| čelo | 95 řad po 10 odbočí a obrátí se: 10 řad po 95 (obr. 12) | 950 mužů |
| těleso | oddíly po 32 řadách bez zbroje vedle sebe (obr. 13, 14) | 46 − 14 = 32, 52 − 20 = 32; 32 × 95 = 3040, tj. 2968 bez zbroje a 72 ve zbroji |
| týl | 95 řad po 10 k zádům (obr. 15) | 950 mužů |
| boky | 3 řady z čela na bok po 7, 3 z týlu na bok po 6 (obr. 16) | 285 + 285 + 28 = 598 = 322 + 276 |
| zbytek | 72 ve zbroji do rohů (obr. 17), nebo 1 řada na každý bok (obr. 18) | 2000 − 598 − 1330 = 72; 2 × 32 = 64, zbude 8 |
| mimo šik | 32 mužů (21 r) | 5000 − 4968 |

## Chyby tisku a nesrovnalosti
1. **12 r (dávka B):** „auanza huomini 27, d'armati“ má být 72 (1402 − 14 × 95 = 72; 18 v, 19 r a 21 r mají 72). Ověřeno na skenu. Poznámka na 18 v na to odkazuje; 12 r potřebuje vlastní.
2. **18 r a 21 r:** tři řady z čela (285) nestačí na bok po 7 mužích (322). Na 21 r se přidává 28 mužů, „kteří chybějí“, ve skutečnosti chybí 37; zbylých 9 přebude z týlu (285 − 276). Poznámky na obou stranách.
3. **Obrazec 13 (16 r)** má 21 stupňů, obrazce 14, 15, 19, 20 a 21 mají po 19 oddílech (19 × 5 = 95). Pruhy v obrazcích 14, 15 a 21 spočítány i skriptem. Uvedeno v popisu.
4. **15 v:** „computo c'haueranno da fare“ – patrně tisková chyba za „compiuto“. V `de` ponecháno, poznámka.
5. **21 v:** nápis „huomiui“ místo „huomini“ (v popisu). **20 r:** „Longa file 52“ vedle jinde užívaného „Lunga“.
6. **19 v:** u obrazce 18 chybí nápis hloubky (46 řad). Před ním na konci odstavce „al secondo.“ je v tisku svislá čárka, zřejmě otisk výplňku; vynechána.

## Sporná místa
- 13 v „m'è stato acaro“ – přepsáno „a caro“ (doplněná mezera).
- 14 v „Battaglia formata per ordine del comandare“ – „šik sestavený podle pořádku velení“; přesný význam (na povel / pro velení) není jistý.
- 17 r: počet mužů v řadě pochodového šiku text neuvádí. Pět mužů je odvozeno z 19 oddílů a z příkladu na 24 r („à 5, per fila“). Text přitom u čela a týlu počítá s řadami po 10, zdvojení řad nezmiňuje.
- 19 r „due file“ – řady po délce boku (32 mužů), ne napříč šikem; potvrzuje to zbytek 8. Poznámka.
- 19 v „Et volendo che l'essercito marchia…“ – věta je v tisku neukončená a pokračuje až novým odstavcem na 21 r; přeložena jako samostatná („Přitom má vojsko pochodovat…“).
- 21 r „come vi ho detto nell' vltimo del terzo modo nel principio“ – vyloženo jako odkaz na závěr výkladu třetího způsobu na 3 v (oddíl ke střežení průchodu a šarvátkám). Úsudek, v poznámce „patrně“.

## Výřezy
Vytvořeno 17 souborů: `obrazec-013r, 014v, 016r, 016r-b/-c/-d, 017v, 018r, 018v, 019r, 019v, 020r, 020r-b/-c/-d/-e, 021v`. Všechny prohlédnuty.
Tabule a jejich vodorovné obrazce mají na snímku modrý odlesk, v němž `vyrez.py` ztrácel čáry; převedeny vlastním skriptem s vyrovnáním pozadí.
Ve výřezech 016r-b/-c/-d a 020r-b/-c jsou zabílené nadpisy a části sousedních obrazců, které do výřezu zasahovaly; kresba samotná je beze změny, `obrazec-016r.jpg` a `obrazec-020r.jpg` ukazují celek.
Obrazec 11 je velmi úzký pruh (2400 × 54 px). Pravý okraj obrazců 12 a 13 leží na kraji snímku.

## Glosář
Všechny `{termíny}` dávky vedou na heslo, nic nechybí. Ke zvážení:
- do poznámky hesla `pochodovy-sik` lze doplnit, že při pochodu po 5 mužích stojí v šiku širokém 95 mužů 19 oddílů vedle sebe.
- nové heslo `teleso-siku`, cs „těleso šiku“, de `corpo della battaglia`, kategorie jednotky, pozn: mužstvo zařazené v šiku na rozdíl od mužů, kteří zbyli mimo něj (v dávce bez `{}`).

Osoby a místa pro rejstřík: žádné nové.
