# Kontrola podle exempláře BNCF – dávka K11 (104 v – 114 v, skeny 233–253)

Všech 21 stran jsem přečetl po 4 zvětšených pruzích (×3,2–3,3). Sporná slova jsem si zvětšil zvlášť (×5–10) a u nejistých míst
porovnal s náhledem RAH (`raw/machiavelli-1521/rah/sken-NNNN.jpg`). Úsek je souvislá replika Fabrizia v knize VII
(obrana měst, obecná pravidla, závěr). Členění bloků (jeden blok na stranu s `pokracovani: true`) i hranice stran
odpovídají tisku. Rozdělená slova jsou vždy celá na straně, kde končí: assi|diati, com|modita, sot|to, uir|tuosamente,
me|diante, han|no, lo|ro.
`over_strany.py … --prisne`: 21 stran, 0 chyb, 0 varování. `over_glosar_odkazy.py knihy/machiavelli-1521`: 0 nefunkčních odkazů
(z 1345). Pole `stav` a `overeno_*` jsem neměnil.

## 1. Opravy `de`

Čísla řádků platí pro danou stranu tisku (1–30/31).

| strana | ř. | původně | nově | druh |
|---|---|---|---|---|
| 104v | 1 | ne murare, ma fusse | ne murare. ma fusse | chyba přepisu (v BNCF i RAH je tečka) |
| 105v | 2 | portate dal fiume | portate da'l fiume | chyba přepisu (apostrof je v tisku v obou exemplářích) |
| 105v | 21 | guardare dal primo | guardare d'al primo | chyba přepisu (totéž) |
| 105v | 29 | ui hanno qualche | ui hano qualche | chyba přepisu (vlnovka v BNCF ani v RAH není) |
| 105v | 30 | molti esserciti | molti eserciti | chyba přepisu (jednoduché ſ v obou exemplářích); odkaz v cs {esserciti} → {eserciti} |
| 106r | 13 | lo essercito | lo esercito | chyba přepisu; odkaz {essercito} → {esercito} |
| 106r | 15 | del luogo | delluogo | chyba přepisu (v tisku spojeno) |
| 106v | 6–7 | per essercitio | per esercitio | chyba přepisu (eser-\|citio) |
| 107r | 27–28 | di metterli in mezo | di mettergli in mezo | chyba přepisu (metter-\|gli) |
| 107v | 22 | preporui huomini | preporui huomeni | chyba přepisu (tvar tisku, srov. 114 v) |
| 107v | 25 | l'oche | loche | chyba přepisu (apostrof v tisku není) |
| 107v | 29 | ordinò | ordino | chyba přepisu (bez akcentu) |
| 108r | 27 | per se medesimo puo | per se medesimo, puo | chyba přepisu (čárka) |
| 110r | 5 | mai fecero | mai feciero | chyba přepisu |
| 110r | 15 | l'ho fatto | l'ho facto | chyba přepisu |
| 110r | 15–16 | per potereui | per poterui | chyba přepisu (poter-\|ui) |
| 110v | 13 | sospetto | sospeto | chyba přepisu (jedno t) |
| 111v | 10 | lascieronne | lasceronne | chyba přepisu |
| 111v | 29–30 | cose, quanto | cose quanto | chyba přepisu (tisk „co-\|se q̃to“ bez čárky) |
| 112r | 1 | Desidereresti | Disidereresti | chyba přepisu |
| 113r | 30 | negli eserciti | ne gli eserciti | chyba přepisu (v tisku rozděleno) |
| 113v | 1 | la quale, e mi | laquale, è mi | chyba přepisu (spojeno, akcent jako na 113 v ř. 17 „come è manca“) |
| 113v | 22 | ò morire ò uincere | ò morire ò, uincere | chyba přepisu (čárka v tisku, srov. „ò, in parte“ na 114 v) |
| 114r | 17 | rozzi | rozi | chyba přepisu (jedno z, v obou exemplářích; „rozzo“ o 4 řádky níž má zz) |
| 114r | 23 | negli scrittoi | ne gli scrittoi | chyba přepisu (v tisku rozděleno, BNCF i RAH) |
| 114v | 6 | guasti. Ma | guasti Ma | chyba přepisu (tečka chybí v obou exemplářích) |
| 114v | 31 | non degli huomini | non degli huomeni | chyba přepisu (tvar tisku, „huomeni lo-\|ro“) |

Tiskové chyby ani rozdíly exemplářů jsem v dávce nenašel. Všude, kde šlo porovnat (104 v, 105 v, 106 v, 114 r, 114 v),
mají BNCF a RAH stejnou sazbu. Žádná oprava nemění smysl. Jde o pravopis, spojování slov a interpunkci tisku,
takže `cs` zůstává beze změny.

## 2. Opravy `cs`
- **105v, 106r**: odkaz do glosáře převeden na tvar z tisku ({eserciti}, {esercito}). Obojí je v glosáři u hesla „vojsko“.
- Jiné věcné opravy nebyly potřeba. `cs` jsem četl proti `de` větu po větě: nic nechybí a smysl, čísla
  (.xxx. braccia, cinque ò sei, .xv. ò .xx. mila, 1494) i jména sedí. Revize G1/G2 už opravila affamare (105 v), à uoi (107 r)
  a parte = zároveň (112 r/v).

## 3. Poznámky
- **113r, pozn. 1**: „(čtení ze skenu nejisté)“ nahrazeno „druhé písmeno je i v exempláři BNCF nezřetelné (snad ‚Tallio‘)“
  (viz oddíl 4).
- Jiné poznámky jsem neměnil. Na stránkách dávky nejsou žádné odkazy na „náhled“, „sken N“ ani značky `[?]`.

## 4. Zůstává nejisté
- **113r ř. 2 „Tullio / Tallio Hostilio“**: na BNCF (výřez ×9) vypadá druhé písmeno spíš jako uzavřené „a“, tedy
  „Tallio“. Zpráva bncf-B ho četla jako „Tullio“. Podle zadání jsem ověřené místo nepřepisoval, `de` zůstává
  „Tullio“ a poznámka uvádí obě čtení. Pokud by se potvrdilo „Tallio“, je to tisková chyba: v `de` napsat „Tallio“
  a v poznámce uvést „tisk má Tallio (= Tullio)“.
- **106r/106v – hranice stran**: první část rozděleného slova na konci 106 r (ř. 30, „gli ass…“) mizí ve hřbetu. Na 106 v
  začíná řádek „diati“. Může jít o „assi-|diati“ nebo „asse-|diati“. Ponechal jsem „assediati“.
- **104v ř. 11 „strami, il bestiame“**: BNCF ukazuje spíš středník („strami;“), RAH čárku. Ponechal jsem čárku.
- **104v ř. 12 „in casa“**: na BNCF to může být „im casa“, RAH má „in“. Ponechal jsem „in“.
- **106v ř. 12 „saccomanni, i quali“**: na BNCF snad středník. Ponechal jsem čárku.
- **112v ř. 9 „giustificatione: uoglio“**: znaménko je nezřetelné (dvojtečka, nebo apostrof). Ponechal jsem dvojtečku.
- **113r ř. 18 „s'egli è, possibile“**: akcent nad „e“ není jistý.
- **114r ř. 13 „non ci è alcuno“**: tisk má spojené „cie“ a akcent je nezřetelný. Ponechal jsem tvar podle přepisu.
- **111v ř. 13, 113v ř. 16**: spojená slova („mihabbia“, „dambi-|due“) jsem nerozepisoval. U druhého slova je konec
  řádku ve hřbetu.

## 5. Návrhy
- **Glosář**: beze změn. Tvary eserciti / esercito / esercitio s jedním „s“ už v glosáři jsou. Tisk tyto tvary
  v této části střídá s „ess-“, takže je dobré je v celé knize ověřovat proti skenu.
- **SPORNA_MISTA.md**: do oddílu „Zůstává nejisté i na BNCF“ doplnit **113r „Tullio / Tallio“**. Dosud je to vedeno jako
  potvrzené „Tullio“.
- **Celá kniha**: v této dávce se opakovaly chyby přepisu podle moderního pravopisu: zdvojené „ss“ v esercito,
  rozepsané „feciero“ → „fecero“, „Disidereresti“ → „Desidereresti“, rozdělené „ne gli“ psané dohromady jako „negli“.
  Podobné chyby se dají čekat i v jiných dávkách.
