# Zadání revize – Giovan Matteo Cicogna, Il primo libro del trattato militare (Benátky 1567)

Všechny strany jsou přeložené (`stav: prelozeno`). Úkol: nezávislá odborná korektura dávky – přepis `de` proti skenu, věrnost
a čeština `cs`, terminologie, výpočty, poznámky. Pravidla přepisu, obrazců a terminologie jsou v `ZADANI_AGENTUM.md` a platí dál.
Nejdřív přečti i `kniha.yaml`, zprávy `zdroje/kontrola/preklad-*.md` svých stran a přehled glosáře
`python -I nastroje/glosar_io.py knihy/cicogna-1567`. Zprávy jsou tvrzení, ne ověřený výsledek.

Překladatelé četli sken jen jednou. Porovnání řádek po řádku je proto hlavní část této práce, ne namátková kontrola.

## Sjednocení napříč knihou (závazné)
- **Glosář byl po překladu doplněn:** neúplná řada (*file rotte*), pikenýr bez zbroje (*picche secche*; ne „beze zbroje“), patka píky
  (*calzo, calci*), trychtýřek, povel „Čelem sem!“, roztroušeně (*alla sfilata*), velká a krátká arkebuza, počty (*abbaco*), střelivo
  a zásoby (*monitioni*), domobrana (*cernide*), doutnák (*corda, corde*), a tvary *fifari, labarda, celade, morioni, corazzine, spadoni,
  cortelazzi, ruota, gouernatore, sergente maggiore*. Kde pojem glosáře v `cs` nemá odkaz, doplň ho: první výskyt na straně, tvar přesně podle `de`.
  Odkaz nedávej, má-li slovo na daném místě jiný význam (*ordinanza* domobrana nebo pořádek, *ponte* hroty, *campagna* pole, *coda* ocas
  nakresleného hada, *disarmati* muži bez zbroje, skutečné *galere*, erbovní lilie).
- *coda*: u postaveného šiku (*battaglia*) i v popisech obrazců = **týl**; u pochodového šiku (*ordinanza*), manipulu nebo řady v pohybu = **konec**.
  *testa* i *fronte* = **čelo**.
- *Dichiaratione* = **Výklad**, *Descrittione* = **Popis**. *Capitano* jako hodnost = kapitán, obecně nebo o antických velitelích = **vojevůdce** (bez odkazu).
- *manipolo* = **manipul**; *sprone, sperone* galéry = **zobec**, *poppe* = **záď**, *remi* = **vesla**; *cantone* = **roh**; *sporto* = **přesah**.
- *Bissa Viola* = **Violův had**, *rosa lunata* = **půlměsícová růže**; „ve tvaru …“ jen tam, kde to vyžaduje věta.
- Věta pod obrazcem: jednotně „Tento šik bude potřebovat prostor …, to jest … kroků“ podle konkrétního znění, stopy a kroky číslem jako v tisku
  (slovy v tisku = slovy v překladu).
- Jméno autora v `cs` = **Cicogna** (tisk kolísá Cicogna / Cigogna).

## Na co se zaměřit
1. **`de` × sken řádek po řádku.** Hlídej drobný pravopis (u/v, h, &, zdvojené souhlásky, apostrofy, přízvuky), rozepsané vlnovky,
   vypadlá krátká slova (*e, di, a, che, si, non*), konce řádků a stran. Pravopis ani chyby tisku se neopravují.
2. **`cs` × `de` větu po větě:** zápor, podmět, čísla, pravá × levá, čelo × týl × bok, co se s čím přikládá. Falešní přátelé: *leuare* vyjmout,
   *banda* strana, *auanzare* zbýt, *gente* mužstvo, *fanti* pěšáci, *però* proto, *pure* přece, *uolere* mít/potřebovat, *ualere* platit, *trattenere*
   zdržet. Pak čeština: žádné italismy, žádné doslovné gerundium. Neopravuj podle vkusu to, co je správně.
3. **Návody musí vyjít.** Znovu a nezávisle projdi každý krok (kolik řad, kolik manipulů, kam se přiloží) a porovnej s nadpisem a obrazcem;
   spočítej kroužky ve výřezu. Chybu předlohy ponech a vysvětli poznámkou; nesmí ji vytvořit překlad.
4. **Obrazce:** `popis` souhlasí s obrázkem, výřez je úplný, narovnaný a čitelný.
5. **Poznámky:** co stojí jen na obecné znalosti a není jisté, označ „patrně“ nebo škrtni; opakované výklady a to, co říká glosář, zkrať. Místo,
   které je odhad, má mít poznámku. U tří typů stran uveď pramen: chybějící strana 1567, rozdíl vydání 1583, oprava z errat.

## Postup a výstup
- Edituj jen své strany a jejich obrazce. Po každé straně ulož `stav: zkontrolovano`; `overeno_clovekem` zůstává `false`.
- Nakonec `over_strany.py … --prisne` (0 chyb) a `over_glosar_odkazy.py knihy/cicogna-1567` (na svých stranách 0 nefunkčních odkazů).
- Zpráva `zdroje/kontrola/revize-<dávka>.md`: počty oprav podle druhu, důležité opravy (před → po, důvod), **sporná místa k rozhodnutí
  člověkem** (strana, IT + CS + důvod), nejistá čtení, tiskové a početní chyby, neověřená fakta, návrhy hesel.

| Dávka | Strany |
|---|---|
| R1 | titul, portret, venovani-1 – 4, spinelli-1 – 2, odpoved, obsah-1 – 3, errata, 001r, 001v, 002r |
| R2 | 002v–010v, 056v–060r (výklady a všechny tabulky) |
| R3 | 011r–017v |
| R4 | 018r–025v |
| R5 | 026r–033v |
| R6 | 034r–041v |
| R7 | 042r–049v |
| R8 | 050r–056r |
| R9 | 060v–065v |
