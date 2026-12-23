# Zpráva: dávka J – skládané tabule 1–9 a obsah (obsah-1 až obsah-4)

## Co je hotovo
- **tab-01** čtyři šiky tří set mužů (nadpis v tisku není, začíná obrázkem); **tab-02** velení plukovníka ve dvojnásobném šiku; **tab-03** půlměsíc; **tab-04** kříž; **tab-05** pořádek pochodu; **tab-06** plán ležení s tabulkou nápisů; **tab-07** početní tabulka s přepsanou číselnou částí; **tab-08** dvojnásobný šik 2000 mužů; **tab-09** bitva v obraze.
- **obsah-1, -2** obsah první knihy, **obsah-3, -4** obsah druhé knihy; každá položka má odkaz na stranu. Přepsáno přímo ze skenu, jiný zdroj neexistuje.

## Umístění tabulí v použitém exempláři
| Tabule | Vevázána mezi | Patří k |
|---|---|---|
| 1 | 80 / 81 | 82 (pokračování obrazců na 84) |
| 2 | 108 / 109 | 109 |
| 3, 4 | 118 / 119 (druhý exemplář 24 / 25) | 115 a 24; 114 a 27 |
| 5 | 122 / 123 (sken 141; zadání uvádí „za 121“) | 122–124 |
| 6 | 128 / 129 | 125–129 |
| 7 | 142 / 143 | textem neodkázána; obsahově 152–155 |
| 8 | 152 / 153 | 113 |
| 9 | 156 / 157 | 135–137 (rukopisné číslo na okraji 136) |

## Počty
- **tab-01** (písmena mužstva, bez A, D, F a důstojníků): 1. šik 297, 2. 295, 3. 296, 4. 316. Počítáno z výřezů; odchylka o jednotky je možná u řad natištěných těsně.
- **tab-02**: 163 sudličníků, 416 volných střelců vně; počet pikenýrů a střelců v krajních řadách jsem nepočítal (písmena se překrývají), v popisu je jen počet řad.
- **tab-06**: 32 děl (po 8 ve čtvrti). **tab-08**: 6 děl. **tab-09**: 5 děl, 14 vozů.
- Počty praporů: tab-03 asi 13, tab-04 8 (text 10), tab-08 přesně nepočítáno, složená pole se nedají spolehlivě oddělit.

## Tabule 7 – ověření výpočtem
- Šířka × délka souhlasí v 8 z 9 řádků. Chyba: `91 broad 111 longe 9191`, má být 101 (potvrzuje mřížka i výměra).
- Druhé mocniny: 8 chyb z 97. Tisk / správně: 34: 1126 / 1156; 36: 1292 / 1296; 42: 1744 / 1764; 98: 9600 / 9604; 49: 2411 / 2401; 53: 2889 / 2809; 63: 3989 / 3969; 73: 5325 / 5329. Všechny ověřeny zvětšením skenu.
- Výměra: při 160 čtverečních prutech na akr vychází ve všech řádcích 0,337–0,338 prutu na muže.
- Levý okraj mřížky má 40 místo 49.
- Ostatní druhé mocniny jsou do YAML vloženy výpočtem; se skenem byly porovnány okem, ne druhým nezávislým přepisem.

## Sporná místa
1. **tab-06 `30 d`** (d s křížkem na dříku) u obou širokých ulic: neurčená zkratka, vysvětleno poznámkou.
2. **tab-06 `SLAWTER HOVSES`** = kasematy. Doslova jatky; vojenský význam znám z dobových slovníků (Florio, heslo casamatta), uvádím ho však z paměti, bez ověření v prameni.
3. **tab-06 `80 PASSIS IN BREADTHE AND 20 PASSIS IN DEPTHE`**: hloubka 20 kroků je nepravděpodobná, text knihy ji neuvádí.
4. **tab-01**: `foutth` místo fourth; ve druhém šiku dvě L, jedno má být patrně C; ve čtvrtém šiku jedno p místo s. Počty na tabuli se od textu str. 82 mírně liší.
5. **tab-05, tab-09**: druhy jízdy jsou určeny podle pořadí v textu (124, 136), obrazy samy popsané nejsou.
6. **tab-09**: jezdci mezi houfy jízdy – předmět s praporcem čtu jako trubku, nikoli žerď.
7. **obsah-1**: `Certeine pointes to the Lieuetenants charge. 37.` – oddíl začíná na 36.
8. **obsah-3**: `900. men … 104` – nadpis je už na 103; `150. men … 110.111` – má být 1500, táž chyba je v nadpisu na 110.
9. **obsah-4** `Of the order of the march … 122`: číslo je v tisku rozmazané, čteno s pomocí strany 122.

## K sjednocení na jiných stranách (neměnil jsem)
- **victuallers**: glosář a strany 033, 035, 041, 054 mají „markytán“ (tak i tab-06), strany 123, 127 a 129 „proviantní“.
- Zadání knihy uvádí tab-05 za str. 121; podle skenu je za str. 122.

## Návrhy do glosáře (jen tvary)
- kasemata ← SLAWTER HOVSES (kat. pevnostnictví; pozn. doslova jatky)
- arkebuzír ← ARGWBVSIERS; kopiník ← LAWNCIS; kyrysník ← MEN OF ARMES; příkop ← TRNCHE (tisková chyba za TRENCHE)
- dvojnásobný šik ← two-folde Battell; široký šik ← hearse or broade square
- soudní vyvolávač ← common criar of the court

Kromě kasemat (v překladu bez odkazu) jde o všech sedm odkazů, které na těchto stranách `over_glosar_odkazy.py` hlásí jako nefunkční.

## Rejstřík
Osoby ani místa se na těchto stranách nevyskytují.

## Kontrola
`over_strany.py --prisne` na 13 stranách: 0 chyb, 11 varování.
- 7× velikost obrázku nad 500 kB (tab-03 až tab-09, tab-07 má 1125 kB); obrázky jsem podle zadání neměnil.
- 4× poměr délek v obsah-2 (bloky 2–5): velmi krátké položky prodloužené odkazem na stranu a termíny, text nechybí.
