# Revize R14 – s. 115–121 (skeny 139–145)

Všech 7 stran je `zkontrolovano`. Každá strana byla přečtena ze skenu ve třech pruzích a porovnána s `de`; přepis byl navíc strojově
porovnán s OCR (nechybí řádek ani slovo). Všechna čísla dvanácti děl, tabulka a sporná slova byly ověřeny ve zvětšených výřezech.
`over_strany.py --prisne`: 0 chyb, 2 varování (118 blok 1: konec věty ze s. 117, text je úplný; 119 blok 5: „fein Goltfarb“ je
správné čtení). `over_glosar_odkazy.py`: 0 nefunkčních odkazů.

## Opravy přepisu (19)

| Strana | Před → po |
|---|---|
| 115 | **durch spiessen → durch spielen** (tisk „spielē“); Feinde → Feindt; Hauffenden → Hauffen den (dělení slov, v tisku bez mezery) |
| 116 | verfaßt → verfast; beduncken → bedüncken; Fußknecht → Fußnecht (tisk); doplněno lomítko na konci strany |
| 117 | Geschütz → Geschützt (tisk); Ordnungs weis → weiß |
| 118 | dieselbigen → Dieselbigen; Fendlein → Fendtlein |
| 119 | „sein soll in Vestung“ → „sein soll / in Vestung“ |
| 120 | funffte → fünffte; schiessen → schiesten (tisk, celá kartouna); Zoll → Zöll (2×) |
| 121 | Stahlschrotten → Stahlschrötten; Schoßkugelschwer → Schos kugelschwer; Geschütz → Geschutz (tisk) |

## Opravy překladu – význam

| Strana | Před → po | Důvod |
|---|---|---|
| 115/116 | běžci se vybírají „podle pík, nebo losem“ → „hrou, nebo losem“ | *spielen*; doklad stejného zvyku: Kirchhof s. 182 „spielen darumb“ |
| 116 | „losem {Losungen}“ → bez `{}` | odkaz vedl na heslo „heslo“ |
| 115 | „městské stráže“ → „stráže na stanovištích“ | shoda se s. 3; viz níže |
| 115 | „chce-li z více houfů, nebo z každého pluku … jeden šik“ → „zda hodlá postavit více než jeden houf, nebo každý pluk zvlášť do jednoho šiku“ | *mehr als ein hauffen* |
| 116 | řada střelců „před první řadu“ dlouhých zbraní → „za první řadu“ | *auff das erst Gliedt* = po první řadě, stejně jako „auff 7. oder 9. Gliedt“ v téže větě; pozn. 1 |
| 116 | „jeho poručík“ → „plukovníkův poručík“ | *deß Leutenant* |
| 117 | „držení města a stráže“ → „držení stanovišť a stráží“ | *Statt vnd Wacht halten* |
| 117 | „i za cenu zlomení zbraně“ → „lámala se jeho [nepřítelova] zbraň“ | *dem Feindt mit abbrechung der Wehr … zugesetzt*; pozn. 3 |
| 117 | „žádat o milost“ → „žádat, aby se směl vzdát“ | *zu ergeben begert* |
| 118 | „nouze nebo okolnosti“ → „nouze nebo pochod“ | *noht oder weg* |
| 118 | „za věc, na kterou je připraven, se stydět nemusí“ → „za to, že byl předem varován, se nikdo nemá stydět“ | rčení |
| 119 | „až po kola a dobré silné vozy“ → „až se dostanou na kola a dobré silné vozy“ | *auch* za *auff*; pozn. 1 |
| 119 | věta o ježkovi a trojúhelníku přestavěna, opraveno „se vznikne“ | gramatika; píky se kříží do kříže, nebo do trojúhelníku |
| 120 | „šestý díl prachu“ apod. → „prachu šestý díl [jeho váhy]“ (4×) | podíl z váhy střely |
| 121 | „třemi díly váhy koule“ → „o váze tří [čtvrtin] koule“ | stupňování ½ – ¾ – 1 |
| 121 | „pánvičky {Pfannen}, víčka“ → „pánve, víka“ s poznámkou | kování lafety, ne pánvička zámku; odkaz byl mylný |

**Terminologie a sjednocení:** „půlkoulovou vahou“ → „prachem o váze poloviny koule“ (6×); „prach pro kulveriny“ → „kulverinový prach“ (2×,
shoda s Fronsbergerem); „zvedací nářadí“ → „kladkostroj“ (glosář); `{Jgel}` → `{Igel}`. Nadpisy 15 a 16 na jednom řádku, česky bez tečky.

**Poznámky:** opravena 120/1 (tvrdila, že se kartouny liší délkou; obě mají 14 stop) a 121/4 (4510 zl. = 410 centů × 11; součet vah je 412).
Nové: 115/1 (1021 místo 10201), 115/2, 116/1, 117/2–3, 119/1, 121/1, 121/3. Vypuštěny ty, které opakovaly glosář (prachový pytel,
stopa, ohnivé dělo). 119/3: tloušťka = patrně vnější průměr hlavně.

## Dvanáct děl (čteno z výřezů nezávisle na přepisu; všechny údaje přepisu souhlasí)

| Dělo | váha (cent) | koule (lb) | délka (stop) | tloušťka u prachu / u ústí | nálož |
|---|---|---|---|---|---|
| Scharffetinlein | 3 | 1 | 7 | 3 / 2 koule | ½ koule |
| Falckenetlein | 5 | 1 | 7 | 3 / 2 | ½ |
| Feldschlange | 8 | 3 | 9 | 3 / 2 | ½ |
| Falckauna | 16 | 9 | 12 | 3 / 2 | ½ |
| Sengerin | 30 | 22 | 10 | 3 / 2 | ½ |
| Nachtigal | 30 | 25 | 10 | 2½ / neuvedeno | ½ |
| Nohtschlange | 36 | 28 | 10 | 3 / 2 | ½ |
| halbe Kartauna | 80 | 80 | 14 | 18 palců | 40 lb |
| gantze Kartauna | 80 | 80 | 14 | 20 / 14 palců | 40 lb |
| scharpffe Metz | 100 | 100 | 16 | 24 / 18 palců | 50 lb |
| Fewerbüchse | 12 | kámen ½ centu, ohnivá koule ¼ | 6 | 18 / 14 palců | 1/6, 1/8 |
| Fewermörsener | 12 | kámen ½ centu, ohnivá koule ¼ | 4 | neuvedeno | 1/16, 1/10 |

Dělovina: 6 centů zvonoviny + 5 mědi + 1 cín = 12, jeden cent ubude.

**Přepočet skriptem:** váhy 412 centů × 11 zl. = 4532 (tisk 4510); 120 děl 45320, z tištěné částky 45100 (tisk 451200).
Koně 105 (tisk 121), z toho s. 121 dává 45. Sazby 334 zl. souhlasí, z toho s. 121 dává 174; desetinásobek 3340 (tisk 30080).
Poznámky 122/1 a 122/2 jsou tedy početně správné.

## Rozhodnutá místa
- **Stráže s. 3 a 115:** „Statt“ = stanoviště. Podporuje to s. 117 „Statt vnd Wacht halten“ a s. 1 „Stand oder Wacht zu halten“. Znění na s. 3
  („stráže na stanovištích“) i její poznámka zůstávají v platnosti; s. 115 je s ní teď shodná.
- **Hranice 117/118:** „nicht Feindt mit Feindt / | oder Freundt mit Freund verkürtzt“ → „aby nebyl zkrácen nepřítel nepřítelem | nebo přítel přítelem.“

## Sporná místa
1. **117** „die angreiffenden *Pherien* oder Feldtzeichen“: přeloženo „strany“ (Partheyen); možné je i „Kreyen“ (bojové pokřiky). Pozn. 4.
2. **117** „der hinder Hut / vnd halten mit Regenwehr“: přeloženo „aby se zadní voj držel v obraně“. „halten“ by mohlo být i „zálohy“. Pozn. 1.
3. **117** „mit abbrechung der Wehr“: lámání zbraní, nebo prolomení obrany. Pozn. 3.
4. **119** „Gallhundt“: čtení jisté, výklad galmej nejistý. Pozn. 2.
5. **121** „Schos kugelschwer“: význam „plná váha koule“ plyne jen ze stupňování. Pozn. 1.
6. **121** „Ellman“: jilm, nebo olše. Pozn. 2.
7. **118** „ehe es die noht oder weg ergreifft“: „weg“ přeloženo „pochod“, výklad je odhad (bez poznámky).

## Návrhy do glosáře
- *los* ← Losung, Losungen (výběr losem); dnes tvar vede jen na „heslo“.
- *kulverinový prach* ← Schlangenpuluer, Schlangepuluer, Schlangen Puluer; dnes pod obecným „střelný prach“.
- *stráž na stanovišti* ← Statt, Start (Statt-/Standwacht), s. 3, 115, 117.
- *čepová pánev* ← Pfannen (lafeta), aby se nepletla s pánvičkou zámku.
