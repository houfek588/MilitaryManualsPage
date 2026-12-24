# Garrard 1591 – revize, dávka 15 (str. 274–293)

Všech 20 stran je ve stavu `zkontrolovano`; `over_strany.py --prisne` 0 chyb a 0 varování, `over_glosar_odkazy.py` 0 nefunkčních odkazů.

**Rozsah kontroly.** Každá strana byla čtena celá na skenu po pruzích (277 na celé straně, místo *Pickeaxes* na 278 v 600 dpi) a `de` navíc strojově porovnáno
s přepisem TCP; všechny odchylky jsou vysvětlené (dočtená místa, rozepsané zkratky, slova přesunutá přes hranici stran, opravy). Český text je porovnán větu po větě.
Fakta v historických poznámkách jsou posouzena jen z obecné znalosti.

## Počty oprav
| Druh | Počet |
|---|---|
| `de`: čtení | 1 (278) |
| `cs`: věcné opravy smyslu | 8 (275, 278, 279, 285, 287, 288, 291, 293) |
| `cs`: stavba věty a čeština | 18 (274, 276 dvakrát, 279 dvakrát, 280 třikrát, 282, 283 dvakrát, 285 dvakrát, 287, 288 dvakrát, 289, 292) |
| terminologie podle glosáře (umělé ohně, ohnivá trouba, fašina, bašta) | 6 (274, 275 dvakrát, 282, 286, 290) |
| nové odkazy na glosář | 21 |
| zrušené odkazy (vedly na jiné heslo nebo se opakovaly) | 16 |
| poznámky: zrušené / upravené / nové | 7 (275 dvě, 284 dvě, 287 dvě, 290) / 2 (279, 288) / 1 (283) |
| obrazce | 2 (277 nový výřez, 293 potlačen prosvítající rub) |

## Důležité opravy
| Str. | Před → po | Důvod |
|---|---|---|
| 278 | `de` *Pickeares* → *Pickeaxes* | písmeno má v 600 dpi dolní dotah jako x v *Axeltrees*; chyba přepisu TCP, ne tisku |
| 278 | „Užitek jejich práce totiž vojsku … prospívá“ → „Vojsko je přitom díky jejich práci … dobře zaopatřeno a posíleno“ | podmětem je vojsko; „totiž“ dávalo nesprávnou příčinu |
| 279 | „hlavní kol“ → „kolových nábojů“ | *Naues* = náboje kol; „hlaveň“ je u děl něco jiného |
| 279 | poznámka k *Salt* | nový výklad: it. *sale* = sůl i množné číslo slova *sala*, náprava; označeno „snad“ |
| 275 | „Čas od času se musí předem postarat“ → „Průběžně se musí předem starat“ | *From time to time* zde znamená soustavně |
| 274, 275 | „ohnivá díla“ → „umělé ohně“ | závazný termín; „ohnivá díla“ mátla s děly |
| 275, 282 | „trubice“ → „ohnivé trouby“ {Trunckes / trunckes} | glosář; na 282 stojí před „a koule s divokým ohněm“ |
| 282 | „umělé sudy“ → „důmyslně zhotovené sudy“ | *artificiall* = zhotovený s umem |
| 283 | „s příkopy {Trenches}“ → „s příkopy“ s poznámkou | viz níže |
| 285 | „ustupuje umělým povolením spíše než“ → „spíše umně povoluje a ustupuje, než aby vzdoroval“ | nesrozumitelné; věta pokračuje na 286 „silou zarputilého odporu“ |
| 287 | „dokud se baterie [teprve] zřizuje“ → „zatímco probíhá ostřelování“ | *whilst the batterie is in making*: trosky, které mají vojáci odklízet, vznikají až ostřelováním (srov. *battery made*, 280) |
| 288 | „podkopat“ → „prokopat“ kurtinu nebo baštu | *cut*, ne *myne* |
| 291 | „čas od času oddalovat“ → „znovu a znovu oddalovat [rozhodnutí]“ | *deferre time after time* |
| 293 | „přiblížit se tak“ → „tak blízko“ | vypadlé *so neere* |

## Výslovně zadaná místa
- **Seznamy (274, 275, 279, 281, 282):** položky spočteny proti skenu, žádná nechybí a nepřebývá. Čísla se v nich nevyskytují, jen „jeden“ kovář a tesař na dělo (274).
- **great Maister(s):** 279 *the great Maister*, *great Maisters ordinances* = zbrojmistr. Na 274 spojení nestojí; je tam *this great Officer* a *chiefe Captaine & master*, přeloženo „vrchnímu veliteli a mistrovi“.
- **283 Trenches:** příkopy. Jde o příkop pevnosti, o několik řádků níže *Ditch*; stejně 284 *Scarpe of the wall or the Trenches*. Odkaz na heslo zákop zrušen, vysvětluje to poznámka.
  Na 284 *crooked Ditches and Trenches* jsou naopak přibližovací zákopy obléhatelů, tam odkaz zůstal.
- **286/287:** 286 končí „Merlones,“ a 287 začíná „Curtines“; v pořádku v `de` i `cs`.
- **287:** *false Portes* = výpadní branky, *Sholders* = ramena bašt, *Merlone* = merlon; potvrzeno.
- **290 reall:** ponecháno „královské“, bez závorek. Věta odkazuje slovy *as is aforesaid* na *force of a Royall Armie* (289), je to tedy výjimka, kterou zadání revize připouští; poznámka zůstává.
  Na 285 *firme and reall defence* = „pevná a skutečná obrana“.
- **290, 292:** valivý zákop sjednocen, výklad přebírá glosář.

## Sporná místa k rozhodnutí člověkem
1. **275** *Quicke peall* – ponecháno nepřeložené. Na skenu je čtení jisté, význam ne; snad zdvojené *quicklime*.
2. **276** *turned towards the fall of the Water, and the other towards the running of the streame* – „po proudu … proti běhu vody“. Úsudek podle funkce mostu.
3. **279** *Salt* – „soli“ podle tisku; výklad omylem z italštiny je domněnka, předloha nenalezena.
4. **283** *which the enemie cannot lay so low, as if the angle were round beneath* – srovnání je v originále nejasné (poznámka).
5. **284** *couers, countercouers* – „krytá postavení, protikryty“; přesný význam není jistý.
6. **286** *that they may be easyly endomaged with fyre* – „[ne]mohl snadno poškodit“; tisk říká opak.
7. **286** *in making of Lotte … dispearse and sowe them* – drny, „osévat“; *sowe* může být i „sešívat“.
8. **287** *the same remayne discouerd* – „zůstala [ne]odkrytá“; tisk říká opak.
9. **290** *Duke Charles at Metz* – patrně Karel V. (1552–1553), titul nesedí.

## Nejistá fakta v poznámkách
Baron de Chevreaux (289), tábor u Rijmenamu (289), Colonnův výpad u Florencie (293), Mirandola a Siena (293): v textu označeno „patrně“ nebo „snad“.
Odkaz na Barreta (288) ověřen v edici, doplněna str. 125.

## Návrhy do glosáře
- **`Caualiere`, `Caualieres`** vedou na heslo *kavalír (voják)*, i když jde o opevnění. Na 284, 286 a 287 jsem proto závorky zrušil. Totéž je třeba ověřit na ostatních stranách o opevnění
  (např. 303, 304 a nový způsob opevnění 308–331). Oba významy nelze rozlišit tvarem; možné řešení je nechat tyto tvary jen u hesla opevnění a voják jen pro *Caualieres of the …*.
- **`flanke`, `flancke`** vedou na *bok (šiku)*; u bašty jsou bez závorky (287). Na 294 odkaz *flankes* vede patrně také na šik (dávka 16).
- `konstabl`: výklad hesla mluví o dělostřelci 17. století; doplnit, že u Garrarda je to poddůstojník nad dělostřelci nebo zástupce zbrojmistra. *Constable* (282) vede na konetábla, zůstává bez závorky.
- `umely-ohen`: přidat tvar *fyre worke* (275). `merlon`: chybí výklad (plný díl předprsně mezi dvěma střílnami).
