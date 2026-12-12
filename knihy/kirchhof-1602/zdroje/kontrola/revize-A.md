# Revize – dávka A (skeny 1–20): titul, ctenari, venovani-1…4, predmluva-1…6, 001–008

Všech 20 stran prošlo kontrolou přepisu proti skenu HAB (výřezy 2000 px, u drobného písma předmluvy po pásech, sporná
místa zvětšená), věrnosti a plynulosti `cs`, terminologie podle ZADANI_REVIZE.md a poznámek. Všechny strany mají
`stav: zkontrolovano` a `overeno_clovekem: false`.
`over_strany.py … --prisne`: 20 stran, 0 chyb, 0 varování. `over_glosar_odkazy.py`: 0 nefunkčních odkazů.

## Opravy přepisu `de`
| strana | bylo | nyní | pozn. |
|---|---|---|---|
| ctenari | 2. verš uložen jako YAML slovník `Jemandt zu tadeln vnd verkleinen: null` | řetězec „Jemandt zu tadeln vnd verkleinen:“ | dvojtečka na konci verše rozbila strukturu bloku `verse`; všechny verše nyní v uvozovkách |
| 006 / 007 | 006 končilo „… von dem der“ | 006 „… von dem“; 007 začíná „der einen Thurn bauwen“ | „der ei-“ na str. 6 je **kustoda**, ne text; slovo „der“ je v tisku na str. 7. Český předěl posunut („o tom, | kdo chce stavět věž …“) |
| venovani-1 | correlativa | correlatiua | u/v podle tisku |
| predmluva-1 | Titi Livii; conversieren | Titi Liuii; conuersieren | u/v podle tisku |
| predmluva-3 | die newen vnd jungen Kriegsleute | die neuwen vnd jungen Kriegsleute | tisk má „neuwen“ |
| 003 | vnd nichts auff Gott verlassen | … auff Got verlassen | tisk má „Got“ (zvětšený výřez) |
| 004 (poznámka) | marginálie „1. Reg. 6.“ | „4. Reg. 6.“ | první číslice nezřetelná, tvarem spíš 4 – a 4. Reg. 6 (= 2 Kr 6,16) věcně sedí |

Ostatní přepis souhlasí se skenem (ověřena data 19. Maij 1602, Anno 55/58, 10. Junii, „drey Tag vber einen Monat“,
Anno 27 a 58, všechny marginálie a biblické odkazy). Hranice stran a kustody uvnitř dávky zkontrolovány – kromě
chyby 006/007 vše v pořádku.

## Opravy překladu `cs` (příklady)
- **titul**: rozpletena věta o 2. díle – „co náleží k obsazení vysokých i jiných úřadů pluku pěchoty, rovněž co je
  obvyklé a nutné při verbování …“ (dříve se „obvyklé a nutné“ vztahovalo i na obsazování úřadů); `{Gardthauffen}`
  místo vlastní poznámky (heslo gartování); „Od Hanse Wilhelma …“ → „Sepsal Hans Wilhelm Kirchhof …“; „lankrabství“ → „lantkrabství“.
- **ctenari**: 1. verš „an dem seinen“ → „abych v tom, co jeho jest, / někoho haněl …“.
- **predmluva-1**: věta „ist wenig Zeit verschienen“ (= málo času uplynulo nazmar) – dříve „mi nazbyt mnoho času
  neuplynulo“, nyní „mi uplynulo jen málo času nazmar“; `{Artalarey}` u „dělostřelci“.
- **predmluva-2**: „Z **dětinné** povinné poslušnosti“ (pejorativní) → „Ze **synovské** …“ (Kindtlichem); „bezmála jeho
  větší část“ → „nejspíš větší jeho část“ (wol).
- **predmluva-4**: doplněno vynechané „selten“ („tím méně, a jen zřídka, má pevný základ válčení pouze z knih“);
  přestavěna věta „Solte dann je sein Will fortgehen … hat er allweg in der Straff seine Güte nit gar abgewendet / also
  auch allhie etliche Mittel … verordnet“ – hlavní věta už není vsuvkou.
- **predmluva-6**: **Feldtherr = válečný pán** `{Feldtherr}` (dříve „vojevůdce“ s poznámkou; poznámka zrušena,
  ostatní přečíslovány).
- **005**: „Gewaltsame mag man mit Gewalt schwächen“ – „násilníka smí člověk silou oslabit“ → „násilí smí člověk
  násilím oslabit a zadržet“ (die Gewaltsame = násilí, překlad Vim vi repellere).
- **007**: `{Hofleut}` = dvořané (nové heslo), vlastní poznámka zrušena.
- **008**: „bez předchozího vědomí a výslovného svolení [pána]“.
- drobné stylistické úpravy: 002 („tak i ty v jiných spisech“), predmluva-5 („a stalo se docela novým“).

## Sporná místa (k rozhodnutí)
| strana | originál | současné řešení | návrh |
|---|---|---|---|
| titul | „Lägerschlagen / **Auffsein** / Bevrlauben“ | přepis „Auffsein“, cs „vytahování“, poznámka | ve skenu spíš „Auffſern“ (písmeno za ſ nezřetelné); smysl „aufsein“ = vytáhnout z ležení. Ponechat, nebo přepsat „Auffsern“ jako tiskovou chybu s poznámkou. |
| predmluva-2 | „gute **Kappen** pflegt zu geben“ | „pořádných šarvátek“ + poznámka „výklad nejistý“ | ponechat; případně ověřit v DWB (Kappe ‚Hieb, Schlag‘?). |
| predmluva-2 | „im **Gl?sserthal**“ | „Glesserthal“, poznámka | písmeno po Gl- nečitelné; údolí mezi St. Wendelem a Tholey neidentifikováno. |
| predmluva-5/6 | „ist nur **wahnschafft** zugangen“ | „to se stalo jen zběžně a nedokonale“ | ponechat. |
| predmluva-6 | „keinen **abbescheiden**“ | ponecháno v `de`, poznámka (tisk. chyba za abgescheiden) | ponechat. |
| predmluva-6 / titul | popis 2. dílu | rozdíl titul × předmluva popsán v pozn. 3 | ponechat. |
| 002 | „Exod. 26.“ | poznámka: věcně spíš Lev. 26 | ponechat. |
| 003 | „der Geistlich / etc. Kriegsmann gesetzt soll werden“ | poznámka: v exempláři HAB žádný takový přívazek není | ověřit jiné exempláře (možná slíbený, ale nevytištěný přívazek). |
| 004 | „Es ist sich aber vor dem bösen …“ bez odsazení | `pokracovani: true` (pokračování 4. článku) | ponechat – řádek je v tisku zarovnán vlevo, další odstavec („Der Glaub“) odsazen. |
| 004 | marginálie „2. Par. 52.“ | poznámka (2 Pa 32,8) | ponechat. |
| 005 | marginálie „Gen 18.“, „drey hundert“ | poznámka (Gn 14, 318 mužů) | ponechat. |
| 001 | podtitul „Von Festungen / … vermeldende.“ | samostatný `odstavec` pod nadpisem 1. úrovně | lze případně sloučit s nadpisem dílu; ponecháno. |

## Nejistá čtení
- titul „Auffsein“ (viz výše), predmluva-1 „ein ſgeringes“ (znak před slovem – tisková vada, přepsáno „ein geringes“),
  predmluva-2 „Glesserthal“, 004 marginálie „4. Reg. 6.“ (číslice nezřetelná), 002 „2. Paral. 18“ (číslice rozmazaná),
  006 „Kareth“ (v tisku snad s malým k-).

## Hranice dávky
- Začátek: titul je první strana knihy.
- Konec: 008 končí „Ist auch bedencklich vnd“ (kustoda „gantz“), 009 (dávka B) začíná „gantz nachtheilig …“
  s `pokracovani: true`; české „Je to také povážlivé a | velmi nevýhodné …“ navazuje. Bez nesouladu.

## Návrhy do glosáře
- **Kriegsleut / Kriegsleute / Kriegsleuten**: v glosáři jsou tvarem hesla **válečný lid**, ale ZADANI_REVIZE určuje
  „válečníci“ – odkaz `{Kriegsleut}` u slova „válečníci“ vede na heslo „válečný lid“. Návrh: nové heslo
  `valecnik` – cs „válečník“, de [Kriegsleut, Kriegsleute, Kriegsleuten, Kriegsmann], kat. osoby, pozn. „voják, člen
  válečného lidu“ (v knižním glosáři kirchhof-1602), a tvary odebrat z hesla válečný lid.
- `Stehendt Recht` → **stanné právo** (kat. soud; pozn. „řádný vojenský soud pod širým nebem, odlišný od práva
  dlouhých pík a hrdelního práva“).
- `Jahrbestallung` → **roční služební list** (kat. služba; pozn. „služba na rok, často s čekacím platem“).
- `Landtsknecht Häuptleut` → tvar k heslu **hejtman** (složenina nyní nefunguje, v textu použito `{Landtsknecht}`).
- `Kriegshauffen` → **válečný houf** (bez odkazu v textu; zvážit tvar k heslu šik/houf).
- `Gegenwehr` → **obrana** (kat. obecné), `Nohtwehr` → **nutná obrana**.
- `Silberkammer` → **pokladna (stříbrnice)**; `Reverß` je v glosáři (revers) – vlastní poznámka na 008 lze zrušit,
  má-li heslo `pozn`.

## Osoby a místa (rejstřík)
Osoby: Hans Wilhelm Kirchhof; Albrecht Otto I., Filip a Jindřich Vilém ze Solmsu a jejich otec Jan Jiří I. ze
Solms-Laubachu; Filip I. Velkomyslný, lantkrabě hesenský; Jan VI. z Leyen, arcibiskup trevírský (nejmenován); Titus
Livius; Julius Caesar; Martin Luther; Andreas Musculus; Kain, Ábel, Abraham, Lot, David, Jóchanan syn Káreachův,
Makabejští; Kroisos; Hérodotos; Ulpianus (pozn.).
Místa: Solms, Münzenberg, Sonnewalde; Spangenberg; Hesensko, Katzenelnbogen, Diez, Ziegenhain, Nidda; Sankt Wendel,
klášter Tholey, „Glesserthal“; Lucemburk (Lützelburg); Trevír; Španělsko, Francie; Sodoma; Siklag; Frankfurt n. M.
