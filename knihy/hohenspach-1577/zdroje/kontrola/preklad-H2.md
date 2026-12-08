# Překlad – dávka H2 (006r–015v, skeny 31–50)

Stav: všech 20 stran `prelozeno`, `overeno_clovekem: false`. `over_strany.py --prisne`: 0 chyb, 3 varování (posouzena,
v pořádku: „fein kräncklich“ je skutečné slovo; 010r a 015v jsou krátké bloky s číslem). `over_glosar_odkazy.py`:
0 nefunkčních odkazů. Originál byl přepsán podle skenů (`pdf/i031–i050.jpg`). OCR v tomto úseku (ř. 634–1160)
je u seznamů nepoužitelné (rozpadlé sloupce, chybějící čísla), přepis je proto ze skenu.

## Obsah
- **006r–006v**: další triky hejtmanského písaře: jak za nemocného vydávat mrtvého (pachole z trénu v
  lancknechtském šatu, domluva s rotou), jak protlačit „slepé“ (smyšlené) jméno při čtení po čtyřech, jak
  zadržet knechta, který chce být vyškrtnut (žold pak zůstane hejtmanovi).
- **007r**: písař má hlídat rejstřík přehlídkového písaře. Uhry: liché zlaté („Vyrten“, ¼), poručík tam
  nestojí v předním listu, ale jako první muž při čtení. Je tam málo prostých knechtů.
- **007v–008v**: Francie: přehlíží se po řadách (5 mužů v řadě, 300 mužů = 60 řad), do řad se staví
  markytáni, nevěstky a chlapci. Úplatky komisařům, výplata nepočítaných peněz v pytlích, „odírání“ knechtů
  hejtmany. Značky pro druhou a třetí přehlídku na starý rejstřík (–+–, –+–+–).
- **008v–009v**: opisování rejstříku pro novou přehlídku. Trik se zvýšeným žoldem a čtení ze starého nebo
  nového rejstříku. Závěrečný součet se píše až při výplatě. Co patří na přední list.
- **010r–015v**: vzorový přehlídkový rejstřík hejtmana Hanse von Barck (1566): přední list (velitelé a
  čeleď, 22 osob), prázdná strana, pak knechti po deseti na stranu s přeplatky a souhrnem „Person … Vbersöld …“.
  Na 015v jsou první střelci z hákovnic (H.). Rejstřík pokračuje na 016r.

## Notace přeplatků (rozhodnutí přepisu)
- Přeplatky (Vbersöld) se počítají **v žoldech po 4 zl.** nad základní žold (ověřeno vzorem na 005r, sken 29:
  „iʒ. ist 10. fl.“, „j. ist 8. fl.“, a uherskými příklady na 007r: 7/9/11/13 zl. = ʒ¼ / j¼ / iʒ¼ / ij¼).
- Polovinové znaménko tisku (tvar podobný ȝ/ʒ, např. „vʒ“ = 5½) přepisuji jako **`ʒ` (U+0292)**. Sázené
  zlomky v součtech („37½“, „8½“) a uherské „¼“ jako znaky ½ a ¼. **Doporučuji sjednotit se stranou 005r (dávka
  H1)**, kde je řada „ʒ. j. iʒ. ij. iiʒ. …“.
- Čáru „gut gemacht“ přepisuji jako „—“ (dlouhá) nebo „–“ (krátká) podle tisku. Na 010v, 011r, 012v jsou vlevo
  mezi čarami svislé linky. Mám je za stopy výplňkového materiálu, ne za značku –+–, a do přepisu je nedávám.
- Roman. čísla ponechána i v `cs`. Výklad značek je v poznámce na 010v, na dalších stranách se na něj odkazuje.

## Ověřené výpočty (součty přeplatků)
| strana | položky | tisk | stav |
|---|---|---|---|
| 010v | 9+6+5+3+1+1+1 = 26 | 25 | **nesouhlasí** (u šikovatele „iij“, u furýra porušená litera „j“; při „ij“ by souhlasilo) |
| 011r | 7 × j = 7 | 6 | **nesouhlasí** (všech 7 značek zřetelných) |
| 012r | 6+5½+…+1½ = 37½ | 37½ | OK |
| 012v | 1+½+2+1+2+1+1+1+1+1 = 11½ | 11 | **nesouhlasí** (značka u Hanse Schmida porušená, tvar „f“; jako ʒ by souhlasilo) |
| 013r | 8 × j + 2 × ʒ = 9 | 9 | OK |
| 013v | 9 × j + iʒ = 10½ | 10 | **nesouhlasí** (iʒ zřetelné) |
| 014r | 7 × j + 3 × ʒ = 8½ | 8½ | OK |
| 014v | 6 × j + 4 × ʒ = 8 | 8 | OK |
| 015r | 8 × j + 2 × ʒ = 9 | 9 | OK |
| 015v | 4 × j = 4; osob 4 + 5 H = 9 | 4; 9; Hacken 5 | OK |
Počty osob souhlasí všude. Nesoulady jsou vysvětleny v poznámkách.

## Sporná čtení a místa ověřená ve skenu
- 006r „so leg ein Hurenjungē“ → „Hurenjungen“. Přeloženo „pachole z trénu“ s poznámkou.
- 006v „ein blinden geschehend … machen“ → „udělat slepého vidoucím“. Poznámka vysvětluje Blinder (smyšlený knecht).
- 006v „ein puncten machen / also .j.“: tisk má tečku vyjádřenou literou „.j.“, ponecháno. Podobně na 008v „noch ein strich .j. also –+–“.
- 007r „Vyrten“ (snad „Vierten“, čtvrtiny). V poznámce, bez `{}`.
- 007v/008r „Transerier“ / „Transcrirer“ jsou dvě zkomoleniny franc. *trésoriers*. Přeloženo „pokladníci“ s poznámkou, bez `{}` (glosář zná jen „Tresonier“).
- 007v „das ding / so in den Latz gehörig / zerspalten ist“: eufemismus pro ženy v lancknechtském šatu. Přeloženo doslovně, s poznámkou.
- 008r „10. fl. drey Sold“: 3 žoldy = 12 zl., nejasný vztah k 10 zl. Ponecháno, poznámka.
- 008r „gond einem … ab“ (alemanské *gond* = gehen). Zkratky „seinē, dz, seltē, Mañ, dañ“ rozepsány.
- 008v „leßt jme der Hauptmann ein jungen passieren“ → „nechá projít [i] pachole“. Výklad je nejistý, je v poznámce.
- 008v „Knebelspieß“ → „knebelspieß“ s poznámkou (kopí s příčkou).
- 008v/009r slovo „Mu-|ster“ rozdělené přes hranici stran přesunuto celé na 009r („Muster Register mustern“).
- 009r „vbersetz ich 10. der 12. fl.“: zřejmě „oder“. Ponecháno, poznámka.
- 009v „so wil ich an jhnen nachgesetztes klein Muster Register …“ → „chci přesto … opatřit obecným předním listem“. Výraz „an jhnen“ je nejasný.
- 010v „Lentenampt“ je tisková chyba za Leutenampt (převrácené u/n). Ponecháno, v cs „poručík“ bez `{}`.
- 010v „Waibel“ (2×): v cs „šikovatel“ s poznámkou „patrně obecní šikovatelé“.
- 014v–015v: abecední smyšlená jména A–Z. Na místě Y je „Jsack Jhemisch von J.“ s literou I/J, stejnou jako u „Jacob Jeger“. Přepsáno „J“.
- I/J: literu I/J přepisuji jednotně jako „J“ („Jn Hungern“, „Jn Franckreich“, „Jsack“). Doporučuji sjednotit s ostatními dávkami.

## Terminologická rozhodnutí
- Vbersöld = přeplatek (podle glosáře); „Person“ = „osob“. Pro souhrnné řádky: „Osob 10. Přeplatků 37½.“
- Musterschreiber = přehlídkový písař (`{Musterschreiber}` vede na heslo „písař“).
- forder blat / Staat = přední list / stav (`{Staat}` vede na heslo „stav“).
- Trommenschlager = bubeník, Pfeiffer = pištec – **bez `{}`**, protože glosář tvary váže na heslo „hudba“ (soubor
  hudebníků), což u jednotlivce zavádí. Reutknecht = podkoní, Koch = kuchař (bez `{}`).
- Místní jména: známá města česky (z Ulmu, z Augsburgu, z Nördlingenu, z Kemptenu, z Mnichova, z Norimberka,
  z Gdaňska, z Vídně, z Lindau, z Feldkirchu, z Biberachu, z Göppingenu, z Kremže, z Harzu). Ostatní a zkratky
  podle tisku („z Werth“, „ze Stam“, „z L.“). U šlechticů na 012r (Sundheim, Esch, Stadian, Schreck, Liebenthal)
  je predikát „von“ ponechán.

## Návrhy do glosáře (needitováno)
| id | cs | de (tvary) | kategorie | pozn |
|---|---|---|---|---|
| vbersold (doplnit tvar) | přeplatek | Vbersöld, vbersolden | žold | součet přeplatků v rejstříku; počítá se v žoldech po 4 zl., ʒ = ½ |
| hackengulden | hákovnicový zlatý | Hacken güldin, Hacken gülden | žold | příplatek střelci z hákovnice (zatím Hacken gülden → „zlatý“) |
| forder-blat | přední list | forder blat, fordern blat, forder blatt, vorblat | správa | první list rejstříku se stavem velitelů (Staat) |
| pokladnik (doplnit tvar) | pokladník | Transerier, Transcrirer | úřady | zkomolené franc. trésoriers |
| bubenik | bubeník | Trommenschlager, Trommenschlaher | hudba | oddělit od hesla „hudba“ (u jednotlivce) |
| pistec | pištec | Pfeiffer | hudba | dtto |
| blinder | slepý (smyšlený knecht) | blinden, Blinder | podvod | jméno v rejstříku bez skutečného muže |
| knebelspiess | knebelspieß (kopí s příčkou) | Knebelspieß | zbraně | zbraň hejtmanů |
| feustling | pistole | Feustling | zbraně | malá ruční palná zbraň |
| hurenjunge | pachole z trénu | Hurenjungen | trén | |
| reitknecht | podkoní | Reutknecht | čeleď | |
| porucik (doplnit tvar) | poručík | Lentenampt | hodnosti | tisková chyba v tisku 010v (a snad 004r) |

## Osoby a místa pro rejstřík
- Hans von Barck – smyšlený hejtman vzorového rejstříku (010r). Ostatní jména vzoru (Juncker Hans Krenstaller,
  Jörg von Sundheim, Albrecht von Esch, Hans von Stadian, Wolff Schieneck von Schreck, Leonhart von Liebenthal
  a abecední řada Adam Alster … Zimprecht Zapff) jsou vzorová a do rejstříku osob je nedoporučuji.
- Místa: Uhry (Hungern), Francie (Franckreich), Ulm, Augsburg, Nördlingen, Kempten, München, Nürnberg, Danzig,
  Wien, Lindau, Feldkirch, Biberach, Göppingen (Geppingen), Krems (Krembs), Fridberg, Harz (Hartz).
