# Zpráva – revize B (mušketa): vyklad-musketa-1 až 4, musketa-01 až 43

47 stran, stav `zkontrolovano`. `over_strany.py --prisne`: 0 chyb, 0 varování; `over_glosar_odkazy.py`: 0 nefunkčních odkazů.
Skriptem ověřena shoda čísla, českého povelu a německého znění mezi seznamem a všemi 43 rytinami i cíl odkazu „Viz výklad“.

**Co je ověřeno na skenu:** celý text skenů 101–104 slovo po slově (pásy, u odst. 29 a slova „dey“ zvětšený výřez). V `de` nebyla nalezena
žádná chyba, přepis zůstal beze změny. Otevřeno bylo všech 43 rytin (otisk Rijksmusea), sporná místa ve výřezu.

## Opravy
| Strana | Před → po | Důvod |
|---|---|---|
| výklad 1, odst. 3 | [o něco] málo klesnout → trochu klesnout | zbytečný doplněk, shoda s ručnicí 2 |
| výklad 1, pozn. 6 | „nářeční tvar“ vypuštěn; šroub „zřejmě prochází pažbou“ | umístění šroubu je úsudek, text říká jen, že je tam mušketa nejlehčí |
| výklad 2, odst. 13, pozn. 1 | poznámka k *fast* zpřesněna | „pevně, těsně“; podle rytiny 13 |
| výklad 2, odst. 14 | a ne ho strhnout → a nestrhnout ho | čeština |
| výklad 2, odst. 17 | kvůli náloži … při nabíjení zdržuje → kvůli nabíjení se posouvají z místa, a to hbitému nabíjení velmi překáží | *ladung* = nabíjení, *fertig laden* = hbité nabíjení; pozn. 4 sladěna s ručnicí 16 („přesouváním“) |
| **výklad 3, odst. 38** | a pravou volně zvednout → a pravou měl volnou | *heben* nejspíš za *haben* (niz. *hebben*); ručnice, odst. 37 má „die rechte handt frey haben möge“; poznámka 4 přepsána |
| výklad 3, pozn. 2 | nahrazena odkazem na odst. 3 | opakovala se |
| povely 4, 11, 32 (seznam i rytiny) | držte zdviženou → držte vzhůru | závazné sjednocení ze ZADANI_REVIZE |
| rytina 2 | „víčka drží na šňůrkách“ → odměrky visí na šňůrkách, které procházejí i víčkem | podle výřezu |
| rytiny 4, 32, 36 | v místě zámku / za zámkem → hned za pánvičkou | ruka kryje zadní část zámkové desky |
| rytiny 11, 12 | hrot „se teprve blíží k zemi“ → je u země; „zapíchnutá“ → opřená hrotem | domněnka / nepřesnost |
| rytiny 22, 26 | „pod hlavní“, „pod ústím“ → mušketa je otočená hlavní dolů, pažba je nahoře | chybná poloha; při cvičení podstatné |
| rytina 23 | „sundává víčko, které zůstává viset“ → palcem odtlačuje víčko navlečené na šňůrce | víčko je ještě na odměrce |
| rytiny 18, 25, 28, 31 | stylistika, odkaz na rytinu 25, vypuštěny údaje opřené jen o kolorování | |
| **rytina 35** | „jen jinak vyrytá zem“ → v haagském exempláři nově vyrytá deska | viz níže |
| rytina 38 | „smeká klobouk na pozdrav“ → drží smeknutý klobouk, zřejmě na pozdrav | pozdrav je úsudek |

Bez změny po kontrole: výklad odst. 1, 15, 22, 24, 29, 36, 40; popisy figur 1, 10, 24.

## Rytina 35
- Otisk Rijksmusea č. 35 je z téže desky jako č. 3 (shodné šrafy, dlažba i kouř). V exempláři KB (skeny 109 a 173) jsou č. 3 a 35 dvě různé desky:
  táž postava, ale jiná kresba tváře, dlažby a kouře. Údaj v `kniha.yaml` („kresba je táž“) tedy pro musketa-35 neplatí;
  zvážit doplnění nebo použití výřezu ze skenu 173.

## Sporná místa
| Místo | Originál | Překlad | Poznámka |
|---|---|---|---|
| 1, odst. 1 | die Musquetten in der rechten handt haltend | mušketu, kterou drží v pravé ruce | věcná chyba předlohy (má být vidlice), ponecháno s poznámkou |
| 2, odst. 17 | dieselben wegen der ladung verruckt werden | kvůli nabíjení se posouvají z místa | *dieselben* vztaženo k odměrkám; věta je v předloze nejasná |
| 2, odst. 29 | Zum 29. [nečitelné]b den ladtstecken | [jak] má …, [aby] | čitelné jen koncové „b“; „wie er vmb“ je pravděpodobný úsudek, v `de` nedoplněn. Rozhodl by jiný exemplář |
| 3, odst. 38 | die rechte frey heben möge | pravou měl volnou | doslovné „zvednout“ by odpovídalo rytině; obojí je v poznámce |
| 3, odst. 40 | vnter die handt abblasen | ofouknout pod ruku | výklad v poznámce je úsudek |

## Rozdíly proti dávce A (neopraveno, k rozhodnutí)
- *herfür bringt*: ručnice 30 „přineste před sebe“, mušketa 31 „přineste dopředu“.
- *wegrucken*: ručnice 13 „neškubat jím“, mušketa 14 „nestrhnout ho“.
- Poznámka o velkém šroubu u ručnice (výklad 1, pozn. 4) tvrdí bez výhrady, že šroub „drží hlaveň v lůžku“; text to neříká.

## Neověřeno
- Shoda ostatních rytin (kromě 1, 3 a 35 nejsou skeny rytin KB připravené) s otiskem Rijksmusea; podle nálezu u č. 35 ji nelze brát za jistou.
  Č. 1 bylo porovnáno jen v celkovém náhledu: kresba souhlasí, značka rytce má v KB tvar „IDGheÿn in“ bez teček.

## Návrhy do glosáře
Žádné nové heslo; tvary použité v dávce v glosáři jsou.
