# Kontrola podle exempláře BNCF – dávka K06 (053 r – 063 r, skeny 114–134)

Každou stranu jsem přečetl slovo po slovu proti snímku `obrazky/bncf-NNNN.jpg` (5 pruhů ×3,1, sporná slova ×7–8).
Odchylky od `de` jsem porovnal s náhledem RAH (`raw/machiavelli-1521/rah/sken-NNNN.jpg`). Pak jsem prošel `cs` proti `de`.
Výsledky kontrol:
- `over_strany.py … --prisne` (21 stran): 0 chyb, 0 varování.
- `over_glosar_odkazy.py`: 0 nefunkčních odkazů.

`stav` i `overeno_*` zůstaly beze změny.

Hranice stran souhlasí s tiskem: del-|le (53 v / 54 r), ha-|uendo, met-|tono, ban-|diera, pre-|stamente, trom-|be, dif-|ficili, impe-|dimenti. Kustoda „sei braccia.“ na 56 v je vynechaná správně.

## 1. Opravy `de`

| strana | řádek | původně | nově | druh |
|---|---|---|---|---|
| 053r | 3 | preocuparla | preoccuparla | chyba přepisu |
| 053r | 6 | radità | radita | chyba přepisu (akcent v tisku není) |
| 054v | 3 | trouato ordini | trouati ordini | chyba přepisu (RAH má totéž) |
| 055v | 20 | l'ufficio | l'uficio | chyba přepisu (tvar „uficio“ je v knize obvyklý) |
| 056r | 8 | mezzo | mezo | chyba přepisu (jediná ligatura z) |
| 056v | 23–26 | & mezzo (3×) | & mezo | chyba přepisu |
| 057r | 2–3 | & mezzo (2×) | & mezo | chyba přepisu |
| 057v | 6 | il mezzo | il mezo | chyba přepisu |
| 058r | 11 | il mezzo del battaglione | il mezo | chyba přepisu |
| 058r | 26 | spatij in mezzo | in mezo | chyba přepisu |
| 058r | 28 | & l'altro | & laltro | chyba přepisu (tisk je bez apostrofu, srov. 062 r „laltra“) |
| 059r | 5 | dal mezzo | dal mezo | chyba přepisu |
| 059r | 29 | l'una battaglia | l'una **bettaglia** | tisková chyba, nová pozn. 2 (RAH má totéž, Errata ji nemají) |
| 059v | 11–12 | nel mezzo, & cosi l'altre | nel mezo, & cosi laltre | chyba přepisu |
| 060r | 6 | l'altre tutte | laltre tutte | chyba přepisu |
| 061r | 4 | un'altra cosa | unaltra cosa | chyba přepisu |
| 061v | ř. 22 textu | ragionamenti | **ragionamanti** | tisková chyba, nová pozn. 5 (RAH má totéž, Errata ji nemají) |
| 062r | 23 | ristrignerui | **ristrgnerui** | tisková chyba, nová pozn. 2 (RAH má totéž, Errata ji nemají) |
| 063r | 1 | fecero | feciero | chyba přepisu (stejně v RAH; srov. 101 v „feciero“) |
| 063r | 7 | quando eglino | **qando** eglino | tisková chyba, nová pozn. 3 (RAH má totéž, Errata ji nemají) |

### 1a. Spojování slov podle tisku (dodatečně, podle rozhodnutí koordinátora)

Platí pravidlo z `kniha.yaml`: „apostrofy a spojení slov podle tisku“. Všech 21 stran jsem proto prošel znovu v pruzích ×3,2–3,4 a v `de` jsem spojil slova, která tisk spojuje. Spojoval jsem jen tam, kde mezera na BNCF zřetelně chybí a kde jde o klitiku nebo funkční slovo (si/se/ui/mi/ne/gli + sloveso, il/la/del + jméno, di/da + slovo, non + sloveso). Pouhé těsné sazby plnovýznamových slov („lasciaraddoppiare“, „nimicosia“) jsem nespojoval, protože tam jde o hustou sazbu, ne o záměrné spojení. Překlad zůstal beze změny.

| strana | původně → nově |
|---|---|
| 053r | si disordina → sidisordina; si rompe → sirompe; se stessa → sestessa; se la lascino → sela lascino |
| 053v | da loro → daloro; ui riderete → uiriderete; se ne puo → sene puo |
| 054r | di rialto → dirialto; si puo → sipuo; i leggieri → ileggieri; i Suizzeri, i quali → iSuizzeri, iquali |
| 054v | se ne possa → sene possa; de nostri → denostri; da nimici → danimici |
| 055r | mi sbigottisce → misbigottisce; di modo → dimodo; ui conchiudo → uiconchiudo |
| 055v | si potrebbero → sipotrebbero; si uengono → siuengono |
| 056r | di qualita (1. výskyt) → diqualita; ui replico → uireplico |
| 056v | gli loro → gliloro; si ritiro → siritiro; se non quattro → senon quattro; di modo → dimodo |
| 057r | ne resta → neresta; lo ricercasse → loricercasse; che l'altre → chel'altre; ui ricordo → uiricordo |
| 057v | se riscontra → seriscontra |
| 058r | ui truoua → uitruoua; ui rispondo → uirispondo; ch'egli non → ch'eglinon; gli riceue → gliriceue |
| 058v | negli ordini → negliordini; gli ordini → gliordini; si ritirino → siritirino; quando le → quandole; Se il → Seil |
| 059r | ui mostrai → uimostrai |
| 059v | di ciascuna → diciascuna; di loro → diloro; si debbe → sidebbe |
| 060r | si conoscano → siconoscano; gli ordini → gliordini; del loro → delloro; **rozděleno**: dipoi → di poi („Et di poi tutte“, v tisku zřetelná mezera) |
| 060v | ui dirò → uidirò; il loro → illoro; si uorrebbe → siuorrebbe |
| 061r | di quello → diquello; ui sia → uisia; di questa → diquesta; che si → chesi; di romoreggiare → diromoreggiare |
| 061v | gli rechera → glirechera; mi metterete → mimetterete |
| 062r | si possa → sipossa; non hai → nonhai; non possa → nonpossa; essendo il → essendoil |
| 062v | il luogo (1. výskyt) → illuogo; ti dia → tidia; di cauagli → dicauagli |
| 063r | il luogo → illuogo |

Všechny strany jsem po úpravách znovu ověřil: `over_strany.py --prisne` hlásí 0 chyb a 0 varování, `over_glosar_odkazy.py` 0 nefunkčních odkazů. Spojená slova nejsou tvary z glosáře, takže se odkazy `{…}` v `cs` nemění.

Rozdíl mezi exempláři jsem v této dávce nenašel. Všechna místa, kde se BNCF liší od `de`, mají stejné čtení i v náhledu RAH.

## 2. Opravy `cs`
- **057r, 057v, 058r, 063r**: u slova „sled“ jsem zrušil odkaz `{schiera}`. Odkaz vede na heslo „šik“, kdežto SPORNA_MISTA.md předepisuje pro schieru ve smyslu linie „sled“ bez odkazu.
- **059r, 061v, 062r, 063r**: do `cs` jsem doplnil značky nových poznámek o tiskových chybách.
- Žádná oprava `de` nezměnila smysl, takže věcné úpravy překladu nebyly potřeba. Při čtení `cs` proti `de` jsem nenašel vynechávky, posuny smyslu ani chyby v číslech nebo mluvčích.

## 3. Poznámky
- Přidané:
  - 059r pozn. 2 (bettaglia), dosavadní pozn. 2 → 3;
  - 061v pozn. 5 (ragionamanti);
  - 062r pozn. 2 (ristrgnerui);
  - 063r pozn. 3 (qando), dosavadní pozn. 3 (Scipine) → 4.
- Změněné ani vypuštěné nejsou. V dávce nebyly žádné odkazy na „náhled“ nebo „sken N“ ani značky `[?]`.

## 4. Zůstává nejisté
- **055r** ř. 9 „i battaglio-|ni“: na BNCF to vypadá spíš na jedno t („bataglioni“), ale ligatura tt v kurzívě se při tomto rozlišení dá přehlédnout a RAH je nečitelný. Ponecháno „battaglioni“.
- **Akcenty** (harò, dirò, ingegnerò a další) se na BNCF většinou rozeznat nedají. Opravil jsem jen „radità“ (053 r), kde akcent zjevně chybí.
- **Spojování slov**: hraniční případy jsem ponechal rozdělené, protože mezera při rozlišení BNCF není jistá. Patří sem:
  - člen „i“ + jméno („i Suizzeri“ 54 v, „i soldati“, „i fanti“, „i Romani“, „i colpi“);
  - „che io“ (53 r), „non la“ (53 v, 55 r), „la uista“ (53 v), „è la picca“ (55 r), „di quiui“ (55 v), „si fa“ (57 v), „che si puo“ (59 r), „di mano“ (59 v), „la citera“ (60 v), „il di non“ (62 v), „tu sia“, „hai poche“, „da fianchi“ (62 r).

  Jde o nejistotu v desítkách míst. Bez většího rozlišení skenu ji nelze rozhodnout.
- **061v**: v nadpisu je jméno autora i v BNCF přeškrtané, `de` ho ponechává podle RAH. Je to známá věc (bncf-B).

## 5. Návrhy
- **SPORNA_MISTA.md**: zapsat rozhodnutí „spojení slov podle tisku“ a mez, kterou jsem použil (spojují se jen klitiky a funkční slova s jasně chybějící mezerou, ne pouhá těsná sazba). Ostatní dávky by měly postupovat stejně, jinak bude edice nejednotná.
- **SPORNA_MISTA.md**, oddíl „Nejasná místa textu“: doplnit tiskové chyby, které Errata neopravují: 59 r „bettaglia“, 61 v „ragionamanti“, 62 r „ristrgnerui“, 63 r „qando“.
- Do glosáře nic nového.
