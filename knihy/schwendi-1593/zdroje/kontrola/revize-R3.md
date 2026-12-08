# Revize R3 – str. 034–053 (skeny 44–63)

Všech 20 stran prošlo kontrolou `de` proti skenu BSB (1100 px, sporná místa ve výřezu) a OCR (slovní diff). Kontrolovalo se také
`cs` proti `de`, terminologie podle `ZADANI_REVIZE.md` a poznámky. Všechny strany mají `stav: zkontrolovano`,
`overeno_clovekem: false`. `over_strany.py --prisne`: 20 stran, 0 chyb, 0 varování. `over_glosar_odkazy.py`:
v dávce nejsou žádné nefunkční odkazy (4 nefunkční odkazy v knize jsou na str. 124, 164 a 165 a do této dávky nepatří).
Ověřil jsem i to, že každý odkaz `{}` v dávce vede na správné heslo (Feldtherr/Feldherr → vojevůdce,
Feldtoberst → polní hejtman, Hauffen → šik atd.).

## Přepis (`de`)
Přepis od překladatele je velmi dobrý. Proti skenu jsem nenašel žádné chybějící ani chybně přečtené slovo, iniciály
jsou doplněny správně a slova rozdělená přes hranici stran jsou na správných stranách (Hoffgesind → 035, sollen → 043,
vrsachen → 047, Wagenburg → 049, Vneinigkeit → 053; „genburg/“ dole na str. 48 je kustoda).
- **Párování 052:** věta „Da es sich begebe / daß der Feind abzüge …“ začíná v tisku na novém řádku, ale **bez odsazení**
  (ověřeno ve výřezu). Patří tedy do předchozího odstavce. Bloky jsem sloučil (`de` i `cs`), takže 052 má nyní 3 bloky.

## Překlad – věcné opravy a stylistika (výběr)
| strana | změna |
|---|---|
| 034 | Navázání na 033: „Vojevůdce má spolu s …,“ + „případně i s mistrem vozové hradby …, **být** sám přítomen …“ (v původním znění chybělo sloveso). „převýšit svými děly“ → „ani na nás z vyšších míst střílet z děl“ (*vberhöcht*); „položeni v nížinách“ → „rozloženi“. Poznámka 1 je zkrácená. |
| 035 | „leží celé válečnictví ladem“ → „celé válečnictví se zhroutí“; „Munici se na vhodném místě obehná šancí“. |
| 036 | *Besoldungen* = „vysoké žoldy“ (podle glosáře žold, dříve „platy“). *finantz* = „lichvářské kličky“ místo „finty“: dobové *Finanz* znamená lichvu nebo podvodný obchod, poznámku 4 jsem o to rozšířil. „nastoupit tuto cestu“ → „zvolit“. |
| 037 | *Articul* = „artikuly“ (podle zadání, dříve „články“); *gemärckt* = „ocejchovány“; *Pferd* = „jezdců“ (místo „koní“). |
| 038 | „tam se má tím lépe zajistit ochrana střelci a jinými [oddíly]“ (předtím toporné). |
| 040 | *Huren* = „nevěstku“ (dříve „ženštinu“; glosář: Huren vnd Buben = nevěstky a pacholci). U „es lige dann in einer Schantz“ je doplněk „[pěchota]“ místo „[stráž]“: středorodé *es* se vztahuje k *das Fußvolck*, ne k *die Wacht*. |
| 042 | Dvojí zápor „zabránit tomu, aby nevpadl, nepobil …“ jsem přepsal na kladné „zabránit, aby vpadl, pobil …“; *wie sich das Volck drein schicke* = „jak si přitom lid počíná“. |
| 043 | *Geleytsleut* = „muži doprovodu“, „dát doprovodu průvodce“ (odstraněna dvojice „průvodní oddíl / průvodce“). |
| 044 | *daß man derselben dest länger geniessen möge* = „aby píce vystačila tím déle“; *auff einander halten* = „navzájem podporovat“. |
| 045 | *Datum* (DWB: „sein Datum auf etwas stellen“ = vložit do něčeho svou snahu, upnout k něčemu záměr) = „do čeho chtějí … vložit své hlavní úsilí a naději“ (dříve „oporu“); „příliš jistý“ → „počínat si příliš sebejistě“. Poznámka 1 je opravená. |
| 046 | Viz sporná místa (*durch die Haar*). „vojevůdce musí“ → „má“ (*soll*); „kládat ležením“ → „zakládat ležení“; „spoléhá-li nepřítel na spěch a na bitvu“. |
| 047 | *redlichst* = „nejzdatnější“ (dříve „nejpoctivější“; *redlich* ve vojenském smyslu znamená statečný). |
| 048 | Poznámka 2 bez zakázaného výrazu „vrchní velitel“: nově „velitel celého vojska (polní hejtman)“. |
| 050 | *grosse Kundtschafft legen* = „bedlivě vysílat zvědy“ (dříve „vynaložit mnoho zvědů“). |

## Terminologie
- Podle zadání jsem doplnil `{Feldtherr}` / `{Feldtherrn}` / `{Feldherr(n)}` při prvním výskytu na stránkách 034–053
  a `{Feldtoberst}` / `{Feldtobersten}` na stránkách 036, 037, 041, 042, 043, 047, 048, 051 a 052.
- Další nově funkční odkazy jsem doplnil při prvním výskytu: `{Capitan der Justicien}` (035), `{Capitan von der Iusticia}` (038),
  `{Vorkauff}` a `{Mercatantern}` (037), `{Hinterhalts}` (044), `{Branntmeister}` a `{Brennfahnen}` (053).
- `{finantz}` jsem odstranil, glosář tento tvar nezná.

## Sporná místa (k rozhodnutí)
1. **046** – *„vnd die Gewißheit des Obsiegs durch die Haar / nicht auß den Händen lesset“*. Navrhuji a do textu jsem
   zapsal čtení „durch die Haar“ = *durch die Harre* (vyčkáváním, vytrváním), což je souběžné s „in die Harr“ na str. 54.
   CS: „a nevypustí z rukou jistotu vítězství, kterou mu přinese vytrvalé vyčkávání“. Poznámka uvádí, že čtení není
   zcela jisté. Alternativa (původní překlad): obrazné „nenechá si jistotu vítězství proklouznout mezi prsty a vyrvat z rukou“.
2. **039** – *„Aber kein reisiger Knecht wirt darvnter gestattet / sonder soll preiß seyn“*. Překlad „jinak má být vydán v plen“
   s poznámkou jsem ponechal. *preiß* = Preis/Beute je pravděpodobné, ne jisté.
3. **052** – sloučení odstavců (viz Přepis). Tisk nemá u věty „Da es sich begebe …“ odsazení, obsahově však začíná nové téma.
   Pokud by se měl brát ohled na obsah, šlo by bloky znovu rozdělit.
4. **048 / 053** – tiskové chyby „fliegen“ (za *fliehen*) a „bremmen“ (za *brennen*) zůstávají v `de` a jsou vysvětleny v poznámce.
5. **040** – doplněk „[pěchota]“ u *„es lige dann in einer Schantz oder Wagenburg / darinnen es sich ein Weil auffhalten möge“*.
   Gramaticky se *es* vztahuje k *Fußvolck*, ale smysl (stráž pěších i jezdců) by unesl i „[stráž]“.
6. **Rejstřík** (jiná dávka): rejstřík uvádí „Vom abziehen vorm Feind 47“, nadpis je však v tisku na str. 49 (sken 59).
   Doporučuji v `de` nechat 47 a v `cs` odkazovat na [[049]] s poznámkou.

## Hranice dávek
- **033 → 034:** návaznost je v pořádku (033 končí „Der Feldtherr soll neben dem Feldtmarschalck / Zeugmeister /“,
  034 má `pokracovani: true`). Českou větu jsem opravil doplněním „být“ na straně 034, stranu 033 jsem neupravoval.
- **053 → 054:** 053 končí odstavcem „… Belägerung begebe.“. Na 054 začíná „Dann da verzehrt …“ bez odsazení
  (ověřeno ve výřezu skenu 64), takže `pokracovani: true` na 054 je správně a čeština navazuje.

## Návrhy do glosáře
| id (návrh) | cs | tvary | kategorie | pozn |
|---|---|---|---|---|
| prostredni-voj | prostřední voj | Mittelzug, Mittelzugs, Mittelhauffen | pochod | hlavní síla mezi předvojem a zadním vojem |
| picovaci-korouhev | pícovací korouhev | Futterfahnen | pochod | korouhev, u níž se shromažďuje a pochoduje trén |
| slepy-poplach | slepý poplach | blinden Lermen | ležení | cvičný, předstíraný poplach |
| rodel | rodel (soupis) | Rotell | správa | jmenný soupis mužstva |
| soumar | soumar | Saumbpferd | trén | |
| pruvodce | průvodce | Wegführer | pochod | znalec cest přidělený doprovodu |
| (doplnit tvar) zvěd | zvěd | Kundtschafft (ve smyslu zpravodajství) | | Kundtschafft je zatím jen u hesla *svědectví* |
| (doplnit pozn.) tažení | – | Zug | | u Schwendiho často „pochod“ (Hauffen im Zug); odkaz `{Zug}` vede na „tažení“ |
| (doplnit pozn.) glejt | – | Geleyt | | ve smyslu „ozbrojený doprovod (proviantu, pícování)“, ne jen průvodní list |
| datum (rčení) | záměr, úsilí | Datum | | „sein Datum auf etwas stellen“ = vložit do něčeho svou snahu (DWB) |

Osoby a místa pro rejstřík: beze změny proti `preklad-T3.md` (turecký císař – 051, pašové – 051, Turci, Němci,
Vlaši, křesťané).
