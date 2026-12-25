# Druhé kolo revize, dávka P8: 096r, 096v, 098r–105v, 107r–111v (28 stran)

Hotovo: 096r 096v 098r 098v 099r 099v 100r 100v 101r 101v 102r 102v 103r 103v 104r 104v 105r 105v 107r 107v 108r 108v 109r 109v 110r 110v 111r 111v

Postup: nejdřív jen `cs` celé dávky (s 095v, 097r–v a 106r–v kvůli návaznosti), pak `cs` × `de` po větách. Všech 28 stran prohlédnuto na snímku celé strany proti `de` (nadpisy, jména, první a poslední řádky, místa s vadnou vazbou); zvětšené výřezy jsem nepoužil.

## Počty
- `de`: 0 oprav. Chyby tisku souhlasí se soupisy v `preklad-J.md` a `revize-V9.md`.
- `cs`: 3 opravy významu, 2 opravy češtiny. Poznámky: 1 přepsaná (103r).

## Opravy
| Strana | Před | Po | Důvod |
|---|---|---|---|
| 103r | že se můžeš dovoleným způsobem … dostat; pozn. „patrně tak, aby se neporušilo uzavřené příměří“ | že se můžeš volně … dostat; pozn. „zde patrně ‚volně, bez překážky‘, stejně jako na listu 84 r“ | viz níže |
| 107r | se má bez váhání trestat a mstít | se má nepochybně trestat a mstít | *indubitablement* = nepochybně, ne rychlost trestu |
| 104v | abys slyšel … na čem se nepřátelé usnášejí | aby ses dovídal … | *entendre* = dovědět se |
| 099v | místo, postavení a úsek, kam je postavil | místo, stanoviště a úsek, kam je hejtman postavil | opakovaný kořen, nezřetelný podmět |
| 099r | nezajímal ani nebral na milost nebo za výkupné | nebral na milost ani nezajímal za výkupné | „brát za výkupné“ není česká vazba |

## Rozhodnutá sporná místa
- **103r *licitement* = volně, bez překážky.** (1) 084r *licitement & sans grand danger* o mužích v záloze: „dovoleně“ tam nedává smysl. (2) 080v *sera licite … en seureté de sortir & entrer ton fort* = bude možné. (3) Příklad se Sullou, na který odkazuje poznámka na 102v (Frontinus I 5, 17–18), je právě odchod pod rouškou příměří; ohled na jeho neporušení v textu není. Oprava prvního kola se tím vrací, slovo je teď stejné jako na 084r.
- **104v *leur donnera grand signe*:** spíš nepřátelům. Zarmoutit a poděsit má důvod nepřítel, ne propuštěný zvěd; stejný účel má příklad u Frontina IV 7, 7. České „pro ně“ se vztahuje k nejbližším „nepřátelům“, text i poznámka vyhovují.
- **108v *pres pour t'assaillir*:** připravení (*prests*); předchází *s'apprester pour te choquer* (108r) a *bien armez*.
- **111r *n'est requis du tout*:** „vůbec není nutné“; věta staví halapartny do protikladu ke zbraním, u nichž je doprovod štítonošů *necessaire*.

## Zbylá sporná místa
- **100v *deux grans moulles d'arbres*:** čtení je jisté, význam ne. Možná souvisí s lat. *moles* (masa, pilíř), i pak by šlo o dvě podpěry z kmenů; doklad nemám, „svazky kmenů“ s „patrně“ ponechávám.
- **111r *Dieu, & nomplus*:** že jde o autorovu devízu, zůstává úsudkem („patrně“).
- **096r *quelque congnoissance qu'il pourroit alleguer*:** „jakých známých by se dovolával“; možné i „jakoukoli známost“ nebo znalost, kterou by se prokazoval. Smysl příkazu se nemění.

## Přes hranici dávky
- 084r: „volně“ ponechat, je teď shodné se 103r. V `SPORNA_MISTA.md` lze *licitement* u 084r vyřadit.
- Přechody 095v/096r, 096v/097r, 097v/098r, 105v/106r a 106v/107r jdou v češtině plynule. Na cizích stranách jsem chybu nenašel. Závazná sjednocení jsou dodržena, hesla nenavrhuji.

## Kontroly
- `over_strany.py --prisne`: 28 stran, 0 chyb, 0 varování.
- `over_glosar_odkazy.py`: 0 nefunkčních odkazů v celé knize.
