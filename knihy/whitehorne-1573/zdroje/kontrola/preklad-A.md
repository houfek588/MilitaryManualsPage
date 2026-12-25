# Překlad – dávka A (titul, 002r–004v, 005v–007v)

Přepsáno ze skenu (verze PDF, sporná místa porovnána s verzí `iiif/`), přeloženo, `stav: prelozeno`. `over_strany.py --prisne`: 12 stran, 0 chyb, 0 varování.
Strana 005r (vzorová) nebyla měněna.

## Obsah
- **Titul.** Název, obsah spisu, impresum.
- **Kap. 1 (002r–003r).** Čtvercový šik podle druhé odmocniny: 100, 200 a 35000 mužů; rozestupy podle Vegetia (70 × 30 stop).
- **Kap. 2 (003r–006v).** Pochodový sled o třech částech a jeho převod do čtverce: 81, 100, 121, 3969, 5776, 2809 a 4000 mužů.
- **Kap. 3 (006v–007v).** Klín (1, 3, 5 … mužů); 100, 120 a 123 mužů.
- **Kap. 4 (007v).** Začátek nůžek; obrazec je až na 008r (dávka B).

## K opravě vedoucím knihy
- **`005r.yaml` má `sken: 15`, správně má být 13** (list N r = 2N + 3; 15 je 006r). Stranu jsem neměnil.

## Obrazce (kroužky spočítány na skenu, z větší části i strojově)
| Soubor | Napočítáno | Text | Čelo |
|---|---|---|---|
| obrazec-002r | 10 řad × 10 = 100 | 100 | nahoře |
| obrazec-002v | 10 × 10 = 100 | 100 | vpravo |
| obrazec-003r | 27 řad × 3 = 81 | 81 | vpravo |
| obrazec-003v | 3 části po 9 × 3; 79 kroužků + A | 81 | vpravo |
| obrazec-003v-b | 9 × 9; 80 kroužků + A | 81 | nahoře |
| obrazec-004r | 27 řad × 3; 79 kroužků + A; 18 H | 81 + 18 | vpravo (bez nápisu, podle polohy A) |
| obrazec-004r-b | 10 × 3, 10 × 4, 10 × 3 = 100; 20 H | 100 + 20 | vpravo |
| obrazec-004v | 10 × 10 = 100 + A mezi řadami; 20 H | 100 + 20 | vpravo |
| obrazec-004v-b | 11 × 4, 11 × 3, 11 × 4 = 121; 22 H | 121 + 22 | neoznačeno |
| obrazec-007r | 1 až 19 = 100 | 100 | nahoře (hrot) |

Písmeno A (prapor) zabírá v 003v a 004r místo dvou kroužků, v 003v-b jednoho. Obrazce jsou vyříznuty bez otáčení, jak stojí v tisku; všechny do 101 kB.

## Chyby tisku a výpočtů (v `de` ponechány)
- 005v: „comes to .71.“ místo 17 (poznámka).
- 007v: „whiche is .46.“ místo 49 (poznámka); závorka končí až za „by a man onely“. Verze `iiif` je rozmazaná, číslo 46 je čteno jen z verze PDF.
- 006r: „the sayde rancke to be deuided into three parts .lxiii. to a rancke“ – smysl a Tartaglia žádají tři části po 63 řadách (přeloženo podle tisku, poznámka).
- Bez poznámky: 003r „fowresqaure“, 006v „nnmber“ a „awaies“, 007v „bewene“ (na konci řádku „be=wene“), 004v „perting“. Titul „Fugures“ je v poznámce.
- Ostatní čísla a výpočty souhlasí (přepočítáno).

## Nejistá čtení
- Titul: „di=/uers“ – začátek řádku vypadá jako „ners“; psáno „diuers“.
- 003r: „.81.“ podruhé má poškozenou osmičku (vypadá jako „s1“).
- 003r: „iorneing“ – předposlední písmena nelze jistě odlišit od „iorneiug“.
- 005v: „is as muche“ – první písmeno poškozené (vypadá jako „es“); „ouerplus“ před „onelye one“ je z části setřené.
- 006v: „ouerplus“ s porušeným o („cuerplus“).
- 007v: „and the verye same“ – vypadá jako „aud“.

## Sporná místa
1. 002r „the fowresquare roote or Quadrante number“ → „druhou odmocninu neboli čtvercové číslo“. Whitehorne klade oba pojmy vedle sebe, míní odmocninu (poznámka).
2. 002r „so manye oughte to be set in araye“ → „po tolika se mají muži stavět do šiku“; Tartaglia má „do řady“ (per fila).
3. 003v „the one on the righte hande, and the other on the lefte hande“, prapor „in the middest of the firste parte“ – věcný rozdíl: Tartaglia (044r) vede obě části po téže straně a prapor staví do druhé části (poznámka).
4. 004r a 004v „Forewarde / Rerewarde“ → „čelo / týl“, na 004v „vpředu“; bez `{}`, protože heslo by vedlo na předvoj a zadní voj.
5. 006r „whome minding in a suddaine to bring“ – vztahuje se mluvnicky k 31 mužům, věcně ke všem 4000 (poznámka).
6. 003r „Capitaine“, 006v „captain“ → „velitel“ podle zadání, bez `{}` (heslo je kapitán). Tartaglia má na místě 003r šikovatele.
7. „araye“ je v této knize šik; heslo glosáře vede na pochodový šik, proto je bez `{}`.

## Návrhy do glosáře (tvary)
- arkebuzír: Harkabutter, Harkabutters
- odmocnina: fowresquare roote, quadrante roote
- šikovatel: Sergant, Sergiant
- nůžky (šik): Sheeres
- nové heslo k úvaze: čtvercové číslo ← Quadrante number, Quadrante nomber, quadrant nomber (číslo, jehož odmocnina je celá)
- pro tuto knihu zvážit výjimku: araye, aray → šik

Bez doplnění zůstává v dávce nefunkčních 7 odkazů: {Harkabutters} 2×, {fowresquare roote} 2×, {Sergant}, {Sergiant}, {Sheeres}.

## Rejstřík
Osoby: Peter Whitehorne, Vegetius, W. Williamson, John Wight. Místa: Londýn.
