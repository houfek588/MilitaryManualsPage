# Revize – dávka O (skeny 268–287): 256–266 (konec Třetího dílu, Beschluß) a rejstrik-1 … rejstrik-9

Všech 20 stran prošlo kontrolou přepisu proti skenu HAB (text po pásech přes sazbu, rejstřík celostránkově
a sporná čísla ve zvětšených výřezech), věrnosti a plynulosti `cs`, terminologie podle ZADANI_REVIZE.md a poznámek.
U rejstříku byla kromě přepisu ověřena i čísla stran: u každého písmene jsem namátkou porovnal s textem knihy
zhruba polovinu hesel (víc než požadovaná 1 z 5). Všechny strany mají `stav: zkontrolovano`
a `overeno_clovekem: false`.
`over_strany.py … --prisne`: 20 stran, 0 chyb, 2 varování. Obě jsou planý poplach: „fein“ je ve skenu skutečně
„fein“ (256 „fein vnd vollkömlich“, rejstrik-5 „ein fein Stratagema“). `over_glosar_odkazy.py`: 0 nefunkčních
odkazů (2554).

## Opravy přepisu `de`
| strana | bylo | nyní | pozn. |
|---|---|---|---|
| 258 | „so wol deß Klagers / als Beklagten“ (3. položka) | „… als Beklagien“ | tisková chyba ponechána podle tisku a vysvětlena v poznámce [^1] |
| 258 | „… so wol als Beklagter 2. Batzen.“ | „… 2. Batz.“ | v tisku je zkratka |
| 258 | „Vom Vrtheil jede Parthey“ | „Vom Vrtheil [je]de Parthey“ | v sazbě je mezera, doplněk je vyznačen (poznámka) |
| 259 | „nicht flugs zuzuplatzen“ (nadpis XXXIX) | „nicht flugs zu zuplatzen“ | tisk „zu zupla-tzen“ |
| rejstrik-8 | „Stehendtrecht daß alleräleste“ | „… allerälteste“ | zvětšený výřez |

Ostatní přepis odpovídá skenu. Ověřil jsem čísla, letopočty a jména (Anno 53 im Augusto, fol. 234, Peter von
Mellerstatt, Hans Rauffer von Ebern, 2. Corinth. 3) i kustody a hranice stran v dávce (261/262 „auffgefahren“,
262/263 „eynnemme“, 264/265 „Were“; rejstřík 2/3 „gefahr“, 4/5 „Kein“).

## Opravy překladu `cs` (příklady)
- **257**: doplněn odkaz `{Feldtwäybel}`.
- **258**: `{Goldtgülden}` (zlatý golden); nadpis „Vedlejší příjmy soudního písaře {Gerichtschreibers}“. Odkaz
  `{…}` jsem přesunul z hranatých závorek. „Ty přináší a naučí …“ jsem změnil na „S nimi seznámí a naučí je
  každodenní praxe …“.
- **259**: „té druhého dne propadá částka dvojnásob“ → „ta je druhého dne povinna zaplatit dvojnásob“. Nadpis XXXIX
  jsem přestylizoval. **Odkaz tisku „fol. 234“** vedl v překladu jako [[234|…]] na nesprávnou stranu. Předvolání
  soudním šikovatelem je ve skutečnosti v kap. XIII na str. 232 (str. 234 obsahuje kap. XVI–XVII). Odkaz jsem
  z textu odstranil; poznámka uvádí [[232|str. 232]] a tiskovou chybu.
- **262**: „připraven ze života o smrt“ → „a tak připraven o život“.
- **266**: „rád to slyším“ → „budu tomu rád“ (wolte ichs gern). Citát 2 K 3,5–6 zní nově: „Nejsme způsobilí něco
  vymyslet jako sami ze sebe; ale že něco dokážeme, je od Boha, který nás učinil způsobilými.“
- **rejstrik-1**: `{Anstandt}` (příměří) a `{Winderlager}` (funguje), „Obležené – čím je …“ (dříve „Obležení“
  dvojznačně jako obléhání).
- **rejstrik-2**: „Burßgesellen“ = **druhové z družiny** `{Burßgesellen}` (dříve „druzi z jedné roty“);
  `{Feldtherr}` = válečný pán. U hesla „Einer vorn Spiessen verdampt …“ vyjadřoval překlad obecné pravidlo („kdo byl
  odsouzen k píkám, bývá popraven mečem“). Jde však o jeden případ ze Schweinfurtu 1553 (str. 227), takže nyní
  „Jeden odsouzený před píkami {Spiessen} je popraven mečem“; opravena i poznámka. „Empter vom gemeinen Man“:
  „obecným mužstvem“ → „obcí {gemeinen Man}“ (podle glosáře).
- **rejstrik-3**: **„Feldt bestellen 84“** = **uspořádání vojska v poli** (kap. XXV: ustanovení velitelů a úřadů
  a sešikování celého houfu na zkoušku). Dřívější překlad „obdělávání polí“ byl chybný. Dále `{Feldtgeschrey}` (polní
  pokřik) a „Quartier“ při poplachu = **stanoviště** (dříve „kvartýr“). Heslo „Fursprechen bedingung“ jsem sjednotil
  s nadpisem na str. 242 („Výhrada řečníků vůči soudu“). Odkaz `{Feldtherrn}` je přesunut na první výskyt na stránce.
- **rejstrik-4**: „Katzen“ (str. 174–175) = **kavalíry** bez `{}`, podle zadání a revidovaných stran 174/175
  (dříve „kočky {Katzen}“). Garthauffen = „gartující houf“, `{verbannen}` = zahájení soudu (jako nadpis str. 239),
  „ji dobyl“ → „ho dobyl“ (Jotapata – město).
- **rejstrik-5**: Lauffschantzen = **přibližovací zákopy** `{Lauffschantzen}` (dříve „běžné šance“ s poznámkou,
  kterou jsem zrušil). Letz Fähnlein = **poslední praporce**: str. 154 mluví o „die letzten drey Fähnlein“; sporné
  místo je tím rozhodnuté a poznámka zpřesněná. Breune = „bräunu“, sjednoceno se str. 202. Heslo „Mangel an wasser …
  116“ jsem ověřil: téma je na **str. 166** (kap. LXXVII), takže číslo tisku zůstává a odkaz vede na 166 (poznámka).
- **rejstrik-6**: Sporná čísla jsem rozhodl obsahem: **182** potvrzuje kap. XCIII „… vnd neuwe Art einer Blendung“
  na str. 182, **62** potvrzuje kap. XIII na str. 62, **210** kap. CXV „Paßporten“ na str. 210. Dále „jak je volit
  z dvořanů a knechtů“ a „jsou představeni a … vzati do přísahy“.
- **rejstrik-7**: **„Schiffbruch … 102“** je tisková chyba za „Schiffbrück“ (nadpis kap. XXXVIII na str. 102 zní
  „Schiffbrück vnd derer Beschreibung“). Překlad „Ztroskotání lodi“ jsem opravil na „Lodní most a jeho popis“ a přidal
  poznámku. Dále „Soud před obcí {gemeinen Mann} …“, `{Ranzion}` a „Rychtář vyzývá soudní osoby k hlasování“.
- **rejstrik-8**: `{Stehendtrecht}`, `{Gartbrüdern}`, „Město přepadené znenadání“.
- **rejstrik-9**: Absag / Feindbrieff = **odpovědní list** `{Absag}`, `{Winderläger}`. „Weyß … einen hauffen wie
  starck er sey“ = jak silné je **vojsko** (str. 84 mluví o celém vojsku). Dále „Vozy pro unavené knechty“ (dříve
  „pacholky“), „Pochod ve válce je trojí“ a „Udílení propustek a propouštění“.

Stránky 256, 260, 261, 263–265 potřebovaly jen drobné úpravy nebo žádné. Překlad vyprávění o Petru von Mellerstatt
je věrný a plynulý.

## Sporná místa (k rozhodnutí)
1. **259 „fol. 234“** – tisk odkazuje na str. 234, téma je však na str. 232 (kap. XIII „Gerichtwäybels Vorgebott“).
   Navrhuji ponechat stav po revizi: text „fol. 234“ bez odkazu a v poznámce [[232|str. 232]].
2. **rejstrik-5 „Mangel an wasser … 116“** – téma je na str. 166. Odkaz nyní vede na [[166|116]] a vysvětluje ho
   poznámka. Jestli se mají odkazy v rejstříku opravovat na skutečnou stranu, nebo ponechat podle tisku, je otázka
   zásady pro celý rejstřík. Poznámka na rejstrik-1 říká: „čísla převzata beze změny, i kde nesedí s textem“.
3. **rejstrik-6 „Mühlstein … 45“** – popis mlýnského kamene na tyči začíná už na str. 44 a pokračuje na 45. Ponecháno
   podle tisku.
4. **264 „Was diß vorgehendt begreifft, wie eben niemandt darzu gezwungen seyn soll, also soll es niemandts Ehr
   leichtlich abkürtzen.“** – smysl je nejasný a překlad ho vykládá s doplňky v [ ]. Ponecháno s poznámkou.
5. **266 „Ehrngedachter“** = „výše ctně zmíněný“ – ponecháno. Případná alternativa je „výše zmíněný ctihodný“.

## Nejistá čtení
- **256** „beeydet vnd bestattet“ – druhé slovo je v tisku rozdělené „bestat-|tet“ a druhé „t“ vypadá jako „k“.
  Ponecháno „bestattet“.
- **262** „wiltu“ – v tisku poškozené, kontext je jasný.
- **rejstrik-1** „Bewerbung der Kriegsleut“ – „s“ je slabě otištěné (zvětšeno), čteno „Kriegsleut“.
- **rejstrik-6** čísla 182, 62 a 210 – slabě otištěná nebo potřísněná, všechna potvrzena obsahem stran (viz výše).
- **rejstrik-2** „240“ – potřísněné, potvrzeno obsahem (kap. XX „Ermahnung an den Vmbstandt“ na str. 240).

## Hranice dávek
- **255 → 256**: str. 255 (jiná dávka) končí celým odstavcem pod nadpisem XXXVI. Str. 256 začíná ve skenu odsazeným
  novým odstavcem („Nach stattung deß Eydts“), proto bez `pokracovani`. Návaznost je v pořádku.
- **266 → rejstrik-1**: text končí „ENDE.“, rejstřík začíná nadpisem úrovně 1. V pořádku.
- **Uvnitř rejstříku** odpovídají kustody (Beklag-, gefahr, Galgen, Kein, Mauren/Mauwren, Philip-, Schuld-,
  Vnbewer-). Rozdělené heslo „Feinde am Sturm … | gefahr vermeiden“ (rejstrik-2/3) je správně vysvětleno poznámkou.

## Návrhy do glosáře (knižní vrstva; glosář jsem neupravoval)
| id | cs | de (tvary) | kategorie | pozn. |
|---|---|---|---|---|
| slepy-poplach (tvary) | slepý poplach | blinde Lermen, Blinder Lerman | tábor | rejstrik-8; teď nefunkční |
| ztraceny-houf (tvary) | ztracený houf | Verlohrner hauffen | šik | rejstrik-8; funguje jen „Verlohrn Hauffen“ |
| primeri (tvar) | příměří | Stilstandt | právo | rejstrik-8; glosář zná jen „Stillstandt“ |
| salva-guardia | salva guardia | Salue Guarde, Saulueguarde | právo | rejstrik-7 a str. 121 |
| hrdelni-vec (tvar) | hrdelní věc | Malefitzhändeln, Malefitzhändel | právo | rejstrik-9, str. 248 |
| lancknecht (tvar) | lancknecht | Landtknecht, Landtknechts, Landtsknecht | hodnosti | rejstrik-5, 265 |
| zoldnersky-jezdec | žoldnéřský jezdec | Solt Reuter, Soldtreuter | jízda | rejstrik-8, str. 126 |
| poznavaci-korouhev | poznávací korouhev | Kennfahn | prapory | rejstrik-5, str. 85 |
| soud-o-dluhy | soud o dluhy | Schuldtrecht, Schuldrecht | právo | 257, rejstrik-8 (návrh z překladu O trvá) |
| soudni-sikovatel | soudní šikovatel | Gerichtwäybel, Gerichtswäybel, Gerichts Wäibels, Gerichtwaibels | hodnosti | 257–259, rejstrik-4/8 |
| lodni-most | lodní most | Schiffbrück | opevnění/pochod | str. 102, rejstrik-7 (v tisku chybně „Schiffbruch“) |
| rast | rast (úsek pochodu) | Rast | pochod | str. 113 |
| letz-fahnlein | poslední praporce | Letz Fähnlein | prapory | str. 154 „die letzten drey Fähnlein“ |

**Osoby a místa pro rejstřík**: Peter von Mellerstatt (hejtman, 262–266), Hans Rauffer von Ebern (rychtář, 264),
N. von Schlüchtern (obžalovaný), H. v. L. (praporečník). Místa: Schweinfurt (1553), Schlüchtern, Ebern,
Mellrichstadt (?), Soest („Sust“). Ostatní viz zprávu preklad-O.md.
