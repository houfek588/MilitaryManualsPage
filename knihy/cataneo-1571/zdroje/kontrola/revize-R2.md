# Revize – dávka R2 (006v–014v, obrazce 1–10)

17 stran, stav `zkontrolovano`. `over_strany.py --prisne`: 0 chyb, 0 varování; `over_glosar_odkazy.py`: 0 nefunkčních odkazů v celé knize.
Text `de` jsem přečetl proti skenu po řádcích (včetně každého čísla) a ještě strojově porovnal s OCR; zbylé rozdíly jsou chyby OCR. V `de` nebylo co opravit.

## Opravy (30 zásahů v textu, 1 výřez)
| Druh | Počet | Strany |
|---|---|---|
| Přepis `de` | 0 | – |
| Přesnost a čeština překladu | 13 | 006v, 007r, 008r, 009r (2), 009v (2), 011r, 012r, 013r (3), 014r |
| Závazné sjednocení (šik rovné / nerovné proporce, „Sebastiano“) | 5 | 009r, 010v (3), 011v |
| Odkazy na heslo a na stranu (corpo della battaglia, scaletta, desátý obrazec) | 6 | 006v, 007r, 008v, 011v (2), 014r |
| Poznámky | 3 | 009r, 011v, 012r |
| Popisy obrazců | 3 | 008v, 013r, 014v |
| Výřez | 1 | `obrazec-006v.jpg`: vybílen zbytek písmene g z nadpisu; kresba beze změny |

### Důležité opravy (před → po)
- 009r: „to jest sedmi řadami … a šesti řadami“ → „to jest v sedmi řadách … a v šesti řadách“ (věta nenavazovala na konec 008v).
- 009r, poznámka: tisk neříká „v každém rohu“. Poznámka to teď označuje „patrně“ a opírá výklad o čtyři skupinky na čtvrtém obrazci.
- 009v: „vlastní a zvláštní věcí … je rychlost“ → „to vlastní a podstatné při obestavění těchto šiků je právě rychlost“; „Nebuďte však proti tomu, abyste mi…“ → „Nebude-li vám to však nemilé, ukažte mi dále…“.
- 011v, poznámka: přesněji, že 10 : 3 je 2000 : 600 (celek k dílu pro boky), kdežto díly 1400 : 600 jsou 7 : 3 jako šířka k hloubce.
- 012r, poznámka ke 27: doplněno, že autor na 18 v sám uvádí 72.
- 013r: „všechno, co můj rozum obsáhne, vám rád ukážu“ → „pokud na to můj rozum stačí, neopomenu vám to ukázat“; „proporci dvou a jedné třetiny, tedy 7 ku 3“ → „dva a třetina k jedné neboli 7 ku 3“.

## Výpočty (přepočteno nezávisle)
| Zbytek | Výpočet | Výsledek |
|---|---|---|
| 30 | 5000 − 70 × 71 | souhlasí; mimo šik |
| 20 | 1000 − 14 × 70 | souhlasí; přičteno k čelu a týlu |
| 51 | 1020 − 17 × 57 | souhlasí; uvnitř šiku (980 + 969 + 51 = 2000) |
| 11 | 980 − 17 × 57 | souhlasí; při návratu chybí na bocích 34 mužů (8 × 57 = 456 místo 490), 23 přebude z čela (9 × 57 = 513) a 11 doplní zbytek |
| 32 | 5000 − 46 × 108 | souhlasí; mimo šik |
| 2 | 600 − 13 × 46 | souhlasí |
| **27** | 1402 − 14 × 95 = **72** | chyba tisku; čtení 27 ověřeno na zvětšeném skenu |
| 28 | 598 − 6 × 95 | souhlasí |

- Přesun z boků (009v–010r): 70 + 17 = 87 řad po 57, čelo 9 + 9 = 18, týl 8 + 8 = 16; souhlasí s pátým obrazcem.
- Obdobně 014r–014v: 46 + 6 = 52 řad po 95, čelo i týl 7 + 3 = 10; souhlasí s desátým obrazcem.
- Rozměry: 213 stop = 42 kroků 3 stopy, 490 = 98 kroků; 324 = 64 kroků 4 stopy, 322 = 64 kroků 2 stopy. Souhlasí.
- 011r: 15000 : 7 = 2142, zb. 6; 46² = 2116, zb. 26; 5000 : 46 = 108, zb. 32. Souhlasí. 013r: 108 : 46 = 2, zb. 16.
- Čísla ve všech deseti obrazcích odpovídají textu.

## Sporná místa k rozhodnutí
1. **009r** „con file 7, à dui per fila alla testa …, & sei file à dui per fila alla coda“ – v každém rohu dává 52 mužů, zbylo 51. Vysvětleno poznámkou; výklad „v každém rohu“ je úsudek podle kresby.
2. **014v** „Battaglia formata per ordine del comandare“ – „šik sestavený podle pořádku velení“; přesný smysl nejistý, obrat se v knize neopakuje. V popisu výklad s „patrně“.
3. **006r / 006v** „quell'vno, che entra | 70, in 100“ – 006v teď začíná „při dělení 100 číslem 70, se přičte k 70“. Na 006r (dávka R1) navrhuji konec „protože ta jedna, která vyjde“ místo „která se vejde“; čte se to i beze změny.
4. **009r** „se hanno la proportione di egualità“ – podmět v tisku chybí, doplněno `[šířka a hloubka]`. Ponecháno.
5. **010v** „à quello che à esso fianco mancaranno“ – „k tomu, na kterém budou chybět“. Smysl potvrzuje přepočet zbytku 11.

## Drobnosti předlohy (v `de` ponechány)
010v inegualià; 011v „voler armarà“; 012r „Figura sertima“; 012r ohlašuje zbylé muže na osmém obrazci, zakresleni jsou až na devátém (poznámka na 012v).
Obrazce 1 a 3 vycházejí podle vlastního měřítka asi 44 × 90 kroků, text počítá 42 3/5 × 98; do poznámek nedáno.
Měřítko chybí u obrazců 2, 4 a 9, ačkoli 007r slibuje, že ho budou mít všechny.

## Glosář
Žádná nová hesla ani tvary nenavrhuji. Neověřená fakta v dávce nejsou.
