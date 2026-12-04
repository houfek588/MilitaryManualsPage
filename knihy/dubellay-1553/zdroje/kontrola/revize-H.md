# Revize – dávka H (Du Bellay 1553), listy 89 r – 100 v

Strany `089r`–`100v` (24 stran, sken 176–199): všechny `stav: zkontrolovano`, `overeno_clovekem: false`.
Kontrola: `over_strany.py … --prisne` → 0 chyb, 0 varování; `over_glosar_odkazy.py` → 0 nefunkčních odkazů.

## Originál (`de`)
Přepis porovnán s OCR e-rara (slovní diff) a všechny rozdíly OCR ↔ `de` posouzeny; sporná místa ověřena ve skenu
(089r, 089v, 090v, 093r, 093v, 094r, 099v, 100v). Přepis je v pořádku, žádný chybějící text, iniciály (POurtant 94 r,
POur 99 v) jsou doplněné. OCR čte v kurzívě „à“, tisk má „a“ bez akcentu (ověřeno) – normalizace překladatele je správná.
094r: OCR „chacun deux comprend“ – v tisku jen „chacun comprend“ (překladatel správně). Párování: každá strana jeden
odstavec s `pokracovani: true` + nadpisy kap. XII (94 r) a XIII (99 v) – sedí s tiskem.
Tiskové chyby ponechány s poznámkou: 093v „C'est icy que ie dresse en aura“, 094r „empoict“, 100v „a scduoir est“.

## Změny podle stran
| Strana | Změny |
|---|---|
| 089r | návaznost na 084v („aniž bychom cokoli měnili ani nic nepřesouvali z místa“); nevětná konstrukce „Je-li…, abychom“ přestavěna; „klín“ bez `{poincte}` (odkaz by vedl na „roh“); officiers = úředníci; poznámky zkráceny (bez opakování glosáře nůžky / ztracený houf) |
| 089v | „Hastáti [obou legií]“; poznámka k pointe zkrácena (glosář roh šiku ji vysvětluje), odkazy na 89 r a 90 r |
| 090r | `{lieutenant general}`; „nejvyššího velitele“ → „nejvyššího hejtmana [celého vojska] {chef general}“; poznámka zkrácena |
| 090v | **dizenier = desátník** (bylo „velitel světnice“), **cap d'esquadre = velitel družstva** (bylo „velitel čety“), **capporal = kaprál** (bylo „desátník“); offices = úřady; „rotní šikovatelé“ → šikovatelé rot; „polní mistři“ → **mistři ležení**; poznámky decurion/guidon/sergent maiour zkráceny |
| 091r | věta o úřadech vs. stupních a královské výjimce (dispenser) zpřesněna; `{lieutenant general}`; „královský generální místodržitel“ |
| 091v | chef general = nejvyšší hejtman `{chef general}`; „nehody“ → nenadálé příhody; `{lieutenant general}`; „prapor velitelů vojsk“ (bez přidaného „nejvyšších“) |
| 092r | pád navazující z 91 v („mezi koňmi volně, bez šiku“); canonniers = **puškaři**; bagage = **zavazadla** (bylo trén); uallets = **čeledíni** (bylo sluhové); „šikování falang“; věta o úřednících v týlu zpřesněna |
| 092v | bez věcných změn |
| 093r | membres = hodnostáři (bylo „členové“) |
| 093v | gendarmerie u Římanů = „jízda“; „jak tito lidé půjdou do díla“; poznámka k tiskové chybě doplněna o čtení „Cestuy cy“ |
| 094r | „silné dělostřelectvo“, „hodlají svést bitvu“, „vystřelit z nich“ |
| 094v | puškaři `{canonniers}`; `{lieutenant general}`; `{harquebuziers a cheual}`; „a propoz“ = obratně |
| 095r | lieutenant du Roy = královský generální místodržitel `{lieutenant du Roy}`; zrušena poznámka opakující glosář (ordonanční arkebuzíři) |
| 095v | esquadre = **družstvo** (bylo četa); chef general = nejvyšší hejtman |
| 096r–098r | drobné stylistické úpravy (096r „vrátila do svého pořádku“, 097r slovosled) ; 097v `{lieutenant general}` |
| 098v | `{lieutenant general}` |
| 099r | „a qui mieulx mieulx“ = o překot |
| 099v | věta „se doit plus garder d'estre attaincte … que de frapper“ přeložena přesněji |
| 100r | „Abyste toho dosáhli a uchránili se…“ |
| 100v | poznámka formálně |

## Rozhodnutá sporná místa ze zprávy překladatele (preklad-H.md)
1. capporal / dizenier / cap d'esquadre – podle ZADANI_REVIZE: kaprál / desátník / velitel družstva (090v).
2. lieutenant general – „generální místodržitel“ s `{lieutenant general}` (heslo v glosáři existuje).
3. chef general – „nejvyšší hejtman {chef general}“, kde hrozí záměna s nejvyšším hejtmanem jízdy/pěších doplněno „[celého vojska]“ (090r).
4. bataille – voje / bitevní postavení / bitva ponecháno podle smyslu.
5. poincte – roh `{poincte}`; „en poincte“ = klín bez odkazu.
6. maistres de camp ou preuost – „mistři ležení neboli profous (neboť je to totéž)“.
7.–9. (098v interpunkce, 096v „Mal ait…“, 097v „sur le cul“) – překlad ponechán, poznámky v pořádku.
10. „XXI mil homes de pied“ (93 v) – odpovídá 084r (dvě římské legie po 10 000 pěších + stejně spojenců); číslo ponecháno.

## Dál sporné (k rozhodnutí člověkem)
- **093v** „C'est icy que ie dresse en aura enuiron XXV mil“ – tisková chyba; navrhuji ponechat CS „Toto [vojsko], které zde sestavuji, jich bude mít asi 25 000“ (poznámka uvádí obě možná čtení).
- **093v** „ils auoyent beaucoup de gendarmerie“ (o Římanech) – přeloženo „mnoho jízdy {gendarmerie}“; odkaz vede na heslo kyrysník. Alternativa: bez `{}`.
- **090v** „guydon“ jako hodnost = „korouhevník {guydon}“ – odkaz vede na heslo korouhev (tvar guydon je v glosáři jen u korouhve).
- **090v** „cest estre des flancs“ – tisk zřejmě bez apostrofu („cest“), v `de` „c'est“ (normalizováno, ponecháno).

## Návrhy do glosáře
| id | cs | fr tvary | kategorie | pozn |
|---|---|---|---|---|
| kornet (úprava pozn) | kornet | cornette | velitele | u Du Bellaye „l'enseigne des chefs des armees“ – prapor u generálního místodržitele, ne jen nejvyššího hejtmana jízdy |
| korouhevnik (tvar) | korouhevník | doplnit „guydon“ ve významu hodnosti? (kolize s korouhví – spíš řešit `homonyma`) | velitele | |
| profous (tvar) | profous | preuost general je už v glosáři; cs „nejvyšší profous“ – zvážit samostatné heslo | velitele | |
| mistr-lezeni (pozn) | mistr ležení | maistres de camp | velitele | doplnit: autor ho na 90 v – 91 r ztotožňuje s profousem |

Osoby a místa: Machiavelli, Vegetius, Fabrizio Colonna (jen v poznámkách); Římané, Řekové.
