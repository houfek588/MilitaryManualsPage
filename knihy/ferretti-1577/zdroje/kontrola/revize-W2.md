# Revize W2: rejstrik-13 až rejstrik-23

Hotovo 11 stran, `stav: zkontrolovano`. `over_strany.py --prisne`: 0 chyb, 0 varování; `over_glosar_odkazy.py`: 0 nefunkčních odkazů.
Každý řádek a číslo jsem četl na skenu (pruhy). Pro každé heslo jsem přečetl český text odkazované strany, u sporných i italský.

## Počty položek (sken = de = cs)
| 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 | 21 | 22 | 23 | celkem |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 26 | 29 | 27 | 33 | 27 | 32 | 29 | 36 | 31 | 30 | 18 | 318 |

Pořadí i přiřazení čísel k položkám souhlasí se skenem; shodu čísel `de` × `cs` jsem ověřil i strojově.

## Opravy podle druhu
- `de`: 0. Znění hesel: 10. Cíl odkazu: 2. Poznámky: 2 zrušené, 5 přepsaných.
- Formát: `pokracovani: true` u prvního seznamu stran 17–23 (13–16 ho měly), čárka místo tečky mezi dvěma odkazy (7×).

## Důležité opravy
| Strana | Heslo | Před → po | Důvod |
|---|---|---|---|
| 18 | *Deue esser molto trattabile* | poznámka o furýrovi zrušena | po revizi mluví strana 14 o šikovateli, stejně jako rejstřík |
| 18 | *Deue imitare, corteggiare, e totalmente obedire* | odkaz 015 → 016, poznámka | doslova *totalmente vbbidire, & imitare* je na s. 16; na s. 15 jen přizpůsobovat se a poslouchat |
| 20 | *Fin che non vede disarborata l'Insegna* | „sňatý z žerdi“ → „že prapor už není vztyčen“ | podle s. 8 |
| 16 | *Pagani antichi* | „málo vážili smrti“ → „málo dbali smrti“; poznámka „mluví opačně“ zrušena | heslo textu s. 122 neodporuje: smrti dbali málo, protože jim šlo o slávu |
| 16 | *Ben'osseruato…* 53 | věta přestavěna („kdežto samotný počet vojáků ne vždy“) | původní znění bylo nesrozumitelné |
| 19 | *il molto saper variare* | „patrně“ v poznámce nahrazeno | s. 32 má téměř tatáž slova (*in questo vfficio bisogna necessariamente variare*), ovšem o nejvyšším šikovateli |
| 23 | *Vita humana incerta* 126 | poznámka doplněna | číslo 126 nese chybně i s. 125; tam je život jen „rozličný a plný obtíží“, nejistota je na s. 110 |
| 23 | *Voti offerti alla Maestà di Dio* | „Sliby obětované…“ → „Přání vznesená k Velebnosti Boží“; ctenari-1 → venovani-3 | viz sporná místa |

Drobné: 13 (doplněn podmět *lance spezzate*), 14 („hlavní ochranou“ podle s. 73, bez `{guardia}`), 15 („Nové [vojenství]“), 16 (*Paghe morte*, spojky), 19 („z hlavního skladu“ podle s. 94),
21 („Za jakým účelem“ stejně jako na rejstrik-14), 23 (citát v poznámce podle s. 5: „sytí a klame dav“).

## Čísla tisku, která nesouhlasí
Znovu jsem prošel všechny případy ze zpráv R2 a R3 pro strany 13–23; čísla jsou na skenu opravdu tak a cíle odkazů platí. Nově přibyl jen přesun *Deue imitare* na s. 16.
- **14** *Luoghi primi* 88 / *Quali… piu sospetti* 17: záměna čísel potvrzena, s. 88 má tatáž slova („nejvíc ohrožená a nejdůležitější“).
- **22** *cuneo, forbice, sega* 90: klín a pila jsou na s. 93, nůžky v knize nejsou (hledáno v celém italském textu).

## Sporná místa k rozhodnutí
1. **23** *Voti offerti alla Maestà di Dio* (první list čtenářům). Takové místo v knize není. Nejblíž je závěr věnování, s. venovani-3: *Così piaccia alla Maestà del Nostro Signore Iddio…*, tedy přání velkovévodovi. Výklad *voti* = přání je úsudek; mohou to být i sliby.
2. **21** *Qual parti deue possedere oltra l'ordinarie* 36 → s. 72: podle obsahu, bez doslovné shody. V poznámce je „patrně“.
3. **13** *Deuono fedelmente riferire al Capitano* 34.72: s. 34 mluví o plukovníkovi, s. 72 o hlášení nic nemá. Ponechány oba odkazy s poznámkou.
4. **15** *Nimicitie, e lor danni, e costume* 21: s. 21 mluví o škodách ze sporů; slovo *inimicitia* a její škodlivost jsou výslovně na s. 3. Ponecháno 21 bez poznámky.
5. **17** *Pouertà noiosa nella buona fortuna*: překlad podle tisku, poznámka upozorňuje na *bassa* ze s. 108.
6. **15** *Monitione di poluere… bene, e mal conditionata*: konec hesla je připojen nesouvisle; vztažen k prachu v `[…]`.

## Chyby tisku ponechané v `de`
*gante di Guerra*, *Guerì* (15). Na 15 je nad *i* ve slově *Nimicitie* zbytečná vlnovka; přepsáno bez ní.

## Pro dávku W1 a vedení knihy
- První seznam stran rejstrik-2 až 8 nemá `pokracovani: true` (9–23 ho mají).
- Tři hesla o Cosimovi na rejstrik-9 míří na ctenari-4; velkovévodu Cosima jmenují jen věnování (venovani-1 až 3). Zvaž stejný postup jako u *Voti*.

Návrhy do glosáře: žádné.
