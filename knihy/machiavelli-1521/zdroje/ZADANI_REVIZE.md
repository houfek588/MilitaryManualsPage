# Zadání revize – Machiavelli, Libro della arte della guerra (Florencie 1521)

Revize celé knihy po překladu ve 13 dávkách (zprávy `zdroje/kontrola/preklad-*.md`). Platí
`zdroje/ZADANI_AGENTUM.md` (skeny, přepis, bloky, dialog) a `PRAVIDLA_PREKLADU.md`. Cílem je sjednotit dávky,
opravit chyby přepisu a překladu a dát stranám `stav: zkontrolovano` (`overeno_clovekem` zůstává `false`).
Závazná terminologie: `python -I nastroje/glosar_io.py knihy/machiavelli-1521` (glosář byl po překladu doplněn).

## Postup
1. Přečti `ZADANI_AGENTUM.md`, tento soubor a zprávu dávky, která tvé strany přeložila (`preklad-<dávka>.md` –
   nejistá čtení, sporná místa, rozdíly proti Wikisource).
2. Každou stranu porovnej se skenem (zvětšené pruhy, viz ZADANI_AGENTUM) a s `zdroje/wikisource/`: úplnost (žádná
   vynechaná věta / replika), hranice stran, pravopis tisku, věrnost a čtivost překladu, sjednocení níže.
3. Ukládej stranu po straně, na konci `python -I nastroje/over_strany.py knihy/machiavelli-1521 <id …> --prisne`
   (0 chyb) a `python -I nastroje/over_glosar_odkazy.py knihy/machiavelli-1521` (odkazy z tvých stran musí vést na
   heslo, jinak závorky zruš nebo uprav tvar podle tisku).

## Závazné sjednocení (rozhodnutí autora projektu a hlavní relace)
| Originál | Česky | Pozn. |
|---|---|---|
| capitano, capitani (velitel vojska – antický i současný, „il capitano“ obecně) | **vojevůdce {Capitano}** | rozhodnutí autora projektu; „kapitán“ jen u kondotiérů a hodnosti setniny, bez odkazu |
| capitano generale | **vrchní vojevůdce {capitano generale}** | ne „generální kapitán“ |
| capo generale (del battaglione) | **hlavní velitel {capo generale}** | velitel bataillonu |
| ordinanza (milice z poddaných) | **domobrana {ordinanza}** | kde jde o bitevní šik: „šik“ bez odkazu |
| huomini d'arme | **kyrysníci {huomini d'arme}** | genti d'arme = těžká jízda / jízda podle smyslu |
| battaglione / battaglia (oddíl 450 mužů) | **bataillon / šik** | battaglia ve smyslu boje = bitva jen tam, kde to smysl vyžaduje |
| giornata / zuffa | **bitva / srážka** | |
| connestabile, conestabole | **konetábl** | ne „konstábl“ (to je v glosáři dělostřelec) |
| capidieci, capodieci | **desátník** | |
| centurione / centuria | **setník / centurie** | |
| veliti (ordinarij, estraordinarij) | **velité** (řádní, mimořádní) | ne „velitové“ |
| scudati, fanti con lo scudo | **štítonoši** | |
| picche ordinarie / estraordinarie | **řádní / mimořádní pikenýři** | |
| scoppiettieri | **střelci** | ne „ručničáři“ |
| suono | **hudba** (signální; „dát znamení hudbou“) | ne „polní hudba“ / „signál“ střídavě |
| tergiduttore | **tergiduktor** | |
| carriaggi / impedimenti / disarmati | **vozy (trén) / zavazadla / nebojovníci** | |
| alloggiamento | **ležení** (jednotlivé místo v něm „ubytování“) | ne „tábor“ |
| steccato (v ležení) | **palisáda** | |
| fortezza | **pevnost** | fortificatione = opevnění |
| deletto | **odvod** | |
| soldo | **žold, služba za žold** | |
| primo / secondo / terzo ordine, schiera (linie šiků za sebou) | **sled** | ordine jinak = řád, uspořádání, ne „rozkaz“ |
| esercito quadrato | **čtvercové vojsko** | |

- **Nadpisy knih** jednotně: „Kniha první (druhá … sedmá) o umění války Niccola Machiavelliho, florentského občana
  a sekretáře, Lorenzu di Filippo Strozzimu[, florentskému patricijovi]“ – závěrečný přívlastek jen tam, kde ho má
  tisk; tečka podle tisku. Proemio: „Předmluva Niccola Machiavelliho, florentského občana a sekretáře, ke Knize
  o umění války, Lorenzu di Filippo Strozzimu, florentskému patricijovi.“ (podle skutečného znění tisku).
- **Mluvčí** v `cs` vždy tučně: **Fabrizio.**, **Cosimo.**, **Zanobi.**, **Battista.**, **Luigi.** Jméno mluvčího
  osamocené na konci strany = samostatný blok, replika na další straně `pokracovani: true`.
- **Ozdobný znak „Et“** (velká ligatura podobná Æ / Ɛ, i uprostřed věty za čárkou) přepisuj všude jako **„Et“**;
  běžné „&“ ponech „&“, malé „et“ jako „et“. Dávka B2 ji psala „E“ – oprav podle skenu.
- **Iniciály**: chybějící iniciála (prázdné místo s návodnou literou) se doplní do slova a zmíní poznámkou jen na
  první straně knihy, kde chybí, jednotným zněním: „V exempláři chybí iniciála; písmeno doplněno podle návodné litery.“
- **Tiskové chyby**: ponech v `de`, vysvětli v poznámce. Ověř v Errata (123 v – 124 r, strany `123v`, `124r`;
  „Car.“ = list, „uer.“ = řádek počítaný přes celý list: líc 1–30, rub 31–60), zda je opravují – pak poznámka „Opraveno
  v Errata (124 r): …“.
- Odkazy `{…}` jen na hesla glosáře, při prvním výskytu na stránce. Vlastní jména bez závorek.

## Hranice dávek
Každý revizor ověří návaznost **na začátku svého úseku** s poslední stranou předchozího úseku (jen čti, needituj):
rozdělené slovo patří celé na stranu, kde končí; replika přes hranici má na další straně `pokracovani: true`
a `cs` předchozí strany nekončí zdvojeným slovem. Nesoulad oprav na své straně, nebo ho popiš ve zprávě.

## Známá místa k ověření
- 016v: poznámka o „Marchese di Mantova“ (Francesco I. Gonzaga, 1404?) – Gonzagové markýzi až od 1433; oprav výklad.
- 033r/033v: „mille cinquecento capidieci“ vs. výpočet 600 – ověř čtení a Errata.
- 086v „.xxxi. braccio“, 088v „di dietro“ – Errata.
- 006r: číslo listu v náhledu vypadá jako „5“ – jen poznámka o chybné foliaci, pokud se potvrdí.

## Výstup
- Zpráva `zdroje/kontrola/revize-<dávka>.md`: co bylo opraveno (souhrnně), sporná místa k rozhodnutí autora (IT + CS
  + důvod), oddíl **„Stáhnout ve větším rozlišení“** jen se stranami, kde náhled **opravdu** nestačí ke čtení
  slov (ne kvůli samotným akcentům – ty uveď souhrnně jednou větou). Do odpovědi shrnutí do 10 řádků.
- Glosář needituj; návrhy hesel do zprávy. Dočasné soubory jen ve vlastní podsložce scratchpadu.
