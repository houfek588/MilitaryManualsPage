# Revize – dávka I: 101 r – 112 v (sken 200–223)

Stav: 24 stran zkontrolováno, `stav: zkontrolovano`, `overeno_clovekem: false` (beze změny).
`over_strany.py … --prisne`: 24 stran, 0 chyb, 0 varování. `over_glosar_odkazy.py`: 0 nefunkčních odkazů.

Přepis `de` porovnán strojově s OCR e-rara (všech 24 stran) a sporná místa ve skenu (101 r, 102 v, 103 r, 104 v,
109 v, 110 v, 112 v): přepis je spolehlivý, opravy OCR od překladatele sedí. Tisk má „a“ bez přízvuku (OCR „à“
čte chybně), „homes“ bez tildy, „si grand' silence“, „en peril“ (104 v), „ou si“ bez přízvuku (112 v).
Návaznost 100 v → 101 r („S'ensuyt donc | que …“ – „Z toho tedy plyne, | že …“) a 112 v → 113 r („& d'une | trompette“) je v pořádku.
Párování: každá strana má jeden blok `odstavec` s `pokracovani: true` (tisk sází text bez odstavcových zlomů) – ponecháno.

## Změny po stranách
| strana | změna |
|---|---|
| 101 r | „dělo se tak obtížně míří“ → „zaměřuje“; poznámka 1 zkrácena; poznámka 2 (bataille = voj) zrušena – opakovala glosář |
| 101 v | poznámka o stradiotech zrušena (opakovala heslo `stradiot`); drobná plynulost |
| 102 r | „včas začínáte zařizovat“ → „začínáte včas pamatovat na to“; čas slovesa |
| 103 r | poznámka (druhé „est“ místo „&“) zkrácena |
| 103 v | „mnohem bezpečněji“ → „s větší jistotou“ (plus seurement; „mnohem“ bylo navíc) |
| 105 r | překlep „lečemu“ → „lecčemu“; poznámka k ordonančním arkebuzírům zkrácena a „setniny“ → „roty“; poznámka ke kvintáně zkrácena |
| 105 v | *compagnie de gens a cheual* „setnina“ → „rota“ (glosář); *capitaines generaulx des osts* (au temps iadis) „generální hejtmani“ → „vojevůdci“ (antika, podle zadání); zrušeny poznámky ke ztracenému houfu a generálnímu místodržiteli (opakovaly glosář); zdvojené `{gensdarmes}` odstraněno |
| 106 r | „bitvy se vybojovávaly“ → „v bitvách se bojovalo“ |
| 106 v | *chef general* „hlavní velitel“ → „nejvyšší hejtman {chef general}“; „postavil na nohy“ → „uvedl do pořádku“ (redressé); poznámka k „bastillon“ zkrácena |
| 107 r | zdvojené `{homes d'armes}` (už `{gendarmerie}`) odstraněno; „přineslo zlé“ → „se zle vymstilo“; v poznámce o Gastonovi de Foix „vrchní velitel“ (zakázaná varianta) → „velitel francouzského vojska“ |
| 107 v | *membres* „ostatní členy [velení]“ → „ostatní hodnostáře“ |
| 108 r | poznámka k principům zkrácena na autorovo rozdělení 5/3/2 rot (definici má glosář) |
| 110 v | *officiers, membres & chefs* (2×) → „důstojníci, hodnostáři a velitelé“ |
| 111 r | *capitaine general* „generální hejtman“ → „nejvyšší hejtman {capitaine general}“ |
| 111 v | „s jízdou, které ta úloha přísluší“ → „jimž“ (vztahuje se k pikenýrům i jízdě); poznámka „baiser la terre“ zestručněna |
| 112 v | *le general* „vojevůdce“ → „nejvyšší hejtman {general}“ (velitel vojska, jež se cvičí; shodně s 111 r a zbytkem knihy); „vyložit ve zlém smyslu“ → „vyložit nesprávně“ (mauuais sens); *trompe de ueneur* „lovecká trubka“ → „lovecká trouba“; poznámka přepsána (věta je logická – druhá podmínka) |
| 102 v, 104 r, 104 v, 108 v, 109 r, 109 v, 110 r, 112 r | beze změny textu, jen `stav` |

## Rozhodnutá sporná místa ze zprávy preklad-I
1. 103 r „est la moindre partie“ – ponecháno, překlad podle smyslu s poznámkou (sken potvrzuje „est“).
2. 106 v „bastillon“ – ponecháno v `de`, poznámka.
3. 107 v „de la quand“ – překlad „když do něj proniká hlouběji“ ponechán.
4. 109 v „leurs premier ordre“ – tisk, ponecháno bez poznámky.
5. 112 v „ou si lon les pouoit …“ – věta je logická (další podmínka); „nesprávně“ místo „ve zlém smyslu“.
6. 105 r „attendre a la Quintaine“ – ponecháno „vyčkávat na místě jako kvintána“ s poznámkou.
8. 105 v „faict picquer tous a un temps“ – „všechny najednou pobídnout koně“ ponecháno; smysl: vyrazit
   současně až těsně před nárazem, jinak stát pevně (navazuje „il y a moindre peril a se tenir ferme“).
9. Velitelé sjednoceni podle ZADANI_REVIZE: 111 r, 106 v, 112 v → nejvyšší hejtman; 105 v a 110 r (antika) → vojevůdci.
10. *trompette* nástroj = trubka (bez `{}`), hudebník = trubač {trompette} – ponecháno.

## Dál sporné (k rozhodnutí člověkem)
- **111 v** „baiser la terre“ – „líbat zem“ s poznámkou (povel k pokleknutí / zalehnutí?). Alternativa „pokleknout k zemi“; nechávám doslovně.
- **112 v** *le general* – zadání připouští „vojevůdce“ v obecných úvahách; zvolil jsem „nejvyšší hejtman {general}“, protože jde o velitele cvičeného francouzského vojska (srov. 111 r, 112 r „lieutenant general“). Pokud má platit obecná úvaha, vrátit „vojevůdce“ bez `{}`.
- **113 r (mimo dávku)** nadpis kapitoly: „Comment un Chef general …“ je přeloženo „vrchní velitel“ – zakázaná varianta; navrhuji „Jak může nejvyšší hejtman {Chef general} řadit své voje …“. Nadpis „Následuje druhá kniha“ je bez tečky (de má „liure.“).

## Tiskové chyby (ponechány v `de`)
103 r „est la moindre partie“ (místo „& la moindre“); 106 v „bastillon“ (bataillon); 107 v „de la“ (de là?);
109 v „leurs premier ordre“.

## Návrhy do glosáře
| id | cs | fr tvary | kategorie | pozn |
|---|---|---|---|---|
| kvintana (nové) | kvintána | quintaine | vycvik | cvičný terč (kůl, otočná figura) pro útok kopím; „attendre a la quintaine“ = přijmout náraz stojmo |
| hodnostar (nové, volitelně) | hodnostář | membres | velitele | u Du Bellaye souhrnně nižší velitelé roty a legie (šikovatelé, kaprálové, desátníci…) – zadání je vede bez `{}`, heslo by vysvětlilo pojem |
| ordonancni-arkebuzir (úprava pozn) | ordonanční arkebuzír | – | jednotky | doplnit „u Du Bellaye jízdní arkebuzíři přidělení k ordonančním rotám kyrysníků“ (dnes pozn. neříká, že jde o jízdu) |
| nejvyssi-hejtman (úprava pozn) | nejvyšší hejtman | – | velitele | pozn. v `zaklad.yaml` mluví jen o Ottovi; doplnit „u Du Bellaye capitaine general / general / chef general – velitel královského vojska“ |

## Osoby a místa (beze změny proti preklad-I)
Fabius Maximus Cunctator, M. Minucius Rufus, Gaston de Foix (107 r), Konradin Štaufský, Karel I. z Anjou (107 r–v);
Marignano 1515 (102 r), Ravenna 1512 (105 v, 107 r), Neapolsko / Tagliacozzo 1268 (107 r–v).
