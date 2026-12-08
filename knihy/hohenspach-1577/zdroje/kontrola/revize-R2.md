# Revize R2 – Hohenspach, Feldtschreiberey (006r–015v, skeny 31–50)

Všech 20 stran prošlo kontrolou proti skenům `pdf/i031–i050.jpg` a teď mají `stav: zkontrolovano`. `overeno_clovekem` zůstává `false`.
Výsledek `over_strany.py --prisne`: 0 chyb a 2 varování. Obě jsou planá: „fein kräncklich“ na 006r je skutečné slovo a na 010r stojí „M. D. LXVI.“ proti „1566.“.
`over_glosar_odkazy.py`: 0 nefunkčních odkazů (504).

## Co bylo opraveno

| strana | změny |
|---|---|
| 006r | Imperativ tisku (*so leg … Gib jhme*) jsem převedl do 2. osoby („ulož…, dej mu…“). *versprechen* = „omlouvat [jako nemocného]“, jednotně s 005v. Poznámku k Hurenjunge jsem zkrátil. |
| 006v | `de`: Hauptmañ → Hauptmann. Konec věty *kan jn hernach wol versprechen* zní nově „může ho pak dál omlouvat“, dřív „za něj odpovídat“. Poznámku 1 jsem zkrátil, místo opakování výkladu odkazuje na 5 v. |
| 007r | `cs`: ʒ → ½ („½. ¼.“, „i½. ¼.“). Přidán odkaz {Schreiber}. *berede es* je nově „ať se ozve“. Výklad značek v pozn. 2 sjednocen (½ v cs, ʒ v přepisu); přepočet 7/9/11/13 zl. sedí. |
| 007v | `de`: Hauptmañ → Hauptmann, vñ → vnnd. Doplnil jsem podmět „[hejtmanovi]“ a předmět „vypůjčí si je“. Poznámky jsou zkrácené a pozn. 1 odkazuje na heslo hákovné. |
| 008r | `de`: **Transcrirer → Transerirer** (ve zvětšeném skenu je po ſ „e“ stejného tvaru jako v koncovce -er). Stylistické úpravy („aby nedostal málo“, „jak se jim zlíbí“). Pozn. 2 („10. fl. drey Sold“) přeformulována jako výčet. |
| 008v | *vnnd wenig zu viel* jsem opravil na „a řekne-li jen o slovo víc“. Dřív tu stálo „trochu příliš [důrazně]“. *wol im bund* = „je s ním zadobře“ (dřív „je spokojen“). Knebelspieß je teď v textu „kopí s příčkou“ s poznámkou; dřív tam stálo německé slovo. Přidán odkaz {thaler} → tolar. `de`: „——“ → „—“ podle tisku, vñ → vnnd. Nová pozn. 3 vykládá „.j.“ (svislou čárku) ve značce –+–. |
| 009r | „popř.“ → „nebo“. Poznámka *beschluß* (závěrek) nově odkazuje na vzory 10 v a dál. |
| 009v | *beim abzelen* = „při odpočítávání [výplaty]“ (jednotně s 005v). *Musterherrn oder Commissarii* = „přehlídkoví komisaři čili komisaři“. *(doch ohne jhren befelch)* = „bez uvedení jejich úřadu“, dřív „hodností“. |
| 010r | Poznámky zkráceny. |
| 010v | Výklad značek v pozn. 1 nově uvádí ½/ʒ. Pozn. 4 (součet 26 × 25) jsem přepsal: na zvětšeném skenu je u šikovatele zřetelně **iij**, kdežto značka u furýra je porušená (j, nebo skvrna). Bez ní by součet seděl. Text H2 tvrdil opak. |
| 011r | Nová pozn. 1: druhý furýr (Furierer bez přeplatku, vedle Furirer s j na 10 v). Ostatní poznámky přečíslovány. |
| 012r–015r | **Rejstříky: `cs` ʒ → ½** (v `de` zůstává ʒ), totéž v poznámkách. Formulace zpřesněny („po ½ (půl žoldu = 2 zl.)“). 012v pozn. 1: „patrně dvojžoldnéři“ s odkazem na pořadí na 3 v. |
| 015v | Souhrn „Person 9. / Hacken 5. Vbersöld 4.“ jsou teď v jednom bloku `seznam`, takže zmizelo varování o nepoměru délek. Poznámka 2 odkazuje na pokračování střelců na 16 r. |

**Římské číslice:** v této dávce jsem nenašel žádné velké „J“. Všechny značky už byly zapsány malými písmeny (j, ij, iij, viiij, iʒ …) a ve skenu jsem je ověřil.
**Přepočty:** prošel jsem všechny součty. 012r 37½, 013r 9, 014r 8½, 014v 8, 015r 9 a 015v 4/9 sedí.
Nesoulady předlohy zůstávají a mají poznámku: 010v 26×25, 011r 7×6, 012v 11½×11, 013v 10½×10. Na 013r je za „9“ skvrna, ne zlomek.

## Sporná místa (k rozhodnutí)
1. **008r „Transerirer“** (dříve „Transcrirer“). Čtení e/c je ve švabachu na hraně, rozhodl jsem pro „e“ (stejný tvar jako v -er). Pokud člověk na skenu vidí „c“, vrátit.
2. **011r „Furierer“** je ve stavu praporce podruhé (10 v „Furirer. j“). Druhá položka může být zkomolený vůdce (Führer). Ponecháno podle tisku, rozpor je v poznámce. Navrhuji nechat.
3. **010v součet 25:** pokud je značka u furýra jen skvrna, součet sedí. Rozhodnout ze lepšího skenu (originál SBB).
4. **008v „ein jungen passieren / so ist er wol im bund“**: výklad „nechá mu projít pachole jako knechta“ je nejistý (v poznámce).
5. **009v „so wil ich an jhnen nachgesetztes …“**: „an jhnen“ zůstává nejasné, překlad to obchází.
6. **015v / 016r – formát řádků střelců:** 015v má `seznam` „H. — jméno“, 016r (jiná dávka) `tabulka` se sloupcem „H. –“. Doporučuji sjednotit v revizi 016r, buď na seznam podle 005r a 015v, nebo naopak.

## Hranice dávky
- 005v → 006r: věta navazuje („…aby si ho dobře zapamatoval / a až se [to jméno] přečte…“), `pokracovani: true`. Bez nálezu.
- 015v → 016r: 015v končí souhrnem, 016r začíná novou stranou střelců. Navázání je v pořádku, liší se jen formát (viz sporné místo 6). Na 016r je „Hacken 9“ při 9 osobách, jedna osoba je bez H. To patří k revizi 016r.

## Návrhy do glosáře (needitováno)
| heslo | změna |
|---|---|
| markytán | doplnit tvar **Marcadanter** (007v; odkaz jsem kvůli tomu odstranil) |
| zlatý / hákovné | tvar **Hacken güldin** (007v): buď k „zlatý“ (jako už existující „Hacken gülden“), nebo nové heslo „hákovnicový zlatý“ |
| pokladník | tvary **Transerier, Transerirer** (zkomolené franc. trésoriers) |
| knebelspiess (nové) | kopí s příčkou ← Knebelspieß; zbraně |
| písař | tvar **Schreibr** (010v, zkrácený tisk) |
| přehlídkový rejstřík / přední list | nové heslo „přední list“ ← forder blat, fordern blat, forder blatt (už navrženo v H2) |
