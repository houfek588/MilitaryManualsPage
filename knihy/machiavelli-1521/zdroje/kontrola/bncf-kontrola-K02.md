# Kontrola přepisu a překladu podle exempláře BNCF – dávka K02 (012r – 022r)

Zdroj: `obrazky/bncf-NNNN.jpg` (sken 32–52). Každou stranu jsem četl ve 4 vodorovných pruzích zvětšených 3× a sporná
slova ve výřezech 7–12×. Kde je okraj ve vazbě nebo se otisk liší, porovnal jsem i náhled RAH
(`raw/machiavelli-1521/rah/sken-NNNN.jpg`). Stav `zkontrolovano` ani `overeno_*` jsem neměnil.
`over_strany.py --prisne`: 21 stran, 0 chyb, 0 varování. Odkazy do glosáře na mých stranách: 61 odkazů, 0 nefunkčních
(ověřeno jen na mých stranách, protože `over_glosar_odkazy.py` pro celou knihu teď končí chybou YAML na **092v**,
viz bod 5).

Text i hranice stran (první a poslední slovo, slova rozdělená přes hranici, kustody) odpovídají BNCF na všech
21 stranách. Nechybí ani nepřebývá žádná věta, replika ani řádek. Všechny opravy jsou drobné: písmena, akcenty,
apostrofy, římské číslice, interpunkce a spojování relativních zájmen.

## 1. Opravy `de`

Kromě 012v („assei“) a 019r („Teibuni“), kde čtení RAH stejné, jde vždy o chybu přepisu (dřívější přepis místy
normalizoval podle moderního textu). Rozdíl exemplářů jsem nenašel nikde.

| strana | řádek (přibl.) | původně | nově | druh |
|---|---|---|---|---|
| 012r | 10 | i quali tutti | iquali tutti | chyba přepisu (spojení) |
| 012r | 16 | comunita secondo | comunità secondo | chyba přepisu (akcent) |
| 012v | 2 | fatti assai uolte | fatti **assei** uolte | **tisková chyba** (RAH stejně), nová pozn. 1 |
| 012v | 9 | antichi. I quali | antichi. Iquali | chyba přepisu |
| 012v | 13 | disputerò | disputero | chyba přepisu (tisk bez akcentu) |
| 012v | 23 | d'uno huomo | duno huomo | chyba přepisu (tisk bez apostrofu) |
| 013r | 15 | esequire | essequire | chyba přepisu |
| 013v | 3 | honorata. Et chi | honorata, Et chi | chyba přepisu (interpunkce) |
| 013v | 24 | l'andustria, la quale | l'andustria, laquale | chyba přepisu |
| 013v | 26 | d'una prouincia | duna prouincia | chyba přepisu |
| 014r | 15 | I quali costumi | Iquali costumi | chyba přepisu |
| 014v | 10 | uel dirò | uel diro | chyba přepisu (tisk bez akcentu, RAH stejně) |
| 014v | 15 | s'accordano | saccordano | chyba přepisu |
| 014v | 25 | di .xvii. sempre | di .xvij. sempre | chyba přepisu |
| 015r | 5 | di .xvii. anni | di .xvij. anni | chyba přepisu |
| 015r | 25 | Romani i quali | Romani iquali | chyba přepisu |
| 015r | 28 | d'altri | daltri | chyba přepisu |
| 015v | 9 | mostrerrò | mostrerro | chyba přepisu |
| 016r | 12 | il che come | ilche come | chyba přepisu |
| 016v | 12 | I quali tanto | Iquali tanto | chyba přepisu |
| 016v | 25 | con l'acque | con lacque | chyba přepisu |
| 017r | 12 | il che è stato | ilche è stato | chyba přepisu |
| 017v | 4, 5 | .xvii. (2×) | .xvij. (2×) | chyba přepisu |
| 017v | 16 | Dopo questi sono | Dopo **questa** sono | chyba přepisu, **mění smysl** (viz 2) |
| 017v | 23 | d'una ordinanza | duna ordinanza | chyba přepisu |
| 017v | 24 | bontà d'uno | bontà duno | chyba přepisu |
| 018r | 5, 9, 11 | la quale (2×), i quali | laquale (2×), iquali | chyba přepisu |
| 018v | 5 | parlerò | parlero | chyba přepisu |
| 018v | 17 | La quale cosa | Laquale cosa | chyba přepisu |
| 019r | 3 | le quali erano | lequali erano | chyba přepisu |
| 019r | 4 | .xxiiii. | .xxiiij. | chyba přepisu |
| 019r | 10 | .iiii. | .iiij. | chyba přepisu |
| 019r | 13 | da i Tribuni (2. výskyt) | da i **Teibuni** | **tisková chyba** (RAH stejně), doplněna pozn. 3 |
| 019v | 2 | la quale si prende | laquale si prende | chyba přepisu |
| 019v | 15 | il quale starebbono | ilquale starebbono | chyba přepisu |
| 019v | 17 | l'oppinione uostra | loppinione uostra | chyba přepisu |
| 019v | 22 | annullerò | annullero | chyba přepisu |
| 019v | 27 | pochissimi i quali | pochissimi iquali | chyba přepisu |
| 020r | 21 | la quale cosa | laquale cosa | chyba přepisu |
| 020v | 25 | l'ordinanza grossa | lordinanza grossa | chyba přepisu |
| 021r | 13 | ui dirò | ui diro | chyba přepisu |
| 021v | 22 | le quali permute | lequali permute | chyba přepisu |
| 022r | 2 | i quali erano | iquali erano | chyba přepisu |
| 022r | 23 | la quale sendo | laquale sendo | chyba přepisu |

### Spojení slov podle tisku (doplněno po upřesnění koordinátora)
Podle pokynu koordinátora („spojení slov podle tisku“, kniha.yaml) jsem spojil i další dvojice, které jsou v BNCF
zřetelně psané dohromady. Všechny případy jsou chyby přepisu (normalizace).

| strana | původně | nově |
|---|---|---|
| 012r | non se ne potesse | non sene potesse |
| 012v | agli altri capi | aglialtri capi |
| 013v | gli altri errori | glialtri errori |
| 014r | ti se ne offerisce; che te ne auanzi | ti sene offerisce; che tene auanzi |
| 015r | ce lo potra; gli altri di piu tempo | celo potra; glialtri di piu tempo |
| 016r | se ne (2×) | sene (2×) |
| 016v | gli altri loro ordini | glialtri loro ordini |
| 018r | se ne truoua | sene truoua |
| 018v | de gli altri consueti | de glialtri consueti |
| 019r | se ne (2×) | sene (2×) |
| 019v | se ne (4×) | sene (4×) |
| 020r | che gli altri | che glialtri |
| 020v | non ce lo ueggo; non se ne intende | non celo ueggo; non sene intende |
| 022r | non me ne fussi | non mene fussi |

Ověřeno a ponecháno rozděleně, protože BNCF má mezeru: 013v „il che noi“, 015r „il che uoi“, 017r „il che quelli“,
018v „i quali chiamauano“, 019r „degli altri tre / due“, 019r a 018r „i quali / Le quali“, 020r „la quale ei“,
021v „il quale per“, „Il che non“, „da loro“ (zde „dà loro“).

**Hranice pravidla:** spojuji shluky klitik (sene, tene, mene, celo), členy se zájmeny a s *altri* (iquali, laquale,
ilquale, lequali, ilche, glialtri, aglialtri) a asimilace (dalloro). Tisk ale těsně sází i další dvojice: klitikum se
slovesem (sipuo, lofecero, loferono, uisono, celopotra, celoueggo), člen s podstatným jménem (isoldati, glianni,
gliantichi, iSuizzeri) a člen s přivlastňovacím zájmenem (imiei, isuoi). Při rozlišení asi 450 px nejde u těchto
dvojic spolehlivě odlišit spojení od úzké mezery, proto jsem je nechal rozdělené. U „celo potra“ a „celo ueggo“ jsem
spojil jen klitika, sloveso je oddělené. Pokud má edice spojovat i tyto typy, je potřeba jednotné rozhodnutí pro celou
knihu; navrhuji ho přidat do kniha.yaml.

## 2. Opravy `cs`
- **017v**: „Po nich přicházejí kováři“ → „**Po tomto řemesle** přicházejí kováři“. Tisk má „Dopo questa“ (= po
  tomto [řemesle zemědělském]), ne „Dopo questi“.
- **021r**: překlep „stranickí předáci“ → „straničtí předáci“.
- Ostatní opravy `de` smysl nemění (pravopis, akcenty, apostrofy). Překlad všech 21 stran jsem přečetl proti `de`.
  Nenašel jsem vynechávky, přidaný text, chybná čísla ani záměnu mluvčích. Terminologie odpovídá ZADANI_REVIZE.

## 3. Poznámky
- **012v**: nová pozn. 1 („assei uolte“ je tisková chyba za „assai“, RAH má totéž, Errata neopravují). Ostatní
  poznámky jsem přečísloval na 2–5.
- **016r** pozn. 1: doplněno „che la non possa“ (ř. 2) s opravou z Errat „ch'ella“ (Errata list 16, ř. ij).
- **016v** pozn. 2: doplněno „che la solda“ (ř. 32) s opravou z Errat „ch'ella“ (Errata list 16, ř. 32).
- **019r** pozn. 3: doplněna tisková chyba „Teibuni“.
- Žádná poznámka na stranách dávky neodkazovala na náhled, starý sken RAH ani nečitelnost. Nic jsem nevypouštěl.

## 4. Zůstává nejisté
- **012v**, ř. 2, „assei“: písmeno za „ss“ je úzké a má očko jako „e“. Tvarem neodpovídá „a“ v „fatti“ na témž
  řádku a stejně vypadá i v RAH. Při lepším snímku ověřit; kdyby šlo o „assai“, stačí vrátit `de` a smazat pozn. 1.
- **012v**, ř. 2, „uostre guardie“ (012r ř. 17): první písmeno má spíš tvar „u“. Ponecháno.
- **022r**, ř. 12, „perimutare“: v BNCF to vypadá spíš na „perumtare“ (srov. bncf-A). Ponecháno podle dřívějšího
  rozhodnutí, znovu jsem to neotvíral.
- Mezery mezi slovy: viz „Hranice pravidla“ v bodě 1.

## 5. Návrhy a upozornění
- **092v** (jiná dávka) má teď nevalidní YAML („mapping values are not allowed here“, ř. 16). Proto
  `over_glosar_odkazy.py` končí pro celou knihu výjimkou. Patrně jde o rozpracovanou úpravu souběžné dávky. Opravit
  hodnotu v uvozovkách nebo v blokovém stylu.
- SPORNA_MISTA.md: do oddílu tiskových chyb lze doplnit „assei“ (012v) a „Teibuni“ (019r), obojí potvrzené na BNCF
  i RAH.
- kniha.yaml (`poznamky_k_prekladu`): rozhodnout, které typy spojení slov se přepisují dohromady (viz bod 1).
- Glosář: bez návrhů.
