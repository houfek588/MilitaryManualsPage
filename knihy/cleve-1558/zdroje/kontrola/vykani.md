# Sjednocení vykání (cleve-1558)

Autor oslovuje jednoho adresáta (knížete Karla) francouzským *vous*. V poli `cs` jsem sjednotil vykání na jednotné číslo mužského rodu („měl byste“, „jste ustanovil“, „vy sám“, „byl byste nucen“). Francouzský tisk má u přísudkových jmen sám převážně jednotné číslo (*vous estes seur*, *deliberé*, *pressé*, *diligent*, *couart*, *surprins*, *fort*, *esbahy*).

## Rozsah
- 155 náhrad ve 63 souborech stran (033–148). Pole `de`, `stav` ani glosář jsem neměnil.
- Poznámka: 048 pozn. 3 (citát ze Solmse „abyste polnímu maršálkovi dal“).
- Typy změn: příčestí v kondicionálu (měli/museli/mohli byste → měl/musel/mohl byste), minulý čas (jste určili/ustanovili/zvítězili → určil/ustanovil/zvítězil), trpné tvary a přísudková jména (překvapeni → překvapen, přítomni → přítomen, jisti → jist, silní → silný, rovni → roven, pilní/zbabělí/smělí/krutí/rozvážní → pilný/zbabělý/smělý/krutý/rozvážný), zájmeno *sám* (sami → sám, vy sami → vy sám, vám samým → vám samému).

## Ponechané množné číslo (sporné případy)
| Strana | Text | Důvod |
|---|---|---|
| 056 | „když jste rozděleni na dvou nebo třech místech“ | fr. *vous estes separez*. Jde o vojsko rozdělené do několika ležení, jednotné číslo („rozdělen“) by u jedné osoby nedávalo smysl. |
| 071 | „seřadit se čelem k městu, připraveni odrazit výpady“ | fr. *prests*. Vztahuje se na knížete spolu s „těmi několika lidmi“, které si ponechá. |
| 091 | „budete vy i vaši tak sužováni“ | Výslovně *vy i vaši*. |
| 137 | „Jste-li však do sebe zaháknuti“ | fr. *acrochez ensemble*: vzájemné zaháknutí vaší lodi a nepřátelské lodi. Navazující „byste shořeli“ jsem převedl na „byste shořel“. |
| 149 | „kvůli nimž byste se museli rozdělit“ | Rozdělí se loďstvo (vy a vaši hejtmani). |

Převedl jsem na jednotné číslo, přestože francouzský text má množné číslo (vy = kníže s vojskem): 048 *loing logez* („kdybyste se položil daleko“), 058 *prests* („nejste-li k útoku připraven“), 070 *venus* („odkud jste přišel“), 137 *bruslez* („byste shořel“), 142 *venus* („odkud jste připlul“). Pokud by se mělo zachovat kolektivní čtení, týká se to právě těchto míst.

Kontrola: `over_strany.py --prisne` 159 stran, 0 chyb, 0 varování; `over_glosar_odkazy.py` 812 odkazů, 0 nefunkčních.
