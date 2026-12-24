# Revize R10 – s. 138–150 (skeny 162–174)

Všech 13 stran je `zkontrolovano`. Každá strana byla přečtena ze skenu ve třech pruzích a porovnána s `de`; zvětšeně jen „hospickiren“,
„hutschen“ (s. 140), písmena v obrazci na s. 146 a začátek 19. oddílu (s. 150). Všech 20 výřezů `drevorez-167` až `173d` bylo otevřeno
a porovnáno s popisem a se skenem. `over_strany.py --prisne`: 0 chyb, 0 varování. `over_glosar_odkazy.py`: v dávce žádný nefunkční odkaz.

## Opravy

| Strana | Před → po | Důvod |
|---|---|---|
| 138 | „koule … ji nelze utěsnit“ → „koule … je nelze utěsnit“ | množné číslo *die kugeln … sie* |
| 138 | „vzadu nechat klesnout na zem“ → „její zadní konec spustit na zem“ | jasnější pohyb píky |
| 139 | „s přirozenou výhodou využívat [síly]“ → „jich tak využívat“ | předmětem je hlava, tělo a nohy; doplněk byl zbytečný |
| 139 | „vyběhl na průlom“ → „zaběhl útokem na průlom“; „dozadu“ → „pozpátku“; „vpravo vbok, [popřípadě] na kteroukoli stranu“ | význam |
| 140 | `de` hospickiren → hofpickiren; „dvorské poskakování“ → „dvorské popichování ostruhami“; přepsaná poznámka 2 | viz sporná místa |
| 140 | `de` SJndt → SIndt | sjednocení I/J, shoda se s. 143 |
| 141 | „vést“ → „nosit“ ručnici; „nevyskočil“ → „nevyrazil vpřed“ | *führen*, *fortspringe* |
| 142 | „provést svůj útok zdálky“ → „vypálit zdálky svou salvu“; přepsaná poznámka 3 | *charge*; autor na s. 148 vykládá *chargieren* jako palbu za chůze |
| 142 | „zásahy a výpady“ → „zásahy a kroky“ | *tretten*; překlad zůstává odhadem |
| 143 | „napáchat velké násilí“ → „způsobit velká spoušť“; rotmistr „stojí vpředu“ → „jde v čele“ | *gewalt*, *vor an tritt* |
| 145 | „po právu poučeni“ → „náležitě poučeni“ | *billich* tady není právní pojem |
| 146 | „cvičeni slovy a kusy“ → „dalším cvičením poučeni o povelech a kusech“ | *worte* = povely (tak i s. 150) |
| 146 | přepsané poznámky 2 a 3 | viz rozhodnutá místa |
| 147 | „při střelbě“ → „při semykání“, nová poznámka 1 | *im schiessen* stojí proti *im öffnen*, tisková chyba za *im schliessen*; `de` beze změny |
| 147, 148 | převracení řad a zástupů: „jdou řady … za sebou v zástupu“ → „jdou [muži každé] řady zástupem jeden za druhým“, obdobně zástupy | odpovídá obrazcům 172 a 172b |
| 148 | „Úplně se zatáčí takto“ → „Například úplně …“ | *Als* |
| 148–150 | {Chargieren}, {Saluiren}, {Chargiret}, {Saluiret} | hesla jsou nově v glosáři |
| 150 | `de` „300 Mann“ → „300. Mann“; „do boku“ → „do flanky {flanck}“ | tečka je pod skvrnou vidět; glosář |

Na s. 138–144, 148 a 150 byly doplněny další tvary v `{}` u termínů, které glosář zná.

### Popisy obrázků
Počty kroužků, teček a písmen i přepis a překlad popisků souhlasí se skenem u všech 20 obrazců, umístění v textu také. Upraveno:

| Obrázek | Změna |
|---|---|
| 168 | směr odtáčení: v obrazci nahoru, při čele vpravo tedy doleva; návaznost na 167d souhlasí |
| 169b | doplněno, že čelo je vpravo |
| 170, 170b | na bok položená písmena jsou všechna *b*, ne *b* a *q*; dřík ukazuje směr pohybu |
| 171 | čárky uprostřed nevedou „od mužů“, stojí na místě, které opustila druhá polovina |
| 171b | dolní dvě řady vpravo jsou *b* obrácená opačně; doplněn směr semykání a postup zadní poloviny |
| 172c | poslední řádek teček má tři tečky, čtvrté místo drží rohový muž, kolem něhož se šik zatáčí |
| 173b | tečky vlevo: patrně místa odešlých zástupů na druhém kraji |
| 173c | A stojí nad kroužky, B nad uličkou mezi dvojicemi *v*; střelci patrně o a b, pikenýři v (dřív bez výkladu) |
| 173d | směr střelby: skrze zástupy dopředu, skrze řady do boku |

## Rozhodnutá místa
- **146, semykání a rozestupování řad:** kroužky (stojící řada) jsou v 170b při pohybu vpřed vzadu a při pohybu vzad vpředu. To neodpovídá textu
  o semykání, ale přesně popiskům „das hinderste“ a „das forderste“ pod obrazcem 170c. Kresby jsou tedy nejspíš zaměněné; úsudek z obrazců.
- **147/148:** popisky „Rechts – Lincks“ stojí nad sebou v pořadí obrazce 172 (vlevo se otáčí pravý krajní muž, vpravo levý). Tabulka na s. 147 zůstává.
- **142, 5. kniha Vergilia:** není to citát, jen odkaz. *Ludus Troianus* i *caestus* do Aeneidy V patří, poznámka platí (z obecné znalosti).
- **139, rychlost pochodu:** přepočet v poznámce souhlasí (3 kroky = 4 hodiny na míli, 5 kroků = 2 h 24 min, tisk 3 hodiny).
- **150, soupis povelů:** 32 položek, pořadí nejdřív levý, potom pravý sloupec; opakované „Lincks öffnet die reyen“ je v tisku. Součet 300 mužů souhlasí.

## Dál sporná místa
| Strana | Originál | Překlad | Důvod |
|---|---|---|---|
| 140 | cortesische hofpickiren / hospickiren | dvorské popichování ostruhami | f a dlouhé s tu nelze rozeznat (stejně vypadá i f v sousedním *pferde*); čtení podle smyslu, z fr. *piquer* |
| 140 | hutschen | posouvat | tisk je zřetelný, výklad nejistý, poznámka zůstává |
| 142 | treffen vnder tretten | zásahy a kroky | snad *vnd tretten*; odhad |
| 142 | in einer follen vnd langen reihe | v plné a dlouhé řadě | smysl nejistý |
| 144 | im haseliren | při dorážení | i tady je možné f; snad z fr. *harceler* |
| 146 | halb / gar rechts vmb | vpravo vbok / vpravo čelem vzad | úhel tisk neuvádí |
| 138 | zum gantzen stande | ve stoji na místě | nejistý |
| 143 | vorjäger | ponecháno | nedoloženo |
| 148 | zusehen kompt | přijde na místo | snad tisková chyba za *zustehen kompt*; bez poznámky |

## Návrhy do glosáře
- Tvary: hlavní zbraň ← *überwehren* (s. 138); válečné cvičení ← *exerciren* (s. 145); zdvojování ← *doppelen, doppeln, doppelung, duppelung, doppelt* (s. 147, 150).
- Nové heslo: **převracení (protipochod)** ← *verkehren, kehret die glidt, kehret die reyen*.
- Nové heslo: **kulatý štít** ← *rondartschen* (s. 143).
