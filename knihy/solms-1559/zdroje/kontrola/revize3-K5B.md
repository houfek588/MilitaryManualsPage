# 3. revize – Solms 1559, dávka K5B (`5-014v` – `5-026v`, 27 stran)

Revize podle `zdroje/ZADANI_REVIZE3.md`: jen proti přepisu `de` v YAML, bez skenů a OCR; `de`, struktura bloků, `id`, `sken`,
`pokracovani`, `stav: zkontrolovano` a `overeno_clovekem: false` beze změny. Sousední strany `5-014r` a `6-titul` jen čteny,
návaznost vět přes hranice stran sedí.

Ověření: `over_strany.py … --prisne` → **27 stran, 0 chyb, 1 varování** (`5-026r` *fein ordenlich* – autentické příslovce, viz 2. revize);
`over_glosar_odkazy.py knihy/solms-1559` → 0 nefunkčních odkazů.

Přepočty: výpočty chleba, žita a masa na `5-015r`–`5-015v` přepočítány (180 chlebů z achtelu, achtel 163 liber, cent 100 liber,
½ libry masa na osobu): poznámka `5-015r` je správná (řádky 10 000 / 5 000 / 1 000 dál půlí předchozí řádek, odpovídají 12 500 /
6 250 / 3 125 chlebům); maso 50 000 lb = 500 c … 500 lb = 5 c souhlasí.

## 1. Změny po stranách

| Strana | Věcné opravy a plynulost | Odkazy `{}` |
|---|---|---|
| `5-014v` | „má poražený houf k posměchu…“ → „je jeho houf poražen k posměchu…“; *gefangnen man* „zajatým mužem“ → „zajatcem“; *Dann es ist nit allwegen* „Není se proto“ → „Není se však“; *das landt … wüst machen* přeformulováno („zemi … co nejdál zpustošit, aby v ní nezůstal proviant ani píce“); *vnwillig* „malomyslní“ → „znechuceni“ | + `{fütterung}` píce, `{Türck}`, `{leger}` (první výskyt ležení, blok 4), `{gewaltigen hauffen}` hlavní houf; − `{hauptleger}` (duplicita ležení) |
| `5-015r` | „Anebo má-li se 100 000 mužů“ → „Anebo je-li mužů 100 000“ | – |
| `5-015v` | *ein ander landtuolck* → „docela jiný zemský lid“ | + `{pferden}` kůň, `{Türck}`, `{Prouiant}`, `{fütterung}` |
| `5-016r` | konec bloku 4 (věta bez přísudku) → „Stejně tak … je třeba je co nejlépe zajistit.“ | − `{Rüstung}` (= příprava, ne zbroj); + `{Kriegßuolck}`, `{Türck}` |
| `5-016v` | *Leut von den Landschafften* „ze zemských krajů“ → „od zemských stavů“ (souhlas s heslem); *Brücken* „podlahy“ → „dělové podlahy“; *zugehörende röstung* „výzbroj“ → „výbava“ (jednotně s bl. 2–3) | − `{Brücken}` (vedl na *most*), − `{röstung}` (zbroj); + `{Pessen}`, `{Zügen}` tažení, `{streiffen}` nájezd, `{befestungen}` |
| `5-017r` | *biß die andern Blochäuser auch kommen* → „dokud nepřijdou [na pomoc] i ostatní sruby“; neúplná věta *Zum dritten …* → „Za třetí [tomu brání] opevnění a sruby, když se také postaví…“; poznámka zkrácena (výklad *streich* opakoval glosář) | − `{Stat}` (vedl na *stav* = vydržování; zde pevné město); + `{Fütterung}`, `{befestungen}` |
| `5-018r`–`5-025b-r` | odkaz na heslo *srub* přesunut do nadpisu (první výskyt na stránce: „První srub {Blochauß}.“ … „Devátý srub {Blochauß}.“), v textu odstraněn; na `5-018r` a `5-022r` dosud chyběl úplně | viz vlevo |
| `5-019r` | zdvojené „srub, z něhož lze z takového stavidlového srubu“ → „mohutný srub: z takového srubu se stavidlem lze krytě chodit za šancí“; „navršena tři prostranství“ → „tři navršená místa pro stanoviště děl“ | − `{Blochhaus}` (do nadpisu) |
| `5-020r` | přidané „a proto“ (*vnnd darinn gut Geschütz sein müst*) odstraněno, věta přestavěna | − `{Blochaus}` (do nadpisu) |
| `5-024r` | pozn.: „k čtverhrannému“ → „ke čtverhrannému“ | |
| `5-025b-r` | „dokud se mu nebude zdát“ (bez podmětu) → „dokud člověk neuzná“; *witter* „lépe“ → „dál“ (*weiter*); pozn. 1 zkrácena (*Legerlein* je v glosáři) | − `{Schantz}`, − `{zwerg Schantz}` (duplicity hesla *šance*) |
| `5-026r` | *zugehörige Rüstung* „výzbroj“ → „výbava“ (jednotně) | − `{Rüstung}` (zbroj), − `{kundtschafft}` (vedl na *svědectví*; zde zprávy od zvědů); + `{Flecken}` městečko |
| `5-026v` | – | + `{Kriegßuolck}` |

Obrázkové strany (`5-017v`, `5-018v`, `5-019v`, `5-020v`, `5-021v`, `5-022v`, `5-023v`, `5-024v`, `5-025v`, `5-025a-v`): popisy
z 2. revize ponechány (odkazy `[[…]]` platné).

## 2. Rozhodnutá stará sporná místa
- **`5-017r`** *biß die andern Blochäuser auch kommen* – smysl: obléhací srub se udrží, dokud nepřijde pomoc z ostatních srubů → „dokud nepřijdou [na pomoc] i ostatní sruby“.
- **`5-025b-r`** *damit mann witter die Gytter der zwerg sehe* – *witter* = *weiter*: „aby byla dál vidět mřížka příčných šancí“ (*Gytter* jako „mřížka“ ponecháno).

## 3. Sporná místa k rozhodnutí (přenesená)
1. **`5-015v`/`5-016r`** – samostatný blok *Mit den Wagen vnd zu schaffung das vnd anders allezeit* (2. revize jej oddělila podle skenu); strukturu neměním.
2. **`5-022r`** *dieweil sie außwendig solche außfürung gleich dem Platz nit haben möchten* – CS „protože vně by podle povahy místa nemohla mít takové vysunutí“. Možné i „takové výběžky jako [srub] na čtverhranném místě“. Ponecháno.
3. **`5-025b-r`** „9. a 10.“ vyobrazení – desáté nejasné (snad `5-025v`, vodní bašta bez textu); poznámka 2 to uvádí.
4. **`5-025b-r`** *Gytter* – „mřížka“ (síť průsečíků podélné a příčných šancí) nejisté.
5. **`5-014v`** *mit spot, schaden vnd schanden* je u poraženého houfu; CS nyní „je jeho houf poražen k posměchu, škodě i hanbě“ – ověřit, že nejde o „má [pak] houf poražený s posměchem…“ (smysl stejný).
6. **`5-016v`** *Leut von den Landschafften* – „lidé od zemských stavů“ (heslo *zemské stavy*); alternativa „lidé z krajů“ bez odkazu.

## 4. Podezřelá místa přepisu (`de` neměněno)
| Strana | Citace | Návrh / pozn. |
|---|---|---|
| `5-015r` | `Dieweil dannn die summa` | trojí *n* – pravděpodobně překlep přepisu za *dann* |
| `5-016r` | `gewaltig grosz vnd klein` | *grosz* se *z* – jinde ligatura převedena na *ß* (*groß*); sjednotit |
| `5-016v` | `die zeit nach nit` | *nach* = *noch* (snad tisk) |
| `5-020r` | `stacker Streichen` | přesmyčka tisku za *starcke* (poznámka je) |
| `5-021r` | `außgeuerdte` | tisk (poznámka je) |
| `5-022r` | `die weide nicht haben künde` | *weide* = *weite* (tisk?) |
| `5-025b-r` | `Stat vder Befestung`; `witter` | *vder* = *oder* (poznámka je); *witter* = *weiter* |
| `5-026r` | `noch gelegenheit` | *noch* = *nach* (snad tisk) |

## 5. Chyby struktury (neopraveno)
- Nadpisy *Das erst … neundte Blochauß* (`5-018r`–`5-025b-r`) mají `uroven: 2`; jako oddíly kapitoly o srubech by spíš patřily na `uroven: 3` (přenos z 2. revize).

## 6. Návrhy do glosáře
| id | cs | de | kategorie | pozn |
|---|---|---|---|---|
| `bocni-obrana` (úprava cs) | boční obrana | Streichen, streich (+ stávající) | opevneni | V 5. knize všude „boční obrana“; heslo „boční obranná stavba“ těžkopádné (návrh už z 2. revize). |
| `stocket` (úprava cs) | palisáda | Stocket | opevneni | Dřevořez 480 (`5-022v`) ukazuje šikmé kůly, ne koše; text `5-023r` má „palisádou {Stocket}“, heslo „palisádové koše“ nesedí. |
| `srub` (úprava pozn) | srub | + Blochhauß, Blochhaus, Bloch oder Erdt Häuser | opevneni | U Solmse (5. kniha) velký zemní srub-pevnůstka u průsmyku či před obleženým místem, ne jen trámová stavba za hradbou. |
| `vybezek` (nové) | výběžek | außfürung, Außfürung, außgefürt wehren | opevneni | Vysunutá obranná část srubu či šance (`5-017r`, `5-022r`–`5-024r`). |
| `stavidlo` (nové) | stavidlo | Schleusen, Schleusung, schleusen | opevneni | Stavidlo u srubu k vzdutí vody (`5-016r`, `5-019r`, `5-026v`). |
| `zasek` (nové) | zásek | verhegen, verhegung | opevneni | Zátaras z pokácených stromů (`5-016v`). |
| `pricna-sance` (nové, z `sance`) | příčná šance | zwerg Schantz, Zwerchschantzen | opevneni | Dnes tvar hesla *šance*, proto odkaz na `5-025b-r` odstraněn jako duplicita. |
| `delova-podlaha` (pozn) | dělová podlaha | (Brücken jen v pozn.) | delostrelectvo | *Brücken* = rozebíratelné podlahy pod děla (`5-016v`); tvar nelze přidat (homonymum s *most*), proto bez odkazu. |
| `zved` (pozn) | zvěd | – | sluzba | *kundtschafft* (zprávy zvědů, `5-026r`) koliduje s tvarem *Kundtschafft* hesla *svědectví*; zvážit `bez_odkazu` nebo rozlišení. |
