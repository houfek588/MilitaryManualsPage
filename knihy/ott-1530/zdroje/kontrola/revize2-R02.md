# Revize 2 – dávka R02: 010r–017v (sken 19–34)

Všech 16 stran mám zkontrolovaných proti skenu BSB (výřezy po pásech, sporná místa zvětšená), `stav: zkontrolovano`,
`overeno_clovekem: false`. Žádná ze stran neměla `overeno_clovekem: true`.
`over_strany.py … 010r–017v --prisne` hlásí 0 chyb a 0 varování. `over_glosar_odkazy.py knihy/ott-1530` hlásí 0 nefunkčních
odkazů. Práci přerušil plný disk C:, po uvolnění místa jsem ověřil, že se všechny upravené soubory načtou jako YAML a jsou úplné.

## Přehled změn podle stran

| Strana | Přepis `de` | Překlad / věcné | Odkazy `{}` a poznámky |
|---|---|---|---|
| 010r | `besten` → `bessten`, `fürnympt` → `fürnymmt` (tilda) | „nelze-li od nepřátel přijmout dohodu tak, jak bylo uvedeno výše“ (*täding … nit anzunemen*) | odebrán {Kriegßrecht} (vede na heslo „soud“, zde jde o válečné právo); oprava odkazu `[[011v|list (11) v]]` |
| 010v | `zů` → `zu` (3×, podle skenu bez kroužku), `hinkomen` → `hinkommen`, `kom` → `komm`, `Trumenschlager`/`Trumen` → `Trummen…` (tilda) | *Schilltwach* = **hlídka** (dříve „stálá stráž“, 3×) | + {leybs straff} |
| 011r | `müss` → `můss`, `Kriegßman` → `Kriegßmann`, `zů gan`/`zů tragen` → `zu` | věta o kořisti: za středníkem chybně stálo „Dále“, nyní „K tomu všechny zbraně a zbroj náležejí…“; *der Oberst* (= tentýž *öberst Hauptman*) → „nejvyšší hejtman“ + nová pozn. 3; „(ať má žold dvojitý, nebo trojitý)“; *über jr bestellung* = „při svém přijetí do služby“ | odebrány {Kriegßrecht} (soud), {bestellung} (služební list – jiný smysl), {eysen} (vedlo na „okovy“) |
| 011v | `zů mindern/ zů meren` → `zu` | beze změny smyslu | – |
| 012r | `zů hallten` (2×), `zů kriegen` → `zu` | *kriegßverstenndigen* = „znalci válečnictví“ (glosář) | odebrán {Regiment} (vede na „pluk“, zde zřízení/vláda); pozn. 3 *gleicher vertrag* zpřesněna (rozhodnuto) |
| 012v | `Zeügmaisters Profoß` → `Zewgmaisters` (tisk) | – | – |
| 013r | `man` → `mann` (tilda) | – | odebrán druhý {Regiment} (zřízení jízdy) |
| 013v | `zů straffen` → `zu`, `zůuerordneten` → `zůuerodneten` (tisk), `söllen` → `sollen`, `dritt tail` → `drittail` | *richt Er mit Recht* = „soudí řádným soudem“ (proti „bez rozsudku“) | pozn. 1 zkrácena (bez opakování glosáře), tisková chyba zaznamenána |
| 014r | `yetz` → `yetzt` | – | odebrány zdvojené {Obersten}, {kriegß Rat}; pozn. 2 k *erblich* rozšířena o 023r a 036v |
| 014v | `man` → `mann` (2×), `Zeughauß` → `Zeüghauß` | – | pozn. 3 (Rana) zkrácena |
| 015r | `vmwerffen` → `vmmwerffen` | „blázni neboli bolery {Boler}“ (dříve „blázni neboli {Boler}“), „12 malých moždířů neboli bolerů“ | odebrán {Valcken} (vedl na „falkona“, Ott tak přezdívá falkonetům) |
| 015v | – | „moždíře neboli bolery“ | odebrán zdvojený {Quartana} |
| 016r | `ainen ScharpffeMetzen` → `ain` (tisk) | *den Zewg nit vmb sonst verschiessen* = „střelivo se nemá vystřílet nadarmo“ (dříve „munice“, termín vyhrazený pro *Mundicey*) | – |
| 016v | `auffzůsehen` → `auffzusehen` | – | – |
| 017r | `Weß` → `Wess` | – | – |
| 017v | – | – | odebrány zdvojený {Sold} a {gesell} (vedl na „rotní druh“) |

Kontrolní výpočty: 015r (55 děl: 18 bořičů hradeb + 37 polních), 015v (512 koní), 016r (192 osob, 704, 176 zl./den,
5280 zl./měsíc) a součty šarfmecí (4 × 24 = 96) i slavíků se zpěvačkami (8 × 14 = 112) sedí.

## Rozhodnutá stará sporná místa
- **010r, pořadí odstavců:** ponecháno podle tisku. Odstavce o zajatcích jsou vsuvka a ohlášený „prostředek“ (tajný
  odchod) následuje od „Nun ist noch ain anderer weg“. Poznámka 1 tam zůstává.
- **erblich (013r, 014r):** rozhodnuto „z moci úřadu“. Ott sám na 023r píše „erblich, von Amptswegen“, totéž užití
  je na 036v. Nejde o tiskovou chybu za *erstlich*. Poznámky 013r a 014r na sebe odkazují.
- **gleicher vertrag (012r):** „stejné urovnávání sporů“ (smír) v řadě „stejná ochrana – stejný smír – stejný trest“.
- **Quartana = kartouna (015r aj.):** rozhoduje závazné zadání („Quartana / Carthaun = kartouna“).
- **Oberst u posádky (011r, 011v):** na 011r *der Oberst* zjevně opakuje *öberst Hauptman* téže věty, proto „nejvyšší
  hejtman“ (bez odkazu, s poznámkou). Na 011v ponechán „plukovník {Oberst} posádky“, protože glosář má tvar
  „Obersten einer Besatzung“ pod heslem plukovník. **Ke sjednocení celé knihy** navrhuji u velitele posádky
  (002r–011v) volit „nejvyšší hejtman“ všude, kde text osobu zároveň jmenuje *öberst Hauptman*, jinak „plukovník“.
- **Vrchní velitel (014r):** *ainen Obersten, Principal über die dreü* = „vrchní velitel“ podle zadání. Pozor:
  glosář má „vrchní velitel“ u hesla nejvyšší polní hejtman mezi zakázanými variantami (✗). Jde o tutéž osobu jako
  *Oberst VeldHauptman* na 013r a 014r. Rozhodnutí nechávám na člověku (viz níže).

## Sporná místa (k rozhodnutí)
1. **014r „vrchní velitel“ × glosář:** zadání předepisuje „vrchní velitel“, glosář ho u nejvyššího polního hejtmana
   zakazuje. Návrh: v Ottovi ponechat „vrchní velitel {Obersten}“ a do glosáře k heslu plukovník doplnit poznámku
   „u Otta Oberst nad třemi pluky = vrchní velitel (= Oberst VeldHauptman)“.
2. **„Not / Fiertel büchsen“ (015r):** „nouzová neboli čtvrtinová děla“. Paralelu ve Fronspergerovi jsem nenašel.
   Přenáším nerozhodnuté (srov. *Notschlangen* = těžké kulveriny).
3. **„gepfnast“ (011v):** čtení ve skenu je jisté, význam ne („rozdychtí“). Přenáším.
4. **„Trümmer vnd strick“ (011r):** „trosky a provazy“, výklad *strick* (doutnáky?) zůstává nejistý. Přenáším.
5. **015v, 20 prázdných vozů:** vyjmenované vozy dávají 16. Číslo jsem ponechal a poznámka 1 to vysvětluje.
6. **„Valcken“ (015r):** Ott tak přezdívá falkonetům. Přeloženo „sokoli“ bez odkazu, protože odkaz vedl na falkonu.
   Případně do glosáře jako přezdívku falkonetu.
7. **Virgule:** strany 011v–017v (z 1. kola dávky B) mají v `de` „/ “ s mezerou, 010r–011r „/“ bez mezery (jako tisk
   a Fronsperger). Kvůli jednotnosti s dalšími dávkami jsem to neměnil. Doporučuji sjednotit hromadně v celé knize.

## Nejistá čtení
- Tildy nad *m* (*kom̃en, berüm̃t, stürm̃t, versaum̃t, zum̃*) jsem rozepisoval jen tam, kde je nadtržení jasné
  (*Trummenschlager, hinkommen, fürnymmt, mann*). Tvar *berümpt* (016v, 017r) ponechán, ve skenu je *berüm̄t*.
- 010v *hinweg* (sken *hiweg* bez viditelné tildy): ponecháno *hinweg*.
- 013v *zůuerodneten* a 015r *Die übrigen* (ü/ö nezřetelné): podle tisku, resp. ponecháno.
- Nadpisové písmo má jen jednu podobu *w*, která vypadá jako velké *W*. V nadpisech proto ponechána malá písmena
  (*wie, werden*).

## Hranice dávky
- 009v → 010r: 009v končí tečkou a 010r začíná novým odstavcem, bez `pokracovani`. V pořádku.
- 017r → 017v: slovo *Büch-|sen* je celé na 017v. V pořádku.
- 017v → 018r: 017v končí tečkou a 018r začíná novým odstavcem („Es wär dann sach …“). V pořádku.
- Paralelu ve Fronspergerovi jsem pro 010r–017v nenašel (grep na *Dryangel, handtraicher, drey finger, Narren,
  Quartana* apod.). Převzaté pasáže začínají zřejmě až dál v dělostřelectvu.

## Návrhy do glosáře
| id | cs | de | kategorie | pozn |
|---|---|---|---|---|
| valecne-pravo | válečné právo | Kriegßrecht, Kriegß Recht, kriegßrechten | pravo | obyčejové právo války (výkupné, kořist, zajatci); oddělit od hesla „soud“, kam tvar *Kriegßrecht* nyní vede |
| zrizeni | zřízení | Regiment (ve smyslu vláda, správa), Stat vnd Regiment | sluzba | homonymum k „pluk“ – nyní každý {Regiment} vede na pluk |
| kazen | kázeň | manzucht, Manszucht | pravo | 012r „ain manzucht zu hallten“ |
| bolery (doplnit pozn. k moždíř) | moždíř | Narren | delostrelectvo | Ott: „Morthier, die man nennt Narren oder Boler“ |
| trakana / slangkana | (pozn. k drak, kulverina) | Trackana, Schlanngkana | delostrelectvo | Ottovy italizující názvy |
| mecikana (doplnit de) | šarfmece | Metzikana | delostrelectvo | glosář zná jen *Matzicana* |
| trojuhelnik | trojúhelník | Dryangel | delostrelectvo | zaměřovací přístroj puškaře (016v) |
| podavac | podavač | handtraicher | delostrelectvo | pomocník puškaře (016r) |
| kresadlo | křesadlo | Fewrzewg | zbrane | 017v |
| propoustec-list | propouštěcí list | Abschid | sluzba | 016r |
| falkonet (doplnit pozn.) | falkonet | Valcken (přezdívka) | delostrelectvo | 015r |
| okovy (bez_odkazu) | – | eysen | – | *eysen* = hrot praporce (011r), ne okovy |
| rotni-druh (bez_odkazu) | – | gesell | – | u puškařů jen „druh, tovaryš“ (017v) |

## Osoby a místa pro rejstřík
Svatá říše římská (Reich, 010v, 012r); selská válka (Pauren krieg, 012r); Švábský spolek (der Pundt in Swaben, 013r);
římský císař, říšské stavy (013r, 017r); Španělsko (Hispania), Francie, Anglie, Benátčané (013r).
