# Kontrola podle BNCF – dávka K12 (115 r – 124 v)

Zdroj: `obrazky/bncf-0254.jpg` – `bncf-0273.jpg`. Text jsem četl po vodorovných pruzích zvětšených 2,8–3,2× a sporná slova
ve výřezech zvětšených 6–8×. Sporná místa jsem porovnal s náhledem RAH (`raw/machiavelli-1521/rah/sken-NNNN.jpg`).
Výsledek kontroly: `over_strany.py … --prisne` hlásí 20 stran, 0 chyb a 0 varování. `over_glosar_odkazy.py` hlásí 0 nefunkčních
odkazů. Pole `stav` a `overeno_*` jsem neměnil.

## 1. Opravy `de`
| strana | řádek | původně | nově | druh |
|---|---|---|---|---|
| 115r | 4 | Macedoni, il quale | Macedoni, **ilquale** | chyba přepisu (spojení slov; obě kopie) |
| 115r | 12 | della natura la quale | della natura **laquale** | chyba přepisu (spojení slov) |
| 115r | 22 | me ne diffido | **mene** diffido | chyba přepisu (spojení slov; obě kopie) |
| 115r | 25 | sanza uergogna. | sanza **uergogra.** | tisková chyba, stejně v RAH (zřetelné „r“), nová pozn. 3 |
| 115r | 26 | di Nicolo Machiauegli | di **Niccolo** Machiauegli | chyba přepisu (v BNCF je jméno přeškrtnuté, v RAH zřetelně „Niccolo“) |
| 116r | 8 | che tutte le picche | che **tute** le picche | tisková chyba, stejně v RAH, nová pozn. 3 |
| 123v | list 40 | uer. xxvi. perche sendo | uer. **xxvi** perche sendo | chyba přepisu (za xxvi v tisku tečka není) |
| 124r | tiráž | adì. XVI. | **adi.** XVI. | chyba přepisu (bez akcentu, potvrzuje i bncf-B) |

Zbytek textu 115 r – 116 r a errata 123 v – 124 r souhlasí se snímkem BNCF slovo po slovu. Ověřil jsem tabulku značek na
115 v (14 značek i popisky, „Capidieri“, „Huomeni“), registr a tiráž.

## 2. Opravy `cs`
- Opravy v `de` smysl nemění, a proto žádná oprava `cs` nebyla nutná. Překlad 115 r – 116 r jsem znovu přečetl proti
  `de` a je věrný. Errata jsou v cs záměrně citována italsky.
- Popisy obrazců (`popis`):
  - **117r**: rohy čtverce jsou upřesněny. C stojí u řádků křížků a pod levým dolním rohem je ještě jedno osamocené C.
  - **118v**: třetí řádek levého úseku začíná několika znaky podobnými Y. V dolním řádku pík je pět křížků. Pravá stěna
    prostranství je široká asi osm mužů (dříve se uvádělo sedm). Značky v prostranství jsou „И, znak jako 9 a znak jako 2“
    (dříve „И, konetábl, hudba (~)“). Místo „vlevo C“ je uvedeno přesné umístění C.
  - **119r**: je upřesněno umístění C. Nejsou jen na hrotech rohů, ale i vlevo nahoře a vlevo u řádku pík.
  - **121r**: místo „tři sloupce znaků t“ je uvedeno „blok dvanácti otočených znaků t, tři řádky po čtyřech“.
  - **124v**: odstraněna je věta o oříznutém náhledu RAH. Doplnil jsem razítko BNCF pod tiskařským znakem a utržený vnější
    okraj listu, kvůli kterému je vidět okraj 123 v.
- Popisy 116v, 117v, 118r, 119v, 120r, 120v, 121v, 122r, 122v a 123r souhlasí s BNCF. Týká se to nápisů FIGVRA / PRIMA … SETTIMA,
  CARRIAGGI·ET· / DISARMATI·, FRONTE, mandrie, di mezo, munitioni darmare, uia di piazza, piazza, artefici priuati et
  publici (v tisku se zkratkami), uia, munitioni di uiueri, uia trauersa a uia … capitana. Souhlasí i skupiny značek
  (ʃ92, ʃΦ2/Z, ω naležato s Y) a signatury q a q ij. Tyto popisy jsem neměnil.

## 3. Poznámky
- **115r**: přidal jsem pozn. 3 („uergogra“). Původní pozn. 3 (stato) je teď pozn. 4.
- **115v**: z pozn. 1 jsem vypustil popis razítka RAH. Nahradila ho věta, že v BNCF je jméno autora v nadpisu přeškrtnuto inkoustem.
- **116r**: přidal jsem pozn. 3 („tute“).

## 4. Zůstává nejisté
- **115r** ř. 24 „perduto“: tisk v obou kopiích vypadá spíš jako „perdnto“, ale u a n v kurzívě při tomto rozlišení nerozliším. Ponecháno „perduto“.
- **115v** „che questa lettera“: mezera mezi „che“ a „questa“ je téměř nulová, stejně jako mezi ostatními slovy řádku. Ponecháno odděleně.
- **123v**:
  - list 13 „ogni altra“ (možná „ognialtra“);
  - list 14 „tanti ch'egli“: tisk má „tãti“, za ním „c h“ a čárku nebo apostrof posazený nízko („tãtic h,egli“);
  - list 23 „xxix. fianco“: tečka za xxix je nezřetelná;
  - list 37: konec položky „dal fianco [ritto]“ a začátek dalšího řádku leží v BNCF ve vazbě.
  Ve všech případech ponecháno.
- **124r**:
  - list 92 „non ti impedisca“ (možná „nonti“);
  - list 52: číslo řádku je v BNCF skryté, čtení „10“ pochází z RAH;
  - konce položek listů 49, 52 a 56 jsou utržené (viz bncf-B).
- **118v**: význam značek v prostranství (И / 9 / 2) a drobného kroužku vlevo dole na místě C není jistý. Podle 115 v lze otočené Z
  číst jako И i jako 2.

## 5. Návrhy
- **kniha.yaml → sken.poznamka / SPORNA_MISTA.md**: v SPORNA_MISTA je stále věta „Web dál ukazuje náhledy RAH – k rozhodnutí,
  zda na web dát snímky BNCF“. Ta je už vyřešená a měla by se aktualizovat.
- **SPORNA_MISTA.md**: doplnit tiskové chyby 115 r „uergogra“ a 116 r „tute“, obě potvrzené v obou exemplářích.
- **Spojování slov** (ilquale, laquale, mene, chequesta …): při tomto rozlišení se dá posoudit jen tam, kde je rozdíl zřetelný.
  Doporučuji jednotné pravidlo pro celou knihu: řídit se tiskem jen u zjevného spojení. Kniha už dnes má smíšeně „laquale“ i
  „la quale“.
- Ke glosáři nic nového.
