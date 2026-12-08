# Revize R2 – Lhor 1569

Strany (23): 061r, 061v, 070r, 070v, 071r, 071v, 072r, 079r, 086r, 093r, 100r, 107r, 114r, priloha-1, priloha-2,
priloha-3 a první strany tabulek 062r, 073r, 080r, 087r, 094r, 101r, 108r. Všechny mají `stav: zkontrolovano` a
`overeno_clovekem: false`. Text jsem porovnal se skenem BSB (1000–1400 px, rozkládací tabule 252 a 255 po výřezech
v nativním rozlišení). `over_strany.py … --prisne`: 23 stran, 0 chyb, 0 varování. `over_glosar_odkazy.py`: 107 odkazů,
0 nefunkčních.

## Přepis (de)
- Všechny textové strany sedí se skenem, včetně iniciál (IN disem, IN disen), dělení slov přes hranici strany
  (*Ge-|neral* celé na 071r) a čísel. Nadpisy na 079r–107r jsem ověřil (*Das ander / drit / viert / fünfft / sechst Büchlin*).
- **priloha-2:** čtení pod falcem jsem upřesnil podle šířky zakrytého pruhu (asi 1–3 znaky): `d[ie] [?] vier` →
  `di[e] vier`, `auß [de]r` → `auß d[e]r`. U `d[ie z]al`, `se[in] sollen` a `die [o]rte` jsem `[?]` vypustil, protože
  doplnění odpovídá šířce mezery i smyslu. Hranaté závorky jako znak doplnění zůstávají.
- **priloha-3:** pořadí řádků mezi oběma bloky druhého výkladu jsem ověřil. Levý řádek *n* pokračuje pravým řádkem *n*
  a potom levým řádkem *n*+1. Spojení do jednoho odstavce je správné. Na skenu jsou zřetelné „N°1“, „N°2“ a „N°3“.

## Překlad a terminologie
- **070v:** „nejvyšší polní hejtman“ jsem nahradil „polní hejtman {Feldoberster}“. U *hauffen* (houf na pochodu) jsem
  odkaz odstranil. Přidal jsem odkaz „odlomit {abbrechen}“. Opravil jsem „má mít svůj počet hotový“ → „výpočet hotový“
  a „těchto šest knížek jsou sestaveny“ → „je sestaveno“.
- **070r, 079r, 086r, 093r, 100r, 107r:** nadpisy jsem převedl na věrnou formu podle zadání: „Druhá knížka, když jdou tři
  vedle sebe: jak se má v dlouhém pochodovém šiku {langen zug} odlomit {abbrechen}“. U 5–7 jsem dal sloveso do
  jednotného čísla („když jde pět“). Na 070r jsem doplnil {Feldzůg} a {langen zůg}.
- **071r, 071v:** u samotného *zug / zůg* jsem odkaz odstranil, protože vedl na „tažení“. Přeloženo je to „na pochodu“
  nebo „v pochodovém šiku“. Doplnil jsem {abbrechen} a stylisticky jsem upravil dotaz „zda musí mít knížku vždy u sebe“.
- **061r:** *inn den andern Büchlin der geuierten Schlachtordnung* je přeloženo jako „v druhé knížce o čtvercovém
  šiku“ (nová pozn. 1, alternativa „v ostatních knížkách“). Do nadpisu jsem doplnil odkazy {Schlachtordnungen} a
  {Driangels}. Odkaz {Driangel} jsem v odstavci vypustil, protože se termín už vyskytl v nadpisu.
- **072r:** „Sám jsem totiž byl při tom … [a viděl], že stavění šiků jde pomalu od ruky“. Původní věta „byl jsem při
  tom a účastnil se toho, že …“ zkreslovala smysl. Poznámku 1 (21krát → správně 13krát) jsem zkrátil podle zadání
  a poznámky 2 a 3 zestručnil.
- **priloha-1:** doplněn odkaz {Schlachtordnungen}.
- **priloha-2:** *ertrendt* (= zertrennt) jsem přeložil „roztrhl“ místo „rozdělil“. *fast am nützlichsten* = „vůbec
  nejužitečnější“, ne „skoro“ (nová pozn. 3: *fast* = velmi). *zeuch dem Feindt an den ecken entgegen* = „proti jeho
  rohům“. **Popis tabule jsem opravil:** ve 2. ukázce nesvírají nepřítele černé trojúhelníky ze čtyř stran. Jde o čtyři
  čtverce po 100 v různých fázích: vlevo čtverec na roh (čtvrtý, ještě zavřený), nahoře a dole dva už rozevřené
  čtverce, které klínem obepínají horní a dolní roh nepřítele, a vpravo třetí, který se právě rozevírá.
- **priloha-3:** odkazy jsem ponechal jen při prvním výskytu (druhé {quatrierten Schlacht}, {hauff}, {Schlacht} jsem
  vypustil). Plynulejší je teď věta o 325 mužích a přesnější „ve stejné šíři a se stejným počtem [mužů] k úderu“.
  V popisu je umístění 2. ukázky upřesněno na „v pravé části … vpravo od něj“.
- **114r:** drobné úpravy (poslední verš „tak budeš mít štěstí a vítězství vždy“) a zkrácená poznámka.

## Tabulky (první strany knížek 4–10)
Prohlédl jsem všech 7 výřezů. Všechny jsou úplné, mají nad sloupci čísla 1.–4. a záhlaví Fendle | Knecht | Glid | (prázdné / „Mall“).
| id | sken | první – poslední řádek | poznámka |
|---|---|---|---|
| 062r | 137 | 10 → 55 … 29 → 435 | 4. sloupec bez nadpisu, prázdný; 27 → 378 (18. řádek) sedí s výkladem 061r |
| 073r | 159 | 81 / 9 / 4 … 784 / 28 / 14 | praporec 1 u 400 |
| 080r | 173 | 81 / 9 / 3 … 784 / 28 / 9 | „411“ místo 441 (potvrzeno) |
| 087r | 187 | 81 / 9 / 2 … 784 / 28 / 7 | foliace „51“ |
| 094r | 201 | 81 / 9 / 1 … 784 / 28 / 5 | foliace „58“ |
| 101r | 215 | 81 / 9 / 1 … 784 / 28 / 4 | – |
| 108r | 229 | 81 / 9 / 1 … 784 / 28 / 4 | – |
Popis sloupců odpovídá výkladu: 061r (3. sloupec = první řada, 2. = počet) a 071r–071v (1. praporce, 2. úhrn lidu,
3. ve které řadě odlomit, 4. kolikrát = Glid ÷ n dolů). Na všech sedmi stranách jsem tuto hodnotu Mal ověřil.
Na 062r a 073r jsem doplnil odkaz na výklad ([[061r]], [[070v]]).

## Sporná místa (k rozhodnutí)
1. **070v „Haupt general“** (zalomení řádku bez spojovníku): v textu stojí „Hauptgeneral“ = vrchní generál.
   Alternativa je „hejtman, generál“. Ponecháno podle zadání.
2. **061r „inn den andern Büchlin“**: CS „v druhé knížce“ (smyslem 027r), alternativa „v ostatních knížkách“.
3. **priloha-3 „in die mit in vier glider stehen“**: *mit* stojí na konci řádku u pravého okraje a pokračuje *in vier
   glider*. Patrně jde o zkomolené *mit[te]*. CS „[vstoupit] doprostřed[?] a postavit se do čtyř řad“.
4. **priloha-3, popisky N° 1–3**: tabule je číslována opačně než text (pozn. 3). Ponecháno, jen upozorněno.
5. **priloha-2, 1. odstavec** *ist sehr nützlich gegen den Feindt zu handlen sind schädlich*: věta je neúplná, doplněno
   „[rohy mu] jsou škodlivé“ (pozn. 1).
6. **072r** *der gestreng vnd oberst Herr Sebastian Schärtle*: „statečný a nejvyšší pan“. *oberst* může narážet na
   Schertlinovu hodnost (Oberster). Ponecháno doslovně.

## Návrhy do glosáře
- `pochodovy-sik`: doplnit tvary **langen zůg** a **langen Feldzůg** (teď fungují jen díky normalizaci ů → u).
  **Samotné *zug / zůg* u Lhora = pochod**, ne „tažení“. Navrhuji výjimku v knižním glosáři, nebo u Lhora *zug*
  neodkazovat (tak jsem postupoval).
- `trojuhelnik`: doplnit tvar **Driangels** (061r, nadpis). Odkaz teď funguje díky normalizaci.
- `ctverec`: Quatrat/Quadrat už v glosáři jsou. Tvar *quatrierten Schlachten* (priloha-2, pod falcem) není potřeba.
- `fortel` (výhoda, fígl) zůstává bez hesla podle zadání. Pokud se objeví i jinde, navrhuji obecné heslo.
- Osoba pro rejstřík: **Sebastian Schertlin von Burtenbach** (tisk *Schärtle*, 072r).
