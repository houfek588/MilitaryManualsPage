# Revize – dávka V (267 v – 279 v, sken 533–557)

Všech 25 stran má nově `stav: zkontrolovano`, `overeno_clovekem` zůstává `false`. `over_strany.py --prisne`: 25 stran, 0 chyb,
0 varování. `over_glosar_odkazy.py`: celá kniha 0 nefunkčních odkazů (i nově přidané `{lieutenant general}`, `{quartier}`,
`{bagage}`, `{esquadre}`, `{caporals}` se v glosáři najdou).

## Kontrola originálu
- Pole `de` jsem po slovech porovnal s OCR e-rara (skript diff). Všechny rozdíly jsou opravy OCR nebo vynechaná záhlaví, kustody
  a signatury. Ve skenu jsem ověřil 533 („a corps“, „defense“, „recommandee“), 540 („contredisans“, „les fins premiers“),
  548 („declairoyent“, „de mesme: ains“), 551 („bataille: car“, „caporals“, „port'enseignes“) a 557 („counoitent“, „excuse forcee“).
  Přepis překladatele odpovídá tisku a opravu nepotřeboval. Potvrzuji také, že tisk má převážně „a“ bez přízvuku.
- Párování sedí: celá dávka je uvnitř jednoho dlouhého odstavce kapitoly IV třetí knihy. Každá strana je jeden blok
  s `pokracovani: true`. Návaznost na 267 r („ni to, že“ → „ho protivník vyzval“) a na 280 r („lidé,“ → „kteří mají raději“) je v pořádku.

## Změny podle stran
| Strana | Změna |
|---|---|
| 267 v | Věta o Manliově synovi přepsaná: „ani to, že ho protivník vyzval k souboji …, a té výzvy by se byl se ctí nemohl zbavit, nebýt zákazu na druhé straně“. Doplněk „[nepřítel]“ už není potřeba. Smazána poznámka 1 (opakovala poznámku 4 z 267 r), poznámky jsou přečíslované. Plynulost: „dalo velkou práci usmířit tehdejšího diktátora“, „Tak svrchovaně si tuto kázeň cenili …“. |
| 268 v | „Alexander Severus“ → „Alexandr Severus“ (česká podoba). „vynakládali tutéž péči, aby zabránili výtržnostem“. |
| 269 r | „quartier“ = „kvartýr {quartier}“ podle glosáře (dřív „čtvrť“). „remonstrer la difference“ = „dá-li se jim pocítit rozdíl“. Budoucí čas „se bude zacházet“ (seront traictees). |
| 269 v | Doplněno `{lieutenant general}`. „en intention de faire leurs uengeances“ = „protože si chtějí … vyřídit účty“ (předtím chybně souřadné „a chtějí“). |
| 270 r | „qu'une meschante uille, ne une bonne auec“ = „kterékoli město, ať špatné, nebo i dobré“ (předtím „a s ním i dobré“). |
| 270 v | Plynulost („uvidíte je onemocnět“). |
| 271 r | „ledict Seigneur“ = „zmíněný pán“ (předtím „náš pán“). |
| 271 v | Doplněno `{lieutenant general}` (Aurelianův list). |
| 272 r | Doplněno „zavazadla {bagage}“ a „družstva {esquadre}“. |
| 272 v | „ces gentils forceurs“ = „s těmi milými násilníky“ (ironie; předtím „spanilými“). |
| 273 v | Oprava odkazu zájmena: „lequel auoit tant aduancé sa besongne“ se týká zrádného hejtmana, ne hraběte. Proto „Zrádce pokročil …“ místo „Ten pokročil …“. |
| 274 r | „ceste prinze fut faicte en tel poinct, que la trahison se deuoit executer deux iours apres“ = „K zatčení došlo ve chvíli, kdy zbývaly do provedení zrady pouhé dva dny.“ |
| 274 v | „c'est raison“ = „je namístě“. |
| 275 v | „le plus souuent“ = „nejčastěji“ (předtím „spíše“). |
| 276 r | „faire enterrer“ = „pohřbít [zaživa]“: doplněk dán do závorek. |
| 276 v | Doplněno „kaprály {caporals}“ (glosář už má caporal = kaprál). |
| 277 r, 279 r | Doplněno `{lieutenant general}`. |
| 268 r, 270 r, 271 v, 272 r, 273 r, 275 r, 277 v – 279 v ostatní | Bez věcných změn. Zkontrolovala se jen návaznost a nastavil stav. |

## Rozhodnutá sporná místa (preklad-V.md)
1. **267 v „si la prohibition n'eust esté de l'autre quartier“**: přeloženo nově („nebýt zákazu na druhé straně“), poznámka už není potřeba.
2. **267 v Q. Fabius „capitaine general de la cheualerie“**: ponecháno „nejvyšší hejtman {capitaine general} římské jízdy“ s poznámkou o magistru equitum, stejně jako u Minucia v dávce L (145 r).
3. **269 r „seignez de la bourse … pis que seignee“**: výklad překladatele ponechán, poznámka 2 také.
4. **270 v „c'est un faire le fault“**: ponecháno „je to nevyhnutelné“.
5. **272 r „son cheual de pris“**: ponecháno „cenného koně“ s poznámkou.
6. **274 v „il a à la barbe“**: ponecháno „má [nepřítele] přímo před vousy“ s poznámkou. Návaznost na další větu (nepřátelé chtějí Turín vyrvat) to podporuje.
7. **276 r „mailloter“ / „matins“**: ponecháno včetně obou poznámek.
8. **general na 277 v – 279 v**: ponecháno. Velitel vojska čtyř legií (= „nostre lieutenant general“ z 277 r) je „nejvyšší hejtman“, obecná maxima na 279 r je „vojevůdce“. Odpovídá to rozhodnutí v revizi L.
9. **273 v „lieutenant pour le Roy“**: ponecháno „královým místodržitelem“ bez `{}`. U Aurelianova „lieutenant general“ (271 v) jsem `{lieutenant general}` doplnil, protože jde o tvar z glosáře. Prosté „lieutenant“ (271 v, 272 v) zůstává bez závorky.
10. **276 v „caporals“**: glosář už caporal vede jako „kaprál“, takže `{caporals}` jsem doplnil.
11. **Vlastní jména**: ponechána v identifikované podobě, tvar tisku je v poznámkách.

## Dál sporné (k rozhodnutí člověkem)
- **267 v / 268 r „Et c'est touchant les faultes principales … quant aux desordres qu'ils font en tenant les champs: car ils courent le pais“**:
  překlad „A tolik o hlavních proviněních …, totiž o výtržnostech, které páchají, když jsou v poli. Běhají po kraji …“ jsem ponechal.
  Možné je i čtení s novým tématem: „Tolik k hlavním proviněním … Pokud jde o výtržnosti, které páchají v poli, [je jich nespočet]: běhají …“.
- **274 v, poznámka 1 (Langey)**: „Monseigneur de Langey qui la gouuerne auiourdhuy“ je ztotožněn s Guillaumem du Bellay (guvernér Turína 1537–1539,
  místodržitel v Piemontu do 1542). Má-li kniha vzniknout až kolem 1548 (Fourquevaux), stálo by za ověření, zda nejde o Martina du Bellay,
  který se po bratrově smrti (1543) psal pánem z Langey. Poznámku jsem neměnil.
- **272 r „mutinement“** ve výčtu Aurelianových pokynů je přeložen jako „vyvolá nepokoje“ (lat. litem = spor). Jinde v dávce je mutinement „vzpoura“.

## Tiskové chyby (ponechány v `de`, vysvětleny v poznámkách nebo zprávě překladatele)
„Aurelius“ za Aurelianus (272 v), „counoitent“ za conuoitent (279 v, ověřeno ve skenu), „& ueult dire“ za ueulx (279 r), „de ses faultes icy“
za ces (277 r), „qu'il ne meritent“ (278 r), „qu'il se trouuassent“ (278 v), „renconnent“ (269 v).

## Návrhy do glosáře
| id | cs | fr tvary | kategorie | pozn |
|---|---|---|---|---|
| praporecnik (doplnit tvar) | praporečník | port'enseigne, port'enseignes | hodnost | tvar z 276 v. Odkaz dnes funguje díky normalizaci, tvar by ale měl být v hesle výslovně. |
| decimace | decimace | disme | trest | volitelné (276 r, 276 v): poprava každého desátého losem |
| setnina | setnina | centaine | útvar | 272 r (Aurelianův list), volitelné |

## Osoby a místa
Seznam ze zprávy preklad-V.md platí beze změn (Manlius Torquatus, Papirius Cursor, Q. Fabius Rullianus, Avidius Cassius, Pescennius Niger,
Alexandr Severus, Aurelianus, Macrinus, Brutus, Tarquinius, Renzo da Ceri, Girolamo da Cremona, hrabě z Borielu, kníže z Melfi, Boutières,
Langey, Montmorency, Montejan, Augustus, Appius Claudius, Hannibal, Scipio; Barletta, Andria, Monte Sant'Angelo, Turín, Arles, Provence,
Lokry, Sparta).
